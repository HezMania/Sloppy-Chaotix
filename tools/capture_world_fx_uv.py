"""Execute original SH2 coordinate probes for every World machine scale.
Only an emulated copy of decoded source frame0 is replaced by a full rectangle
of coordinate colors. The reference ROM/disassembly are never changed.
"""
import ctypes as C,hashlib,json,os,struct
from pathlib import Path
import test_sound as e
R=Path(__file__).resolve().parents[1];O=R/'exports/World Entrance';rom=(R.parent/'chaotix-master/out/chaotix.32x').read_bytes();e.test_rom=lambda:rom;c=e.Core(R/'tools/32x/picodrive_libretro.dll');c.run(1);original=(O/'chaotix-original.state').read_bytes();source=json.loads((O/'sprites.json').read_text());size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
def lng(a,v):c.word(a,v>>16);c.word(a+2,v)
def snapshot():
 assert c.dll.retro_serialize(buf,size);data=buf.raw;p=12;out={}
 while p+5<len(data):
  k,n=struct.unpack_from('<BI',data,p);p+=5;out[k]=data[p:p+n];p+=n
 return out
xs=sorted({65535//(2*q)for q in range(4,129,4)}|{256}|{256-8*j for j in range(17)})
ys=sorted({65535//q for q in range(4,257,4)}|{256+16*j for j in range(17)})
records=[]
for frame in(3,4,5,6,7):
 f=source['banks']['88'][frame];w=f['width'];h=f['height'];x0=f['x'];y0=f['y']
 for axis,inverses in(('x',xs),('y',ys)):
  state=bytearray(original);p=12
  while p+5<len(state):
   k,n=struct.unpack_from('<BI',state,p);p+=5
   if k==36:
    ram=bytearray(n);ram[::2]=state[p+1:p+n:2];ram[1::2]=state[p:p+n:2];table=struct.unpack_from('>I',ram,0x3614+88*4)[0]&0x3ffff;scratch=struct.unpack_from('>I',ram,table)[0]&0x3ffff
    probe=bytearray(struct.pack('>4h',x0,x0+w,y0*256,(y0+h-1)*256))
    for y in range(h):probe.extend(struct.pack('>bbh',x0,x0+w,(y0+y)*256));probe.extend(bytes((x+1 if axis=='x'else y+1)for x in range(w)))
    probe.extend(bytes(4));assert len(probe)<=3402;ram[scratch:scratch+len(probe)]=probe;state[p:p+n:2]=ram[1::2];state[p+1:p+n:2]=ram[::2];break
   p+=n
  assert c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),len(state));obj=0xad08
  for a in(0xe028,0xe02a,0xe02e):c.word(a,0)
  c.word(0xe02c,obj)
  for a in range(obj,obj+64):c.byte(a,0)
  c.word(obj+2,0xe02c);c.word(obj+4,0x8080);c.word(obj+6,0x7c);lng(obj+0x10,0x158);c.word(obj+0x22,0x6040)
  for flip in(0,1 if axis=='x'else 2):
   for inverse in inverses:
    c.word(obj+0x20,flip);c.word(obj+0x3c,inverse if axis=='x'else 256);c.word(obj+0x3e,inverse if axis=='y'else 256);c.word(obj+8,c.word(0xdfe8)+160);c.word(obj+12,c.word(0xdfea)+112);c.run(6);ch=snapshot();raw=ch[37];fb=bytearray(len(raw));fb[::2]=raw[1::2];fb[1::2]=raw[::2];bank=struct.unpack_from('<H',ch[32],0x4a)[0]&1;base=bank*131072;pixels={}
    for y in range(224):
     row=struct.unpack_from('>H',fb,base+y*2)[0]*2
     for x in range(64,256):
      v=fb[base+row+x]
      if v:pixels[x-160,y-112]=v
    if pixels:
     left=min(x for x,y in pixels);right=max(x for x,y in pixels)+1;top=min(y for x,y in pixels);bottom=max(y for x,y in pixels)+1
     values=[pixels.get((x,top),0)-1 for x in range(left,right)]if axis=='x'else[pixels.get((left,y),0)-1 for y in range(top,bottom)];assert min(values)>=0
     anchor=left if axis=='x'else top
    else:values=[];anchor=0
    records.append(dict(frame=frame,axis=axis,flip=flip,inverse=inverse,anchor=anchor,values=values))
  print('World UV',frame,axis,len(inverses),flush=True)
report=dict(reference_sha256=hashlib.sha256(rom).hexdigest(),source_snapshot_sha256=hashlib.sha256(original).hexdigest(),probe='Original SH2 fullrectangle sourcecoordinate spans in emulated bank88/frame0 scratch; hardwareFS displayedbank',x_inverses=xs,y_inverses=ys,records=records)
(O/'source-fx-uv-axes.json').write_text(json.dumps(report,separators=(',',':'))+'\n');print('Captured',len(records),'axes',sum(len(r['values'])for r in records),flush=True);os._exit(0)
