"""Capture every exact original SH2 inverse-XY scale of the CTTZ D8 platform.

The reference ROM and disassembly are read-only. A null original callback holds
one original compound at a fixed camera-relative position; its own SH2 program
does all sampling and compositing. No engine renderer contributes expectations.
"""
import ctypes as C, hashlib, json, os, struct, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import test_sound as emulator

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'exports/Chaotix Techno Tower'
rom=(ROOT.parent/'chaotix-master/out/chaotix.32x').read_bytes()
emulator.test_rom=lambda:rom
c=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(1)
state=bytearray((OUT/'chaotix-original.state').read_bytes())
q=12
while q+5<len(state):
 kind,n=struct.unpack_from('<BI',state,q);q+=5
 if kind==36:
  ram=bytearray(n);ram[::2]=state[q+1:q+n:2];ram[1::2]=state[q:q+n:2]
  table=struct.unpack_from('>I',ram,0x3614+40*4)[0]&0x3ffff
  frame=struct.unpack_from('>I',ram,table+34*4)[0]&0x3ffff
  cursor=frame+8
  while True:
   xs,xe,y=struct.unpack_from('>bbh',ram,cursor);cursor+=4
   if xs==xe:break
   for k in range(xe-xs):ram[cursor+k]=(xs+k+16 if sys.argv[1]=='x'else y//256+16)+1
   cursor+=xe-xs
  state[q:q+n:2]=ram[1::2];state[q+1:q+n:2]=ram[::2];break
 q+=n
state=bytes(state)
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
for flip in (0,2):
 c.word(obj+0x20,0x2800|flip)
 for inverse in range(288,481,32):
  c.word(obj+8,c.word(0xdfe8)+160);c.word(obj+12,c.word(0xdfea)+112)
  c.word(obj+0x3c,inverse);c.word(obj+0x3e,inverse);c.run(8)
  ram=buffers();planes=[]
  for bank in(0,1):
   base=bank*131072;pixels={}
   for y in range(64,160):
    row=struct.unpack_from('>H',ram,base+y*2)[0]*2
    for x in range(96,224):
     value=ram[base+row+x]
     if value:pixels[x-160,y-112]=value
   planes.append(pixels)
  assert planes[0]==planes[1],('In-flight original frame',inverse)
  pixels=planes[0];assert pixels,('Original D8 is invisible',inverse)
  left=min(x for x,y in pixels);right=max(x for x,y in pixels)+1
  top=min(y for x,y in pixels);bottom=max(y for x,y in pixels)+1
  data=bytes(pixels.get((x,y),0)for y in range(top,bottom)for x in range(left,right))
  frames.append(dict(flip=flip,inverse=inverse,x=left,y=top,width=right-left,height=bottom-top,pixels=data.hex()))
  print('SOURCE_D8',inverse,[left,top,right,bottom],flush=True)
report=dict(reference_rom_sha256=hashlib.sha256(rom).hexdigest(),source_snapshot_sha256=hashlib.sha256(state).hexdigest(),source_compound='0x8A2286',source_bank=40,source_frame=34,frames=frames)
(OUT/('d8-uv-probe-'+sys.argv[1]+'.json')).write_text(json.dumps(report,separators=(',',':'))+'\n')
sys.stdout.flush();os._exit(0)
