"""Isolated Island original bitmap/RGB555 and baked-scale tests on the staged engine."""
import hashlib,json,os,struct,sys
from pathlib import Path
import test_mm_32x as base
import test_sound as em
from build_32x_ssz import decode_stream
from build_32x_island import character_indicators,bake_gate
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
ROM=Path(os.environ.get('ISLAND_TEST_ROM',ROOT/'sonic-engine.32x'));base.ROM=ROM
address=base.address;long=base.long;blank=base.blank

def core(region,mode=0):
 em.test_rom=lambda:ROM.read_bytes();c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xffde,0);c.word(0xfe10,0x700);c.word(0xfe02,1);c.run(480)
 assert c.byte(0xf600)==12 and c.byte(0xd005)==2
 return c

def scenario(region):
 c=core(region);c.byte(0xf744,1);long(c,0xd000,0);long(c,0xd000+74,0);c.run(8)
 for a in range(0xd940,0xf500,74):blank(c,a)
 obj=0xd940;mapping=address('Map_IslandObjects');long(c,obj,address('DisplaySprite'));long(c,obj+12,mapping);c.byte(obj+4,0x44);c.byte(obj+7,127);c.word(obj+8,0x180);c.word(obj+16,c.word(0xf700)+160);c.word(obj+20,c.word(0xf704)+112)
 report=json.loads((OUT/'isl-render-source.json').read_text());bank=(OUT/'isl-object-bank.bin').read_bytes();contract=json.loads((ROOT/'artunc/Island Chaotix/Source.json').read_text());character_indicators(contract);bake_gate(contract);checked=cases=0
 def colors(act=0,time=0):return struct.unpack_from('>96H',bank,report['palette_base']+(act*4+time)*192)
 def expected(frame,flip=0,px=160,py=112):
  out={};palette=colors()
  for dx,dy,p,flags in report['models'][frame][4]:
   offset,w,sh,h,scale=report['primitives'][p];data=decode_stream(bank[report['pixel_base']+offset:],w*sh)
   if flip&1:dx=-dx-w
   if flip&2:dy=-dy-h
   flags^=flip
   for y in range(h):
    for x in range(w):
     value=data[(h-1-y if flags&2 else y)*w+(w-1-x if flags&1 else x)]
     if value and 0<=px+dx+x<320 and 0<=py+dy+y<224:out[px+dx+x,py+dy+y]=base.rgb(palette[value])
  return out
 def check(e,label):
  nonlocal checked,cases
  actual=base.pixels(c)
  for(x,y),color in e.items():assert actual[y][x]==color,(label,x,y,hex(actual[y][x]),hex(color))
  checked+=len(e);cases+=1
 source_pixels=0
 for key,f in report['frames'].items():
  b,n=map(int,key.split(':'));original=contract['source']['banks'][str(b)][n];decoded=decode_stream(bank[report['pixel_base']+f['offset']:],f['width']*f['height'])
  for phase,pal in enumerate(contract['palettes']):
   physical=colors(phase//4,phase%4)
   for old,new in zip(bytes.fromhex(original['pixels']),decoded):
    if not old:assert not new;continue
    r,g,b=contract['source']['palette'][old];color=0x8000|((b*31+127)//255)<<10|((g*31+127)//255)<<5|((r*31+127)//255)
    if 96<=old&127<128:color=0x8000|pal[(old&127)-96]
    assert physical[new]==color,('Original RGB555',key,phase,old,new)
   source_pixels+=len(decoded)
 for frame in range(95):
  if frame>=23:long(c,obj+12,address('Map_IslandSpring'));c.word(obj+0x36,(frame-23)//3);c.byte(obj+0x22,(frame-23)%3)
  else:long(c,obj+12,mapping);c.byte(obj+0x22,frame)
  for flip in range(4):
   c.byte(obj+4,0x44|flip);c.byte(obj+0x2a,flip);c.run(8);selected=95+frame-4 if 4<=frame<=11 and flip&2 else frame;check(expected(selected,flip),('model',frame,flip))
 long(c,obj+12,mapping);refs=json.loads((ROOT/'exports/Isolated Island/gate-original-scales-flips.json').read_text())['frames'];cmap={int(k):v for k,v in report['source_color_map'].items()};palette=colors()
 for f in refs:
  phase=report['runtime']['original_inverse_y_scales'].index(f['inverse']);c.byte(obj+0x22,4+phase);c.byte(obj+4,0x44|f['flip']);c.byte(obj+0x2a,f['flip']);c.run(8)
  e={(160+f['x']+i%f['width'],112+f['y']+i//f['width']):base.rgb(palette[cmap[v]])for i,v in enumerate(bytes.fromhex(f['pixels']))if v and 0<=112+f['y']+i//f['width']<224};check(e,('original gate',f['inverse'],f['flip']))
 clip_cases=0
 for frame in(0,4,5,8,11,15,20,21,22):
  c.byte(obj+0x22,frame)
  for flip in range(4):
   c.byte(obj+4,0x44|flip);c.byte(obj+0x2a,flip);selected=95+frame-4 if 4<=frame<=11 and flip&2 else frame
   for px,py in((0,112),(319,112),(160,0),(160,223),(0,0),(319,223)):
    c.word(obj+16,c.word(0xf700)+px);c.word(obj+20,c.word(0xf704)+py);c.run(8);check(expected(selected,flip,px,py),('clip',frame,flip,px,py));clip_cases+=1
 # Exercise the complete decoded working set from deliberately nonzero RAM.
 # Snapshot injection occurs only after uninstrumented stage entry has finished.
 import ctypes as C,re
 listing=Path(os.environ.get('ENGINE_TEST_SH2_LISTING',OUT/'sh2.lst')).read_text()
 def label(name):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)&0x3ffff
 size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
 def snapshot():
  assert c.dll.retro_serialize(buffer,size);raw=bytearray(buffer.raw);at=12
  while at+5<len(raw):
   kind,length=struct.unpack_from('<BI',raw,at);at+=5
   if kind==36:
    data=raw[at:at+length];ram=bytearray(length);ram[::2]=data[1::2];ram[1::2]=data[::2];return raw,at,ram
   at+=length
  raise AssertionError('SDRAM')
 long(c,obj,0);c.run(8)
 cleared,_,_=snapshot();cursor=12;transparent_pixels=0
 while cursor+5<len(cleared):
  kind,n=struct.unpack_from('<BI',cleared,cursor);cursor+=5
  if kind==37:
   data=cleared[cursor:cursor+n];framebuffer=bytearray(n);framebuffer[::2]=data[1::2];framebuffer[1::2]=data[::2]
   for plane in range(2):
    origin=plane*131072
    for y in range(224):
     row=origin+struct.unpack_from('>H',framebuffer,origin+y*2)[0]*2
     assert not any(framebuffer[row:row+320]),('Sprite/background restoration left32X pixels',plane,y)
     transparent_pixels+=320
   break
  cursor+=n
 long(c,obj,address('DisplaySprite'))
 raw,at,ram=snapshot();start=label('BGTexture');mask=label('StageMaskSpace');used=report['bank_bytes'];bounds=[(mask+22528,64),(start+64576,64)];canaries=[bytes(ram[a:a+n])for a,n in bounds]
 for a,n in((mask,22528),(start+used,64576-used)):ram[a:a+n]=bytes((i*73+91)&255 for i in range(n))
 for name in('SSZCachedCount','SSZCachedEnd','MirroredObjectSource'):struct.pack_into('>I',ram,label(name),0)
 struct.pack_into('>I',ram,label('MirroredObjectSource')+8,0)
 swapped=bytearray(len(ram));swapped[::2]=ram[1::2];swapped[1::2]=ram[::2];raw[at:at+len(ram)]=swapped;assert c.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),size)
 c.word(obj+16,c.word(0xf700)+160);c.word(obj+20,c.word(0xf704)+112)
 for frame in range(95):
  if frame>=23:long(c,obj+12,address('Map_IslandSpring'));c.word(obj+0x36,(frame-23)//3);c.byte(obj+0x22,(frame-23)%3)
  else:long(c,obj+12,mapping);c.byte(obj+0x22,frame)
  for flip in range(4):
   c.byte(obj+4,0x44|flip);c.byte(obj+0x2a,flip);c.run(8);selected=95+frame-4 if 4<=frame<=11 and flip&2 else frame;check(expected(selected,flip),('poisoned',frame,flip))
 _,_,ram=snapshot();assert bytes(ram[start:start+used])==bank[:used],'Immutable bank prefix was overwritten'
 for(a,n),before in zip(bounds,canaries):assert bytes(ram[a:a+n])==before,('Decoded cache boundary overwritten',hex(a))
 count=struct.unpack_from('>I',ram,label('SSZCachedCount'))[0];end=struct.unpack_from('>I',ram,label('SSZCachedEnd'))[0];capacity=struct.unpack_from('>I',ram,label('SSZCacheCapacity'))[0];assert count<=64 and end<=capacity==report['cache_bytes']
 sizes={start+report['pixel_base']+p[0]:p[1]*p[2]for p in report['primitives']}
 for i in range(count):
  source,dest=struct.unpack_from('>2I',ram,label('SSZCachedSources')+i*8);source&=0x3ffff;assert source in sizes,('Unknown cache source',i,hex(source))
  n=sizes[source];dest&=0x3ffff;assert(mask<=dest and dest+n<=mask+22528)or(start+used<=dest and dest+n<=start+64576),('Cache allocation escaped ownership',i,hex(dest),n)
 result=dict(region=region,rom_sha256=hashlib.sha256(ROM.read_bytes()).hexdigest(),cases=cases,pixels=checked,original_rgb555_pixels=source_pixels,original_gate_scale_flip_cases=32,clipped_cases=clip_cases,bank_bytes=report['bank_bytes'],colors=report['colors'],poisoned_cache=True,cache_entries=count,cache_used=end,cache_capacity=capacity,immutable_prefix_bytes=used,cache_boundary_canary_bytes=128,transparent_restoration_pixels=transparent_pixels)
 (OUT/f'test-island-32x-{region}.json').write_text(json.dumps(result,indent=2)+'\n');return result
if __name__=='__main__':
 try:r=scenario(sys.argv[1]if len(sys.argv)>1 else'auto');print('REPORT',json.dumps(r),flush=True);os._exit(0)
 except Exception:
  import traceback;traceback.print_exc();sys.stderr.flush();os._exit(1)
