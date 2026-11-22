import os,sys,struct,json
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
c=t.core('auto',3,2,2);t.long(c,0xd000,t.address('TTZ_Return'));t.long(c,0xd4a0,t.address('TTZ_Return'));c.byte(0xf744,1);c.run(4)
hook=bytes.fromhex('48e7fffe41f8d4a03438a3003638a3023a38a3043c38a3063678a30849f8a3402a78a30a4e9531c1a35021c9a35231c4a3565278a35a4cdf7fff4e75')
for i,v in enumerate(hook):c.byte(0xa380+i,v)
t.long(c,0xd000+127*74,0xffa380);c.word(0xa308,16);c.word(0xa304,14);c.word(0xa306,0);c.byte(0xd4a4,132)
def query(name,x,y):
 c.word(0xa300,y);c.word(0xa302,x);t.long(c,0xa30a,t.address(name));old=c.word(0xa35a)
 for _ in range(4):
  c.run(1)
  if c.word(0xa35a)!=old:break
 return(c.word(0xa350)+32768)%65536-32768
out=[]
for x in(1375,1343,1311,1279,1247,1215):
 out.append(dict(x=x,y=1388,fg=query('FindWallNative',x,1388),bg=query('MM_BGFindWall',x-c.word(0x9f20),1388-c.word(0x9f22)),reference=query('MM_FindWallDualReference',x,1388),fast=query('MM_FindWallDual',x,1388)))
print(json.dumps(dict(ship=[c.word(0x9f20),c.word(0x9f22)],cases=out)),flush=True);os._exit(0)
