import sys,json,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools')
import test_ssz_32x as t
from test_32x_sonic import address
root=Path.cwd();base=(root/'sonic-engine.32x').read_bytes()
source=''' org $7FF00
 cmpi.b #3,($FFFFFE10).w
 beq.s ssz
 jmp ($%X).l
ssz:
 movem.l d0/a0-a1,-(sp)
 lea ($FFFFC700).w,a1
 move.w #128,d0
 sub.w d1,d0
 lsr.w #1,d0
 jmp copy(pc,d0.w)
copy:
'''%address('BBZ_UploadArt')
source+=' move.l (a0)+,(a1)+\n'*32
source+=''' lea ($FFFFC700).w,a0
 jsr ($%X).l
 movem.l (sp)+,d0/a0-a1
 rts
'''%address('BBZ_UploadArt')
p=root/'TEMPfolder/ssz-native-profile';p.mkdir(exist_ok=True);(p/'unrolled.asm').write_text(source)
r=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-','TEMPfolder/ssz-native-profile/unrolled.asm,TEMPfolder/ssz-native-profile/unrolled.bin'],capture_output=True);assert not r.returncode,r.stdout
rom=bytearray(base);code=(p/'unrolled.bin').read_bytes();assert len(code)<256
rom[0x7ff00:0x7ff00+len(code)]=code;struct.pack_into('>HI',rom,address('SSZ_UploadTerrainRow'),0x4ef9,0x7ff00)
struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
def core(region):
 t.em.test_rom=lambda:bytes(rom)
 c=t.em.Core(root/'tools/32x/picodrive_libretro.dll',region=region)
 c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 return c
t.core=core;t.OUT=p/'unrolled';t.OUT.mkdir(exist_ok=True)
for mode in (1,3):
 for act in (3,4):
  try:r=t.placed_performance('auto',act,mode)
  except AssertionError as e:r=e.args[0]
  print(mode,act+1,r['gameplay_updates'],r['presented_frames'],r['longest_renderer_hold'],flush=True)
