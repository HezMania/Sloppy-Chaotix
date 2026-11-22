import os,sys,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
image=bytearray(Path(os.environ['MM_TEST_ROM']).read_bytes());at=address('Level_UploadHScroll');delta=struct.unpack_from('>b',image,at+7)[0];lines=at+8+delta
asm=f''' org $7FC00
 cmpi.b #4,($FFFFFE10).w
 blo.s lines
 lea ($C00004).l,a5
 move.l #$7C000003,(a5)
 move.l ($FFFFCC00).w,($C00000).l
 rts
lines:jmp (${lines:X}).l
'''
name='TEMPfolder/mm-hscroll-candidate';Path(name+'.asm').write_text(asm);p=subprocess.run(['asm68k.exe','/p','/o','ae-',name+'.asm,'+name+'.bin'],capture_output=True);assert not p.returncode,p.stdout
raw=Path(name+'.bin').read_bytes();assert image[0x7fc00:0x7fc00+len(raw)]==b'\xff'*len(raw);image[0x7fc00:0x7fc00+len(raw)]=raw;struct.pack_into('>HI',image,at,0x4ef9,0x7fc00);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);Path(name+'.32x').write_bytes(image)
