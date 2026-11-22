"""Compare MM hull machine code with the saved shipping6 callback on native68000."""
import hashlib,itertools,json,os,struct,sys,traceback
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address
address=lru_cache(None)(address)
ROOT=Path(__file__).resolve().parents[1];P=0xd000;Q=P+16*74;O=P+60*74;S=P+31*74;X=0x900;Y=0x600

def scenario(region='auto'):
 path=Path(os.environ.get('MM_TEST_ROM',str(ROOT/'sonic-engine.32x'))).resolve();image=path.read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 def put(a,data):
  for i,b in enumerate(data):c.byte(a+i,b)
 def get(a,n=74):
  data=bytearray(c.byte(a+i) for i in range(n));data[4]&=127;return bytes(data)
 def obj(code=0):
  b=bytearray(74);struct.pack_into('>I',b,0,code);return b
 def actor(height,width,x,y,vy,status=2,routine=2,owner=60):
  b=obj(address('TTZ_Return'));b[5]=routine;b[0x1e]=height;b[0x1f]=width;b[0x2a]=status;b[0x41]=owner
  struct.pack_into('>I',b,16,x<<16);struct.pack_into('>I',b,20,y<<16);struct.pack_into('>h',b,0x18,0x123);struct.pack_into('>h',b,0x1a,vy);struct.pack_into('>h',b,0x1c,-0x155);b[0x26]=0x77
  return b
 c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xfe10,0x500);c.word(0xfe02,1);c.run(480)
 c.byte(0xf744,1);c.byte(0xfe1e,0)
 for n in range(128):put(P+n*74,bytes(74))
 for a in(P,Q,S):put(a,obj(address('TTZ_Return')))
 for i in range(32):c.byte(0xf560+i,0)
 # Finish any player callback already in flight at the entry VBlank.
 c.run(4)
 baseline=(ROOT/'exports/Marina Madness/mm-hull-baseline-6.bin').read_bytes();meta=json.loads((ROOT/'exports/Marina Madness/mm-hull-baseline-6.json').read_text())
 old=struct.pack('>I',meta['aa_vertical_actor']);assert baseline.count(old)==1;baseline=baseline.replace(old,struct.pack('>I',address('AA_VerticalActor')));put(0xa300,baseline)
 def wrapper(target):return bytes.fromhex('4eb9')+struct.pack('>I',target)+bytes.fromhex('20bc')+struct.pack('>I',address('TTZ_Return'))+bytes.fromhex('11fc0001f5c34e75')
 put(0xa340,wrapper(0xffffa300));put(0xa380,wrapper(address('MM_HullContacts')))
 def execute(target,p,q,hull,debug=0,mode=1,owners=0):
  put(P,p);put(Q,q);platform=obj(address('TTZ_Return'));platform[0x2a]=8;platform[0x46]=1;put(S,platform);put(O,hull);long(O,target)
  c.word(0xff84,mode);c.word(0xfe08,debug);c.word(0xf568,O if owners&1 else 0);c.word(0xf56a,O if owners&2 else 0);c.byte(0xf5c3,0)
  for _ in range(4):
   c.run(1)
   if c.byte(0xf5c3):break
  assert c.byte(0xf5c3),'One-shot native hull callback never returned'
  return get(P),get(Q),get(S),c.byte(O+0x3f)
 sizes=json.loads((ROOT/'exports/Marina Madness/object-metadata.json').read_text());profiles=sorted(set(sizes['sizes220']+sizes['sizes254']));actors=((19,9),(15,9),(14,7),(9,4),(38,18));checks=0
 def check(width,height,ah,aw,dx,dy,vy,which,status=2,routine=2,debug=0,owner=60,mode=1):
  nonlocal checks
  selected=actor(ah,aw,X+dx,Y+dy,vy,status,routine,owner);selected[0x2c]=which;far=actor(ah,aw,X+2048,Y+1024,0,owner=31)
  p,q=(selected,far) if which==0 else(far,selected)
  hull=obj();hull[0x1f]=width;hull[0x1e]=height;hull[0x25]=60;struct.pack_into('>I',hull,16,X<<16);struct.pack_into('>I',hull,20,Y<<16);struct.pack_into('>h',hull,0x30,(-4,0,4)[checks%3])
  old=execute(0xffffa340,p,q,hull,debug,mode);new=execute(0xffffa380,p,q,hull,debug,mode)
  assert old==new,dict(check=checks,profile=[width,height],actor=[ah,aw],offset=[dx,dy],vy=vy,which=which,status=status,routine=routine,debug=debug,owner=owner,mode=mode,old=[x.hex() if isinstance(x,bytes) else x for x in old],new=[x.hex() if isinstance(x,bytes) else x for x in new])
  checks+=1
 for packed in profiles:
  w,h=packed>>8,packed&255
  for ah,aw in actors:
   for dx,dy,vy,which in itertools.product((-w-aw-1,-w-aw,0,w+aw,w+aw+1),(-h-ah-1,-h-ah,0,h+ah,h+ah+1),(-1,0,1),(0,1)):
    check(w,h,ah,aw,dx,dy,vy,which)
   for which,status,routine,debug,owner,mode in itertools.product((0,1),(0,6,8),(2,4),(0,1),(31,60),(0,1)):
    check(w,h,ah,aw,0,-h-ah,0,which,status,routine,debug,owner,mode)
  print('Compared source hull profile',hex(packed),checks,flush=True)
 capture_checks=0
 for ah,aw in actors:
  for owners in(1,2,3):
   p=actor(ah,aw,X,Y-h-ah,0,8,owner=60) if owners&1 else actor(ah,aw,X+2048,Y+1024,0,owner=31)
   q=actor(ah,aw,X,Y-h-ah,0,8,owner=60) if owners&2 else actor(ah,aw,X+2048,Y+1024,0,owner=31)
   hull=obj();hull[0x1f]=255;hull[0x1e]=h;hull[0x25]=60;struct.pack_into('>I',hull,16,X<<16);struct.pack_into('>I',hull,20,Y<<16);struct.pack_into('>h',hull,0x30,4)
   result=execute(0xffffa380,p,q,hull,owners=owners)
   assert result[0]==p and result[1]==q,('Captured actor changed',ah,aw,owners)
   capture_checks+=1
 assert path.read_bytes()==image
 report=dict(region=region,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),baseline_sha256=meta['rom_sha256'],source_profiles=len(profiles),actor_sizes=actors,equivalent_cases=checks,source_captured_inert_cases=capture_checks)
 (ROOT/f'32x/generated/test-mm-hull-equivalence-{region}.json').write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
