"""Compare real displayed player pixels above/below the 32X waterline."""
import hashlib,json,os,struct,sys,traceback
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
os.environ['MM_TEST_ROM']=os.environ['ENGINE_TEST_ROM']
from test_mm_32x import core as original_core,long,address,pixels,rgb,blank

def core(region,mode,act,time):
 c=original_core(region,mode,act,time)
 c.byte(0xfff6,2);c.word(0xff84,5);c.word(0xfe02,1);c.run(480)
 return c

def scenario(region,time,mode,motion=False):
 c=core(region,mode,1,time);c.byte(0xf744,1)
 c.word(0xf700,1850);c.word(0xf704,1742)
 for a in range(0xd940,0xf500,74):blank(c,a)
 code=struct.pack('>HI',0x4ef9,address('DisplaySprite')) # Isolate row tint from splash sprites crossing the moving waterline.
 for i,v in enumerate(code):c.byte(0xf5c0+i,v)
 actors=[0xd000]+([0xd4a0]if mode&1 else [])
 for n,a in enumerate(actors):
  long(c,a,0xfffff5c0);c.word(a+16,2010+n*64);c.word(a+20,1830);c.byte(a+0x2a,2)
 tail=0xd4ea;tail_active=bool(c.word(tail)|c.word(tail+2))
 tail_frame=c.byte(tail+0x22)
 if tail_active:
  c.word(tail+16,2010+(0 if mode&2 else 64));c.word(tail+20,1830)
 def capture(visible,height):
  c.word(0xf646,height)
  if tail_active:long(c,tail,address('DisplaySprite')if visible else 0)
  for _ in range(12):
   for a in actors:
    frame=int(json.loads((ROOT/'32x/generated/knuckles-bank.json').read_text())['poses']['86'])if mode>=4 and c.byte(a+0x2c)==0 else 1
    c.byte(a+0x22,frame if visible else 0)
   if tail_active:c.byte(tail+0x22,tail_frame)
   c.word(0xfe04,100);c.run(1)
  return pixels(c)
 capture(False,4000) # Settle the newly visible placement-loader window before the reference image.
 for a in range(0xd940,0xf500,74):blank(c,a)
 hidden=capture(False,4000);dry=capture(True,4000);wet=capture(True,1838)
 # Use original opaque sprite pixels, rather than background differences inside
 # the dirty rectangle; relocated background colors can change independently.
 from combi_art import frames
 base=struct.unpack('>256H',(ROOT/'32x/generated/ttz-palette.bin').read_bytes())
 source=frames()[0];opaque={}
 for i,v in enumerate(bytes.fromhex(source['pixels'])):
  if v:opaque[160+source['x']+i%source['width'],88+source['y']+i//source['width']]=base[v]
 source=json.loads((ROOT/'artunc/Players/Knuckles/Source.json').read_text())['frames'][86]
 native=struct.unpack('>16H',(ROOT/'artunc/Players/Knuckles/Palette.bin').read_bytes())
 colors=[0x8000|(((v&14)*31+7)//14)|(((((v>>4)&14)*31+7)//14)<<5)|(((((v>>8)&14)*31+7)//14)<<10)for v in native]
 for i,v in enumerate(bytes.fromhex(source['pixels'])):
  if v:opaque[224+source['x']+i%source['width'],88+source['y']+i//source['width']]=colors[v]
 assert len(opaque)==1282
 counts=[0,0];checked=len(opaque)
 for(x,y),color in opaque.items():
  assert dry[y][x]==rgb(color),('Original source dry',time,x,y,hex(dry[y][x]),hex(rgb(color)))
  expected=color if y<96 else color-((color>>2)&0x1ce7)
  assert wet[y][x]==rgb(expected),('Original source wet',time,x,y)
  counts[y>=96]+=1
 motion_pixels=0
 if motion:
  for height in (1810,1822,1838,1848,1856,4000,1838,4000):
   moved=capture(True,height);line=height-1742
   for(x,y),color in opaque.items():
    expected=color if y<line else color-((color>>2)&0x1ce7)
    assert moved[y][x]==rgb(expected),('Reversible original source tint',region,time,height,x,y,hex(moved[y][x]),hex(rgb(expected)))
    motion_pixels+=1
 c.save_frame(str(ROOT/f'TEMPfolder/water-split-{region}-time{time}-mode{mode}.png'))
 return dict(region=region,time=time,mode=mode,pixels=checked,dry_pixels=counts[0],wet_pixels=counts[1],
  motion_pixels=motion_pixels,rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest())
if __name__=='__main__':
 try:
  result=scenario(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),len(sys.argv)>4 and sys.argv[4]=='motion')
  (ROOT/('32x/generated/test-combi-water-pixels-'+'-'.join(sys.argv[1:])+'.json')).write_text(json.dumps(result,indent=2)+'\n')
  print('REPORT',json.dumps(result),flush=True)
 except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
 os._exit(0)
