"""Selected native BBZ bridge checks; --fixture isolates new code in a disposable ROM.
No presentation or NTSC timing claim is made by this functional oracle.
"""
import sys,os,json,hashlib,itertools,random
from pathlib import Path
r=Path(__file__).resolve().parents[1]
os.chdir(r)
if '--fixture' in sys.argv:
 import test_boss_bbz_bridge_fixture
 test_boss_bbz_bridge_fixture.build()
 os.environ['ENGINE_TEST_ROM']=str(r/'TEMPfolder/bbz-bridge-fixture.32x')
 os.environ['ENGINE_TEST_LISTING']=str(r/'TEMPfolder/bbz-bridge-combined.lst')
from test_spring2 import Native,P,Q,O,address
n=Native('auto');c=n.c;counter=address('CB_IntroBridgeCounter')&65535
for a in range(0xd940,0xf500,74):n.blank(a)
c.byte(0xff8d,2);c.byte(counter,6);n.call('CB_BBZ_SpawnBridge')
bridges=[a for a in range(0xd940,0xf500,74)if n.readlong(a)==address('CB_BBZ_Bridge')]
assert len(bridges)==5
assert [c.word(a+16)for a in bridges]==list(range(0xe10,0xf11,0x40))
for a in bridges:
 assert c.word(a+20)==0x53c and c.byte(a+0x30)==8
 for actor in(P,Q):c.byte(actor+0x2a,8);c.byte(actor+0x41,77)
 before=[n.snapshot(actor)for actor in(P,Q)];n.call('CB_BBZ_Bridge',a0=a)
 assert before==[n.snapshot(actor)for actor in(P,Q)],'Postintro bridge claimed/corrected player'
n.call('CB_BBZ_SpawnBridge');assert sum(n.readlong(a)==address('CB_BBZ_Bridge')for a in range(0xd940,0xf500,74))==5
print('PASS postintro five sourceposes, no synthetic collision, duplicate spawn',flush=True)
rng=random.Random(0x4800);cases=0
for ps,qs,owners in itertools.product((0,2,8,10,255),(0,2,8,10,255),((1,1),(1,0),(0,1),(0,0))):
 n.blank(O);n.long(O,address('CB_BBZ_Bridge'));c.byte(O+5,2);c.byte(O+0x25,60);c.byte(O+0x30,8);c.byte(0xff8d,0)
 expected=[]
 for actor,status,same in zip((P,Q),(ps,qs),owners):
  for off in range(4,74):c.byte(actor+off,rng.randrange(256))
  c.byte(actor+5,2);c.byte(actor+0x2a,status);c.byte(actor+0x41,60 if same else 77)
  b=bytearray(n.snapshot(actor))
  if same and status&8:b[0x2a]=(status&~8)|2;b[0x41]=0
  expected.append(bytes(b))
 n.call('CB_BBZ_Bridge',a0=O)
 assert expected==[n.snapshot(actor)for actor in(P,Q)],('Incorrect standing release',ps,qs,owners)
 cases+=1
print('PASS ownership cases',cases,flush=True)
# Native oracle holds the gameplay CPU; these are functional callback calls,
# not video-timing measurements.
for a in range(0xd940,0xf500,74):n.blank(a)
for actor in(P,Q):n.actor(actor,0,0)
c.byte(0xff8d,2);c.byte(counter,1);c.word(0xf700,0xe00);c.word(0xf704,0x3b0);n.call('CB_BBZ_SpawnBridge')
bridges=[a for a in range(0xd940,0xf500,74)if n.readlong(a)==address('CB_BBZ_Bridge')]
for tick in range(1000):
 for a in bridges:n.call('CB_BBZ_Bridge',a0=a)
 if c.byte(counter)==6:break
else:raise AssertionError('Original collapse did not finish')
assert all(c.byte(a+0x30)==8 and 0x53c<=c.word(a+20)<=0x53e for a in bridges)
print('PASS original collapse counter and threshold',tick+1,flush=True)
proof=dict(fixture="--fixture" in sys.argv,sha256=hashlib.sha256(n.image).hexdigest(),postintro_original_sprite_poses=True,postintro_has_no_collision=True,duplicate_spawns_prevented=True,release_cases=cases,actor_bytes_exact=True,collapse_callbacks=tick+1,original_random_step_and_threshold=True,timing_not_measured=True)
(r/'32x/generated/test-bbz-boss-bridge.json').write_text(json.dumps(proof,indent=2)+'\n');sys.stdout.flush();os._exit(0)
