"""Live Amazing Arena object interactions, exact paths and source power rules."""
import hashlib,json,os,struct,sys,traceback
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
 for label,child,count in (('AA_Obj034','AA_Catapult',1),('AA_Obj050','AA_ObstacleFront',1),('AA_Obj28C','AA_ArmTip',1),('AA_Obj004','AA_WheelMesh',2)):
  fixture(label)
  ox,oy=c.word(O+16),c.word(O+20);blank(O);long(O,address(label));c.word(O+16,ox);c.word(O+20,oy)
  for n in range(32,128):
   a=P+n*74
   if a!=O:blank(a);long(a,address('TTZ_Return'))
  c.run(2);assert not children(child,O),(label,'unexpected free slot')
  for n in range(32,36):blank(P+n*74)
  c.run(4);assert len(children(child,O))==count,(label,'allocation did not retry',len(children(child,O)))
  passed(label+' retries exhausted child allocation')
 # Persist a palette-wheel activation using its real per-placement state.
 fixture('AA_Obj004');c.byte(O+0x47,10);c.byte(0xfc0c,0);c.byte(0xf56c,1);c.byte(O+0x3a,1)
 c.run(2);assert c.byte(0xfc0c)&1 and c.byte(O+0x3c)==1
 ox,oy=c.word(O+16),c.word(O+20)
 for n in range(32,128):blank(P+n*74)
 long(O,address('AA_Obj004'));c.word(O+16,ox);c.word(O+20,oy);c.byte(O+0x47,10);c.run(3)
 assert c.byte(O+0x3c)==2,'Activated palette wheel was not restored'
 passed('palette wheel activation persists after unload/reload')
 report=dict(region=region,rom_sha256=hashlib.sha256(em.test_rom()).hexdigest(),checks=checks)
 (ROOT/f'32x/generated/test-aa-allocation-{region}.json').write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
