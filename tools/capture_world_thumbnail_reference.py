"""Original SH2 thumbnail pop images and independent texel-coordinate probes."""
import ctypes as C,hashlib,json,os,struct,sys
from pathlib import Path
import test_sound as e
R=Path(__file__).resolve().parents[1];O=R/'exports/World Entrance';rom=(R.parent/'chaotix-master/out/chaotix.32x').read_bytes();e.test_rom=lambda:rom;c=e.Core(R/'tools/32x/picodrive_libretro.dll');c.run(1);original=(O/'chaotix-original.state').read_bytes();size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
def lng(a,v):c.word(a,v>>16);c.word(a+2,v)
def init(state):
 assert c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),len(state));obj=0xad08
 for a in(0xe028,0xe02a,0xe02e):c.word(a,0)
 c.word(0xe02c,obj)
 for a in range(obj,obj+64):c.byte(a,0)
 c.word(obj+2,0xe02c);c.word(obj+4,0x8080);c.word(obj+6,0x7c);c.word(obj+0x22,0x6040);return obj
def image(obj,bank,frame,flip,inverse,style=0):
 lng(obj+0x10,0x100|bank);c.word(obj+0x20,(frame<<8)|flip|style);c.word(obj+0x3c,inverse);c.word(obj+0x3e,inverse);c.word(obj+8,c.word(0xdfe8)+160);c.word(obj+12,c.word(0xdfea)+112);c.run(6);assert c.dll.retro_serialize(buf,size);raw=buf.raw;p=12;ch={}
 while p+5<size:
  k,n=struct.unpack_from('<BI',raw,p);p+=5;ch[k]=raw[p:p+n];p+=n
 raw=ch[37];fb=bytearray(len(raw));fb[::2]=raw[1::2];fb[1::2]=raw[::2];base=(struct.unpack_from('<H',ch[32],0x4a)[0]&1)*131072;pixels={}
 for y in range(64,160):
  row=base+struct.unpack_from('>H',fb,base+y*2)[0]*2
  for x in range(96,224):
   v=fb[row+x]
   if v:pixels[x-160,y-112]=v
 assert pixels
 l=min(x for x,y in pixels);r=max(x for x,y in pixels)+1;t=min(y for x,y in pixels);b=max(y for x,y in pixels)+1
 return dict(x=l,y=t,width=r-l,height=b-t,pixels=bytes(pixels.get((x,y),0)for y in range(t,b)for x in range(l,r)).hex())
records=[]
if '--uv'in sys.argv:
 for axis in('x','y'):
  state=bytearray(original);p=12
  while p+5<len(state):
   k,n=struct.unpack_from('<BI',state,p);p+=5
   if k==36:
    ram=bytearray(n);ram[::2]=state[p+1:p+n:2];ram[1::2]=state[p:p+n:2];scratch=0x2e61c;table=struct.unpack_from('>I',ram,0x3614+93*4)[0]&0x3ffff;struct.pack_into('>I',ram,table,0x06000000|scratch);probe=bytearray(struct.pack('>4h',-36,36,-20*256,19*256))
    for y in range(40):probe.extend(struct.pack('>bbh',-36,36,(y-20)*256));probe.extend(bytes(x+1 if axis=='x'else y+1 for x in range(72)))
    probe.extend(bytes(4));assert len(probe)<=3402;ram[scratch:scratch+len(probe)]=probe;state[p:p+n:2]=ram[1::2];state[p+1:p+n:2]=ram[::2];break
   p+=n
  obj=init(state)
  for flip in(0,1 if axis=='x'else 2):
   for inverse in range(190,257,2):
    f=image(obj,93,0,flip,inverse);data=bytes.fromhex(f['pixels']);values=[data[i]-1 for i in range(f['width'])]if axis=='x'else[data[i*f['width']]-1 for i in range(f['height'])];assert min(values)>=0;records.append(dict(axis=axis,flip=flip,inverse=inverse,anchor=f['x']if axis=='x'else f['y'],values=values))
  print('UV',axis,flush=True)
 name='thumbnail-original-uv.json'
else:
 obj=init(original)
 for attraction,(bank,frame)in enumerate(((93,0),(92,0),(92,1),(93,1),(93,2))):
  for flip in range(4):
   for inverse in range(190,257,2):records.append(dict(attraction=attraction,bank=bank,frame=frame,flip=flip,inverse=inverse,**image(obj,bank,frame,flip,inverse,4 if bank==93 else 0)))
  print('Thumbnail',attraction,flush=True)
 name='thumbnail-original-scales-flips.json'
report=dict(reference_sha256=hashlib.sha256(rom).hexdigest(),source_snapshot_sha256=hashlib.sha256(original).hexdigest(),displayed_framebuffer_from_hardware_FS=True,records=records);(O/name).write_text(json.dumps(report,separators=(',',':'))+'\n');print(name,len(records),flush=True);os._exit(0)
