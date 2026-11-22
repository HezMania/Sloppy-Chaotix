import os,sys,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
image=bytearray(Path(os.environ['MM_TEST_ROM']).read_bytes());publish=address('Mars_Publish');opl=address('ObjPosLoad')
asm=f''' org $7FC00
EarlyPublish:
 cmpi.b #5,($FFFFFE10).w
 bne.s publish
 cmpi.b #12,($FFFFF600).w
 bne.s publish
 movem.l d0-d7/a0-a6,-(sp)
 jsr (${opl:X}).l
 movem.l (sp)+,d0-d7/a0-a6
publish:jmp (${publish:X}).l
 org $7FD00
LateOPL:
 cmpi.b #5,($FFFFFE10).w
 bne.s original
 cmpi.b #12,($FFFFF600).w
 bne.s original
 rts
original:jmp (${opl:X}).l
'''
name='TEMPfolder/mm-overlap-opl';Path(name+'.asm').write_text(asm);p=subprocess.run(['asm68k.exe','/p','/o','ae-',name+'.asm,'+name+'.bin'],capture_output=True);assert not p.returncode,p.stdout
raw=Path(name+'.bin').read_bytes();assert image[0x7fc00:0x7fc00+len(raw)]==b'\xff'*len(raw);image[0x7fc00:0x7fc00+len(raw)]=raw
call=struct.pack('>HI',0x4eb9,publish);start=address('DeformLayers');at=image.index(call,start,start+300);struct.pack_into('>I',image,at+2,0x7fc00)
call=struct.pack('>HI',0x4eb9,opl);start=address('Level_MainLoop');at=image.index(call,start,start+500);struct.pack_into('>I',image,at+2,0x7fd00)
struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);Path(name+'.32x').write_bytes(image)
