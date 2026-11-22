"""ROM-only native queue phase observer, uses reserved16diagnostic bytes."""
import struct,subprocess,os
from pathlib import Path
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]
def patch(image):
 data=bytearray(image);base=0x95000
 assert data[base:base+512]==b'\xff'*512
 def stamp(off):return f''' move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,(${0xffff7ff0+off:X}).l
 move.w ($C00008).l,d0
 move.w d0,(${0xffff7ff2+off:X}).l
 move.w (sp)+,d0
 move.w (sp)+,ccr
'''
 code=f''' org ${base:X}
Begin:
{stamp(0)} jmp (${address('BPN_BeginUpdate'):X}).l
Seal:
{stamp(4)} jmp (${address('BPN_CapturePacket'):X}).l
End:
{stamp(8)} jsr (${address('BPN_EndUpdate'):X}).l
{stamp(12)} rts
'''
 stem=ROOT/f'TEMPfolder/pipeline-native-hv-{os.getpid()}';stem.with_suffix('.asm').write_text(code)
 p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))+',,'+str(stem.with_suffix('.lst'))],capture_output=True);assert p.returncode==0,p.stdout
 import re
 listing=stem.with_suffix('.lst').read_text()
 for label,target in [('Begin','BPN_BeginUpdate'),('Seal','BPN_CapturePacket'),('End','BPN_EndUpdate')]:
  dest=int(re.search(r'^([0-9A-F]{8})[^\n]*\b'+label+':',listing,re.M)[1],16)
  needle=struct.pack('>HI',0x4eb9,address(target));sites=[]
  for at in range(0,len(data)-6,2):
   if data[at:at+6]==needle:data[at:at+6]=struct.pack('>HI',0x4eb9,dest);sites.append(at)
  assert len(sites)==1,(target,sites)
 blob=stem.with_suffix('.bin').read_bytes();data[base:base+len(blob)]=blob
 struct.pack_into('>H',data,0x18e,sum(struct.unpack('>'+str((len(data)-512)//2)+'H',data[512:]))&65535)
 return bytes(data)
