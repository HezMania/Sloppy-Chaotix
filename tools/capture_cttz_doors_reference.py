"""Capture original CTTZ door compounds at all eight inverse-Y scales.

The reference ROM and disassembly are read-only. A null original callback holds
one original compound at a fixed camera-relative position; its own SH2 program
does all sampling and compositing. No engine renderer contributes expectations.
"""
import ctypes as C, hashlib, json, os, struct, sys
from pathlib import Path
import test_sound as emulator

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'exports/Chaotix Techno Tower'
rom=(ROOT.parent/'chaotix-master/out/chaotix.32x').read_bytes()
emulator.test_rom=lambda:rom
c=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(1)
state=(OUT/'chaotix-original.state').read_bytes()
assert c.dll.retro_unserialize(C.create_string_buffer(state),len(state))
size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)

def long(a,v):c.word(a,v>>16);c.word(a+2,v)
def buffers():
 assert c.dll.retro_serialize(buf,size)
 raw=buf.raw;p=12
 while p+5<size:
  kind,n=struct.unpack_from('<BI',raw,p);p+=5
  if kind==37:
   b=raw[p:p+n];out=bytearray(n);out[::2]=b[1::2];out[1::2]=b[::2];return out
  p+=n
 raise AssertionError('Missing original 32X framebuffer')

obj=0xad08
for a in(0xe028,0xe02a,0xe02e):c.word(a,0)
c.word(0xe02c,obj)
for a in range(obj,obj+64):c.byte(a,0)
c.word(obj+2,0xe02c);c.word(obj+4,0x8080);c.word(obj+6,0x7c)
long(obj+0x10,0x028a2286);c.word(obj+0x20,0x2800);c.word(obj+0x22,0x2010)
frames=[]
for shape,compound in enumerate((0x9d9294,0x9d929c,0x9d92a8,0x9d92b8,0x9d92c0,0x9d92cc,0x9d92dc,0x9d92e4,0x9d92f0)):
 long(obj+0x10,0x02000000|compound)
 parts=[];cursor=compound-0x700000
 while True:
  dy,dx,frame,flags=struct.unpack_from('>bbBB',rom,cursor);parts.append(dy);cursor+=4
  if flags&128:break
 ymin=min(parts)-16;ymax=max(parts)+16
 for flip in range(4):
  c.word(obj+0x20,0x2800|flip)
  for inverse in (256,292,341,409,512,682,1024,2048):
   c.word(obj+8,c.word(0xdfe8)+160);c.word(obj+12,c.word(0xdfea)+max(100,100+ymax if flip&2 else 100-ymin))
   c.word(obj+0x3c,256);c.word(obj+0x3e,inverse);c.run(8)
   ram=buffers();planes=[]
   for bank in(0,1):
    base=bank*131072;pixels={}
    for y in range(64,240):
     row=struct.unpack_from('>H',ram,base+y*2)[0]*2
     for x in range(96,224):
      value=ram[base+row+x]
      if value:pixels[x-160,y-max(100,100+ymax if flip&2 else 100-ymin)]=value
    planes.append(pixels)
   assert planes[0]==planes[1],('In-flight original frame',inverse,[len(v)for v in planes],list((k,planes[0].get(k),planes[1].get(k))for k in planes[0].keys()|planes[1].keys()if planes[0].get(k)!=planes[1].get(k))[:20])
   pixels=planes[0];assert pixels,('Original door is invisible',shape,inverse,flip)
   left=min(x for x,y in pixels);right=max(x for x,y in pixels)+1
   top=min(y for x,y in pixels);bottom=max(y for x,y in pixels)+1
   data=bytes(pixels.get((x,y),0)for y in range(top,bottom)for x in range(left,right))
   frames.append(dict(shape=shape,compound=compound,flip=flip,inverse=inverse,x=left,y=top,width=right-left,height=bottom-top,pixels=data.hex()))
   print('SOURCE_DOOR',shape,inverse,flip,flush=True)
report=dict(reference_rom_sha256=hashlib.sha256(rom).hexdigest(),source_snapshot_sha256=hashlib.sha256(state).hexdigest(),source_bank=40,source_frames=[3,4],source_compounds=sorted({f['compound']for f in frames}),frames=frames)
(OUT/'doors-original-scales-flips.json').write_text(json.dumps(report,separators=(',',':'))+'\n')
sys.stdout.flush();os._exit(0)
