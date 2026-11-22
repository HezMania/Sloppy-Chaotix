"""Actual68000 bounded source-boss candidate exact response parity."""
import ctypes as C,functools,hashlib,itertools,json,os,struct,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c
 def put(a,data):
  d=bytearray(data)
  if c.xor:d[::2],d[1::2]=data[1::2],data[::2]
  C.memmove(C.addressof(c.ram)+a,bytes(d),len(d))
 def get(a,z):
  d=bytes(c.ram[a:a+z])
  if not c.xor:return d
  b=bytearray(z);b[::2],b[1::2]=d[1::2],d[::2];return bytes(b)
 def lists():return [[c.word(at+2+i*2)for i in range(min(96,c.word(at)))]for at in(0xa000,0xa100)]
 fixtures={}
 for pattern,count in itertools.product(range(4),(0,1,8,32,96)):
  pool=bytearray(96*74)
  for i in range(count):
   at=i*74;callback=f.address('RingLoss');kind=0x47;render=0xc4
   if pattern==1 and i%3==1:kind=0x48
   if pattern==2 and i%3==0:render=0x44
   if pattern==3 and i%3==0:callback=f.address('Spikes');kind=0
   struct.pack_into('>I',pool,at,callback);pool[at+4]=render;pool[at+5]=2;pool[at+0x28]=kind;pool[at+0x1e]=8;pool[at+0x1f]=8
   struct.pack_into('>H',pool,at+16,(160,168,206,300)[i%4]);struct.pack_into('>H',pool,at+20,(100,116,132,220)[(i//4)%4])
  fixtures[pattern,count]=bytes(pool)
 def run(builder,pattern,count,timers,shift,enc=3):
  put(0xd940,fixtures[pattern,count]);c.byte(0xfe10,3);c.byte(0xff8d,enc);c.byte(0xf5a8,0);c.word(0xfe20,17)
  for actor,x,height,timer in((0xd000,160,19,timers[0]),(0xd4a0,168,15,timers[1])):
   player=bytearray(74);player[4]=0xc4;player[5]=2;player[0x1e]=height;player[0x1f]=9;struct.pack_into('>H',player,16,x);struct.pack_into('>H',player,20,100);struct.pack_into('>H',player,0x34,timer);put(actor,player)
  c.word(0xa274,96-count if count else 0xffff);c.word(0xfe08,0);c.word(f.address('f_restart')&65535,0);c.byte(0xf600,12)
  n.call(builder);cached=lists();assert all(len(a)<=96 for a in cached)
  nonrings=[[a for a in lst if c.byte(a+0x28)!=0x47]for lst in cached]
  for actor in(0xd000,0xd4a0):c.word(actor+16,c.word(actor+16)+shift[0]);c.word(actor+20,c.word(actor+20)+shift[1])
  r0=n.call('ReactToItem',a0=0xd000)[0];r1=n.call('ReactToItem',a0=0xd4a0)[0]
  claims=bytes(v for i in range(96)for v in(c.byte(0xd940+i*74+5),c.byte(0xd940+i*74+0x28)))
  return (get(0xd000,74),get(0xd4a0,74),claims,c.word(0xfe20),r0,r1),nonrings,cached
 cases=supersets=scratch_differences=0
 for pattern,count,timers,shift in itertools.product(range(4),(0,1,8,32,96),((0,0),(60,60),(89,89),(90,90),(127,127),(127,60),(127,0)),((0,0),(32,0),(33,0),(-32,16),(0,33))):
  if pattern==3 and not(timers[0]>=90 and timers[1]>=90):continue
  ref,nr,old=run('BuildCollisionCandidatesAA',pattern,count,timers,shift)
  actual,anr,new=run('BuildCollisionCandidatesSourceBoss',pattern,count,timers,shift)
  assert nr==anr,('Non-ring geometry/order',pattern,count,timers,shift,nr,anr)
  # ReactToItem has no D0 return contract. Both real callsites immediately
  # call Sonic_Loops/Sonic_Water and do not consume it; existing AA's protected
  # shortcut deliberately returns0 whereas the legacy branch leaves scratch.
  assert ref[:4]==actual[:4],('Exact paired functional response',pattern,count,timers,shift,[(i,a,b)for i,(a,b)in enumerate(zip(ref[:4],actual[:4]))if a!=b])
  scratch_differences+=int(ref[4:]!=actual[4:])
  assert all(set(a)<=set(b)for a,b in zip(old,new)),('Conservative candidate superset',pattern,count,timers)
  supersets+=int(old!=new);cases+=1
 dispatch_checks=0
 for enc in range(8):
  expected=run('BuildCollisionCandidatesAA'if enc>=2 else'BuildCollisionCandidatesNormal',0,96,(127,127),(0,0),enc)
  actual=run('BuildCollisionCandidates',0,96,(127,127),(0,0),enc)
  assert actual==expected,('Encounter dispatcher',enc)
  dispatch_checks+=1
 report=dict(passed=True,dispatcher_checks=dispatch_checks,rom_sha256=hashlib.sha256(n.image).hexdigest(),cases=cases,actual68000=True,both_players_in_order=True,nonring_geometry_and_order=True,exact_player_claim_and_ringcount=True,scratch_D0_differences_not_consumed_by_callers=scratch_differences,pickup_delay_and32px_fallback=True,maximum96_candidates=True,conservative_superset_cases=supersets,performance_not_established=True)
 (R/'32x/generated/test-boss-ring-candidate-response.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
