import sys,os,json
sys.path.insert(0,'tools');import test_egg_barrier as t
c=t.enter(t.boot(1))
for i in range(5000):
 c.word(t.P+0x34,127);c.word(t.Q+0x34,123);c.run(1)
 root=c.word(t.WORK)
 if i==2000:
  rows=[]
  for obj in range(0xd940,0xf500,74):
   if t.lng(c,obj)!=t.addr('EggBarrierActor'):continue
   a=obj+8
   rows.append(dict(a=hex(a),cls=c.byte(a+0x24),state=c.byte(a+0x25),render=hex(t.lng(c,a+0x10)),pos=[c.word(a+8),c.word(a+12)],next=hex(c.word(a)),prev=hex(c.word(a+2)),signal=hex(c.word(a+0x28)),data=[c.word(a+x) for x in range(0x28,0x40,2)]))
  print(json.dumps(rows,indent=2));break
sys.stdout.flush();os._exit(0)


