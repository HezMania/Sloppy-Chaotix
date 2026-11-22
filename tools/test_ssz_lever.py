"""Selected SSZ lever trajectory and activation/re-entry native checks."""
import argparse,hashlib,json,os
from collections import Counter
from pathlib import Path
from test_spring2 import Native,P,Q,O,address
R=Path(__file__).resolve().parents[1];ap=argparse.ArgumentParser();ap.add_argument('--baseline',action='store_true');args=ap.parse_args()
n=Native('auto');c=n.c;rows=[]

def signed(v):return (v+32768)%65536-32768

def actor(a,sub,x=2000,y=2136):
 n.actor(a,x,y);c.byte(a+0x2c,sub);c.byte(a+0x1e,15 if sub else 19);c.byte(a+0x40,1)

def setup(mode=0,reverse=False,cooldown=0):
 c.word(0xff84,mode);c.word(0xfe08,0);c.word(0xfe10,0x300);c.word(0xf700,1840);c.word(0xf704,2096)
 for off in range(32):c.byte(0xf560+off,0)
 n.blank(O);n.long(O,address('SSZ_Obj26C'));c.word(O+16,2000);c.word(O+20,2200)
 c.byte(O+0x3d,cooldown)
 leader=(mode>>1)&1
 if reverse:leader=1-leader
 actor(P,leader);actor(Q,1-leader if mode&1 else 1,x=2000 if mode&1 else 3000)

def run_cycle():
 seen=[]
 for tick in range(1,50):
  n.call('SSZ_Obj26C');seen.append(c.byte(O+0x22))
  assert c.word(O+20)==2200,'Temporary detection offset leaked into the object position'
  if tick==1:assert c.byte(O+0x3c)==1,'Contact did not arm the lever'
  if not c.byte(O+0x3c):return tick,seen
 raise AssertionError('Lever never released')

if args.baseline:
 setup();ticks,_=run_cycle();initial=signed(c.word(P+0x1a));c.byte(0xf602,0);n.call('Sonic_JumpHeight',a0=P);clamped=signed(c.word(P+0x1a))
 assert initial==-0xf00 and clamped==-0x400,('Original jump-release failure not reproduced',initial,clamped)
 actor(P,0);ticks,_=run_cycle();second=signed(c.word(P+0x1a))
 assert second==0,('Original cooldown failure not reproduced',second)
 rows.append(dict(initial_velocity=initial,first_air_update_velocity=clamped,second_activation_velocity=second,windup_updates=ticks))
else:
 for mode,name in ((0,'Sonic'),(2,'Tails'),(4,'Knuckles')):
  for held in (False,True):
   setup(mode);ticks,seen=run_cycle();assert ticks==35
   assert signed(c.word(P+0x1a))==-0xf00 and not c.byte(P+0x40),'Mechanical launch was button-controlled'
   start=(c.word(P+20)<<16)|c.word(P+22);expected=start;lowest=start;velocity=-0xf00;frames=0
   while velocity<0:
    c.byte(0xf602,0x30 if held else 0);n.call('Sonic_JumpHeight',a0=P);n.call('ObjectFall',a0=P)
    expected=(expected+velocity*256)&0xffffffff;velocity+=0x38;frames+=1
    actual=c.word(P+20)<<16|c.word(P+22)
    assert actual==expected and signed(c.word(P+0x1a))==velocity,('Launch trajectory changed',name,held,frames,actual,expected)
    lowest=min(lowest,actual)
   rows.append(dict(test=1,character=name,jump_held=held,windup_updates=ticks,ascent_updates=frames,rise_pixels=(start-lowest)/65536,all_ascent_updates_match_fixed_point_reference=True))
 for mode,reverse in ((0,False),(2,False),(4,False),(1,False),(3,False),(5,False),(5,True)):
  setup(mode,reverse,cooldown=8)
  for trip in range(3):
   for a in (P,Q):actor(a,c.byte(a+0x2c),x=2000 if a==P or mode&1 else 3000)
   before=[(c.word(a+16),c.word(a+20))for a in (P,Q)]
   ticks,seen=run_cycle();assert ticks==35
   expected_frames={address('SSZ_Frame_26C_'+str(i))for i in range(4)}
   assert set(seen)==expected_frames,'Incomplete source animation'
   for a in (P,Q)if mode&1 else(P,):
    assert signed(c.word(a+0x1a))==-0xf00 and not c.byte(a+0x40),('Release suppressed',mode,reverse,trip,a)
    assert c.word(a+0x18)==0,'Lever added horizontal velocity'
   assert before==[(c.word(a+16),c.word(a+20))for a in (P,Q)],'Lever teleported an actor'
   rows.append(dict(test=2,mode=mode,reverse_leader=reverse,activation=trip+1,windup_updates=ticks,animation_frames=seen,stale_bumper_cooldown_does_not_suppress_launch=True))
 # Actors outside the rectangle do not arm the lever.
 for dx,dy in ((42,0),(-42,0),(0,100),(0,-100)):
  setup();actor(P,0,x=2000+dx,y=2136+dy)
  for tick in range(40):n.call('SSZ_Obj26C')
  assert not c.byte(O+0x3c) and not c.word(P+0x1a)
  rows.append(dict(test=2,outside_offset=[dx,dy],no_false_activation=True))
 # The source checks contact again at release; leaving the lever cancels only
 # that actor, while a remaining partner can still receive the release.
 for remaining in ('neither','primary','partner'):
  setup(1);n.call('SSZ_Obj26C')
  if remaining!='primary':c.word(P+16,3000)
  if remaining!='partner':c.word(Q+16,3000)
  for tick in range(34):n.call('SSZ_Obj26C')
  assert not c.byte(O+0x3c)
  for a,role in ((P,'primary'),(Q,'partner')):
   assert signed(c.word(a+0x1a))==(-0xf00 if remaining==role else 0),('Contact-at-release failure',remaining,role)
  rows.append(dict(test=2,contact_at_release=remaining,only_contacting_actor_launched=True))
report=dict(selected_tests=[1,2],baseline=args.baseline,region='NTSC',rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),cases=rows,real_native_lever_sequence=True,real_jump_height_and_gravity=True,controlled_fixture_not_level_traversal=True,NTSC_timing_tests_not_selected=True)
(R/'32x/generated'/('test-ssz-lever-'+('baseline'if args.baseline else'fixed')+'.json')).write_text(json.dumps(report,indent=2)+'\n');print('PASS',('baseline reproduction'if args.baseline else'fixed'),len(rows),'cases',flush=True)
