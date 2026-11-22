"""Live Amazing Arena object interactions, exact paths and source power rules."""
import json,os,struct,sys,traceback,random,hashlib
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from import_aa_objects import source
ROOT=Path(__file__).resolve().parents[1];P=0xd000;Q=P+16*74;O=P+60*74;X=0x900;Y=0xe00

def scenario(region='auto'):
 em.test_rom=lambda:Path(os.environ.get('AA_TEST_ROM',str(ROOT/'sonic-engine.32x'))).read_bytes()
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 def blank(a):
  for i in range(74):c.byte(a+i,0)
 def actor(a,x,y,code='TTZ_Return'):
  long(a,address(code));c.word(a+16,x);c.word(a+20,y);c.byte(a+5,2);c.byte(a+0x1e,19);c.byte(a+0x1f,9);c.byte(a+0x2a,2)
  for off in(0x18,0x1a,0x1c,0x34):c.word(a+off,0)
 def fixture(label,sub=0,mode=0):
  c.word(0xff84,mode);c.byte(0xf744,1);c.word(0xf700,X-160);c.word(0xf704,Y-128)
  for n in range(32,128):blank(P+n*74)
  for off in range(0,32,2):c.word(0xf560+off,0)
  actor(P,X+240,Y-100);actor(Q,X+240,Y-100);c.run(4)
  for n in range(32,128):blank(P+n*74)
  ox,oy=X,Y
  kinds={'AA_Obj00C':12,'AA_Obj004':4,'AA_Obj2F0':0x2f0,'AA_Obj2F4':0x2f4}
  if label in kinds:
   ox,oy=next((x,y) for n in range(1,6) for x,y,k,s in source(n,1) if k==kinds[label] and s==sub)
   c.word(0xf700,max(0,ox-160));c.word(0xf704,max(0,oy-128))
  blank(O);long(O,address(label));c.word(O+16,ox);c.word(O+20,oy);c.byte(O+0x2c,sub);c.run(2)
 def children(label,parent=None):return [P+n*74 for n in range(32,128) if (c.word(P+n*74)<<16|c.word(P+n*74+2))==address(label) and (parent is None or ((c.word(P+n*74+0x40)<<16|c.word(P+n*74+0x42))&0xffffff)==0xff0000+parent)]
 def signed(v):return (v+32768)%65536-32768
 checks=[]
 def passed(name):
  assert c.byte(0xf600)==12 and c.byte(P+5)<6,('Gameplay stopped',name,c.byte(0xf600),c.byte(P+0x2a))
  checks.append(name);print('Checked '+name,flush=True)
 c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xfe10,0x400);c.word(0xfe02,1);c.run(480);c.word(0xfe08,0)
 assert c.byte(0xf600)==12 and c.byte(P+5)==2,('AA stage failed entry',c.byte(0xf600),c.byte(P+0x2a),c.word(0xfe10))
 # Exercise the native helper directly against an independent source formula.
 c.byte(0xf744,1);c.word(0xf700,X-160);c.word(0xf704,Y-128)
 for n in range(32,128):blank(P+n*74)
 actor(P,X,Y);actor(Q,X,Y);c.run(3)
 for n in range(32,128):blank(P+n*74)
 actor(P,X,Y);actor(Q,X,Y);long(O,address('TTZ_Return'));r=O+74
 rng=random.Random(0x38);vectors=[]
 for width,height in ((9,19),(9,15),(4,9),(18,38)):
  for dx in (-33-width,-32-width,-31-width,0,31+width,32+width,33+width):
   for dy in (-9-height,-8-height,-7-height,0,7+height,8+height,9+height):vectors.append((width,height,dx,dy,0))
 for _ in range(256):vectors.append((9,19,rng.randrange(-60,61),rng.randrange(-50,51),rng.choice((-256,0,256))))
 for i,(width,height,dx,dy,vy) in enumerate(vectors):
  a=P if i&1 else Q
  actor(a,X+dx,Y+dy);c.byte(a+0x2a,0);c.byte(a+0x41,0);c.byte(a+0x1f,width);c.byte(a+0x1e,height);c.word(a+0x1a,vy);c.word(a+0x18,0x100)
  c.word(O+16,X);c.word(O+20,Y);c.byte(O+0x25,60);c.byte(O+0x3f,0);c.byte(O+0x1f,32);c.byte(O+0x1e,8)
  hook=bytes.fromhex('2f0841f8')+struct.pack('>H',O)+bytes.fromhex('43f8')+struct.pack('>H',a)+struct.pack('>HI',0x4eb9,address('AA_CatapultActor'))+bytes.fromhex('205f20bc')+struct.pack('>I',address('TTZ_Return'))+bytes.fromhex('4e75')
  for off,value in enumerate(hook):c.byte(0xf5c0+off,value)
  blank(r);long(r,0xfff5c0);c.run(1)
  hit=abs(dx)<=32+width and abs(dy)<=8+height and vy>=0
  target=Y+(height+9 if dy>0 else -height-7) if hit else Y+dy
  assert (c.word(a+16),c.word(a+20),bool(c.byte(O+0x3f)),c.word(a+0x1a))==(X+dx,target,hit,0 if hit else vy&65535),('Source contact vector',i,width,height,dx,dy,vy,hex(c.word(a+20)),target,c.byte(O+0x3f))
 report=dict(region=region,source_vectors=len(vectors),both_actors=True,source_bounds_vertical_resolution=True,rom_sha256=hashlib.sha256(em.test_rom()).hexdigest())
 (ROOT/f'32x/generated/test-aa-catapult-source-{region}.json').write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
