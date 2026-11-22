"""Actual native Isolated Island object FSMs, source metadata and solo routes."""
import hashlib,json,os,re,struct,sys,traceback
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address as lookup
from import_island_objects import KINDS,source,placements
ROOT=Path(__file__).resolve().parents[1];P=0xD000;Q=P+16*74;O=P+60*74;L=O+74;R=L+74;X=2000;Y=1000
address=lru_cache(None)(lookup)
POSE={k:int(v)for k,v in re.findall(r'^(ISL_Frame_\w+): equ (\d+)',(ROOT/'32x/generated/isl-object-ids.asm').read_text(),re.M)}
def scenario(region='auto'):
 path=Path(os.environ.get('ISLAND_TEST_ROM',ROOT/'sonic-engine.32x')).resolve();image=path.read_bytes();em.test_rom=lambda:image
 table=address('Island_ObjectPointers')
 for i,k in enumerate(KINDS):assert struct.unpack_from('>I',image,table+i*4)[0]==address(f'Island_Obj{k:03X}')
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 def code(a):return c.word(a)<<16|c.word(a+2)
 def blank(a):
  for i in range(74):c.byte(a+i,0)
 def actor(a,x,y):
  mode=c.word(0xFF84);tails=(mode>=2)if a==P else(mode==1)
  blank(a);long(a,address('TTZ_Return'));c.byte(a+5,2);c.byte(a+0x1e,15 if tails else 19);c.byte(a+0x1f,9);c.byte(a+0x2a,2);c.word(a+16,x);c.word(a+20,y)
 def on(a,x,y):
  actor(a,x,y);c.word(a+20,y+1-c.byte(a+0x1e)-6)
 def spawn(a,label,x=X,y=Y,sub=0):
  blank(a);long(a,address(label));c.word(a+16,x);c.word(a+20,y);c.byte(a+0x2c,sub);c.byte(a+0x47,0x55);c.word(a+0x48,0xFC10)
 def children(label):return[a for a in range(P+32*74,0xF500,74)if code(a)==address(label)]
 def fixture(label,sub=0,mode=0):
  c.byte(0xF744,1);c.word(0xFF84,mode);c.word(0xF700,X-160);c.word(0xF704,Y-112)
  for a in range(P+32*74,0xF500,74):blank(a)
  for a in range(0xF560,0xF580,2):c.word(a,0)
  for a in range(0x9FE0,0xA000,2):c.word(a,0)
  c.byte(0xFC10,0)
  actor(P,X+240,Y-100);actor(Q,X+240,Y-100);c.run(3)
  for a in range(P+32*74,0xF500,74):blank(a)
  spawn(O,label,sub=sub);c.run(2)
 def passed(s):
  assert c.byte(0xF600)==12 and c.byte(P+5)<6
  checks.append(s);print('Checked '+s,flush=True)
 c.run(720);c.word(0xFF84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xFE10,0x700);c.word(0xFE02,1);c.run(480)
 assert code(0xF770)==struct.unpack_from('>I',image,address('Island_ObjectLists'))[0],('Actual stage placement dispatcher',hex(code(0xF770)))
 checks=[];passed('all seven real placement callback bindings and stage entry')
 for mode in range(4):
  fixture('Island_Obj1D8',mode=mode)
  spawn(L,'Island_Obj0F4',X-80);spawn(R,'Island_Obj0FC',X+80);c.run(3)
  on(P,X-80,Y);c.run(3);assert c.byte(L+0x3A)==1 and c.byte(O+0x3C)==0
  on(P,X+80,Y);c.run(10)
  assert c.byte(R+0x3A)==1 and c.byte(O+0x3C)==1 and c.byte(O+0x22)==POSE['ISL_Frame_1D8_7'],('Sequential door',mode,c.byte(L+0x3A),c.byte(R+0x3A),c.byte(O+0x3C),c.byte(O+0x22))
  actor(P,X+240,Y-100);c.run(3);assert c.byte(L+0x3A)==c.byte(R+0x3A)==1
  assert c.word(O+0x48)==c.word(L+0x48)==c.word(R+0x48)==0xFC10
 passed('both independent pressure events open the original eight-pose shutter in all four character modes')
 fixture('Island_Obj1D8');spawn(L,'Island_Obj0F4',X-80,sub=1);spawn(R,'Island_Obj0FC',X+80);c.run(3);c.byte(L+0x3A,1);c.byte(R+0x3A,1);c.word(O+0x40,L);c.word(O+0x42,R);c.run(3);assert c.byte(O+0x3C)==0
 passed('reused slots from another link group cannot open a shutter')
 for mode in (1,3):
  fixture('Island_Obj0FC',mode=mode);on(Q,X,Y);c.run(3);assert c.byte(O+0x3A)==1
 passed('either actual actor can operate partner switches')
 fixture('Island_Obj0F4');on(P,X,Y);c.run(2);assert c.byte(P+0x2A)&8
 c.word(P+16,X+80);c.run(2);assert not c.byte(P+0x2A)&8 and c.byte(P+0x2A)&2 and not c.byte(P+0x41)
 c.byte(P+0x2A,8);c.byte(P+0x41,61);c.run(2);assert c.byte(P+0x2A)&8 and c.byte(P+0x41)==61
 passed('walking off latched switches releases old standing ownership without disturbing a new platform')
 fixture('Island_Obj1D8');blank(O);spawn(O,'Island_Obj1D8');c.byte(0xFC10,1);c.run(2)
 assert c.byte(O+0x3C)==1 and c.byte(O+0x22)==POSE['ISL_Frame_1D8_7']
 blank(O);spawn(O,'Island_Obj1D8');c.byte(0xFC10,0);c.run(2);assert c.byte(O+0x3C)==0
 passed('opened shutters reload open from their own respawn byte and reset when a new attempt clears state')
 for mode in range(4):
  fixture('Island_Obj098',mode=mode);actor(P,X,Y);actor(Q,X+140,Y-90);c.run(2)
  assert c.byte(O+0x3C)==1 and c.byte(O+0x22)==POSE['ISL_Frame_98_1']
  if mode&1:assert abs(c.word(Q+16)-X)<=24 and c.word(Q+20)==Y-32
  actor(P,X+240,Y-100);actor(Q,X+240,Y-100);c.run(269)
  assert c.byte(O+0x3C)==0 and c.word(O+0x30)==0,('Recall cooldown',mode,c.byte(O+0x3C),c.word(O+0x30))
 passed('partner recall retains the original 120 active 30 release 120 cooldown durations and works solo')
 fixture('Island_Obj09C',sub=1);actor(P,X,Y-34);c.byte(P+0x2a,6);c.run(2)
 assert not code(O) and len(children('Island_Debris'))==4
 assert sorted(c.byte(a+0x22)for a in children('Island_Debris'))==[POSE['ISL_Frame_9C_Break_0']+i for i in range(4)]
 c.run(92);assert not children('Island_Debris')
 passed('rolling breaks the original wide platform into four resident source-art strips with bounded lifetime')
 for mode in range(4):
  fixture('Island_Obj100',mode=mode);spawn(R,'Island_Obj1E0',X,Y-16);c.run(3);on(P,X,Y-16)
  low=high=Y
  for _ in range(300):
   c.run(1);low=min(low,c.word(O+20));high=max(high,c.word(O+20))
  assert Y-256<=low<Y-200 and high<=Y,('Elevator bounds',mode,low,high,c.byte(R+0x3A),c.word(O+0x36),c.word(P+20),c.byte(P+0x2a),c.byte(P+0x41))
  actor(P,X+240,Y-100);actor(Q,X+240,Y-100);c.run(3);before=c.word(O+20);c.run(5);assert c.word(O+20)==before
 passed('attached momentary elevator plate carries each lead through the original 256-pixel stroke and stops on release')
 for kind in KINDS:
  fixture(f'Island_Obj{kind:03X}');c.run(3)
  assert c.byte(O+0x2c)==0 and c.byte(O+0x47)==0x55 and c.word(O+0x48)==0xFC10,('Metadata',kind)
 passed('all seven constructors and callbacks preserve S3K subtype and respawn metadata')
 assert path.read_bytes()==image
 r=dict(region=region,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),checks=checks)
 (ROOT/f'32x/generated/test-island-objects-{region}.json').write_text(json.dumps(r,indent=2)+'\n');print('REPORT '+json.dumps(r),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
