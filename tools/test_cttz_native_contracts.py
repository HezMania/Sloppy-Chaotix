"""Native 68000 CTTZ dispatch, exact touch bounds and conveyor field oracle."""
import hashlib,itertools,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1];P=0xD000;O=P+60*74

def scenario(region='auto'):
 path=Path(os.environ.get('CTTZ_TEST_ROM',ROOT/'sonic-engine.32x')).resolve();image=path.read_bytes();assert image[0x7FE00:0x80000]==b'\xff'*512
 asm=''' org $7FE00
 move.w #$2700,sr
wait:
 move.w ($FFFFA3D0).w,d0
 cmp.w ($FFFFA3D2).w,d0
 beq.s wait
 move.w d0,($FFFFA3DA).w
 movem.l ($FFFFA400).w,d0-d7/a0-a6
 jsr (a5)
 movem.l d0-d7/a0-a6,($FFFFA500).w
 move.w sr,($FFFFA53C).w
 move.w ($FFFFA3DA).w,($FFFFA3D2).w
 bra.s wait
'''
 stem=ROOT/f'TEMPfolder/cttz-native-contract-oracle-{region}';stem.with_suffix('.asm').write_text(asm);proc=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not proc.returncode,proc.stdout+proc.stderr
 payload=stem.with_suffix('.bin').read_bytes();patched=bytearray(image);patched[0x7FE00:0x7FE00+len(payload)]=payload;struct.pack_into('>H',patched,0x18e,sum(struct.unpack('>'+str((len(patched)-512)//2)+'H',patched[512:]))&65535);em.test_rom=lambda:bytes(patched)
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 def blank(a):
  for off in range(74):c.byte(a+off,0)
 c.run(720);c.word(0xFF84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xFFD6,2);c.word(0xFE10,0x600);c.word(0xFE02,1);c.run(480)
 assert c.byte(0xF600)==12
 c.word(0xA3D0,0);c.word(0xA3D2,0)
 long(P,0x7FE00);c.run(2);print('Native contract loop ready',region,os.getpid(),flush=True)
 def invoke(label,a0=O,a1=P,d0=0):
  regs=[0x11330000+i*0x10101 for i in range(15)];regs[0]=d0;regs[7]=0x13579BDF;regs[8]=0xFFFF0000+a0;regs[9]=0xFFFF0000+a1;regs[13]=address(label)
  for i,value in enumerate(regs):long(0xA400+i*4,value)
  c.word(0xF590,0);token=(c.word(0xA3D0)+1)&65535;c.word(0xA3D0,token)
  for _ in range(3):
   c.run(1)
   if c.word(0xA3D2)==token:break
  assert c.word(0xA3D2)==token,('Native oracle stalled',label)
  out=[c.word(0xA500+i*4)<<16|c.word(0xA502+i*4)for i in range(15)];assert out[7]==regs[7],('Executor D7 clobbered',label)
  return out,c.word(0xA53C)
 contacts_only=bool(os.environ.get('CTTZ_CONTRACT_CONTACTS_ONLY'));dispatch=0
 for zone,kind,high in([]if contacts_only else itertools.product(range(7),range(0x60,0x72),(0,1,12,127,128,255))):
  c.byte(0xFE10,zone);blank(O);out,_=invoke('SetObjectID',P,O,(high<<8)|kind);actual=c.word(O)<<16|c.word(O+2)
  table=address('CTTZ_ObjectPointers')if zone==6 else address('Obj_Index')
  offset=(kind-0x60)*4 if zone==6 else(kind-1)*4
  expected=struct.unpack_from('>I',image,table+offset)[0];assert actual==expected,('ID high-byte/zone dispatch',zone,kind,high,hex(actual),hex(expected));dispatch+=1
 print('Checked native high-byte dispatch',dispatch,flush=True)
 # Original strict rectangle comparison with actual actor radii, including
 # asymmetric width/height grow/shrink combinations and unsigned edge wraps.
 touch=0;c.byte(0xFE10,6);c.word(0xF568,0);c.word(0xF56A,0)
 for widths,heights,dx,dy in([]if contacts_only else itertools.product(((4,8),(9,16),(18,32),(9,72)),((7,16),(15,32),(19,56),(38,64)),(-91,-34,-25,-1,0,1,25,34,91),(-103,-39,-22,-1,0,1,22,39,103))):
  blank(O);blank(P);c.byte(P+5,2);c.word(O+16,4000);c.word(O+20,2000);c.word(P+16,4000+dx);c.word(P+20,2000+dy);c.byte(P+0x1f,widths[0]);c.byte(O+0x1f,widths[1]);c.byte(P+0x1e,heights[0]);c.byte(O+0x1e,heights[1])
  _,sr=invoke('CTTZ_TouchGeometry');expected=abs(dx)<sum(widths)and abs(dy)<sum(heights);assert bool(sr&1)==expected,('Source rectangle mismatch',widths,heights,dx,dy,sr);touch+=1
 print('Checked native touch bounds',touch,flush=True)
 # Pin one editable native chunk word; artwork/profile numbers are irrelevant
 # to conveyor classification. Actual helper performs its own layout lookup.
 conveyor=0
 for plane,selector,flip,direction,status,fraction in([]if contacts_only else itertools.product((0,1),(0,1,2,3),(0,1),(-1,0,1),(0,2,8,10),(0,0x1234,0xF234))):
  blank(P);c.byte(P+5,2);c.byte(P+4,plane*64);c.byte(P+0x1f,9);c.byte(P+0x1e,19);c.byte(P+0x2a,status);c.word(P+16,1000);c.word(P+18,fraction);c.word(P+20,1500)
  row=c.word(0x8008+((1519>>7)&31)*4);c.byte(row+(1000>>7),0)
  raw=(selector<<(14 if plane else 12))|(flip<<10)|1;c.word((1519&0x70)+((1000>>3)&14),raw);c.byte(0x9FEA,direction)
  before=bytes(c.byte(P+off)for off in range(74));invoke('CTTZ_ConveyorActor',P,O);actual=bytes(c.byte(P+off)for off in range(74));expected=bytearray(before)
  if selector==2 and direction and not status&10:struct.pack_into('>I',expected,16,(((1000<<16)|fraction)+direction*(-1 if flip else 1)*0x4000)&0xffffffff)
  assert actual==expected,('Conveyor changed wrong actor fields',plane,selector,flip,direction,status,fraction,[(i,x,y)for i,(x,y)in enumerate(zip(actual,expected))if x!=y]);conveyor+=1
 full_contacts=0;c.byte(0xFE10,6);c.word(0xFE08,0)
 shapes=((16,32),(24,7),(40,12),(16,64));radii=((4,9),(9,15),(9,19),(18,38))
 for shape,radius,point,status in itertools.product(shapes,radii,range(8),(0,2,8,10)):
  rw,rh=shape;aw,ah=radius;sx=rw+aw;sy=rh+ah
  dx,dy=((0,0),(sx-1,0),(-sx+1,0),(0,sy-1),(0,-sy+1),(sx,0),(0,sy),(sx-1,sy-1))[point]
  who=P if(full_contacts//4)&1 else P+16*74;other=P+61*74;own=full_contacts%3!=0;held=full_contacts%11==0
  for a in(O,who,other):blank(a);long(a,address('TTZ_Return'))
  c.word(O+16,1000);c.word(O+20,1500);c.byte(O+0x1f,rw);c.byte(O+0x1e,rh);c.byte(O+0x25,60)
  c.word(who+16,1000+dx);c.word(who+18,0x1234);c.word(who+20,1500+dy);c.word(who+22,0xABCD);c.byte(who+5,2);c.byte(who+0x1f,aw);c.byte(who+0x1e,ah);c.byte(who+0x2a,status);c.byte(who+0x41,60 if own else 61);c.byte(who+0x26,0x35)
  vx=0x100 if full_contacts&1 else -0x100;vy=(-0x100,0,0x100)[(full_contacts//3)%3]
  c.word(who+0x18,vx);c.word(who+0x1a,vy);c.word(who+0x1c,0x2345);c.byte(other+0x2a,8);c.byte(other+0x46,2)
  c.word(0xF568,0xDA00 if held and who==P else 0);c.word(0xF56A,0xDA00 if held and who!=P else 0)
  expected=bytearray(c.byte(who+off)for off in range(74));old=bytearray(c.byte(other+off)for off in range(74));contact=False
  def detach():
   if expected[0x2a]&8 and expected[0x41]==60:expected[0x2a]=(expected[0x2a]&~8)|2;expected[0x41]=0
  if held or abs(dx)>=sx or abs(dy)>=sy:detach()
  elif sy-abs(dy)>=sx-abs(dx):
   struct.pack_into('>H',expected,16,1000+(-sx if dx<=0 else sx));struct.pack_into('>H',expected,0x18,0);struct.pack_into('>H',expected,0x1c,0);detach();contact=True
  elif status&2 and vy<0:detach()
  else:
   struct.pack_into('>H',expected,20,1500+(-sy if dy<=0 else sy)+1);struct.pack_into('>H',expected,0x1a,0);struct.pack_into('>H',expected,0x1c,vx&65535);expected[0x26]=0;expected[0x2a]=(status&~2)|8;expected[0x41]=60;contact=True
   if who==P and status&8 and not own:old[0x2a]&=~8;old[0x46]=0
  invoke('CTTZ_FullActor',O,who);actual=bytes(c.byte(who+off)for off in range(74))
  assert actual==expected,('Source full-contact actor mismatch',shape,radius,point,status,who,own,held,vx,vy,[(i,x,y)for i,(x,y)in enumerate(zip(actual,expected))if x!=y])
  assert bytes(c.byte(other+off)for off in range(74))==old,('Other standing owner changed incorrectly',shape,radius,point,status,who,own,vx,vy,[(i,c.byte(other+i),v)for i,v in enumerate(old)if c.byte(other+i)!=v])
  assert bool(c.byte(O+0x3F))==contact,('Contact result mismatch',shape,radius,point,status)
  full_contacts+=1
 print('Checked full source contacts',full_contacts,flush=True)
 assert path.read_bytes()==image
 report=dict(region=region,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),dispatch_cases=dispatch,strict_source_touch_cases=touch,conveyor_full_actor_bytes_cases=conveyor,all_d7_values_preserved=True,source_full_contact_cases=full_contacts)
 (ROOT/f'32x/generated/test-cttz-native-{"contacts"if contacts_only else"contracts"}-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print('REPORT '+json.dumps(report),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

