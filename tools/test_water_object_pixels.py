"""Exact source colors on dry/wet sides of static world sprites, all flips."""
import os,sys,json,hashlib,traceback,struct
from build_title_art import png_pixels
from build_32x_ssz import decode_stream
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];os.environ['MM_TEST_ROM']=os.environ['ENGINE_TEST_ROM']
from test_mm_32x import core,long,address,blank,pixels,rgb

def scenario(region,time):
 c=core(region,0,1,time);c.byte(0xf744,1);c.word(0xf700,1850);c.word(0xf704,1742)
 for a in range(0xd940,0xf500,74):blank(c,a)
 long(c,0xd000,address('TTZ_Return'));c.word(0xd010,1600);long(c,0xd4ea,0)
 o=0xd940;checks=[]
 report=json.loads((ROOT/'32x/generated/mm-render-source.json').read_text());bank=(ROOT/'32x/generated/mm-object-bank.bin').read_bytes()
 palette=list(struct.unpack('>256H',(ROOT/'32x/generated/ttz-palette.bin').read_bytes()));palette[:96]=struct.unpack_from('>96H',bank,report['palette_base']+(4+time//2)*192)
 def source_points(kind,frame,flip):
  points={}
  def point(x,y,color):
   if flip&1:x=-1-x
   if flip&2:y=-1-y
   if 24<=160+x<296 and 40<=96+y<168:points[160+x,96+y]=color
  if kind=='giant':
   source=json.loads((ROOT/'artunc/Objects32X/Giant Ring/Source.json').read_text())
   giantpal=json.loads((ROOT/'32x/generated/object-frame-report.json').read_text())['giant_ring_palette']
   for i,v in enumerate(bytes.fromhex(source['frames'][frame]['pixels'])):
    if v:point(i%64-32,i//64-32,giantpal[str(v)])
  elif kind=='mm':
   for dx,dy,primitive,flags in report['models'][frame][4]:
    at,w,sh,h,scale=report['primitives'][primitive];raw=decode_stream(bank[report['pixel_base']+at:],w*sh)
    for y in range(h):
     yy=(h-1-y if flags&2 else y)*scale//256
     if yy>=sh:continue
     for x in range(w):
      index=raw[yy*w+(w-1-x if flags&1 else x)]
      if index:point(dx+x,dy+y,palette[index])
  else:
   sheet={'ring':'Rings','monitor':'Monitors','spike':'Spikes'}[kind]
   image=png_pixels(ROOT/f'artunc/Objects32X/{sheet}.png',alpha=True)[2]
   parts={'ring':[(32,0,16,16,-8,-8)],'monitor':[(0,0,32,32,-16,-17),(0,32,16,16,-8,-11)],'spike':[(0,0,8,32,x,-16)for x in(-20,-4,12)]}[kind]
   for sx,sy,w,h,dx,dy in parts:
    for y in range(h):
     for x in range(w):
      r,g,b,a=image[sy+y][sx+x]
      if a:point(dx+x,dy+y,((r*31+127)//255)|(((g*31+127)//255)<<5)|(((b*31+127)//255)<<10))
  return points
 cases=[('mm',i)for i in (1,7,8,9,10,11,12,13,32,71,77,80,84,87,88,90,94,95,96,101,102,107)]+[('ring',0),('monitor',0),('spike',0)]+[('giant',i)for i in range(4)]
 for kind,frame in cases:
  for flip in range(4):
   blank(c,o);c.byte(o+5,2);c.byte(o+4,0x44|flip);c.byte(o+7,127);c.word(o+8,0x80)
   c.word(o+16,2010);c.word(o+20,1838);c.byte(o+0x22,frame)
   if kind=='mm':callback=address('Mars_QueueMMObject')
   else:
    callback=address('Mars_QueueObject');long(c,o+12,address({'ring':'Map_Ring','monitor':'Map_Monitor','spike':'Map_Spike','giant':'Map_GiantReward'}[kind]))
   def capture(visible,height):
    long(c,o,callback if visible else 0);c.word(0xf646,height)
    # Fixed frame counter selects common ring phase 1 (PNG column 32).
    for _ in range(12):
     c.byte(0xfec2,127);c.byte(0xfec3,0);c.word(0xfe04,100);c.run(1)
    return pixels(c)
   dry=capture(True,4000);wet=capture(True,1838)
   tested=0;bad=[];sides=[0,0]
   for (x,y),color in source_points(kind,frame,flip).items():
    assert dry[y][x]==rgb(color),(region,time,kind,frame,flip,'dry source pixel',x,y,hex(dry[y][x]),hex(rgb(color)))
    expected=rgb(color if y<96 else color-((color>>2)&0x1ce7))
    if wet[y][x]!=expected:bad.append((x,y,hex(dry[y][x]),hex(wet[y][x]),hex(expected)))
    sides[y>=96]+=1;tested+=1
   assert tested>=4,(kind,frame,flip,'vacuous source')
   assert not bad,(region,time,kind,frame,flip,len(bad),bad[:8])
   checks.append(dict(kind=kind,frame=frame,flip=flip,pixels=tested,dry_wet_pixels=sides))
 return dict(region=region,time=time,cases=checks,rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest())
if __name__=='__main__':
 try:
  result=scenario(sys.argv[1],int(sys.argv[2]));(ROOT/('32x/generated/test-water-object-pixels-'+'-'.join(sys.argv[1:])+'.json')).write_text(json.dumps(result,indent=2));print('REPORT',json.dumps(result),flush=True)
 except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
 os._exit(0)


