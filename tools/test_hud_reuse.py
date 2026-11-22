"""Compare both MM HUD framebuffer banks with the original renderer.

Visual-only fixture: disable placement loading in the test ROM, freeze actors,
and make warning phases stable. No performance assertion uses this fixture.
"""
import os,sys,json,struct,ctypes as C,hashlib,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
REGIONS=((16,8,112,16),(16,24,76,32),(16,200,60,16))

def capture(region,out):
 import test_sound as em
 from test_32x_sonic import address
 image=bytearray(Path(os.environ['ENGINE_TEST_ROM']).read_bytes());placement=address('BBZ_LoadObjects');image[placement:placement+2]=bytes.fromhex('4e75')
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 em.test_rom=lambda:bytes(image);c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 def step(clock,n=16):
  for _ in range(n):c.byte(0xfe05,clock);c.run(1)
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
 def snapshot():
  assert c.dll.retro_serialize(buffer,size);raw=buffer.raw;at=12;chunks={}
  while at+5<size:
   kind,length=struct.unpack_from('<BI',raw,at);at+=5
   if not length:break
   chunks[kind]=raw[at:at+length];at+=length
  d=chunks[37];fb=bytearray(len(d));fb[::2]=d[1::2];fb[1::2]=d[::2]
  banks=[]
  for b in range(2):banks.append(bytes(fb[b*131072+512+y*512+x+dx]for x,sy,w,h in REGIONS for y in range(sy,sy+h)for dx in range(w)).hex())
  return dict(banks=banks,bitmap_mode=struct.unpack_from('<H',chunks[32],0x40)[0]&3)
 rows=[];hud=0xd04a;hudfn=address('HUD');idle=address('TTZ_Return')
 cases=[
  ('debug_initial',1,0x1234,0x456,0x111,0x222,123456,12,3,1,2,8,1,True),
  ('only_y',1,0x1234,0x480,0x111,0x230,123456,12,3,1,2,8,1,True),
  ('only_y_shrink',1,0x1234,1,0x111,0,123456,12,3,1,2,8,1,True),
  ('only_x',1,0x1111,1,0x222,0,123456,12,3,1,2,8,1,True),
  ('normal',0,0x1111,1,0x222,0,999999,999,99,9,59,8,1,True),
  ('normal_shrink',0,0x1111,1,0x222,0,7,1,1,0,2,8,1,True),
  ('zero_warning_off',0,0x1111,1,0x222,0,0,0,0,9,0,8,1,True),
  ('both_warnings_on',0,0x1111,1,0x222,0,0,0,0,9,0,0,1,True),
  ('both_warnings_off',0,0x1111,1,0x222,0,0,0,0,9,0,8,1,True),
  ('ring_warning_only',0,0x1111,1,0x222,0,0,0,0,0,0,0,1,True),
  ('ring_warning_clear',0,0x1111,1,0x222,0,0,1,0,0,0,0,1,True),
  ('debug_again',1,0x1111,0xFFFF,0x222,0xFFF,0,1,3,0,0,8,1,True),
  ('tails_icon',1,0x1111,0xFFFF,0x222,0xFFF,0,1,3,0,0,8,3,True),
  ('hidden',1,0x1111,0xFFFF,0x222,0xFFF,0,1,3,0,0,8,3,False),
  ('shown_again',1,0x1111,0xFFFF,0x222,0xFFF,0,1,3,0,0,8,3,True)]
 for time in(2,6):
  c.word(0xff8e,time);c.word(0xfe10,0x500);c.byte(0xfe30,0);c.word(0xfe02,1);c.run(480);assert c.byte(0xf600)==12
  for a in(0xd000,0xd4a0,0xd4ea):long(a,idle)
  c.byte(0xf744,1);c.byte(0xfe1e,0)
  for name,debug,px,py,cx,cy,score,rings,lives,minute,second,clock,mode,enabled in cases:
   c.word(0xfffa,0x100 if debug else 0);c.word(0xff84,mode);c.word(0xd010,px);c.word(0xd014,py);c.word(0xf700,cx);c.word(0xf702,0);c.word(0xf704,cy);c.word(0xf706,0)
   long(0xfe26,score);c.word(0xfe20,rings);c.byte(0xfe12,lives);c.byte(0xfe23,minute);c.byte(0xfe24,second);long(hud,hudfn if enabled else 0)
   step(clock);row=snapshot();row.update(time=time,case=name);rows.append(row)
  c.word(0xfe02,0);c.byte(0xf600,4);c.run(480);assert c.byte(0xf600)==4
  row=snapshot();assert row['bitmap_mode']==0,'HUD layer leaked onto native title';rows.append(dict(time=time,case='native_title',bitmap_mode=0))
  c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 Path(out).write_text(json.dumps(dict(region=region,rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),cases=rows),indent=2)+'\n')
 print('CAPTURE',region,len(rows),flush=True)

def main():
 reference=Path(os.environ['HUD_REFERENCE_ROM']);candidate=Path(os.environ.get('ENGINE_TEST_ROM',str(ROOT/'sonic-engine.32x')));out=ROOT/'TEMPfolder/hud-cache-proof';out.mkdir(exist_ok=True);results=[]
 for region in('auto','pal'):
  paths=[]
  for label,rom in(('reference',reference),('candidate',candidate)):
   env=os.environ.copy();env['ENGINE_TEST_ROM']=str(rom);path=out/f'{label}-{region}.json';p=subprocess.run([sys.executable,__file__,'capture',region,str(path)],env=env,capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr;paths.append(path)
  a,b=(json.loads(p.read_text())for p in paths);assert len(a['cases'])==len(b['cases']);pixels=0
  for aa,bb in zip(a['cases'],b['cases']):
   assert(aa['time'],aa['case'])==(bb['time'],bb['case']);assert aa['bitmap_mode']==bb['bitmap_mode'],(region,aa['case'])
   if 'banks'in aa:
    for bank,(av,bv)in enumerate(zip(aa['banks'],bb['banks'])):
     assert av==bv,('HUD bank pixels differ',region,aa['time'],aa['case'],bank,next((i for i,(x,y)in enumerate(zip(bytes.fromhex(av),bytes.fromhex(bv)))if x!=y),None));pixels+=len(av)//2
  results.append(dict(region=region,cases=len(a['cases']),both_bank_pixels=pixels));print(results[-1],flush=True)
 report=dict(reference_sha256=hashlib.sha256(reference.read_bytes()).hexdigest(),candidate_sha256=hashlib.sha256(candidate.read_bytes()).hexdigest(),results=results);(ROOT/'32x/generated/test-hud-cache-equivalence.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':
 try:
  capture(sys.argv[2],sys.argv[3])if len(sys.argv)>1 and sys.argv[1]=='capture'else main()
 except BaseException:
  import traceback;traceback.print_exc();sys.stdout.flush();os._exit(1)
 sys.stdout.flush();os._exit(0)

