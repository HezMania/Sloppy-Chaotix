"""Exact compact state for original Chaotix sprite-mode5 pixel debris."""
import struct,json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def pack(x,y,color,angle,age,L,A):
 assert 0<=age<128 and 32<=L<=95 and 0<=A<8
 return struct.pack('>hhBBH',x,y,color,angle,(age<<9)|((L-32)<<3)|A)
def unpack(b):
 x,y,c,a,p=struct.unpack('>hhBBH',b);return x,y,c,a,p>>9,((p>>3)&63)+32,p&7

def position(x,y,angle,t,L,A,sine):
 B=-(64*A//L);d=A*t+((B*t*t)>>8)
 return x+((d*sine[angle&255])>>16),y+((d*sine[(angle+64)&255]+(t*t<<9))>>16)
class Random:
 def __init__(self,seed):
  self.a=[0]*55;x=1;y=seed&0xFFFFFFFF
  for i in range(55,0,-1):x,y=(y-x)&0xFFFFFFFF,x;self.a[(21*i)%55]=x
  for _ in range(3):
   for i in range(55):self.a[i]=(self.a[i]-self.a[(i+31)%55])&0xFFFFFFFF
  self.index=124
 def next(self):
  self.index-=4
  if self.index<=0:self.index=220
  j=self.index-96
  if j<=0:j+=220
  self.a[j//4-1]=(self.a[self.index//4-1]-self.a[j//4-1])&0xFFFFFFFF
  return self.a[j//4-1]
if __name__=='__main__':
 b=(R.parent/'chaotix-master/src/mars/sh2_program.bin').read_bytes()
 sine=list(struct.unpack_from('>256h',b,0x3948))
 (R/'32x/generated/boss-dissolve-tables.bin').write_bytes(bytes((-(64*A//L))&255 for A in range(8)for L in range(32,96))+struct.pack('>256h',*sine)+bytes((21*i)%55 for i in range(55,0,-1))+bytes(1))
 rows=json.loads((R/'TEMPfolder/source-dissolve-particles.json').read_text())['rows'];assert all(v['B']==-(64*v['A']//v['L'])for v in rows)
 cases=0
 for A in range(8):
  for L in range(32,96):
   for age in (0,1,L,L+1):
    v=(-123,234,70,201,age,L,A);assert unpack(pack(*v))==v;cases+=1
 print(json.dumps(dict(original_B_coefficients=len(rows),compact_roundtrips=cases,capacity=2048,pool_bytes=2048*8,derived_B_table_bytes=512,sine_bytes=512)))
