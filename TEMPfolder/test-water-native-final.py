import sys,os,hashlib,json
from pathlib import Path
r=Path.cwd();sys.path.insert(0,str(r/'tools'));import test_sound as e
from test_level_entry import enter_stage
p=r/'TEMPfolder/water-final-native.bin';e.test_rom=lambda:p.read_bytes();c=e.Core(r/'tools/32x/picodrive_libretro.dll',region='auto')
c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
assert c.byte(0xf600)==12 and c.word(0xfe10)==0x800,(c.byte(0xf600),c.word(0xfe10))
assert c.word(0xff84)==1
enter_stage(c,0x501);assert c.byte(0xf64c)==1 and c.word(0xf646)==0x72e
start=c.word(0xfe04)
for f in range(600):c.word(0xd034,127);c.run(1)
assert (c.word(0xfe04)-start)&65535==600
result=dict(native_rom_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),default_world=True,default_sonic_and_tails=True,mm2_water=True,ntsc_updates=600,video_frames=600)
(r/'32x/generated/test-water-native-build.json').write_text(json.dumps(result,indent=2));print(result,flush=True);os._exit(0)
