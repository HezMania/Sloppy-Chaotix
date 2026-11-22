"""ROM-only timing of one native pipeline command, no state/save/load."""
import os,re,struct,subprocess
from pathlib import Path
from test_32x_sonic import address
R=Path(__file__).resolve().parents[1]
def patch(image,command):
 image=bytearray(image);base=0x95000;entry=address('BPN_Command');end=address('BPN_Configure')
 clone=image[entry:end];assert image[base:base+768]==b'\xff'*768
 def stamp(off,counter=False):return f''' move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,(${0xffff7ff0+off:X}).l
 move.w ($C00008).l,d0
 move.w d0,(${0xffff7ff2+off:X}).l
{(' addq.l #1,($FFFF7FFC).l' if counter else '')}
 move.w (sp)+,d0
 move.w (sp)+,ccr
'''
 source=f''' org ${base:X}
 cmpi.w #${command:X},d0
 bne.s BeforeDone
{stamp(0,True)}
BeforeDone:
 jsr (${base+0x100:X}).l
 move.w sr,-(sp)
 cmpi.w #${command:X},d0
 bne.s AfterDone
{stamp(4)}
AfterDone:
 move.w (sp)+,ccr
 rts
'''
 stem=R/f'TEMPfolder/pipeline-command-hv-{os.getpid()}';stem.with_suffix('.asm').write_text(source)
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert p.returncode==0,p.stdout
 code=stem.with_suffix('.bin').read_bytes();assert len(code)<=256
 image[base:base+len(code)]=code;image[base+256:base+256+len(clone)]=clone
 image[entry:entry+6]=struct.pack('>HI',0x4ef9,base)
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 return bytes(image)
