import sys,os,collections
sys.path.insert(0,'tools');import test_egg_barrier as t
c=t.enter(t.boot());c.run(2)
print('count',c.word(0xf590),flush=True)
for i in range(c.word(0xf590)):
 print(i,[hex(c.word(0xc800+i*6+j))for j in(0,2,4)],flush=True)
print('objects',[(hex(a),hex(c.byte(a+8+0x24)),c.byte(a+8+0x12),c.byte(a+8+0x21))for a in range(0xd940,0xf500,74)if t.lng(c,a)==t.addr('EggBarrierActor')],flush=True)
sys.stdout.flush();os._exit(0)
