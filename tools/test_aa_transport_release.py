"""Selected AA transport tests: endpoint/release, paired riders and return boarding."""
import os,json,hashlib
from pathlib import Path
from test_spring2 import Native,P,Q,O,address
R=Path(__file__).resolve().parents[1];n=Native('auto');c=n.c;routes=json.loads((R/'exports/Amazing Arena/routes.json').read_text());rows=[]
def pos(a):return ((c.word(a+16)<<16)|c.word(a+18),(c.word(a+20)<<16)|c.word(a+22))
def board(mode):
 x,y=c.word(O+16),c.word(O+20);n.actor(P,x,y-35);n.actor(Q,x+8 if mode&1 else x+240,y-31 if mode&1 else y+100)
 n.call('AA_Obj01C');assert c.byte(O+0x3c)==1 and c.word(0xf568)==O,('Board',mode)
 for tick in range(120):n.call('AA_Obj01C')
 assert c.byte(O+0x3c)==2,('Hold never completed',mode)
def trip(sub,back,mode):
 start=pos(O);expected=list(start);segments=routes[f'AA_Route_01C_{"Back"if back else"Out"}_{sub}'];ticks=0
 for duration,vx,vy in segments:
  if duration>=32768:break
  vx=(vx+32768)%65536-32768;vy=(vy+32768)%65536-32768
  for frame in range(duration):
   c.word(0xf700,(c.word(O+16)-160)&65535);c.word(0xf704,(c.word(O+20)-128)&65535);n.call('AA_Obj01C')
   expected[0]=(expected[0]+vx*256)&0xffffffff;expected[1]=(expected[1]+vy*256)&0xffffffff;ticks+=1
   assert pos(O)==tuple(expected),('Wrong route position',sub,back,mode,ticks,pos(O),expected,c.word(O+0x30),c.word(O+0x32))
   assert c.word(P+16)==c.word(O+16),('Primary detached',sub,back,mode,ticks)
   if mode&1:assert c.word(Q+16)==c.word(O+16),('Partner detached',sub,back,mode,ticks)
 n.call('AA_Obj01C');assert c.byte(O+0x3c)==3 and c.word(O+0x18)==0 and c.word(O+0x1a)==0 and not c.word(0xf568)and not c.word(0xf56a),('Failed to stop/release',sub,back,mode,c.byte(O+0x3c),hex(c.word(O+0x18)),hex(c.word(O+0x1a)),hex(c.word(0xf568)))
 endpoint=pos(O)
 for tick in range(150):
  n.call('AA_Obj01C');assert pos(O)==endpoint and c.byte(O+0x3c)==3 and not c.word(0xf568)and not c.word(0xf56a),('Restarted with riders still aboard',sub,back,mode,tick,c.byte(O+0x3c))
 if mode&1:
  c.word(P+16,(c.word(O+16)+160)&65535);n.call('AA_Obj01C')
  assert c.byte(O+0x3c)==3 and not c.word(0xf568)and not c.word(0xf56a),('Departed primary restarted partner trip',sub,back,mode)
 # Move away through ordinary player movement, then confirm capture is not reapplied.
 for a in (P,Q):c.word(a+16,(c.word(O+16)+160)&65535);c.word(a+0x18,0x100)
 n.call('SpeedToPos',a0=P);player=pos(P);n.call('AA_Obj01C');assert pos(P)==player and not c.word(0xf568)and c.byte(O+0x3c)==0,('Could not leave',sub,back,mode)
 rows.append(dict(variant=sub,return_trip=bool(back),mode=mode,movement_updates=ticks,endpoint=[v/65536 for v in endpoint],stopped_and_released=True,reboard_ready=True))
for mode in (0,1,2,3,4,5):
 for sub in (range(24)if mode in(0,1)else(0,)):
  for a in range(0xd940,0xf500,74):n.blank(a)
  for i in range(0,32,2):c.word(0xf560+i,0)
  c.word(0xff84,mode);c.word(0xfe08,0);c.word(0xf700,16224);c.word(0xf704,16256)
  n.actor(P,16624,16484);n.actor(Q,16624,16484);n.long(O,address('AA_Obj01C'));c.word(O+16,16384);c.word(O+20,16384);c.byte(O+0x2c,sub);n.call('AA_Obj01C')
  for back in(0,1):board(mode);trip(sub,back,mode)
report=dict(rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),selected_tests=['Stop and release','Partner and re-entry'],region='NTSC',cases=rows,reference='Original route durations and fixed-point velocities',timing_tests_not_run=True)
(R/'32x/generated/test-aa-transport-release.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS',len(rows),'transport journeys',report['rom_sha256'])
