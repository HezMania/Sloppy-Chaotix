"""Model-check monotone split-span cache retention; no gameplay timing claim."""
import itertools,json,random
from pathlib import Path

class Cache:
 def __init__(self,first,tail,retain=True):self.first=first;self.cap=first+tail;self.end=0;self.gap=0;self.entries=[];self.wraps=0;self.full=0;self.hits=0;self.retain=retain
 def physical(self,pos):return pos if pos<self.first else 100000+pos-self.first
 def use(self,key,size):
  assert 0<size<=max(self.first,self.cap-self.first)
  for k,p,n in self.entries:
   if k==key:assert n==size;self.hits+=1;return p
  if len(self.entries)==64:self.entries=[];self.end=self.gap=0;self.full+=1
  while True:
   pos=self.end
   if pos<self.first:
    if pos+size>self.first:self.gap=pos;pos=self.first
   elif self.gap+size<=self.first:pos=self.gap
   if pos+size>self.cap or pos<self.first and pos+size>self.first:
    if not self.retain:self.entries=[]
    self.end=self.gap=0;self.wraps+=1;continue
   break
  p=self.physical(pos)
  # The proposed implementation swap-deletes starts in the replacement range.
  # Exact lengths are used ONLY by this independent oracle, never for eviction.
  self.entries.append((key,p,size));i=0
  while i<len(self.entries):
   k,q,n=self.entries[i]
   if k!=key and p<=q<p+size:
    self.entries[i]=self.entries[-1];self.entries.pop();continue
   i+=1
  for k,q,n in self.entries:
   if k!=key:assert p+size<=q or q+n<=p,('Retained block straddles cursor',self.first,self.cap,self.end,self.gap,key,size,self.entries)
  end=(pos+size+3)&~3
  if end<=self.first:self.gap=end
  self.end=max(self.end,end)
  assert 0<=self.end<=self.cap and 0<=self.gap<=self.first
  assert len(self.entries)<=64 and len({k for k,p,n in self.entries})==len(self.entries)
  return p

def main():
 traces=0;ops=0;wraps=0;full=0
 for first,tail in itertools.product((8,12),(0,4,8)):
  sizes=(1,3,4,5,8)
  for trace in itertools.product(range(5),repeat=6):
   c=Cache(first,tail)
   for key in trace:c.use(key+1,sizes[key]);ops+=1
   wraps+=c.wraps;full+=c.full;traces+=1
 for seed in range(64):
  rng=random.Random(seed)
  for first,tail in itertools.product((16,32,64,1024),(0,4,16,64)):
   c=Cache(first,tail);sizes={k:rng.randrange(1,max(first,tail)+1)for k in range(1,97)}
   for _ in range(1000):key=rng.randrange(1,97);c.use(key,sizes[key]);ops+=1
   wraps+=c.wraps;full+=c.full;traces+=1
 for first,tail in ((1024,0),(1024,64),(5632,56),(22016,56)):
  c=Cache(first,tail)
  for key in range(1,257):c.use(key,1);ops+=1
  wraps+=c.wraps;full+=c.full;traces+=1
 assert full>0,'The original 64-slot reset fallback was not exercised'
 result=dict(passed=True,traces=traces,operations=ops,wraps=wraps,slot_limit_resets=full,retained_block_nonoverlap=True,all_hits_exact_size=True,span_bounds=True,eviction_uses_start_only=True,scope='Independent allocator invariant model only; no production code or timing acceptance')
 Path('32x/generated/test-cttz-cache-cursor-model.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
if __name__=='__main__':main()
