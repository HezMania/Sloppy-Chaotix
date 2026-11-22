exec(open('TEMPfolder/knuckles-abilities-smoke.py').read().split('n=Native')[0]);n=Native('auto');c=n.c;c.word(0xff84,4);found=[]
for y in range(136,1000,64):
 for x in range(118,2048,16):
  n.actor(P,x,y,0,0,False,True)
  d=n.call('Knuckles_WallProbe',a0=P)[1]&65535
  if d!=65535:continue
  top=n.call('Knuckles_WallAtY',a0=P,d2=y-11)[1]&65535
  if top!=65535:continue
  n.actor(P,x-8,y,0,0,False,True)
  away=n.call('Knuckles_WallProbe',a0=P)[1]&65535
  if away==7:found=[x,y];break
 if found:break
print('found',found,'calls',n.calls)
if found:
 x,y=found;n.actor(P,x,y,1024,0,False,True);c.byte(0xf538,1);c.byte(0xf539,0);c.word(P+0x1c,1024);c.byte(P+0x1e,10);c.byte(P+0x1f,10);c.byte(address('v_jpadhold2')&65535,32);n.call('Knuckles_Physics',a0=P);print('grab',c.byte(0xf538),c.word(P+16),c.word(P+20));c.byte(address('v_jpadhold2')&65535,33);c.byte(address('v_jpadpress2')&65535,0);n.call('Knuckles_Physics',a0=P);print('up',c.byte(0xf538),c.word(P+20))

