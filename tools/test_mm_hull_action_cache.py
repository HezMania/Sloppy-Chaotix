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
 baseline=(ROOT/'exports/Marina Madness/mm-hull-action-baseline-6.bin').read_bytes();meta=json.loads((ROOT/'exports/Marina Madness/mm-hull-action-baseline-6.json').read_text())
 for label in('AA_StandingSlot','MM_Sizes254','MM_HullActions'):
  old=struct.pack('>I',meta[label]);assert baseline.count(old)==1;baseline=baseline.replace(old,struct.pack('>I',address(label)))
 # Expand the one external BSR into JSR. Only the initial forward BNE
 # crosses that insertion; all remaining local branch offsets stay intact.
 assert baseline[4:6]==bytes.fromhex('6600') and baseline[8:10]==bytes.fromhex('6100')
 baseline=baseline[:8]+bytes.fromhex('4eb9')+struct.pack('>I',address('MM_Init'))+baseline[12:]
 baseline=bytearray(baseline);struct.pack_into('>H',baseline,6,struct.unpack_from('>H',baseline,6)[0]+2)
 put(0xa300,baseline+bytes.fromhex('4ef9')+struct.pack('>I',address('MM_HullContacts')))
 def wrapper(target):return bytes.fromhex('4eb9')+struct.pack('>I',target)+bytes.fromhex('20bc')+struct.pack('>I',address('TTZ_Return'))+bytes.fromhex('11fc0001f5c34e75')
 put(0xa390,wrapper(0xffffa300));put(0xa3b0,wrapper(address('MM_Obj254')))
 def execute(target,p,q,hull,debug=0,mode=1,owners=0):
  put(P,p);put(Q,q);platform=obj(address('TTZ_Return'));platform[0x2a]=8;platform[0x46]=1;put(S,platform);put(O,hull);long(O,target)
  c.word(0xff84,mode);c.word(0xfe08,debug);c.word(0xf568,O if owners&1 else 0);c.word(0xf56a,O if owners&2 else 0);c.byte(0xf5c3,0)
  for _ in range(4):
   c.run(1)
   if c.byte(0xf5c3):break
  assert c.byte(0xf5c3),'One-shot native hull callback never returned'
  return get(O)
 actions=json.loads((ROOT/'exports/Marina Madness/object-metadata.json').read_text())['hull_actions'];checks=0
 p=actor(19,9,X+2048,Y+1024,0,owner=31);q=actor(15,9,X+2048,Y+1024,0,owner=31)
 def normalize(b):
  data=bytearray(b);data[0x38]=0;data[0x40:0x44]=bytes(4);return data
 for sub,(bit,dx,dy) in enumerate(actions):
  hull=obj();hull[0x2c]=sub;struct.pack_into('>I',hull,16,X<<16);struct.pack_into('>I',hull,20,Y<<16)
  c.byte(0x9f28,0);c.word(0x9f20,0);c.word(0x9f22,0)
  old_init=execute(0xffffa390,p,q,hull);new_init=execute(0xffffa3b0,p,q,hull)
  assert normalize(old_init)==normalize(new_init),('Init semantics',sub)
  assert new_init[0x38]==1<<bit and struct.unpack_from('>I',new_init,0x40)[0]==address('MM_HullActions')+sub*6,('Action cache',sub)
  for mask in range(256):
   c.byte(0x9f28,mask);c.word(0x9f20,37);c.word(0x9f22,-23)
   old=execute(0xffffa390,p,q,old_init);new=execute(0xffffa3b0,p,q,new_init)
   assert normalize(old)==normalize(new),('Action mismatch',sub,mask,old.hex(),new.hex())
   active=bool(mask&(1<<bit));ox,oy=X+(dx if active else 0),Y+(dy if active else 0)
   assert struct.unpack_from('>H',new,0x34)[0]==ox and struct.unpack_from('>H',new,0x36)[0]==oy
   assert struct.unpack_from('>H',new,16)[0]==ox+37 and struct.unpack_from('>H',new,20)[0]==oy-23
   if active:
    again=execute(0xffffa3b0,p,q,new)
    assert normalize(again)==normalize(new),('Action applied twice',sub,mask)
   checks+=1
  print('Compared cached hull action',sub,checks,flush=True)
 assert path.read_bytes()==image
 report=dict(region=region,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),all_source_subtypes=26,completion_masks=256,equivalent_cases=checks,once_only=True)
 (ROOT/f'32x/generated/test-mm-hull-action-cache-{region}.json').write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
