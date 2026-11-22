import os,sys,re,struct,subprocess,json,functools
from pathlib import Path
sys.path.insert(0,'tools');import test_sound as em
from test_32x_sonic import address
address=functools.lru_cache(None)(address);raw=Path(os.environ['MM_TEST_ROM']).read_bytes();image=bytearray(raw);start=address('BBZ_LoadObjects');entry=image.index(bytes.fromhex('0C50FFFF'),start,start+700) if not os.environ.get('SCAN_CANDIDATE') else 0x1cc40
asm=f''' org $7FE00
 tst.b ($FFFFF5C0).w
 beq.s done
 clr.b ($FFFFF5C0).w
 jsr (${address('MM_GetObjectList'):X}).l
 lea ($FFFFFC00).w,a2
 lea ($FFFF9F00).w,a4
 moveq #1,d2
 move.w ($FFFFF700).w,d4
 subi.w #128,d4
 move.w ($FFFFF704).w,d5
 subi.w #128,d5
 jsr (${entry:X}).l
 move.b #1,($FF7400).l
done:rts
'''
Path('TEMPfolder/scan-debug-hook.asm').write_text(asm);p=subprocess.run(['asm68k.exe','/p','/o','ae-','TEMPfolder/scan-debug-hook.asm,TEMPfolder/scan-debug-hook.bin'],capture_output=True);assert not p.returncode,p.stdout
hook=Path('TEMPfolder/scan-debug-hook.bin').read_bytes();image[0x7fe00:0x7fe00+len(hook)]=hook;struct.pack_into('>I',image,address('VBla_Music')+2,0x7fe00);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
em.test_rom=lambda:bytes(image);c=em.Core('tools/32x/picodrive_libretro.dll');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xfe10,0x500);c.word(0xff8e,2);c.word(0xfe02,1);c.run(480);c.word(0xf63a,1);c.run(3)
for i in range(96*74):c.byte(0xd940+i,0)
for i in range(384):c.byte(0xfc00+i,0)
for i in range(32):c.byte(0x9f00+i,0)
c.word(0xf77a,0);c.word(0xf700,1909);c.word(0xf704,1548);c.byte(0x9f41,0);c.byte(0x7400,0);c.byte(0xf5c0,1);c.run(3);assert c.byte(0x7400)==1
objects=[]
for a in range(0xd940,0xf500,74):
 ptr=c.word(a)<<16|c.word(a+2)
 if ptr:objects.append([hex(ptr),c.word(a+16),c.word(a+20),c.byte(a+0x48),c.byte(a+0x2c)])
print('COUNT',c.word(0xf77a),'OBJS',objects,flush=True);print('FLAGS',bytes(c.byte(0xfc00+i)for i in range(160)).hex(),flush=True);os._exit(0)
