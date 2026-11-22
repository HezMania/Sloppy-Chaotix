import os,sys,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
image=bytearray(Path(os.environ['MM_TEST_ROM']).read_bytes());dle=address('DynamicLevelEvents');pub=address('Mars_Publish');body=image[dle:dle+6]
asm=f''' org $7FC00
DLEBefore:
 cmpi.b #5,($FFFFFE10).w
 bne.s original
 cmpi.b #12,($FFFFF600).w
 bne.s original
 rts
original:
 dc.b {','.join('$%02X'%v for v in body)}
 jmp (${dle+6:X}).l
 org $7FD00
EarlyPublish:
 jsr (${pub:X}).l
 cmpi.b #5,($FFFFFE10).w
 bne.s done
 jsr original
done:rts
'''
name='TEMPfolder/mm-dle-publish';Path(name+'.asm').write_text(asm);p=subprocess.run(['asm68k.exe','/p','/o','ae-',name+'.asm,'+name+'.bin'],capture_output=True);assert not p.returncode,p.stdout
raw=Path(name+'.bin').read_bytes();assert image[0x7fc00:0x7fc00+len(raw)]==b'\xff'*len(raw);image[0x7fc00:0x7fc00+len(raw)]=raw;struct.pack_into('>HI',image,dle,0x4ef9,0x7fc00)
start=address('DeformLayers');call=struct.pack('>HI',0x4eb9,pub);at=image.index(call,start,start+300);struct.pack_into('>I',image,at+2,0x7fd00)
struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);Path(name+'.32x').write_bytes(image)
