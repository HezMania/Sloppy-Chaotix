import os,sys,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
image=bytearray(Path(os.environ['MM_TEST_ROM']).read_bytes());at=address('Mars_UploadSprites');count=address('v_spritecount');body=image[at:at+6]
asm=f''' org $7FC00
 cmpi.b #5,($FFFFFE10).w
 bne.s original
 cmpi.b #12,($FFFFF600).w
 bne.s invalid
 tst.b (${count:X}).w
 bne.s invalid
 tst.b ($FFFFFFBD).w
 bne.s done
 move.b #1,($FFFFFFBD).w
 bra.s original
invalid:clr.b ($FFFFFFBD).w
original:
 dc.b {','.join('$%02X'%v for v in body)}
 jmp (${at+6:X}).l
done:rts
'''
name='TEMPfolder/mm-sat-idle';Path(name+'.asm').write_text(asm);p=subprocess.run(['asm68k.exe','/p','/o','ae-',name+'.asm,'+name+'.bin'],capture_output=True);assert not p.returncode,p.stdout
raw=Path(name+'.bin').read_bytes();assert image[0x7fc00:0x7fc00+len(raw)]==b'\xff'*len(raw);image[0x7fc00:0x7fc00+len(raw)]=raw;struct.pack_into('>HI',image,at,0x4ef9,0x7fc00);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);Path(name+'.32x').write_bytes(image)
