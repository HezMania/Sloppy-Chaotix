import json,os,sys
import test_mm_real_trips as trips
rows=[]
def after(c,act,sub,mode,owner):
 actors=[]
 for a in(trips.P,trips.Q):
  actors.append(dict(slot=hex(a),x=c.word(a+16),y=c.word(a+20),status=c.byte(a+0x2a),standing_slot=c.byte(a+0x41),expected_slot=(owner-trips.P)//74,vy=c.word(a+0x1a)))
 rows.append(dict(act=act,sub=sub,mode=mode,actors=actors));print('STANDING '+json.dumps(rows[-1]),flush=True)
 c.buttons.add(7)
 for _ in range(48):c.run(1)
 c.buttons.clear()
 print('WALK '+json.dumps([dict(x=c.word(a+16),y=c.word(a+20),status=c.byte(a+0x2a),vy=c.word(a+0x1a))for a in(trips.P,trips.Q)]),flush=True)
trips.scenario(sys.argv[1]if len(sys.argv)>1 else'auto',int(sys.argv[2])if len(sys.argv)>2 else 1,after)
print(json.dumps(rows));os._exit(0)

