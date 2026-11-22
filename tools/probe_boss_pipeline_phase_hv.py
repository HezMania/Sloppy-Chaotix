"""ROM-only late native phase timing; preserves original routine ABI."""
import os,struct,subprocess
from pathlib import Path
from test_32x_sonic import address
R=Path(__file__).resolve().parents[1]
def patch(image,label):
 image=bytearray(image);base=0x95000;target=address(label)
 assert image[base:base+256]==b'\xff'*256
 opcode=0x4ef9 if label=='CB_EndFrame' else 0x4eb9
 needle=struct.pack('>HI',opcode,target)
 nested=label in('CB_EndFrame','CB_FlushPalette','CB_QueueParticleTick')
 begin=address('ExecuteObjects')if nested else address('Level_MainLoop')
 end=begin+4096 if nested else address('Level_ChkDemo')
 entry=label in('CB_Actor','Mars_Publish','BPN_UploadSlot','CBMD_MainCapture')
 stolen=10 if label=='Mars_Publish'else 6 if label in('BPN_UploadSlot','CBMD_MainCapture')else 8
 sites=[target]if entry else[i for i in range(begin,end,2) if image[i:i+6]==needle]
 assert len(sites)==1,(label,sites)
 if label=='CB_Actor':
  if image[target:target+6]==bytes.fromhex('48e701824eb9'):
   assert image[target+4:target+10]==struct.pack('>HI',0x4eb9,address('BPN_TryServiceReady'))
   stolen=10
  else:assert image[target:target+8]==bytes.fromhex('48e701824de80008')
 if label=='Mars_Publish':assert image[target:target+10] in (bytes.fromhex('48e7fff80c380001ff8d'),bytes.fromhex('48e7fff80c380002ff8d'))
 if label=='BPN_UploadSlot':assert image[target:target+6]==bytes.fromhex('48e7ffe02448')
 if label=='CBMD_MainCapture':assert image[target:target+6]==struct.pack('>HI',0x4eb9,address('BPN_MainCaptureEnabled'))
 def stamp(off):return f''' move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,(${0xffff7ff0+off:X}).l
 move.w ($C00008).l,d0
 move.w d0,(${0xffff7ff2+off:X}).l
 move.w (sp)+,d0
 move.w (sp)+,ccr
'''
 guard=''' move.w sr,-(sp)
 cmpi.w #$110,14(a0)
 beq.s measured
 move.w (sp)+,ccr
 jmp trampoline
measured:
 move.w (sp)+,ccr
'''if label=='CB_Actor'else''
 destination='trampoline'if entry else f'(${target:X}).l'
 trampoline=f'''trampoline:
 dc.b {','.join('$'+format(b,'02X')for b in image[target:target+stolen])}
 jmp (${target+stolen:X}).l
'''if entry else''
 source=f''' org ${base:X}
{guard}{stamp(0)} jsr {destination}
{stamp(4)} rts
{trampoline}
'''
 stem=R/f'TEMPfolder/pipeline-phase-hv-{os.getpid()}';stem.with_suffix('.asm').write_text(source)
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert p.returncode==0,p.stdout
 code=stem.with_suffix('.bin').read_bytes();image[base:base+len(code)]=code;image[sites[0]:sites[0]+6]=struct.pack('>HI',0x4ef9 if entry else opcode,base)
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);return bytes(image)
