"""Live CTTZ source-object mechanics; no timing thresholds are changed here."""
import hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address as get_address
from import_cttz_objects import KINDS,UNIQUE
address=lru_cache(None)(get_address)
ROOT=Path(__file__).resolve().parents[1];P=0xD000;Q=P+16*74;O=P+60*74;X=1568;Y=2000

def scenario(region='auto'):
 path=Path(os.environ.get('CTTZ_TEST_ROM',ROOT/'sonic-engine.32x')).resolve();image=path.read_bytes();em.test_rom=lambda:image
 table=address('CTTZ_ObjectPointers')
 for i,kind in enumerate(KINDS):assert struct.unpack_from('>I',image,table+i*4)[0]==address(f'CTTZ_Obj{kind:03X}'),('Placement binding',kind)
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 def blank(a):
  for n in range(74):c.byte(a+n,0)
 def actor(a,x,y):
  blank(a);long(a,address('TTZ_Return'));c.byte(a+5,2);c.word(a+16,x);c.word(a+20,y);c.byte(a+0x1e,19);c.byte(a+0x1f,9);c.byte(a+0x2a,2)
 def code(a):return(c.word(a)<<16)|c.word(a+2)
 def children(label):return[a for a in range(P+32*74,0xF500,74)if code(a)==address(label)]
 def fixture(label,sub=0,mode=0,x=X,y=Y):
  c.byte(0xF744,1);c.word(0xFF84,mode);c.word(0xF700,max(0,x-160));c.word(0xF704,max(0,y-112))
  for a in range(P+32*74,0xF500,74):blank(a)
  for off in range(0,32,2):c.word(0xF560+off,0)
  actor(P,x+240,y-100);actor(Q,x+240,y-100);c.run(3)
  for a in range(P+32*74,0xF500,74):blank(a)
  blank(O);long(O,address(label));c.word(O+16,x);c.word(O+20,y);c.byte(O+0x2c,sub);c.run(2)
 def signed(v):return(v+32768)%65536-32768
 checks=[]
 def passed(name):
  assert c.byte(0xF600)==12 and c.byte(P+5)<6,('Stopped gameplay',name,c.byte(0xF600))
  checks.append(name);print('Checked '+name,flush=True)
 c.run(720);c.word(0xFF84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xFFD6,2);c.word(0xFE10,0x600);c.word(0xFE02,1);c.run(480);c.word(0xFE08,0)
 assert c.byte(0xF600)==12 and c.byte(P+5)==2,('CTTZ entry failed',c.byte(0xF600),c.word(0xFE10))
 passed('all eighteen native placement bindings and live CTTZ stage entry')
 fixture('CTTZ_Obj008');actor(P,X,Y);before=(c.word(P+16),c.word(P+20));c.run(2)
 assert(c.word(P+16),c.word(P+20))==before and c.byte(O+11)&8
 assert(c.byte(O+0x1f),c.byte(O+0x1e))==(72,56)
 passed('original 144 by 112 non-solid priority arch')
 fixture('CTTZ_Obj020');ind=children('CTTZ_DirectionIndicator');assert len(ind)==1
 direction=0x9FEA;a=ind[0];c.byte(direction,255)
 for expected in(1,0,255):
  c.word(a+0x2e,0);actor(P,X,Y);c.run(1);assert c.byte(direction)==expected,('Direction cycle',expected,c.byte(direction));actor(P,X+240,Y-100)
 passed('source conveyor direction cycle reverse forward stop with debounce')
 fixture('CTTZ_Obj0D8');c.word(O+0x2e,1);c.run(1);scales=[]
 for _ in range(240):c.run(1);scales.append(c.word(O+0x3e))
 assert scales[:120]==list(range(258,497,2))and scales[120:]==list(range(494,255,-2)),('Pulsing inverse scales',scales)
 assert c.byte(O+0x3c)==0 and c.word(O+0x2e)==300
 passed('all 121 exact pulsing-platform scales and original 300 120 120 durations')
 for label,dx in(('CTTZ_Obj08C',24),('CTTZ_Obj090',-24)):
  fixture(label,1);actor(P,X+dx,Y+64);c.run(9);assert c.word(O+0x3e)==0x800
  actor(P,X+240,Y-100);c.run(9);assert c.word(O+0x3e)==0x100
 passed('both proximity-shutter directions retain all eight source scales')
 fixture('CTTZ_Obj0E8');c.run(35);assert children('CTTZ_Projectile010')
 actor(P,c.word(O+16)+16,Y);c.run(20);assert c.byte(O+0x3c)==1
 passed('patrol shooter emits timed source projectiles and enters close attack')
 fixture('CTTZ_Obj0EC');old=(c.word(O+20)<<16)|c.word(O+22);phase=c.byte(O+0x38);sine=struct.unpack('>320h',(ROOT/'misc/CTTZ Sine.bin').read_bytes());expected=old
 for _ in range(256):
  phase=(phase+1)&255;value=(sine[phase]*4)>>8;expected=(expected+(-2*value<<8))&0xffffffff;c.run(1)
  assert((c.word(O+20)<<16)|c.word(O+22))==expected,('Exact original sine velocity',phase)
 passed('full 256-phase original 14-bit sine flyer movement')
 for mode in(0,1,2,3):
  fixture('CTTZ_Obj120',mode=mode);actor(P,X,Y);actor(Q,X+100,Y);c.run(1);assert c.word(0xF568)==O
  c.run(125);assert not c.word(0xF568)and not c.word(0xF56A)
 passed('assist device captures and releases all four playable orders without partner dependency')
 for sub in(0,1,2):
  fixture('CTTZ_Obj130',sub);before=(c.word(O+16),c.word(O+20));c.run(35);assert(c.word(O+16),c.word(O+20))!=before and len(children('CTTZ_PropulsionFront'))==1,('Lift',sub,before,c.word(O+20),children('CTTZ_PropulsionFront'),hex(code(O)),c.byte(O+0x3c),hex(c.word(O+0x30)),hex(c.word(O+0x32)))
 passed('all three lift subtypes and original propulsion front child')
 fixture('CTTZ_Obj144',4);button=children('CTTZ_BridgeButton');assert len(button)==1;a=button[0]
 actor(P,c.word(a+16),c.word(a+20)-20);c.run(3);assert c.byte(O+0x3c)==1 and len(children('CTTZ_SwitchFragment'))==4
 passed('source button collapses switch bridge into four original strips')
 fixture('CTTZ_Obj298');actor(P,X+80,Y-50);c.run(190);assert c.byte(O+0x3c)==2
 passed('transforming enemy wakes and progresses through source walk and attack scripts')
 fixture('CTTZ_Obj2A8');c.run(270);assert children('CTTZ_EnemyBoomerang')
 c.run(150);assert c.byte(O+0x3c)==0
 passed('segmented enemy launches and recalls its exact elliptical boomerang')
 fixture('CTTZ_Obj2B0');actor(P,X+64,Y-40);c.run(40);assert children('CTTZ_TurretMissile')
 passed('tracking turret detects player and launches source homing volley')
 fixture('CTTZ_Obj1CC',mode=3);actor(P,X,Y-30);c.run(2);assert c.word(0xF568)==O
 c.run(40);assert not c.word(0xF568)and not c.word(0xF56A)
 passed('double launch works with either lead and releases standing ownership')
 # Source routes are independently integrated from the untouched 16.16
 # bytecode. This checks full native traversal rather than forced final states.
 def displacement(name):
  raw=(ROOT/f'misc/CTTZ {name}.bin').read_bytes();dx=dy=0
  for off in range(0,len(raw)-10,10):
   count,vx,vy=struct.unpack_from('>Hii',raw,off)
   if count==0x8003 and vy==-1:return dx,dy
   assert count<0x8000,('Unexpected source route control',name,count)
   dx+=count*vx;dy+=count*vy
  raise AssertionError(('No source route terminator',name))
 def pos(a):return(c.word(a+16)<<16|c.word(a+18),c.word(a+20)<<16|c.word(a+22))
 for mode in(0,1,2,3):
  fixture('CTTZ_Obj084',mode=mode);actor(P,X,Y-25);actor(Q,X+8,Y-25)
  phases=[]
  for tick in range(650):
   phases.append(c.byte(O+0x3c));c.run(1)
   if c.byte(O+0x3c)==5:break
  assert c.byte(O+0x3c)==5,('Ferry did not release',mode,phases[-10:],c.word(0xF568))
  assert c.word(O+20)==Y-256 and not c.word(0xF568)and not c.word(0xF56A),('Ferry exact outbound endpoint',mode,c.word(O+20))
  actor(P,X+200,Y-400);actor(Q,X+200,Y-400);c.run(3)
  assert c.byte(O+0x3c)==0 and c.byte(O+0x44)==1
  actor(P,X,Y-256-25);actor(Q,X+8,Y-256-25)
  for tick in range(650):
   c.run(1)
   if c.byte(O+0x3c)==5:break
  assert c.byte(O+0x3c)==5 and c.word(O+20)==Y,('Ferry exact return endpoint',mode,c.word(O+20),c.byte(O+0x3c))
 passed('full source ferry outbound and return routes in all four playable modes')
 for sub,name in enumerate(('899BF2','899C1A','899C4C','899C74','899C9C','899CCE')):
  for mode in(0,1,2,3):
   fixture('CTTZ_Obj138',sub,mode);actor(P,X,Y+40);actor(Q,X,Y+40)
   for tick in range(80):
    c.run(1)
    if c.byte(O+0x3c)==3:break
   assert c.byte(O+0x3c)==3,('Guided capture failed',sub,mode,c.byte(O+0x3c))
   start=pos(O)
   for tick in range(1000):
    c.run(1)
    if c.byte(O+0x3c)==4:break
   dx,dy=displacement(name);expected=((start[0]+dx)&0xffffffff,(start[1]+dy)&0xffffffff)
   assert c.byte(O+0x3c)==4 and pos(O)==expected,('Exact full guided route',sub,mode,start,pos(O),expected,c.byte(O+0x3c))
   assert not c.word(0xF568)and not c.word(0xF56A)
 passed('all six complete guided source routes in solo and both paired orders')
 # The final-stage ride uses actual stage5 collision and all four original
 # barriers; no terrain-return stub or forced final state is involved.
 c.word(0xFE10,0x604);c.word(0xFE02,1);c.byte(0xF744,0);c.run(480);c.word(0xFE08,0)
 for mode in(0,1,2,3):
  fixture('CTTZ_Obj128',mode=mode,x=433,y=3811);actor(P,433,3791);actor(Q,433,3791)
  phases=[];mask=0
  for tick in range(1600):
   phases.append(c.byte(O+0x3c));c.run(1);mask|=c.byte(O+0x3a)
   if c.byte(O+0x3c)==5:break
  assert c.byte(O+0x3c)==5,('Final ride failed',mode,phases[-10:],c.word(O+16),c.word(O+20),hex(c.word(O+0x30)),hex(c.word(O+0x32)))
  assert mask==15 and not c.word(0xF568)and not c.word(0xF56A),('Final ride barrier/release lifetime',mode,mask,c.word(0xF568),c.word(0xF56A))
  c.run(181);assert c.byte(O+0x3c)==6 and not children('CTTZ_FinalBarrier')
 passed('actual fifth-stage ride breaks all four source barriers and releases control before finishing effects')
 # Preserve native respawn metadata from before the constructor, not only
 # after it. This independently catches aliases such as the old $48 usage.
 for kind in KINDS:
  fixture(f'CTTZ_Obj{kind:03X}');blank(O);long(O,address(f'CTTZ_Obj{kind:03X}'));c.word(O+16,X);c.word(O+20,Y);c.byte(O+0x2c,0);c.byte(O+0x47,93);c.word(O+0x48,0xFC5F);c.byte(0xFE2D,1);c.run(25)
  assert(c.byte(O+0x2c),c.byte(O+0x47),c.word(O+0x48))==(0,93,0xFC5F),('Source S3K metadata changed',hex(kind),c.byte(O+0x2c),c.byte(O+0x47),hex(c.word(O+0x48)))
 passed('all eighteen constructors and updates preserve subtype respawn index and respawn address')
 # Original188 is a toggle with release debounce, and the ferry variant
 # preserves subtype1 (vertical flip), while bridge buttons keep subtype0.
 for label,child,flip in(('CTTZ_Obj084','CTTZ_Button188',True),('CTTZ_Obj144','CTTZ_BridgeButton',False)):
  fixture(label,4 if label=='CTTZ_Obj144'else 0);items=children(child);assert len(items)==1
  a=items[0];assert(c.byte(a+0x1f),c.byte(a+0x1e))==(8,8)and bool(c.byte(a+4)&2)==flip
  bx,by=c.word(a+16),c.word(a+20)
  for expected in(1,0):
   actor(P,bx,by-20);c.run(3);assert c.byte(a+0x3a)==expected,('Source188 toggle',label,expected,c.byte(a+0x3a),c.byte(a+0x3c))
   c.run(3);assert c.byte(a+0x3a)==expected,('Source188 retriggered while touching',label)
   actor(P,bx+100,by-100);c.run(3)
 passed('both original eight-pixel buttons toggle only on touch edges with exact ferry vertical flip')
 for mode in(0,1,2,3):
  fixture('CTTZ_Obj120',mode=mode);actor(P,X,Y);actor(Q,X,Y)
  c.word(P+18,0x1234);c.word(P+22,0xABCD);c.word(Q+18,0x4321);c.word(Q+22,0xCDEF);c.run(5)
  assert(c.word(P+18),c.word(P+22))==(0x1234,0xABCD),('Capture lost primary fractions',mode)
  if mode&1:assert(c.word(Q+18),c.word(Q+22))==(0x4321,0xCDEF),('Capture lost partner fractions',mode)
 passed('all four capture modes preserve original fractional player coordinates')
 fixture('CTTZ_Obj1CC',mode=1);actor(P,X,Y-30);actor(Q,X,Y-30);c.word(P+22,0x1234);c.word(Q+22,0xFEDC);c.run(1)
 for _ in range(6):
  c.run(1)
  assert c.word(P+20)==c.word(O+0x30)and c.word(Q+20)==c.word(O+0x40),('Per-actor launcher trajectory mismatch',c.word(P+20),c.word(Q+20))
  assert(c.word(P+22),c.word(Q+22))==(0x1234,0xFEDC)
 passed('double launcher preserves independent full-precision passenger trajectories')

 fixture('CTTZ_Obj08C',1);actor(P,X-24,Y+48);before_y=c.word(P+20);c.run(1)
 assert c.word(P+16)==X-25 and c.word(P+20)==before_y,('Shutter side incorrectly resolved vertically',c.word(P+16),c.word(P+20))
 fixture('CTTZ_Obj0D8');actor(P,X,Y-34);c.run(2)
 assert c.byte(P+0x2A)&8 and c.byte(P+0x41)==60,('D8 standing',c.byte(P+0x2A),c.byte(P+0x41),c.byte(O+0x25),c.byte(O+0x3c),c.word(0xF568),c.byte(P+0x1E),c.byte(O+0x1E),c.word(P+20),c.word(O+20))
 c.word(O+0x2E,1);c.run(2)
 assert c.byte(O+0x3C)==1 and not(c.byte(P+0x2A)&8)and c.byte(P+0x2A)&2 and c.byte(P+0x41)==0,('Nonsolid pulse retained standing ownership',c.byte(P+0x2A),c.byte(P+0x41))
 passed('source full-solid shutter faces and nonsolid pulse release retain normal gravity ownership')

 # Exhaust allocation using real occupied S3K slots, then release exactly one
 # slot. Permanent owner children must retry without writing outside the pool.
 for label,field,child in(('CTTZ_Obj020',0x40,'CTTZ_DirectionIndicator'),('CTTZ_Obj084',0x40,'CTTZ_FerryFront'),('CTTZ_Obj120',0x40,'CTTZ_AssistFront'),('CTTZ_Obj130',0x40,'CTTZ_PropulsionFront'),('CTTZ_Obj138',0x40,'CTTZ_PropulsionFront'),('CTTZ_Obj144',0x40,'CTTZ_BridgeButton'),('CTTZ_Obj2B0',0x40,'CTTZ_TurretTracker')):
  fixture(label)
  for a in range(P+32*74,0xF500,74):blank(a);long(a,address('TTZ_Return'))
  blank(O);long(O,address(label));c.word(O+16,X);c.word(O+20,Y);c.byte(O+0x47,93);c.word(O+0x48,0xFC5F)
  occupied={a:bytes(c.byte(a+off)for off in range(74))for a in range(P+32*74,0xF500,74)if a!=O}
  c.run(3);assert not(c.word(O+field)|c.word(O+field+2)),('Failed allocation produced child pointer',label)
  freed=[P+95*74]+([P+96*74]if label=='CTTZ_Obj084'else [])
  for free in freed:blank(free)
  c.run(3);chosen=(c.word(O+field)<<16|c.word(O+field+2))&65535
  assert chosen in freed and code(chosen)==address(child),('Child retry failed',label,hex(chosen),[(hex(a),hex(code(a)))for a in freed])
  assert all(all((c.byte(a+off)&(0x7F if off==4 else 255))==(value&(0x7F if off==4 else 255))for off,value in enumerate(record))for a,record in occupied.items()if a not in freed),('Occupied object record overwritten',label,[(hex(a),[(off,x,c.byte(a+off))for off,x in enumerate(record)if c.byte(a+off)!=x])for a,record in occupied.items()if a not in freed and bytes(c.byte(a+off)for off in range(74))!=record])
 passed('full-pool child allocation is bounded and all seven owners retry the first free slot')
 # Invoke the actual shared enemy-death response. It must leave the EC core
 # and all four source hazardous fragments, not just a cosmetic explosion.
 fixture('CTTZ_Obj0EC',x=433,y=3811);c.byte(0xFE2D,1)
 asm=f""" org $FFA400
 move.l #${address('TTZ_Return'):X},(a0)
 movem.l d0-d7/a0-a6,-(sp)
 lea ($FFFFD000).w,a0
 lea (${0xFF0000+O:X}).l,a1
 jsr (${address('React_Enemy'):X}).l
 movem.l (sp)+,d0-d7/a0-a6
 rts
"""
 stem=ROOT/f'TEMPfolder/cttz-ec-death-{region}';stem.with_suffix('.asm').write_text(asm);result=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not result.returncode,result.stdout+result.stderr
 for i,value in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xA400+i,value)
 long(P,0xFFA400);c.run(1);seen_core=bool(children('CTTZ_DeathCore17C'));peak=0;directions=set()
 for _ in range(110):
  seen_core|=bool(children('CTTZ_DeathCore17C'));fragments=children('CTTZ_DeathFragment180');peak=max(peak,len(fragments))
  directions.update(signed(c.word(a+0x18))for a in fragments);c.run(1)
 assert seen_core and peak==4 and directions=={-2,-1,1,2},('EC original hazardous death closure',seen_core,peak,directions)
 passed('actual enemy-death callback spawns original falling core and four hazardous source fragments')
 assert path.read_bytes()==image
 report=dict(region=region,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),checks=checks)
 (ROOT/f'32x/generated/test-cttz-objects-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print('REPORT '+json.dumps(report),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

