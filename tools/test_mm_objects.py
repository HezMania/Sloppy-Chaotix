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
 # Use the production deferred destination transaction. GM_Level applies it
 # before loading layouts; the old frame keeps its actual zone/OPL format.
 c.word(0xFF00,0x500);c.word(0xfe02,1);c.run(480);c.word(0xfe08,0)
 assert c.word(0xfe10)==0x500 and c.word(0xfe02)==0,('Native stage transition did not complete',c.word(0xfe10),c.word(0xfe02))
 assert c.byte(0xf600)==12 and c.byte(P+5)==2,('AA stage failed entry',c.byte(0xf600),c.byte(P+0x2a),c.word(0xfe10))
 assert len(children('MM_Obj254'))==5,('Persistent stage1 bootstrap',children('MM_Obj254'))
 passed('all eleven native placement bindings and five offcamera persistent hulls')
 # Use the actual starting terrain and the actual projectile callback, not
 # a fabricated floor-return stub, to exercise the three-bounce transition.
 sx,sy=c.word(P+16),c.word(P+20);cx,cy=c.word(0xf700),c.word(0xf704)
 c.byte(0xf744,1)
 for n in range(32,128):blank(P+n*74)
 actor(P,sx+160,sy-100);actor(Q,sx+160,sy-100)
 blank(O);long(O,address('MM_Projectile1C0'));c.word(O+16,sx);c.word(O+20,sy-48)
 bounces=set();blast_ticks=0;seen_blast=False
 for tick in range(180):
  code=c.word(O)<<16|c.word(O+2)
  if not code:break
  if code==address('MM_Projectile1C0'):bounces.add(c.byte(O+0x30))
  if code==address('MM_Blast1B4'):
   seen_blast=True
   if c.byte(O+5):blast_ticks+=1
  c.run(1)
 assert {1,2}<=bounces and seen_blast and blast_ticks==15,('Three-bounce blast duration',sx,sy,sorted(bounces),seen_blast,blast_ticks,c.word(O+20))
 passed('actual starting terrain gives three projectile bounces and full fifteen tick explosion')
 # Straight flyers preserve source travel instead of a substitute patrol.
 for name,step in [('MM_Obj0E0',2),('MM_Obj1DC',3)]:
  fixture(name);old=c.word(O+16);c.run(20)
  assert abs(signed(c.word(O+16)-old))==20*step,(name,c.word(O+16),old)
  assert c.byte(O+0x28)==11
 # Exercise multiple animation periods and the source16bit counter wrap.
 fixture('MM_Obj0E0');base=c.byte(O+0x22)
 for phase in (0,19,20,39,40,99,65535):
  c.word(O+0x30,phase);c.run(1)
  assert c.byte(O+0x22)==base+(phase%20)//5,('Flyer phase',phase,c.byte(O+0x22),base)
 fixture('MM_Obj1BC');base=c.byte(O+0x22)
 for phase,pose in ((0,0),(8,1),(16,2),(24,2),(32,1),(40,0),(48,0),(65535,1)):
  c.word(O+0x30,phase);c.run(1)
  assert c.byte(O+0x22)==base+pose,('Hover phase',phase,c.byte(O+0x22),base)
 passed('two original straight flyers and exact speeds plus full-period animation counter wrap')
 fixture('MM_Obj1B0');actor(P,X,Y);c.word(O+0x38,0);c.run(2)
 assert children('MM_Projectile1C0'),('Patrol gun did not launch',c.byte(O+0x3c))
 passed('source timed patrol enemy launches original bouncing projectile')
 fixture('MM_Obj1BC');actor(P,X,Y);c.run(2);assert c.byte(O+0x3c)==1
 c.run(80);assert c.byte(O+0x3c)==2 and c.word(O+20)==Y-20
 passed('source hover enemy rise and patrol phases')
 for name,axis in [('MM_Obj278',20),('MM_Obj27C',16)]:
  fixture(name);old=c.word(O+axis);c.run(10);assert c.word(O+axis)==old-10
 passed('original vertical and horizontal swimmers')
 fixture('MM_Blast1B4');c.run(1);assert len(children('MM_BlastSpark'))==6
 c.run(16);assert not children('MM_BlastSpark') and not(c.word(O)|c.word(O+2))
 passed('original fifteen tick damaging blast and six finite sparks')
 fixture('MM_Obj15C',1);assert len(children('MM_Button',O))==1
 a=children('MM_Button',O)[0];typ=c.byte(a+0x2c)&3;bx,by=c.word(a+16),c.word(a+20)
 actor(P,bx+(-8 if typ==3 else 8 if typ==2 else 0),by+(-20 if typ==0 else 20 if typ==1 else 0));c.run(12)
 assert c.word(O+0x30)==7,('Gate did not open',c.word(O+0x30),c.byte(a+0x3c))
 passed('directional button opens all eight original gate scales')
 fixture('MM_Obj220',0);actor(P,X,Y-20);c.word(0x9f20,12);c.run(1)
 assert c.word(O+16)==X+12 and c.word(P+16)==X+12
 passed('moving hull carries standing player by exact ship delta')
 fixture('MM_Obj254',9);actor(P,X,Y-20);c.byte(0x9f28,1);c.run(1)
 assert c.word(O+0x36)==Y+256
 c.run(2);assert c.word(O+0x36)==Y+256
 passed('persistent hull relocation applies room completion exactly once')
 # Each source controller owns a real mutable BG rectangle. Force only its
 # final state to isolate cell-copy semantics from the camera/interpolation.
 layout=address('v_lvllayout')&65535;valid_rows=[c.word(layout+10+4*y) for y in range(17)]
 valid_cells=[[c.byte(row+x) for x in range(32)] for row in valid_rows]
 for sub in range(0,16,2):
  fixture('MM_Obj234',sub)
  # Populate all32x32secondary row cells with deterministic values, then
  # evaluate the same forward-copy/clear operation independently in Python.
  layout=address('v_lvllayout')&65535
  rows=[c.word(layout+10+4*y) for y in range(32)]
  # Literal source bytes are fixed authoritative command operands.
  raw=bytes.fromhex(['0e0c0b010002000001000080','0204070200fc0000fe000080','0204070200fc0000fe000080','000507020004000002000080','0e0d08020800040000000100','010107020004000002000080','010a07020004000002000080','160c0803f800fc0000000100'][sub//2])
  sx,sy,wm,hm=raw[:4];dx,dy=struct.unpack('bb',raw[4:6]);height=max(sy+hm+1,sy+dy+hm+1)
  expected=[[((y*32+x)*17+3)%255+1 for x in range(32)] for y in range(height)]
  for y,row in enumerate(expected):
   for x,v in enumerate(row):c.byte(rows[y]+x,v)
  for y in range(sy,sy+hm+1):
   for x in range(sx,sx+wm+1):expected[y+dy][x+dx]=expected[y][x];expected[y][x]=0
  c.byte(O+0x3c,7);c.run(1)
  for y,row in enumerate(expected):
   assert [c.byte(rows[y]+x) for x in range(32)]==row,('BGcopy',sub,y)
  c.word(0x9f3e,0)
  for row,data in zip(valid_rows,valid_cells):
   for x,value in enumerate(data):c.byte(row+x,value)
 passed('all eight original room move rectangles preserve exact forward overlap')
 for sub in range(0,16,2):
  print('Checking isolated trip',sub,flush=True)
  mode=0 if sub==0 else 1 if sub&2 else 3
  fixture('MM_Obj234',sub,mode)
  for a in (0xf73a,0xf73c):c.word(a,0)
  for a in (0xf728,0xf72c):c.word(a,0)
  for a in (0xf72a,0xf72e):c.word(a,0x7fff)
  actor(P,X,Y-20);actor(Q,X+96,Y-120)
  phases=[]
  for tick in range(500):
   phase=c.byte(O+0x3c);phases.append(phase)
   if phase==8:break
   before=(c.word(O+16),c.word(O+20),c.word(address('MM_TripCameraX')&65535),c.word(address('MM_TripCameraY')&65535))
   c.run(1)
   if phase==6:
    after=(c.word(O+16),c.word(O+20),c.word(address('MM_TripCameraX')&65535),c.word(address('MM_TripCameraY')&65535))
    assert signed(after[0]-before[0])==signed(after[2]-before[2]) and signed(after[1]-before[1])==signed(after[3]-before[3]),('BG/widget sync',sub,before,after)
  assert c.byte(O+0x3c)==8,('Trip did not finish',sub,mode,c.byte(O+0x3c),c.word(O+0x30),c.word(0xf568),c.word(0xf56a))
  assert phases.count(6)==(257 if sub in (8,14) else 129),('Source interpolation duration',sub,phases.count(6))
  assert not c.word(0xf568) and not c.word(0xf56a) and not(c.byte(0x9f29)&0x16)
  assert c.word(P+16)==c.word(O+16)
  if mode&1:assert c.word(Q+16)==c.word(O+16) and phases.count(3)==128,('Partner pull',sub,phases.count(3))
 passed('all eight room trips capture solo or either paired order and release after exact129/257step travel')
 for sub in range(0,16,2):
  fixture('MM_Obj234',sub)
  blank(O);long(O,address('MM_Obj234'));c.word(O+16,X);c.word(O+20,Y);c.byte(O+0x2c,sub)
  c.byte(0x9f28,1<<(sub//2));c.byte(0x9f29,0)
  actor(P,X,Y-20)
  layout=address('v_lvllayout')&65535;rows=[c.word(layout+10+4*y) for y in range(17)]
  before=bytes(c.byte(row+x) for row in rows for x in range(32))
  c.run(5)
  assert not c.word(0xf568) and not(c.byte(0x9f29)&16) and (c.word(P+16),c.word(P+20))==(X,Y-20),('Restored controller recaptured',sub)
  assert before==bytes(c.byte(row+x) for row in rows for x in range(32)),('Restored controller recopied BG',sub)
 passed('all eight completed-room identities remain inert when their placements respawn')
 for target,right,expected,shift,steps in ((-3,0x7fff,0,3,3),(104,100,99,-5,5)):
  fixture('MM_Obj234',0);c.byte(O+0x3c,5);c.word(O+0x42,target);c.word(O+0x44,0)
  c.word(0xf728,0);c.word(0xf72a,right)
  bgx=address('MM_TripCameraX')&65535;c.word(bgx,100)
  for _ in range(20):
   c.run(1)
   if c.byte(O+0x3c)==6:break
  assert signed(c.word(O+0x42))==expected and c.word(bgx)==100+shift and c.byte(O+0x3c)==6,('Source camera prepare',target,c.word(O+0x42),c.word(bgx),c.byte(O+0x3c))
 passed('manual BG camera prepares each out-of-bound destination one pixel per update')
 assert rom_path.read_bytes()==rom_bytes,'The pinned ROM file changed during this test'
 report=dict(region=region,rom_path=str(rom_path),listing_path=os.environ.get('ENGINE_TEST_LISTING'),rom_sha256=hashlib.sha256(rom_bytes).hexdigest(),checks=checks)
 (ROOT/f'32x/generated/test-mm-objects-{region}.json').write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
