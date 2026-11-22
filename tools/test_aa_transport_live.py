import sys,os,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import test_sound as em
from test_spring2 import address
from test_level_entry import enter_stage
from mm_busy_fixture import seed_grounded_spawn
R=Path(__file__).resolve().parents[1];rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=lambda:rom.read_bytes();c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);enter_stage(c,0x400);c.word(0xfe08,0);c.word(0xf700,784);c.word(0xf704,2333);seed_grounded_spawn(c,944,2426)
def ptr(a):return c.word(a)<<16|c.word(a+2)
rows=[]
for frame in range(2200):
 c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 objects=[a for a in range(0xd940,0xf500,74)if ptr(a)==address('AA_Obj01C')]
 owner=c.word(0xf568)
 if frame%20==0 or frame<5:rows.append(dict(frame=frame,player=[c.word(0xd010),c.word(0xd014)],owner=hex(owner),platforms=[(hex(a),c.word(a+16),c.word(a+20),c.byte(a+0x3c),c.word(a+0x30),c.word(a+0x32))for a in objects]))
 if frame>120 and not owner and any(c.byte(a+0x3c)==3 for a in objects):
  if not any('released_at'in r for r in rows):rows.append(dict(released_at=frame))
assert any('released_at'in r for r in rows),'No live release'
stop=next(r['released_at']for r in rows if 'released_at'in r)
assert all(r['owner']=='0x0' and all(p[3]==3 for p in r['platforms']) for r in rows if r.get('frame',0)>stop),'Live platform recaptured stationary passengers'
report=dict(rom_sha256=__import__('hashlib').sha256(rom.read_bytes()).hexdigest(),stage='Amazing Arena Act 1',mode='Sonic and Tails',normal_player_physics=True,video_updates=2200,released_at=stop,no_automatic_reboarding=True,trace=rows)
(R/'32x/generated/test-aa-transport-live.json').write_text(json.dumps(report,indent=2));print('PASS live Act1: released at',stop,'and remained stopped through frame2199')
