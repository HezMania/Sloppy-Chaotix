import os,sys,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
image=bytearray(Path(os.environ['MM_TEST_ROM']).read_bytes());start=address('VBlank');at=image.index(bytes.fromhex('303C070051C8FFFE'),start,start+100)
asm=f''' org $7FC00
 cmpi.b #5,($FFFFFE10).w
 bne.s legacy
 cmpi.b #12,($FFFFF600).w
 beq.s ready
legacy:
 move.w #$700,d0
waitPAL:dbf d0,waitPAL
ready:jmp (${at+8:X}).l
'''
name='TEMPfolder/mm-pal-no-delay';Path(name+'.asm').write_text(asm);p=subprocess.run(['asm68k.exe','/p','/o','ae-',name+'.asm,'+name+'.bin'],capture_output=True);assert not p.returncode,p.stdout
raw=Path(name+'.bin').read_bytes();assert image[0x7fc00:0x7fc00+len(raw)]==b'\xff'*len(raw);image[0x7fc00:0x7fc00+len(raw)]=raw;image[at:at+8]=struct.pack('>HIH',0x4ef9,0x7fc00,0x4e71);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);Path(name+'.32x').write_bytes(image);print('PAL wait',hex(at))
