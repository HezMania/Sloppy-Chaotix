"""World original resident source shapes, palette words and framebuffer restoration."""
import ctypes as C,hashlib,json,os,re,struct,sys
from pathlib import Path
import test_mm_32x as base
import test_sound as em
from build_32x_cttz import decode_cttz
from build_world_thumbnails import decode_thumbnail
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated';ROM=Path(os.environ.get('WORLD_TEST_ROM',ROOT/'sonic-engine.32x'));base.ROM=ROM
address=base.address;long=base.long;blank=base.blank

def core(region):
 em.test_rom=lambda:ROM.read_bytes();c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xfe10,0x800);c.word(0xfe02,1);c.run(480);assert c.byte(0xf600)==12 and c.byte(0xd005)==2;return c

def scenario(region):
 c=core(region);c.byte(0xf744,1)
 for a in range(0xd000,0xf500,74):blank(c,a)
 c.run(8)
 for a in range(0xd940,0xf500,74):blank(c,a)
 obj=0xd940;mapping=address('Map_WorldObjects');long(c,obj,address('DisplaySprite'));long(c,obj+12,mapping);c.byte(obj+4,0x44);c.byte(obj+7,127);c.word(obj+8,0x180)
 report=json.loads((OUT/'world-render-source.json').read_text());bank=(OUT/'world-object-bank.bin').read_bytes();contract=json.loads((ROOT/'artunc/World Entrance Chaotix/Source.json').read_text());checked=cases=0
 listing=Path(os.environ.get('ENGINE_TEST_SH2_LISTING',OUT/'sh2.lst')).read_text()
 def label(name):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)&0x3ffff
 size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 def snapshot():
  assert c.dll.retro_serialize(buf,size);raw=bytearray(buf.raw);p=12;chunks={}
  while p+5<size:
   k,n=struct.unpack_from('<BI',raw,p);p+=5;chunks[k]=(p,raw[p:p+n]);p+=n
  at,d=chunks[36];ram=bytearray(len(d));ram[::2]=d[1::2];ram[1::2]=d[::2];d=chunks[37][1];fb=bytearray(len(d));fb[::2]=d[1::2];fb[1::2]=d[::2];display=struct.unpack_from('<H',chunks[32][1],0x4a)[0]&1;base=display*131072
  image=[bytes(fb[base+struct.unpack_from('>H',fb,base+y*2)[0]*2:base+struct.unpack_from('>H',fb,base+y*2)[0]*2+320])for y in range(224)]
  return raw,at,ram,image,struct.unpack('<256H',chunks[38][1])
 def decode(off,w,h):
  return decode_thumbnail(bank,report,off)if bank[off&0x1fffffff]==4 else decode_cttz(bank[off:],w*h)
 def expected(frame,flip,px,py):
  result={}
  for dx,dy,p,flags in report['models'][frame][4]:
   off,w,sh,h,scale=report['primitives'][p];data=decode(report['pixel_base']+off,w,sh)
   if flip&1:dx=-dx-w
   if flip&2:dy=-dy-h
   flags^=flip
   for y in range(h):
    sy=(h-1-y if flags&2 else y)*scale//256
    for x in range(w):
     v=data[sy*w+(w-1-x if flags&1 else x)]
     if v and 0<=px+dx+x<320 and 0<=py+dy+y<224:result[px+dx+x,py+dy+y]=v
  return result
 def show(frame,flip=0,px=160,py=112,tag='ordinary'):
  nonlocal checked,cases
  c.word(obj+0x3e,0);c.byte(obj+0x22,frame);c.byte(obj+4,0x44|flip);c.byte(obj+0x2a,flip);c.word(obj+16,c.word(0xf700)+px);c.word(obj+20,c.word(0xf704)+py);c.run(8);_,_,ram,image,palette=snapshot();e=expected(frame,flip,px,py)
  assert struct.unpack_from('>I',ram,label('ObjectArtBank'))[0]==8
  for(x,y),v in e.items():assert image[y][x]==v,(tag,frame,flip,x,y,image[y][x],v)
  checked+=len(e);cases+=1
 for frame in range(report['model_count']):
  for flip in range(4):show(frame,flip)
 # Compare integrated native selector/codec/blitter directly to originalSH2
 # images, including the source's distinct V texel phase and odd-width padding.
 references=json.loads((ROOT/'exports/World Entrance/thumbnail-original-scales-flips.json').read_text())['records'];cmap={int(k):v for k,v in report['source_color_map'].items()};thumbnail_pixels=0
 for f in references:
  c.byte(obj+0x22,report['thumbnail_public_frame_ids'][f['attraction']]);c.word(obj+0x3e,f['inverse']);c.byte(obj+4,0x44|f['flip']);c.byte(obj+0x2a,f['flip']);c.word(obj+16,c.word(0xf700)+160);c.word(obj+20,c.word(0xf704)+112);c.run(8);_,_,_,image,_=snapshot()
  e={(160+f['x']+i%f['width'],112+f['y']+i//f['width']):cmap[v]for i,v in enumerate(bytes.fromhex(f['pixels']))if v}
  for(x,y),v in e.items():assert image[y][x]==v,('Originalintegratedthumbnail',f['attraction'],f['inverse'],f['flip'],x,y,image[y][x],v)
  thumbnail_pixels+=len(e);checked+=len(e);cases+=1
 clips=0
 for frame in(0,8,27,28,29,30,31,32,33,34,65,66,71):
  for flip in range(4):
   for px,py in((0,112),(319,112),(160,0),(160,223),(0,0),(319,223)):show(frame,flip,px,py,'clip');clips+=1
 # Every decoded source byte is checked independently of runtime source indices.
 source_pixels=0;cmap={int(k):v for k,v in report['source_color_map'].items()}
 for key,f in report['frames'].items():
  b,n=map(int,key.split(':'));source=contract['source']['banks'][str(b)][n];data=decode(report['pixel_base']+f['offset'],f['width'],f['height']);expected_raw=bytes((v if b in contract.get('external_banks',[]) else cmap[v])if v else 0 for v in bytes.fromhex(source['pixels']));assert data==expected_raw,('Sourcepixels',key);source_pixels+=len(data)
 long(c,obj,0);c.run(8);raw,at,ram,image,palette=snapshot();assert not any(any(row)for row in image),'HiddenWorldobjectleft32Xpixels'
 # Poison cache ownership after entry, never during the cache-coherency test.
 used=report['bank_bytes'];start=label('BGTexture');mask=label('StageMaskSpace');bounds=[(mask+22528,64),(start+64576,64)];guards=[bytes(ram[a:a+n])for a,n in bounds]
 for a,n in((mask,22528),(start+used,64576-used)):ram[a:a+n]=bytes((73*i+91)&255 for i in range(n))
 for name in('SSZCachedCount','SSZCachedEnd','MirroredObjectSource'):struct.pack_into('>I',ram,label(name),0)
 struct.pack_into('>I',ram,label('MirroredObjectSource')+8,0);sw=bytearray(len(ram));sw[::2]=ram[1::2];sw[1::2]=ram[::2];raw[at:at+len(ram)]=sw;assert c.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),size);long(c,obj,address('DisplaySprite'))
 for frame in range(report['model_count']):show(frame,0,tag='poisoned')
 _,_,ram,_,_=snapshot();state=report['palette_state_offset'];actual_prefix=bytearray(ram[start:start+used]);expected_prefix=bytearray(bank[:used])
 for off,n in report.get('mutable_ranges',[[state,4]]):actual_prefix[off:off+n]=expected_prefix[off:off+n]
 assert actual_prefix==expected_prefix,'ImmutableWorldprefixchanged'
 for(a,n),g in zip(bounds,guards):assert bytes(ram[a:a+n])==g,('Cachecanary',a)
 count=struct.unpack_from('>I',ram,label('SSZCachedCount'))[0];end=struct.unpack_from('>I',ram,label('SSZCachedEnd'))[0];assert count<=64 and end<=report['cache_bytes']
 result=dict(passed=True,region=region,rom_sha256=hashlib.sha256(ROM.read_bytes()).hexdigest(),bank_sha256=hashlib.sha256(bank).hexdigest(),cases=cases,pixels=checked,source_decoded_pixels=source_pixels,original_thumbnail_cases=len(references),original_thumbnail_pixels=thumbnail_pixels,clipped_cases=clips,models=report['model_count'],palette_colors=report['colors'],cache_capacity=report['cache_bytes'],cache_entries=count,cache_used=end,poisoned_cache=True,immutable_prefix_except_palette_key=True,canary_bytes=128,displayed_framebuffer_from_hardware_FS=True);(OUT/f'test-world-32x-{region}.json').write_text(json.dumps(result,indent=2)+'\n');print('REPORT',json.dumps(result),flush=True);os._exit(0)
if __name__=='__main__':scenario(sys.argv[1]if len(sys.argv)>1 else'auto')
