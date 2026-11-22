"""Live Marina Madness object interactions, exact paths and source power rules."""
import hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from functools import lru_cache
address=lru_cache(None)(address)
from import_mm_objects import source
ROOT=Path(__file__).resolve().parents[1];P=0xd000;Q=P+16*74;O=P+60*74;X=0x900;Y=0xe00

def scenario(region='auto'):
 rom_path=Path(os.environ.get('MM_TEST_ROM',str(ROOT/'sonic-engine.32x'))).resolve();rom_bytes=rom_path.read_bytes()
 em.test_rom=lambda:rom_bytes
 image=em.test_rom();table=address('Obj_Index')
 for obj,kind in enumerate((0xE0,0x140,0x15C,0x1B0,0x1BC,0x1DC,0x220,0x234,0x254,0x278,0x27C),0x65):
  assert struct.unpack_from('>I',image,table+(obj-1)*4)[0]==address(f'MM_Obj{kind:03X}'),('Placed MM dispatch',hex(obj),hex(kind))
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
  for off in range(0,48,2):c.word(0x9f20+off,0)
  actor(P,X+240,Y-100);actor(Q,X+240,Y-100);c.run(4)
  for n in range(32,128):blank(P+n*74)
  ox,oy=X,Y
  blank(O);long(O,address(label));c.word(O+16,ox);c.word(O+20,oy);c.byte(O+0x2c,sub);c.run(2)
 def children(label,parent=None):return [P+n*74 for n in range(32,128) if (c.word(P+n*74)<<16|c.word(P+n*74+2))==address(label) and (parent is None or ((c.word(P+n*74+0x40)<<16|c.word(P+n*74+0x42))&0xffffff)==0xff0000+parent)]
 def signed(v):return (v+32768)%65536-32768
 checks=[]
 def passed(name):
  assert c.byte(0xf600)==12 and c.byte(P+5)<6,('Gameplay stopped',name,c.byte(0xf600),c.byte(P+0x2a))
  checks.append(name);print('Checked '+name,flush=True)
 c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xfe10,0x500);c.word(0xfe02,1);c.run(480);c.word(0xfe08,0)
 assert c.byte(0xf600)==12 and c.byte(P+5)==2,('AA stage failed entry',c.byte(0xf600),c.byte(P+0x2a),c.word(0xfe10))
 for sub in (1,2,3,4,5):
  fixture('MM_Obj15C',sub)
  for n in range(32,128):
   a=P+n*74
   if a!=O:blank(a);long(a,address('TTZ_Return'))
  c.word(O+0x40,0);c.word(O+0x42,0)
  c.run(2);assert not children('MM_Button',O)
  for n in range(32,36):blank(P+n*74)
  c.run(4);assert len(children('MM_Button',O))==1,('Button allocator did not retry',sub)
  long(O,address('TTZ_Return'));c.run(2);assert not children('MM_Button'),('Orphan button survived',sub)
 passed('all five placed gate types retry allocation and remove owned child with parent')
 fixture('MM_Obj140');actor(P,X,Y-35);c.run(65)
 assert len(children('AA_BridgePiece'))==4
 passed('shared collapsing bridge creates all four originalMMfragments')
 assert rom_path.read_bytes()==rom_bytes,'The pinned ROM file changed during this test'
 report=dict(region=region,rom_path=str(rom_path),listing_path=os.environ.get('ENGINE_TEST_LISTING'),rom_sha256=hashlib.sha256(rom_bytes).hexdigest(),checks=checks)
 (ROOT/f'32x/generated/test-mm-allocation-{region}.json').write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
