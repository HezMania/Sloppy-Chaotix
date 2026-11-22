"""Real MM234 travel must release its standing owner and restore terrain gravity."""
import hashlib,json,os,sys,traceback
from pathlib import Path
import test_mm_real_trips as trips
ROOT=Path(__file__).resolve().parents[1]
def scenario(region='auto'):
 rows=[]
 def after(c,act,sub,mode,owner):
  slot=(owner-trips.P)//74
  entry=[]
  for a in((trips.P,trips.Q)if mode&1 else(trips.P,)):
   state=dict(actor=hex(a),x=c.word(a+16),y=c.word(a+20),status=c.byte(a+0x2a),standing_slot=c.byte(a+0x41),vy=c.word(a+0x1a))
   assert not(state['status']&8 and state['standing_slot']==slot),('Completed MM234 still owns standing actor',act,sub,mode,state,slot)
   entry.append(state)
  samples=[];c.buttons.add(7)
  try:
   for tick in range(180):
    c.run(1)
    states=[dict(x=c.word(a+16),y=c.word(a+20),status=c.byte(a+0x2a),standing_slot=c.byte(a+0x41),vy=c.word(a+0x1a),angle=c.byte(a+0x26))for a in(trips.P,trips.Q)]
    for state in(states if mode&1 else states[:1]):assert not(state['status']&8 and state['standing_slot']==slot),('Old button standing returned after release',act,sub,mode,tick,state)
    samples.append(states)
  finally:c.buttons.clear()
  if act==1:
   assert any(0<s[0]['vy']<0x8000 for s in samples[:32]),('No gravity after actual MM1 trip',mode,entry,samples[:32])
   assert any(s[0]['y']!=entry[0]['y']for s in samples[:32]),('Primary floats after walking from MM1 button',mode,entry,samples[:32])
   assert any(abs(s[0]['x']-entry[0]['x'])>=32 for s in samples),('Walking input did not move actual player',mode)
  slopes=[s[0]for s in samples if not(s[0]['status']&10)and s[0]['angle']not in(0,128)]
  if act==3:
   assert len(slopes)>=2 and len({s['x']for s in slopes})>1 and len({s['y']for s in slopes})>1,('Released actor did not follow actualMM3 slope',mode,slopes)
  ledges=sum(not(samples[i-1][0]['status']&2)and(samples[i][0]['status']&2)and any(0<s[0]['vy']<0x8000 for s in samples[i:i+4])for i in range(1,len(samples)))
  if act in(2,3):assert ledges>0,('No natural grounded-to-falling ledge transition',act,mode)
  rows.append(dict(act=act,subtype=sub,mode=mode,entry=entry,old_standing_never_returned=True,primary_gravity_samples=sum(0<s[0]['vy']<0x8000 for s in samples),follower_gravity_samples=sum(0<s[1]['vy']<0x8000 for s in samples),primary_grounded_slope_samples=len(slopes),primary_walk_off_ledge_transitions=ledges,last=samples[-1]))
  print('Checked release/walk',act,sub,mode,flush=True)
 for mode in(1,3):trips.scenario(region,mode,after)
 for mode in(0,2):trips.scenario(region,mode,after,stage_filter=(1,3))
 path=Path(os.environ['MM_TEST_ROM']).resolve();report=dict(region=region,rom_path=str(path),rom_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),real_trips_both_character_orders_and_solo=rows,normal_physics_unfrozen=True)
 (ROOT/f'32x/generated/test-mm-trip-release-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print('REPORT '+json.dumps(report),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
