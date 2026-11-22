"""CTTZ original bitmap/RGB555 and continuous-scale tests on the staged engine."""
import hashlib,json,os,struct,sys
from pathlib import Path
import test_mm_32x as base
import test_sound as em
from build_32x_cttz import decode_cttz
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
ROM=Path(os.environ.get('CTTZ_TEST_ROM',ROOT/'sonic-engine.32x'));base.ROM=ROM
address=base.address;long=base.long;blank=base.blank

def core(region):
 em.test_rom=lambda:ROM.read_bytes();c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xffd6,2);c.word(0xfe10,0x600);c.word(0xfe02,1);c.run(480)
 assert c.byte(0xf600)==12 and c.byte(0xd005)==2
 return c

def scenario(region):
 c=core(region);c.byte(0xf744,1);long(c,0xd000,address('TTZ_Return'));c.run(4);c.word(0xd010,c.word(0xf700)-256);long(c,0xd000+74,0) # Disable HUD only in this isolated level-sprite pixel fixture.
 for a in range(0xd940,0xf500,74):blank(c,a)
 obj=0xd940;mapping=address('Map_CTTZObjects');long(c,obj,address('DisplaySprite'));long(c,obj+12,mapping);c.byte(obj+4,0x44);c.byte(obj+7,127);c.word(obj+8,0x188);c.word(obj+16,c.word(0xf700)+160);c.word(obj+20,c.word(0xf704)+112)
 report=json.loads((OUT/'cttz-render-source.json').read_text());bank=(OUT/'cttz-object-bank.bin').read_bytes();source=json.loads((ROOT/'artunc/CTTZ Chaotix/Source.json').read_text());checked=cases=0
 def palette(act=0,time=1):
  off=struct.unpack_from('>I',bank,report['palette_base']+(act*4+time)*4)[0];return struct.unpack_from('>96H',bank,off)
 def expected(frame,flip=0,act=0,time=1):
  out={};colors=palette(act,time)
  for dx,dy,p,flags in report['models'][frame][4]:
   offset,w,sh,h,scale=report['primitives'][p];data=decode_cttz(bank[report['pixel_base']+offset:],w*sh)
   if flip&1:dx=-dx-w
   if flip&2:dy=-dy-h
   flags^=flip
   for y in range(h):
    yy=(h-1-y if flags&2 else y)*scale//256
    if yy>=sh:continue
    for x in range(w):
     value=data[yy*w+(w-1-x if flags&1 else x)]
     if value and 0<=160+dx+x<320 and 0<=112+dy+y<224:out[160+dx+x,112+dy+y]=base.rgb(colors[value])
  return out
 def check(e,label):
  nonlocal checked,cases
  actual=base.pixels(c)
  for(x,y),color in e.items():
   assert actual[y][x]==color,(label,x,y,hex(actual[y][x]),hex(color))
  checked+=len(e);cases+=1
 # All immutable source shapes and physical palette rows independently match.
 source_pixels=0
 for key,f in report['frames'].items():
  b,n=map(int,key.split(':'))
  if b==1009:continue
  old=source['source']['banks'][str(b)][n];data=decode_cttz(bank[report['pixel_base']+f['offset']:],f['width']*f['height'])
  for t,pal in enumerate(source['palettes']):
   physical=palette(t//4,t%4)
   for before,after in zip(bytes.fromhex(old['pixels']),data):
    if not before:assert not after;continue
    rr,gg,bb=source['source']['palette'][before];color=0x8000|((bb*31+127)//255)<<10|((gg*31+127)//255)<<5|((rr*31+127)//255)
    if 96<=before&127<128:color=0x8000|pal[(before&127)-96]
    assert physical[after]==color,('original RGB555',key,t,before,after)
   source_pixels+=len(data)
 d8=report['public_models']['CTTZ_Frame_0D8_0']
 # Public objects and all72 spring poses retain all four original flips.
 for frame in range(report['ordinary_model_count']):
  if frame>=142:long(c,obj+12,address('Map_CTTZSpring'));kind=(frame-142)//3;pose=(frame-142)%3;c.word(obj+0x36,kind);c.byte(obj+0x22,pose)
  else:long(c,obj+12,mapping);c.byte(obj+0x22,frame)
  for flip in range(4):
   c.word(obj+0x3e,256);c.byte(obj+4,0x44|flip);c.byte(obj+0x2a,flip);c.run(8);check(expected(frame,flip),('model',frame,flip))
 long(c,obj+12,mapping)
 palette_frame=report['public_models']['CTTZ_Frame_0E8_0'];c.byte(obj+0x22,palette_frame);c.byte(obj+4,0x44);c.byte(obj+0x2a,0)
 for act in range(5):
  for time in range(4):
   c.word(0xfe10,0x600+act);c.word(0xffd6,time*2);c.run(8);check(expected(palette_frame,0,act,time),('palette',act,time))
 c.word(0xfe10,0x600);c.word(0xffd6,2);c.run(8)
 # Nine source doors use every original inverse-Y value, including tiny poses.
 gate=0;door_refs=json.loads((ROOT/'exports/Chaotix Techno Tower/doors-original-scales-flips.json').read_text())['frames'];door_colors=palette();door_cmap={int(k):v for k,v in report['source_color_map'].items()}
 for kind,count in (('08C',3),('090',6)):
  for pose in range(count):
   base_id=report['public_models'][f'CTTZ_Frame_{kind}_{pose}'];c.byte(obj+0x22,base_id)
   for phase,scale in enumerate((0x100,0x124,0x155,0x199,0x200,0x2aa,0x400,0x800)):
    frame=report['runtime']['private_gate_indices'][gate*8+phase]
    for flip in range(4):
     c.word(obj+0x3e,scale);c.byte(obj+4,0x44|flip);c.byte(obj+0x2a,flip);c.run(8);f=next(f for f in door_refs if f['shape']==gate and f['inverse']==scale and f['flip']==flip);e={(160+f['x']+i%f['width'],112+f['y']+i//f['width']):base.rgb(door_colors[door_cmap[v]])for i,v in enumerate(bytes.fromhex(f['pixels']))if v and 0<=160+f['x']+i%f['width']<320 and 0<=112+f['y']+i//f['width']<224};check(e,('original door',kind,pose,scale,flip))
   gate+=1
 c.byte(obj+0x22,d8)
 refs=json.loads((ROOT/'exports/Chaotix Techno Tower/d8-original-scales-flips.json').read_text())['frames'];colors=palette();cmap={int(k):v for k,v in report['source_color_map'].items()}
 for f in refs:
  c.word(obj+0x3e,f['inverse']);c.byte(obj+4,0x44|f['flip']);c.byte(obj+0x2a,f['flip']);c.run(8)
  e={(160+f['x']+i%f['width'],112+f['y']+i//f['width']):base.rgb(colors[cmap[v]])for i,v in enumerate(bytes.fromhex(f['pixels']))if v}
  check(e,('original D8',f['inverse'],f['flip']))
 # Source silhouettes remain exact at every viewport edge, including odd-height
 # D8 scales and every orientation; offscreen pixels are excluded, never moved.
 clip_cases=0
 for frame in (0,report['public_models']['CTTZ_Frame_0E8_0']):
  c.byte(obj+0x22,frame);c.word(obj+0x3e,256)
  for flip in range(4):
   c.byte(obj+4,0x44|flip);c.byte(obj+0x2a,flip)
   for px,py in ((0,112),(319,112),(160,0),(160,223),(0,0),(319,223)):
    c.word(obj+16,c.word(0xf700)+px);c.word(obj+20,c.word(0xf704)+py);c.run(8)
    # Reconstruct the full source before clipping; center expectation itself
    # must not discard pixels which become visible after translation.
    e=expected(frame,flip);shift={(x-160+px,y-112+py):v for(x,y),v in e.items()if 0<=x-160+px<320 and 0<=y-112+py<224}
    check(shift,('clipped bitmap',frame,flip,px,py));clip_cases+=1
 c.byte(obj+0x22,d8)
 for f in refs:
  if f['inverse']not in(258,288,384,496):continue
  c.word(obj+0x3e,f['inverse']);c.byte(obj+4,0x44|f['flip']);c.byte(obj+0x2a,f['flip'])
  for px,py in ((0,112),(319,112),(160,0),(160,223),(0,0),(319,223)):
   c.word(obj+16,c.word(0xf700)+px);c.word(obj+20,c.word(0xf704)+py);c.run(8)
   e={(px+f['x']+i%f['width'],py+f['y']+i//f['width']):base.rgb(colors[cmap[v]])for i,v in enumerate(bytes.fromhex(f['pixels']))if v and 0<=px+f['x']+i%f['width']<320 and 0<=py+f['y']+i//f['width']<224}
   check(e,('clipped original D8',f['inverse'],f['flip'],px,py));clip_cases+=1
 # A packed cartridge prefix deliberately leaves arbitrary resident cache-tail
 # bytes. Loading and decoding may never assume this workspace starts at zero.
 import ctypes as C,re
 listing=Path(os.environ.get('ENGINE_TEST_SH2_LISTING',OUT/'sh2.lst')).read_text()
 def label(name):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)&0x3ffff
 size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size);assert c.dll.retro_serialize(buffer,size);snapshot=bytearray(buffer.raw);at=12
 while at+5<len(snapshot):
  kind,length=struct.unpack_from('<BI',snapshot,at);at+=5
  if kind==36:
   raw=snapshot[at:at+length];ram=bytearray(length);ram[::2]=raw[1::2];ram[1::2]=raw[::2];start=label('BGTexture')+report['bank_bytes'];end=label('BGTexture')+64576
   ram[start:end]=bytes((i*73+91)&255 for i in range(end-start))
   for name in('SSZCachedCount','SSZCachedEnd','MirroredObjectSource'):struct.pack_into('>I',ram,label(name),0)
   struct.pack_into('>I',ram,label('MirroredObjectSource')+8,0)
   swapped=bytearray(length);swapped[::2]=ram[1::2];swapped[1::2]=ram[::2];snapshot[at:at+length]=swapped;break
  at+=length
 assert c.dll.retro_unserialize(C.create_string_buffer(bytes(snapshot)),size)
 c.word(obj+16,c.word(0xf700)+160);c.word(obj+20,c.word(0xf704)+112);c.byte(obj+4,0x44);c.byte(obj+0x2a,0)
 for frame in range(142):
  c.byte(obj+0x22,frame);c.word(obj+0x3e,256);c.run(8);check(expected(frame),('poisoned tail',frame))
 for inverse in(258,288,384,496):
  c.byte(obj+0x22,d8);c.word(obj+0x3e,inverse);c.run(8);f=next(f for f in refs if f['inverse']==inverse and not f['flip']);e={(160+f['x']+i%f['width'],112+f['y']+i//f['width']):base.rgb(colors[cmap[v]])for i,v in enumerate(bytes.fromhex(f['pixels']))if v};check(e,('poisoned D8',inverse))
 # Only documented per-record metadata may mutate inside the packed prefix.
 # Texture bytes, palette rows, PIC instructions, masks and pointer tables stay
 # byte-identical even after all scale changes and forced cache wrapping.
 assert c.dll.retro_serialize(buffer,size);raw=buffer.raw;at=12
 while at+5<len(raw):
  kind,length=struct.unpack_from('<BI',raw,at);at+=5
  if kind==36:
   swapped=raw[at:at+length];ram=bytearray(length);ram[::2]=swapped[1::2];ram[1::2]=swapped[::2];break
  at+=length
 prefix=bytes(ram[label('BGTexture'):label('BGTexture')+report['bank_bytes']]);mutable=set()
 info=struct.unpack_from('>I',bank,56)[0];_,dynamic_model,dynamic_primitive,_=struct.unpack_from('>4I',bank,info)
 mutable.update(range(dynamic_model+2,dynamic_model+10));mutable.update(range(dynamic_model+12,dynamic_model+16));mutable.update(range(dynamic_primitive,dynamic_primitive+12))
 for index in report['runtime']['private_gate_indices']:
  model=struct.unpack_from('>I',bank,report['model_table']+index*4)[0]
  mutable.update((model+4,model+5,model+10,model+11))
  for n in range(struct.unpack_from('>H',bank,model)[0]):
   part=model+12+n*8;mutable.update((part+2,part+3));primitive=struct.unpack_from('>H',bank,part+4)[0]&0x7fff;primitive=report['primitive_base']+primitive*16;mutable.update((primitive+14,primitive+15))
 for i,(before,after)in enumerate(zip(bank,prefix)):
  assert i in mutable or before==after,('Unexpected resident prefix mutation',hex(i),before,after)
 result=dict(region=region,rom_sha256=hashlib.sha256(ROM.read_bytes()).hexdigest(),cases=cases,pixels=checked,original_rgb555_pixels=source_pixels,all121_d8_scales_four_flips=True,original_door_scale_flip_cases=288,resident_bank_bytes=report['bank_bytes'],clipped_cases=clip_cases,poisoned_tail=True,original_palette_choices=20,immutable_prefix_bytes=report['bank_bytes']-len(mutable))
 (OUT/f'test-cttz-32x-{region}.json').write_text(json.dumps(result,indent=2)+'\n');return result
if __name__=='__main__':
 try:r=scenario(sys.argv[1]if len(sys.argv)>1 else'auto');print('REPORT',json.dumps(r),flush=True);os._exit(0)
 except Exception:
  import traceback;traceback.print_exc();sys.stderr.flush();os._exit(1)
