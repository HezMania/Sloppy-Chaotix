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
 fixture('AA_Obj008');actor(P,X,Y);c.run(2)
 assert (c.word(P+16),c.word(P+20))==(X,Y) and not c.byte(O+0x46)
 assert (c.byte(O+0x1f),c.byte(O+0x1e))==(64,32)
 passed('AA arch overlap is non-solid')
 fixture('AA_Obj140');actor(P,X,Y-35);c.run(65);assert len(children('AA_BridgePiece'))==4
 passed('AA collapsing bridge retains four original source quarters')
 fixture('AA_Obj050');frames=set()
 for _ in range(30):c.run(1);frames.add(c.byte(O+0x22))
 assert len(frames)==9 and len(children('AA_ObstacleFront',O))==1,('Assembly poses',sorted(frames),children('AA_ObstacleFront',O),hex(c.word(O+16)),hex(c.word(O+20)),c.byte(0xfc44))
 passed('nine-pose solid assembly and front child')
 # Original catapultmode1 resolves vertically, without side pushing/crushing.
 for dx,dy,vy,expect in ((40,-10,0,-26),(41,-10,0,-26),(42,-10,0,None),(0,10,0,28),(0,-10,-0x100,None)):
  fixture('AA_Obj034');a=children('AA_Catapult',O)[0];py=c.word(a+20)
  actor(P,X+dx,py+dy);c.word(P+0x1a,vy);c.run(1)
  assert c.word(P+16)==X+dx and not(c.byte(P+0x2a)&32),('Catapult introduced horizontal pushing',dx,dy)
  assert c.word(P+20)==py+(expect if expect is not None else dy),('Source catapult vertical face',dx,dy,vy,c.word(P+20),py,expect)
 passed('source catapult contact resolves both vertical faces without side pushing')
 for sub,force in ((0,-0xa00),(1,-0xc00),(2,-0xf00),(5,-0xf00)):
  fixture('AA_Obj034',sub);cat=children('AA_Catapult',O);assert len(cat)==1
  a=cat[0];actor(P,X,c.word(a+20)-27);c.run(36)
  assert signed(c.word(P+0x1a))==force,('Catapult launch',sub,hex(c.word(P+0x1a)),c.word(a+0x38))
 passed('solo source catapult compression and all launch strengths')
 fixture('AA_Obj00C');button=children('AA_Button',O);assert len(button)==1,('Generator button',button,hex(c.word(O+0x40)),hex(c.word(O+0x42)),hex(c.word(0xf700)),hex(c.word(0xf704)),c.byte(0xfc44))
 a=button[0];typ=c.byte(a+0x2c)&3;bx,by=c.word(a+16),c.word(a+20)
 actor(P,bx+(-8 if typ==3 else 8 if typ==2 else 0),by+(-20 if typ==0 else 20 if typ==1 else 0));c.run(4)
 assert c.byte(0xf56c)&1,('Power button failed',typ,c.byte(a+0x3c),c.byte(O+0x3a))
 passed('original directional generator button sets mandatory power')
 fixture('AA_Obj2F0',0);button=children('AA_Button',O);assert len(button)==1
 a=button[0];typ=c.byte(a+0x2c)&3;bx,by=c.word(a+16),c.word(a+20)
 actor(P,bx+(-8 if typ==3 else 8 if typ==2 else 0),by+(-20 if typ==0 else 20 if typ==1 else 0));c.run(12)
 assert c.word(O+0x30)==7
 passed('original gate button and all eight retraction phases')
 fixture('AA_Obj280');actor(P,X,Y+160);c.run(3);assert c.byte(O+0x3c)==1 and c.byte(O+0x28)==0x0b
 fixture('AA_Obj284');c.run(130);assert abs(signed(c.word(O+16)-X))<=32 and abs(signed(c.word(O+20)-Y))<=32
 fixture('AA_Obj290');old=c.word(O+16);c.run(20);assert c.word(O+16)!=old and c.byte(O+0x28)==0x25
 fixture('AA_Obj28C');tip=children('AA_ArmTip',O);assert len(tip)==1
 for _ in range(32):
  c.run(1);a=tip[0]
  # Both callbacks run in source object order; sample after a settling frame.
  assert abs(signed(c.word(a+16)-c.word(O+16)))<=65 and abs(signed(c.word(a+20)-c.word(O+20)))<=65,('Arm endpoint',hex(c.word(a+16)),hex(c.word(a+20)),hex(c.word(O+16)),hex(c.word(O+20)),hex(c.word(O+0x3a)),hex(c.word(O+0x3c)),c.byte(0xfc44))
 passed('four unique enemies retain trigger patrol roaming and articulated tip')
 # Real controller paths retain and release paired passengers.
 for kind in ('AA_Obj01C','AA_Obj174'):
  fixture(kind,mode=1)
  oy=Y-35 if kind=='AA_Obj01C' else Y
  actor(P,X,oy);actor(Q,X+8,oy);c.run(2)
  assert c.byte(O+0x3c)==1 and c.word(0xf568)==O and c.word(0xf56a)==O,(kind,'capture',c.byte(O+0x3c),c.word(0xf568),c.word(0xf56a))
  seen_route=False
  for tick in range(900):
   c.word(0xf700,max(0,c.word(O+16)-160));c.word(0xf704,max(0,c.word(O+20)-128));c.run(1)
   if c.byte(O+0x3c)==2:
    seen_route=True
    assert c.word(P+16)==c.word(O+16) and c.word(Q+16)==c.word(O+16),(kind,'passengers detached')
   if not c.word(0xf568):break
  assert seen_route and not c.word(0xf568) and not c.word(0xf56a),(kind,'route release')
 passed('source elevator and capture-pod routes carry and release both actors')
 # Radius transitions execute the real primary effect callback without gravity.
 fixture('AA_Obj044');actor(P,X,Y,'BBZ_PlayerEffects');c.byte(P+0x2a,0)
 c.word(0xf56e,1200);c.run(2)
 assert (c.byte(P+0x1e),c.byte(P+0x1f))==(9,4) and c.byte(0xf570)==1
 feet=c.word(P+20)+c.byte(P+0x1e)
 c.word(0xf56e,1);c.run(2)
 assert (c.byte(P+0x1e),c.byte(P+0x1f))==(19,9) and not c.byte(0xf570)
 assert c.word(P+20)+c.byte(P+0x1e)==feet
 passed('source1200tick shrink uses matching physical radii and restores feet')
 # Exercise the S1 signpost guard itself, including its camera lock.
 fixture('Signpost');actor(P,X+8,Y);left=c.word(0xf728);c.run(5)
 assert c.byte(O+5)==2 and c.word(0xf728)==left,('Unpowered signpost locked',c.byte(O+5),left,c.word(0xf728))
 c.byte(0xf56c,1);c.run(1);assert c.byte(O+5)>=4
 passed('unpowered S1 signpost keeps camera backtracking open')
 # An unpowered AA exit may never advance; powered completion is allowed.
 fixture('AA_Exit',0xac);actor(P,X,Y);c.run(3);assert c.word(O)|c.word(O+2)
 c.byte(0xf56c,1);c.run(3);assert not(c.word(O)|c.word(O+2))
 passed('unpowered exit stays open for backtracking and powered exit completes')
 report=dict(region=region,rom_sha256=hashlib.sha256(em.test_rom()).hexdigest(),checks=checks)
 (ROOT/f'32x/generated/test-aa-objects-{region}.json').write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)



