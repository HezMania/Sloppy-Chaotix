"""Capture every exact original SH2 inverse-XY scale of the CTTZ D8 platform.

The reference ROM and disassembly are read-only. A null original callback holds
one original compound at a fixed camera-relative position; its own SH2 program
does all sampling and compositing. No engine renderer contributes expectations.
"""
import ctypes as C, hashlib, json, os, struct, sys
from pathlib import Path
import test_sound as emulator

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'exports/Isolated Island'
rom=(ROOT.parent/'chaotix-master/out/chaotix.32x').read_bytes()
emulator.test_rom=lambda:rom
c=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(1)
state=bytearray((OUT/'chaotix-original.state').read_bytes())
if '--uv' in sys.argv:
 at=12
 while at+5<len(state):
  kind,length=struct.unpack_from('<BI',state,at);at+=5
  if kind==36:
   ram=bytearray(length);ram[::2]=state[at+1:at+length:2];ram[1::2]=state[at:at+length:2];table=struct.unpack_from('>I',ram,0x3614+46*4)[0]&0x3ffff;frame=struct.unpack_from('>I',ram,table+17*4)[0]&0x3ffff;cursor=frame+8
   while True:
    xs,xe,y=struct.unpack_from('>bbh',ram,cursor);cursor+=4
    if xs==xe:break
    for x in range(xe-xs):ram[cursor+x]=y//256+33
    cursor+=xe-xs
   state[at:at+length:2]=ram[1::2];state[at+1:at+length:2]=ram[::2];break
  at+=length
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

obj=0xda08
for a in(0xe028,0xe02a,0xe02e):c.word(a,0)
c.word(0xe02c,obj)
for a in range(obj,obj+64):c.byte(a,0)
c.word(obj+2,0xe02c);c.word(obj+4,0x8080);c.word(obj+6,0x7c)
long(obj+0x10,0x0289ac0e);c.word(obj+0x20,0x2e00);c.word(obj+0x22,0x2010)
frames=[]
for flip in range(4):
 c.word(obj+0x20,0x2e00|flip)
 for inverse in (256,292,341,409,512,682,1024,2048):
  c.word(obj+8,c.word(0xdfe8)+160);c.word(obj+12,c.word(0xdfea)+(164 if flip&2 else 100))
  c.word(obj+0x3c,256);c.word(obj+0x3e,inverse);c.run(8)
  ram=buffers();planes=[]
  for bank in(0,1):
   base=bank*131072;pixels={}
   for y in range(84,240):
    row=struct.unpack_from('>H',ram,base+y*2)[0]*2
    for x in range(96,224):
     value=ram[base+row+x]
     if value:pixels[x-160,y-(164 if flip&2 else 100)]=value
   planes.append(pixels)
  assert planes[0]==planes[1],('In-flight original frame',inverse)
  pixels=planes[0];assert pixels,('Original gate is invisible',inverse,hex(c.word(obj+6)),hex(c.word(obj+0x10)),hex(c.word(obj+0x12)),hex(c.word(obj+4)),hex(c.word(obj+0x20)),hex(c.word(0xe02c)),hex(c.word(obj+8)),hex(c.word(obj+12)),hex(c.word(0xdfe8)),hex(c.word(0xdfea)))
  left=min(x for x,y in pixels);right=max(x for x,y in pixels)+1
  top=min(y for x,y in pixels);bottom=max(y for x,y in pixels)+1
  data=bytes(pixels.get((x,y),0)for y in range(top,bottom)for x in range(left,right))
  frames.append(dict(flip=flip,inverse=inverse,x=left,y=top,width=right-left,height=bottom-top,pixels=data.hex()))
  print('SOURCE_D8',inverse,[left,top,right,bottom],flush=True)
report=dict(reference_rom_sha256=hashlib.sha256(rom).hexdigest(),source_snapshot_sha256=hashlib.sha256(state).hexdigest(),source_compound='0x89AC0E',source_bank=46,source_frame=17,frames=frames)
(OUT/('gate-original-y-probes.json'if '--uv'in sys.argv else'gate-original-scales-flips.json')).write_text(json.dumps(report,separators=(',',':'))+'\n')
sys.stdout.flush();os._exit(0)
