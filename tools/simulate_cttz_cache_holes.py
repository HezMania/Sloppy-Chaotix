"""Read-only cache-policy replay from sealed native packets, not an FPS test."""
import collections,json,math,statistics,sys
from pathlib import Path
from test_cttz_cache_cursor_model import Cache
R=Path(__file__).resolve().parents[1]

class Holes:
 def __init__(self,first,tail,slots=32,best=False):
  self.spans=((0,first),(100000,100000+tail));self.entries={};self.slots=slots;self.best=best;self.evictions=0
 def fit(self,size):
  holes=[]
  for lo,hi in self.spans:
   cursor=lo
   for key,(p,n,age)in sorted(self.entries.items(),key=lambda e:e[1][0]):
    if not lo<=p<hi:continue
    if p-cursor>=size:holes.append((p-cursor,cursor))
    cursor=max(cursor,p+n)
   if hi-cursor>=size:holes.append((hi-cursor,cursor))
  if not holes:return None
  return min(holes)[1]if self.best else min(p for n,p in holes)
 def evict(self):
  key=min(self.entries,key=lambda k:(self.entries[k][2],self.entries[k][0]))
  del self.entries[key];self.evictions+=1
 def use(self,key,size,age):
  size=(size+3)&~3
  if key in self.entries:
   p,n,_=self.entries[key];assert n==size;self.entries[key]=(p,n,age);return False
  if len(self.entries)==self.slots:self.evict()
  p=self.fit(size)
  while p is None:self.evict();p=self.fit(size)
  for q,n,_ in self.entries.values():assert p+size<=q or q+n<=p
  self.entries[key]=(p,size,age);assert len(self.entries)<=self.slots
  return True

class FixedReuse:
 """Reuse whole stale blocks; retain the existing circular fallback."""
 def __init__(self,first,tail):self.cache=Cache(first,tail);self.ages={};self.evictions=0
 @property
 def entries(self):return self.cache.entries
 def use(self,key,size,age):
  for k,p,n in self.entries:
   if k==key:self.ages[key]=age;return False
  pos=self.cache.end
  if pos<self.cache.first and pos+size>self.cache.first:pos=self.cache.first
  elif pos>=self.cache.first and self.cache.gap+size<=self.cache.first:pos=self.cache.gap
  fresh_fits=pos+size<=self.cache.cap and not(pos<self.cache.first and pos+size>self.cache.first)
  fits=[]if fresh_fits else[(n,self.ages[k],p,i)for i,(k,p,n)in enumerate(self.entries)if n>=size and self.ages[k]<age-1]
  if fits:
   n,old,p,i=min(fits);oldkey=self.entries[i][0]
   self.entries[i]=(key,p,n);self.ages[key]=age;self.evictions+=1
  else:
   if len(self.entries)==32:self.cache.entries=[];self.cache.end=self.cache.gap=0;self.cache.full+=1
   self.cache.use(key,size);self.ages[key]=age
  return True

class SortedHoles:
 """Planned SH2 layout:32 sorted entries, capacity16 and modulo age16."""
 def __init__(self,first,tail):
  self.spans=((0,first),(100000,100000+tail));self.entries=[];self.evictions=0
 def use(self,key,size,age):
  size=(size+3)&~3;age&=65535
  for i,(k,p,n,a)in enumerate(self.entries):
   if k==key:
    assert n==size;self.entries[i]=(k,p,n,age);return False
  while True:
   holes=[]
   for lo,hi in self.spans:
    cursor=lo
    for k,p,n,a in self.entries:
     if not lo<=p<hi:continue
     if p-cursor>=size:holes.append((p-cursor,cursor))
     cursor=p+n
    if hi-cursor>=size:holes.append((hi-cursor,cursor))
   if holes and len(self.entries)<32:
    p=min(holes)[1];self.entries.append((key,p,size,age));self.entries.sort(key=lambda e:e[1]);return True
   assert self.entries,'Requested pose exceeds both owned spans'
   i=max(range(len(self.entries)),key=lambda i:((age-self.entries[i][3])&65535,-self.entries[i][1]))
   del self.entries[i];self.evictions+=1

def requests(frame,asset,flags,visible,clip):
 records=frame['ordered_native_records'];camx,camy=frame['camera']
 order=sorted(range(len(records)),key=lambda i:(((records[i][2]>>11)&7),i),reverse=True)
 signed=lambda v:(v+32768)%65536-32768
 trunc=lambda a,b:(abs(a)//b)*(-1 if a<0 else 1)
 for i in order:
  x,y,tag=records[i]
  if tag&0xc4ff==0xc422:
   assert i and records[i-1][2]==0xc001
   clip[:]=[signed(records[i-1][0]),signed(x),signed(records[i-1][1]),signed(y)]
   continue
  if tag&0xc480==0xc480:model=tag&127
  elif tag&0xc4ff==0xc420:model=asset['ring_first_model']+frame['ring_phase']
  else:continue
  dx,dy,w,h,parts=asset['models'][model]
  sx,sy=records[i-1][:2]if i and records[i-1][2]==0xc001 else(256,256)
  sx=sx or 256;sy=sy or 256
  if tag&0x100:dx=-dx-w
  if tag&0x200:dy=-dy-h
  left=signed(x)-camx+trunc(dx*256,sx);top=signed(y)-camy+trunc(dy*256,sy)
  width=(w*256+sx-1)//sx;height=(h*256+sy-1)//sy
  bounds=clip if visible=='viewport'else(0,319,0,223)
  if visible and not(max(left,bounds[0],0)<=min(left+width-1,bounds[1],319)and max(top,bounds[2],0)<=min(top+height-1,bounds[3],223)):continue
  for part in parts:
   primitive=part[2]
   if flags[primitive]in(3,4,5):continue
   source,w,h,*_=asset['primitives'][primitive]
   yield primitive,source,w*h

def replay(frames,asset,flags,policy,visible,tail=56):
 current=None;epoch=None;hits=misses=decoded=0;perframe=[];byprimitive=collections.Counter();peak_entries=0;clip=[0,319,0,223]
 for age,frame in enumerate(frames):
  if epoch!=frame['epoch']:
   epoch=frame['epoch'];current=Cache(22016,tail)if policy=='circular64'else(SortedHoles(22016,tail)if policy=='sortedbest32'else FixedReuse(22016,tail)if policy=='reuse32'else Holes(22016,tail,32,policy=='bestfit32'));clip=[0,319,0,223]
  total=0
  for primitive,key,size in requests(frame,asset,flags,visible,clip):
   if policy=='circular64':
    miss=not any(k==key for k,p,n in current.entries);current.use(key,size)
   else:miss=current.use(key,size,age)
   if miss:misses+=1;decoded+=size;total+=size;byprimitive[primitive]+=1
   else:hits+=1
   peak_entries=max(peak_entries,len(current.entries))
  perframe.append(total)
 values=sorted(perframe)
 return dict(policy=policy,visibility_cull=visible,tail_bytes=tail,frames=len(frames),lookups=hits+misses,hits=hits,misses=misses,decoded_bytes=decoded,
             worst_frame_decoded_bytes=max(values),p95_frame_decoded_bytes=values[math.ceil(len(values)*.95)-1],
             zero_decode_frames=perframe.count(0),peak_cached_entries=peak_entries,misses_by_primitive=dict(byprimitive),
             wraps=current.wraps if policy=='circular64'else None,evictions=None if policy=='circular64'else current.evictions)

def main():
 path=Path(sys.argv[1]);trace=json.loads(path.read_text())
 frames=sorted(trace['native_sealed_frame_sets'],key=lambda f:(f['epoch'],f['ticket']))
 assert all('ordered_native_records'in f for f in frames),'Unordered model sets cannot establish exact request order'
 asset=json.loads((R/'TEMPfolder/boss-mm-caller-capture-guard-symbols/boss-cttz-render-source.json').read_text())
 # Descriptor flags are immutable in the archived native candidate.
 import re,struct
 listing=(R/'TEMPfolder/boss-mm-caller-capture-guard.lst').read_text();rom=(R/'TEMPfolder/boss-mm-caller-capture-guard.32x').read_bytes()
 bank=int(re.search(r'^([0-9A-F]{8})[^\n]*\bCB_Bank_cttz:',listing,re.M)[1],16)
 header=struct.unpack_from('>16I',rom,bank)
 flags=[struct.unpack_from('>H',rom,bank+header[1]+i*16+14)[0]for i in range(header[5])]
 viewports=sum(1 for f in frames for x,y,t in f['ordered_native_records']if t&0xc4ff==0xc422)
 tail=int(sys.argv[2])if len(sys.argv)>2 else 56
 rows=[replay(frames,asset,flags,p,v,tail)for v in('screen','viewport',False)for p in('circular64','firstfit32','bestfit32','sortedbest32','reuse32')]
 for visibility in('screen','viewport',False):
  old=next(r for r in rows if r['policy']=='bestfit32'and r['visibility_cull']==visibility)
  new=next(r for r in rows if r['policy']=='sortedbest32'and r['visibility_cull']==visibility)
  assert all(old[k]==new[k]for k in('lookups','hits','misses','decoded_bytes','p95_frame_decoded_bytes','misses_by_primitive')),(visibility,old,new)
 rows.extend(replay(frames,asset,flags,'circular64',v,8248)for v in('screen','viewport',False))
 report=dict(trace=str(path),base_rom_sha256=trace['base_rom_sha256'],busy_bursts=trace['bursts'],viewport_records=viewports,results=rows,
             scope='Host policy simulation only. Native bucket/LIFO order, source IDs, ring phase, viewport commands and transforms; conservative ceil-sized bbox visibility. Queued and visible variants bound cull uncertainty. No shipping code, capacity, colors or timing thresholds changed; no NTSC performance claim.')
 out=R/'32x/generated/cttz-cache-hole-simulation.json';out.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':main()
