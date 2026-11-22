import sys,os,struct,re
sys.path.insert(0,'tools');import test_egg_barrier as t
c=t.enter(t.boot());free=next(a for a in range(0xd940,0xf500,74)if not t.lng(c,a));t.lng(c,free,t.addr('RingLoss'));c.word(free+16,c.word(t.P+16));c.word(free+20,c.word(t.P+20)-24);c.word(0xfe20,99)
s=t.RenderState(c);prev=s.sample()[0]
print('initial player',c.word(t.P+16),c.word(t.P+20),c.byte(t.P+0x16),flush=True)
for i in range(1):
 c.word(t.P+0x34,127);c.word(t.Q+0x34,123);c.run(1);n,m=s.sample()
 if i%10==0:
  print(i,n-prev,len(m),hex(c.word(0xf590)),[(k,len(v),[hex(x)for x in struct.unpack('<20I',v[:80])])for k,v in t.state_chunks(c).items()if len(v)==160],flush=True)
 if i==80:c.save_frame(str(t.ROOT/'TEMPfolder/egg-busy.png'))
 prev=n
sys.stdout.flush();os._exit(0)






