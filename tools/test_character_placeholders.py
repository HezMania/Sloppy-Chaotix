"""Options-only checks for the four selectable Sonic-clone placeholders."""
import hashlib,json,os,sys
from pathlib import Path
import test_sound as em
ROOT=Path(__file__).resolve().parents[1]
rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=lambda:rom.read_bytes()
region=sys.argv[1]if len(sys.argv)>1 else'auto'
c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);c.run(720)
assert c.word(0xff84)==1 and c.byte(0xff97)==0
names=['SONIC','SONIC & TAILS','TAILS','TAILS & SONIC','KNUCKLES','KNUCKLES & TAILS','MIGHTY','VECTOR','CHARMY','ESPIO']
def tap(b):
 c.buttons.add(b);c.run(2);c.buttons.clear();c.run(8)
def check(choice):
 assert c.word(0xa82c)==choice,('Menu selection',choice,c.word(0xa82c))
 assert c.word(0xff84)==(choice if choice<6 else 0),('Sonic clone routing',choice)
 assert c.byte(0xff97)==(choice if choice>=6 else 0),('Placeholder identity',choice)
tap(5);tap(3);assert c.word(0xa822)==2;tap(5);check(1)
for choice in range(2,10):
 tap(7);check(choice)
 if choice>=6:
  c.save_frame(str(ROOT/'TEMPfolder'/f'placeholder-{names[choice].lower()}-{region}.png'))
  tap(0);tap(5);tap(3);assert c.word(0xa822)==2;tap(5);check(choice)
tap(7);check(0)
for choice in range(9,-1,-1):tap(6);check(choice)
tap(7);check(1)
report=dict(region=region,rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),placeholder_ids=dict(zip(names[6:],range(6,10))),sonic_clones=True,options_reentry=True,wrap_both_directions=True,default_sonic_and_tails=True,scope='Options menu only; no gameplay or timing tests requested')
(ROOT/'32x/generated'/f'test-character-placeholders-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print('REPORT',json.dumps(report))
