"""User-selected functional death/promotion checks; no performance assertions."""
import os,json,hashlib,sys,traceback
from pathlib import Path
from test_spring2 import Native,P,Q,O,address
ROOT=Path(__file__).resolve().parents[1]
def main():
 n=Native('auto');c=n.c;rows=[]
 def setup(mode=1,choice=0,hurt=False):
  c.word(0xff84,mode);c.byte(0xfff6,choice);c.byte(0xf600,12);c.word(0xfe08,0);c.word(0xfffa,0);c.byte(0xffe2,0);c.byte(0xfe12,3)
  for i in range(32):c.byte(0xf560+i,0)
  c.byte(address('f_lockctrl')&65535,0);c.byte(address('f_lockmulti')&65535,0);c.byte(0xf605,0)
  n.actor(P,1000,400,0x200,0x100);n.actor(Q,1056,380,0x234,0xff80)
  n.long(P,address('SonicPlayer'));n.long(Q,address('TailsFollower'))
  ptag,qtag=((1,0)if choice==2 else(0,1))if choice else(mode>>1&1,1-(mode>>1&1))
  c.byte(P+44,ptag);c.byte(Q+44,qtag);c.byte(Q+5,4 if hurt else 2);c.word(0xf500,6);c.word(0xfe10,0x100);c.word(0xf72e,800)
  return qtag
 for mode,choice in[(1,0),(3,0),(5,0),(5,2),*[(1,i)for i in range(3,7)]]:
  for cause in('enemy','pit','drown'):
   tag=setup(mode,choice);before=n.snapshot(Q);lives=c.byte(0xfe12)
   if cause=='enemy':n.call('KillSonic',a0=P)
   elif cause=='pit':
    c.word(P+20,1300);n.call('Sonic_LevelBound',a0=P)
   else:
    c.byte(0xf64c,1);c.word(0xf646,100);c.byte(0xfe15,1);c.byte(0xf7ce,1);c.byte(0xf64d,30);n.call('Water_Breath',a0=P)
   assert c.byte(P+5)==6,('Death fixture',mode,choice,cause,c.byte(P+5))
   n.call('Players_CheckDeathTakeover')
   assert n.readlong(P)==address('SonicPlayer')and not n.readlong(Q)
   assert c.byte(P+5)==2 and c.byte(P+44)==tag
   for off,size in[(16,8),(24,4),(30,2),(34,2),(38,1),(42,1)]:
    assert n.snapshot(P)[off:off+size]==before[off:off+size],('Survivor physical record changed',mode,choice,cause,off)
   assert c.byte(0xfe12)==lives,'Life lost with a survivor'
   n.call('Players_CheckDeathTakeover');assert not n.readlong(Q)
   # With no follower, A reaches normal jump handling rather than being swallowed.
   c.word(0xf602,0x4040);n.call('Players_FilterLeaderA');assert c.word(0xf602)==0x4040
   rows.append(dict(mode=mode,choice=choice,cause=cause,survivor_in_place=True,fallen_removed=True,team_lives_unchanged=True))
 setup(hurt=True);c.byte(P+5,6);n.call('Players_CheckDeathTakeover');assert c.byte(P+5)==4 and not n.readlong(Q);rows.append(dict(hurt_survivor=True))
 setup();c.byte(P+5,6);c.byte(Q+0x33,0x81);c.word(0xf500,2);n.call('Players_CheckDeathTakeover');assert c.byte(P+5)==6 and n.readlong(Q)
 c.byte(Q+0x33,0);c.word(0xf500,6);n.call('Players_CheckDeathTakeover');assert c.byte(P+5)==2 and not n.readlong(Q);rows.append(dict(recovering_follower_not_promoted_until_active=True))
 setup();n.call('KillSonic',a0=Q);assert not n.readlong(Q);n.call('KillSonic',a0=P);n.call('Players_CheckDeathTakeover');assert c.byte(P+5)==6
 c.word(P+20,1400);c.word(0xf72e,800);n.call('GameOver',a0=P);assert c.byte(0xfe12)==2 and c.byte(P+5)==8;rows.append(dict(both_dead_ordinary_life_loss=True))
 setup();n.call('KillSonic',a0=Q);assert not n.readlong(Q);n.call('Players_LevelInit');assert n.readlong(Q)==address('TailsFollower');rows.append(dict(level_initialization_restores_pair=True))
 for zone in(0x200,0x400):
  setup();c.word(0xfe10,zone);c.byte(P+5,6);c.word(0xf560,120);c.byte(0xf562,1)
  c.word((address('v_aa_effects')+14)&65535,120);c.byte((address('v_aa_effects')+16)&65535,1)
  n.call('Players_CheckDeathTakeover');assert not c.word(0xf560)and not c.byte(0xf562)
  n.call('BBZ_PlayerEffects',a0=P);assert c.byte(P+30)==19
  rows.append(dict(zone=zone,leader_size_effect_does_not_resize_survivor=True))
 setup();c.byte(P+5,6);n.blank(O);c.byte(O+0x3f,1);c.word(0xf568,O);c.byte(address('f_lockctrl')&65535,1)
 n.call('Players_CheckDeathTakeover');assert not c.byte(O+0x3f)&1 and not c.word(0xf568)and not c.byte(address('f_lockctrl')&65535)
 rows.append(dict(dead_leader_capture_released=True))
 setup();c.byte(P+5,6);c.byte(Q+0x33,0x81);c.word(0xf500,4);before=n.snapshot(Q)
 n.call('Players_CheckDeathTakeover');assert c.byte(P+5)==2 and not c.byte(P+0x33)and not n.readlong(Q)
 assert n.snapshot(P)[16:24]==before[16:24]
 rows.append(dict(recovery_flight_survivor_becomes_controllable_in_place=True))
 report=dict(passed=True,rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),cases=rows,performance_not_selected=True)
 (ROOT/'32x/generated/test-death-takeover-native.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS',len(rows),'takeover cases',flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)


