"""ROM-only native CAPTURED ownership latency, no state/save/load."""
import os,struct,subprocess
from pathlib import Path
from test_32x_sonic import address
R=Path(__file__).resolve().parents[1]
def patch(image):
 image=bytearray(image);base=0x95000;entry=address('BPN_AcceptCaptured');end=address('BPN_EndCapture');clone=image[entry:end]
 assert image[base:base+768]==b'\xff'*768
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
 btst #2,1(a0)
 bne.s AlreadyCaptured
 movem.l d0-d1,-(sp)
 move.w 4(a0),d0
 cmp.w ($FFFF7FF8).l,d0
 beq.s SameTicket
 move.w d0,($FFFF7FF8).l
{stamp(0)}
SameTicket:
 movem.l (sp)+,d0-d1
 jsr (${base+256:X}).l
 move.w sr,-(sp)
 btst #2,1(a0)
 beq.s NoCapture
{stamp(4)}
NoCapture:
 move.w (sp)+,ccr
 rts
AlreadyCaptured:
 jmp (${base+256:X}).l
'''
 stem=R/f'TEMPfolder/pipeline-capture-hv-{os.getpid()}';stem.with_suffix('.asm').write_text(code)
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert p.returncode==0,p.stdout
 data=stem.with_suffix('.bin').read_bytes();assert len(data)<=256
 image[base:base+len(data)]=data;image[base+256:base+256+len(clone)]=clone;image[entry:entry+6]=struct.pack('>HI',0x4ef9,base)
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);return bytes(image)
