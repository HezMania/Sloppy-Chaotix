"""Live SSZ gameplay contracts on the shipping 32X ROM, with real object execution."""
import hashlib,json,os,re,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]
if os.environ.get('SSZ_TEST_LISTING'):
 def address(label):
  match=re.search(r'^([0-9A-F]{8})[^\n]*\b'+label+':',Path(os.environ['SSZ_TEST_LISTING']).read_text(),re.M)
  assert match,label
  eq=re.match(r'^[0-9A-F]{8}\s+=([0-9A-F]+)',match[0])
  return int(eq[1] if eq else match[1],16)
P=0xd000; Q=P+16*74; O=P+60*74; X=0x900;Y=0x500

def scenario(region='auto'):
 rom_path=Path(os.environ.get('SSZ_TEST_ROM',str(ROOT/'sonic-engine.32x'))).resolve();image=rom_path.read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 def blank(a):
  for n in range(74):c.byte(a+n,0)
 def actor(a,x,y):
  long(a,address('TTZ_Return'));c.word(a+16,x);c.word(a+20,y)
  c.byte(a+5,2);c.byte(a+0x1e,19);c.byte(a+0x1f,9);c.byte(a+0x2a,2)
  for n in (0x18,0x1a,0x1c,0x34):c.word(a+n,0)
 def fixture(label,sub=0,mode=0):
  c.word(0xff84,mode);c.byte(0xf744,1);c.word(0xf700,X-160);c.word(0xf704,Y-128)
  c.word(0xf76e,(X-160)&0xff80);c.word(0xf5b4,(Y-128)&0xff80)
  for slot in range(32,128):blank(P+slot*74)
  c.word(0xf568,0);c.word(0xf56a,0)
  actor(P,X+250,Y-100);actor(Q,X+250,Y-100)
  c.run(1)  # Complete any callback still in flight before replacing its slot.
  blank(O);long(O,address(label));c.word(O+16,X);c.word(O+20,Y);c.byte(O+0x2c,sub)
  if label=='SSZ_Obj2D8':actor(P,X,Y-120)
  c.run(2)
 def children(label):
  addr=address(label)
  return [P+n*74 for n in range(32,128) if (c.word(P+n*74)<<16|c.word(P+n*74+2))==addr]
 def signed(v):return v-65536 if v&32768 else v
 results=[]
 def passed(name):results.append(name);print('Checked '+name,flush=True)
 c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xff84,0);c.word(0xfe10,0x300);c.word(0xfe02,1);c.run(480)
 assert c.byte(0xf600)==12 and c.byte(P+5)==2
 c.word(0xfe08,0)
 # Keep the live level loader but remove terrain for controlled object contacts.
 for row in range(c.word(0x8004)):
  ptr=c.word(0x8008+row*4)
  for col in range(c.word(0x8000)):c.byte(ptr+col,0)
 fixture('SSZ_Obj008');actor(P,X,Y);c.run(2)
 assert (c.word(P+16),c.word(P+20))==(X,Y) and not c.byte(O+0x46)
 assert c.word(O+10)&0x8008==0x8008
 actor(P,X+200,Y);c.run(2);assert not c.word(O+10)&0x8008
 passed('source arch priority region without solidity')
 fixture('SSZ_Obj140');actor(P,X,Y-16-19);c.run(65)
 assert len(children('SSZ_BridgePiece'))==4,('bridge debris',children('SSZ_BridgePiece'),c.byte(O+0x3c))
 passed('collapsing bridge four source pieces')
 fixture('SSZ_Obj144',5);switch=children('SSZ_BridgeSwitch');assert len(switch)==1
 # Original switch is at8F0/660; keep the parent and button within the live camera.
 actor(P,0x8f0,0x660);c.run(2);assert c.byte(O+0x3c)==1
 passed('original controlled bridge switch')
 fixture('SSZ_Obj158');assert c.byte(O+0x28)==6
 old=c.word(O+16);c.run(24);assert c.word(O+16)!=old
 passed('hopper movement and enemy collision')
 for sub,height in ((5,8),(7,16)):
  fixture('SSZ_Obj178',sub);actor(P,X,Y-height-19);c.run(2)
  assert c.byte(P+0x2a)&8 and c.word(P+20)==Y-height-20
 passed('original decorative supports retain solidity')
 fixture('SSZ_Obj0C8');actor(P,X,Y+150);c.run(2)
 assert c.byte(O+0x3c)==1,('dropper opening',c.byte(O+0x3c))
 c.run(16);assert c.byte(O+0x3c)==2 and c.word(O+0x1a)>0
 passed('dropper fifteen tick opening and gravity')
 fixture('SSZ_Obj264',mode=1);actor(P,X-20,Y);actor(Q,X+20,Y);c.run(2)
 assert signed(c.word(P+0x18))==-0xa00 and signed(c.word(Q+0x18))==0x600
 passed('roaming bumper launches both actors')
 fixture('SSZ_Obj268');actor(P,X,Y-32-19);c.run(2);assert c.byte(O+0x3c)==1
 actor(P,X+180,Y);c.run(173);assert c.byte(O+0x3c)==2
 passed('falling cage source ring sequence expires')
 fixture('SSZ_Obj1E4');assert len(children('SSZ_RodPiece'))==8,('rod children',len(children('SSZ_RodPiece')))
 passed('eight original swinging rod parts')
 fixture('SSZ_Obj258');actor(P,X,Y-12-19);c.run(2)
 assert c.byte(O+0x3c)==1 and c.word(0xf568)==O,('solo lift board',c.byte(O+0x3c),hex(c.word(0xf568)))
 c.run(120+361+62)
 assert c.word(O+20)==Y-360 and not c.word(0xf568),('lift route',hex(c.word(O+20)),c.byte(O+0x3c))
 passed('solo lift closes travels opens and releases')
 fixture('SSZ_Obj26C');actor(P,X,Y-64);c.run(35)
 assert signed(c.word(P+0x1a))==-0xf00,('lever launch',hex(c.word(P+0x1a)))
 passed('source lever launch')
 fixture('SSZ_Obj2C0');actor(P,X,Y+32);c.word(0xfe20,20);c.run(3)
 assert c.byte(O+0x3c)==1 and len(children('SSZ_ParasiteShell'))==1,('parasite attach',c.byte(O+0x3c),children('SSZ_ParasiteShell'),hex(c.word(O+16)),hex(c.word(O+20)))
 c.run(360);assert c.byte(O+0x3c)==3
 rings=c.word(0xfe20);c.run(91);assert c.word(0xfe20)==rings-1
 c.run(1410);assert c.byte(O+0x3c)==4
 passed('parasite source attach delays ring drain and timed retreat')
 fixture('SSZ_Obj2C8');assert len(children('SSZ_WalkerDrop'))==2
 old=c.word(O+16);c.run(20);assert c.word(O+16)!=old
 passed('walker and two independently bouncing pods')
 fixture('SSZ_Obj2D8');actor(P,X,Y-120);c.run(10)
 assert c.word(O+0x30)==7,('column retract',c.word(O+0x30),hex(c.word(P+16)),hex(c.word(O+16)),c.byte(O+0x3c))
 actor(P,X+200,Y-120);c.run(10);assert not c.word(O+0x30)
 passed('presence controlled column retracts and extends')
 fixture('SSZ_Obj2DC');actor(P,X-128,Y-16-19);c.run(2)
 assert c.word(0xf568)==O,('ferry capture',c.byte(O+0x3c),hex(c.word(0xf568)))
 c.run(190);assert c.word(O+16)==X+128 and not c.word(0xf568),('ferry crossing',hex(c.word(O+16)))
 passed('solo ferry 128 tick source crossing')
 for sub,vx,vy in [(0,0,-3072),(4,-2704,-2704),(18,-3840,0),(21,2703,-2704)]:
  # Actual S2 top/sloped face: the old test embedded the standing actor
  # twelve pixels inside the spring, exercising the broken Touch rectangle.
  dx=(12 if vx>0 else -12)if vy else(-19 if vx<0 else 19)
  dy=-19 if vx and vy else(-27 if vy<0 else 0)
  fixture('SSZSpring',sub);actor(P,X+(dx if vx else 0),Y+dy);c.run(2)
  assert (signed(c.word(P+0x18)),signed(c.word(P+0x1a)))==(vx,vy),('spring vector',sub,hex(c.word(P+0x18)),hex(c.word(P+0x1a)))
  assert c.word(O+0x36)==sub
 fixture('SSZSpring',0);actor(P,X,Y+27);c.word(P+0x1a,(-256)&65535);c.run(1)
 assert not c.word(O+0x32)and signed(c.word(P+0x1a))!=-3072,'Rear of an up spring must not launch'
 passed('original cardinal and diagonal spring vectors')
 assert rom_path.read_bytes()==image
 report=dict(region=region,rom_path=str(rom_path),rom_sha256=hashlib.sha256(image).hexdigest(),checks=results)
 (ROOT/f'32x/generated/test-ssz-objects-{region}.json').write_text(json.dumps(report,indent=2)+'\n')
 return report
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
