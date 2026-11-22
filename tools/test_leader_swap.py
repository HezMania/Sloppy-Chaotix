"""User-selected functional checks, groups 1 and 2. No timing benchmark."""
import argparse, hashlib, json, os
from pathlib import Path
from test_spring2 import Native, P, Q, O, address

ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser();parser.add_argument('kind',choices=('native','live'));parser.add_argument('--mode',type=int,default=1);args=parser.parse_args()
rows=[]

def native():
 n=Native('auto');c=n.c
 def setup(mode=1,air=False,rolling=False):
  c.word(0xff84,mode);c.word(0xfe08,0);c.byte(0xf600,12);c.byte(0xf7cc,0);c.byte(0xf64c,0)
  c.byte(address('f_lockctrl')&65535,0);c.byte(address('f_lockmulti')&65535,0)
  for i in range(32):c.byte(0xf560+i,0)
  n.actor(P,1000,400,0x345,0x123,rolling,air);n.actor(Q,1056,380,0x234,0xff80,rolling,air)
  n.long(P,address('SonicPlayer'));n.long(Q,address('TailsFollower'))
  c.byte(P+0x2c,mode>>1&1);c.byte(Q+0x2c,1-(mode>>1&1));c.word(0xf500,6)
  c.byte(0xf605,0x40);c.word(0xf602,0x4040);c.byte(0xfe15,21);c.byte(0xf64d,28);c.word(0xf7ce,0x1122)
 def call():n.call('Players_CheckLeaderSwap')
 def physical(a):return n.snapshot(a)[4:0x36]+n.snapshot(a)[0x3a:]
 for mode in (1,3,5):
  for state,air,roll in [('standing',False,False),('running',False,False),('airborne',True,False),('rolling',False,True),('airborne roll',True,True)]:
   setup(mode,air,roll);c.word(P+0x36,600);c.word(P+0x38,300)
   p,q=physical(P),physical(Q);call()
   assert physical(P)==q and physical(Q)==p,('Physical state moved',mode,state)
   assert n.readlong(P)==address('SonicPlayer') and n.readlong(Q)==address('TailsFollower')
   assert c.word(P+0x36)==600 and c.word(P+0x38)==300,'Powerup expiry ownership'
   assert (c.byte(0xfe15),c.byte(0xf64d),c.word(0xf7ce))==(28,21,0x2211),'Air did not follow identity'
   assert c.word(0xf500)==6 and not c.word(0xf502),'AI initialized incorrectly'
   assert c.word(0xcb00)==1056 and c.word(0xcb02)==380 and c.word(0xcbfc)==1056,'Stale follower trail'
   call();assert physical(P)==p and physical(Q)==q,('Return swap',mode,state)
   rows.append(dict(mode=mode,state=state,exact_physical_state_preserved_both_directions=True))
 for mode in range(6):
  setup(mode);c.word(0xf602,0x7f7f);n.call('Players_FilterLeaderA');assert c.word(0xf602)==(0x3f3f if mode&1 else 0x7f7f)
  if not mode&1:
   before=n.snapshot(P),n.snapshot(Q);call();assert before==(n.snapshot(P),n.snapshot(Q))
  rows.append(dict(mode=mode,paired_A_consumed_solo_A_retained=True))
 for name,mutate in [
  ('debug',lambda:c.word(0xfe08,1)),('primary captured',lambda:c.word(0xf568,O)),('partner captured',lambda:c.word(0xf56a,O)),
  ('primary controlled',lambda:c.byte(P+0x33,1)),('partner controlled',lambda:c.byte(Q+0x33,1)),
  ('dead primary',lambda:c.byte(P+5,6)),('hurt partner',lambda:c.byte(Q+5,4)),('respawning partner',lambda:c.word(0xf500,4)),
  ('locked controls',lambda:c.byte(address('f_lockctrl')&65535,1)),('no A edge',lambda:c.byte(0xf605,0)),
  ('demo',lambda:c.byte(0xf600,8)),('size monitor',lambda:c.byte(0xf562,1))]:
  setup();mutate();before=n.snapshot(P),n.snapshot(Q);call()
  if name=='dead primary':
   assert c.byte(P+5)==2 and not n.readlong(Q),'Survivor takeover failed'
   rows.append(dict(dead_primary_automatic_takeover=True))
  else:
   assert before==(n.snapshot(P),n.snapshot(Q)),name
   rows.append(dict(unavailable=name,swap_ignored=True))
 setup();n.blank(O);n.blank(O+74);c.byte(P+0x2a,8);c.byte(P+0x41,60);c.byte(Q+0x2a,8);c.byte(Q+0x41,61)
 c.byte(O+0x2a,8);c.byte(O+0x46,2);call()
 assert not(c.byte(O+0x2a)&8) and c.byte(O+0x46)==0,'Old primary platform ownership'
 assert c.byte(O+74+0x2a)&8 and c.byte(O+74+0x46)==2,'New primary platform ownership'
 rows.append(dict(platforms='separate standing platforms',ownership_transferred=True))

 for platform in ('BasicPlatform','SwingingPlatform'):
  for shared in (False,True):
   setup();n.blank(O);n.blank(O+74)
   for a,x,y,r in ((O,1000,428,4),(O+74,1056,408,2)):
    n.long(a,address(platform));c.word(a+16,x);c.word(a+20,y);c.byte(a+5,r)
   c.byte(P+0x2a,8);c.byte(P+0x41,60);c.word(P+0x44,0x2345)
   c.byte(Q+0x2a,8);c.byte(Q+0x41,60 if shared else 61);c.word(Q+0x44,1000 if shared else 1056)
   if shared:c.word(Q+16,1008);c.word(Q+20,400)
   call()
   assert c.word(Q+0x44)==1000,'Former leader carry anchor was not initialized'
   assert c.byte(O+5)==(4 if shared else 2) and c.byte(O+74+5)==(2 if shared else 4),'Native platform routine ownership'
   old=(c.word(Q+16),c.word(Q+20));n.call('Tails_CarryPlatform',a0=Q)
   assert (c.word(Q+16),c.word(Q+20))==old,('First follower carry teleported',platform,shared)
   c.word(O+16,1003);c.word(O+20,430);n.call('Tails_CarryPlatform',a0=Q)
   assert (c.word(Q+16),c.word(Q+20))==(old[0]+3,old[1]+2)
   rows.append(dict(platform=platform,shared=shared,role_ownership_and_continued_carry=True))
 for mode in (1,3,5):
  setup(mode);call();tail=P+17*74;n.blank(tail);n.call('TailsTail',a0=tail)
  target=P if c.byte(P+0x2c) else Q
  assert (c.word(tail+16),c.word(tail+20))==(c.word(target+16),c.word(target+20)),'Tail follows old slot'
  rows.append(dict(mode=mode,tail_tracks_Tails_identity=True))
 setup(5,True);c.word(P+0x1a,0xff00);c.byte(P+0x40,1);call()
 c.word(0xf602,0x2020);n.call('Knuckles_Physics',a0=Q)
 assert c.byte(0xf538)==1,'Knuckles follower cannot glide'
 before=c.byte(0xf538);r=n.call('Knuckles_Physics',a0=P)
 assert not r[0] and c.byte(0xf538)==before,'Tails inherited Knuckles ability'
 call();assert c.byte(P+0x2c)==0 and c.byte(0xf538)==1,'Knuckles glide state lost on return'
 n.call('Sonic_Animate',a0=P)
 assert c.byte(P+0x22)==address('KnuxFrame_C0'),'Returned leader uses wrong animation'
 rows.append(dict(knuckles_glide_preserved_across_both_roles=True))

 for old_air,new_air in ((30,8),(8,30),(8,7),(30,29)):
  for shoes in (False,True):
   setup();c.byte(0xf64c,1);c.byte(0xfe15,old_air);c.byte(0xf64d,new_air);c.byte(0xfe2e,int(shoes));c.byte(Q+0x2a,0x42)
   call()
   assert (c.byte(0xfe15),c.byte(0xf64d))==(new_air,old_air),'Submerged air ownership'
   assert c.word(address('v_sonspeedmax')&65535)==(0x600 if shoes else 0x300),'Submerged leader speed'
   rows.append(dict(old_air=old_air,new_air=new_air,shoes=shoes,underwater_role_state=True))

def live():
 import test_sound as em
 from test_level_entry import enter_stage
 from mm_busy_fixture import seed_grounded_spawn
 from build_title_art import png_pixels
 from test_32x import hud_matches
 _,_,hud_sheet=png_pixels(ROOT/'artunc/HUD 32X.png',alpha=True)
 _,_,knux_hud=png_pixels(ROOT/'artunc/Players/Knuckles/Life32X.png',alpha=True)
 mode=args.mode;rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=lambda:rom.read_bytes()
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.byte(0xfe30,0);enter_stage(c,0x100);c.word(0xfffa,0)
 def xy(a):return c.word(a+16),c.word(a+20)
 def step(button=None,frames=1):
  c.buttons.clear()
  if button is not None:c.buttons.add(button)
  for _ in range(frames):c.word(P+0x34,127);c.word(Q+0x34,127);c.run(1)
 def ready(x=256,y=944):
  c.word(0xfe08,0);c.word(0xfe30,0);c.word(address('f_debugmode')&65535,0)
  seed_grounded_spawn(c,x,y);step(frames=60)
  assert c.byte(P+5)==2 and (not mode&1 or (c.word(0xf500)==6 and c.byte(Q+5)==2)),('Setup follower unavailable',xy(P),xy(Q),c.word(0xf500))
 def swap(state):
  before=[xy(P),xy(Q)];ident=c.byte(P+0x2c);frame=c.word(0xfe04)
  step(1,1) # Genesis A = libretro Y
  for _ in range(3):
   if c.byte(P+0x2c)!=ident:break
   step(1,1)
  assert c.byte(P+0x2c)!=ident,('A did not transfer control',mode,state,c.word(0xf604),c.word(0xfe08))
  after=[xy(P),xy(Q)]
  assert all(abs(after[i][j]-before[1-i][j])<32 for i in range(2) for j in range(2)),('Position jump',mode,state,before,after)
  step(1,12);assert c.byte(P+0x2c)!=ident,'Held A swapped repeatedly'
  assert not c.word(0xf602)&0x4040,'A reached physics'
  assert bool(c.word(0xf58e)&0x80)==bool(c.byte(P+0x2c)),'HUD uses configured leader'
  if c.byte(P+0x2c):assert hud_matches(c,hud_sheet,64,104,200,width=56),'Actual 32X life art: Tails'
  elif mode>=4:assert hud_matches(c,knux_hud,0,0,200,width=56),'Actual 32X life art: Knuckles'
  else:assert hud_matches(c,hud_sheet,8,104,200,width=56),'Actual 32X life art: Sonic'
  step(frames=2)
  rows.append(dict(mode=mode,state=state,before=before,after=after,one_swap_per_press=True,HUD_matches_leader=True))
 if not mode&1:
  for button in (1,0,8):
   ready();ident=c.byte(P+0x2c);step(button,3)
   assert c.byte(P+0x2a)&2,('Solo jump failed',mode,button)
   assert c.byte(P+0x2c)==ident,'Solo character changed'
   rows.append(dict(mode=mode,button=button,solo_jump=True))
  return
 ready();swap('standing');swap('standing return')
 ready();c.word(Q+16,c.word(P+16)+96);step(frames=2);old_camera=c.word(0xf700);swap('separated characters');step(frames=60)
 assert c.word(0xf700)>old_camera+16 and abs(c.word(P+16)-c.word(0xf700)-160)<=64,'Camera follows former leader'
 rows.append(dict(mode=mode,camera_tracks_new_leader=True))
 ready();step(7,12);swap('running');step(frames=25)
 ready();step(0,3);assert c.byte(P+0x2a)&2,'B did not jump';swap('airborne');step(frames=60)
 ready();step(8,3);assert c.byte(P+0x2a)&2,'Paired C did not jump';step(frames=60)
 rows.append(dict(mode=mode,C_jump_retained=True))
 # Each leader remains controllable and the former leader resumes following.
 for iteration in range(4):
  ready();swap('repeated recovery '+str(iteration));start=xy(P);step(7,30)
  assert xy(P)[0]>start[0],('New leader not controlled',mode,iteration,start,xy(P))
  assert c.byte(Q+5)==2 and c.word(0xf500)==6 and not c.byte(Q+0x33),'Former leader did not follow'
  step(0,2);assert c.byte(P+0x2a)&2,'New leader B jump failed'
 rows.append(dict(mode=mode,new_leader_movement_and_jump=True,follower_recovered=True,camera=[c.word(0xf700),c.word(0xf704)]))
 # The process owns the emulator lifetime, as in the existing fixtures.

native() if args.kind=='native' else live()
report=dict(selected_tests=[1,2],kind=args.kind,mode=args.mode,rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),cases=rows,performance_tests_not_selected=True)
out=ROOT/f'32x/generated/test-leader-swap-{args.kind}-{args.mode}.json';out.write_text(json.dumps(report,indent=2)+'\n');print('PASS',args.kind,args.mode,len(rows),'functional cases',flush=True)
