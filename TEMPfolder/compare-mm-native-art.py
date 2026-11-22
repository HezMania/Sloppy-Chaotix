import os,sys,struct,json,ctypes as C,hashlib
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
r=Path.cwd()
def chunks(raw):
 p=12;d={}
 while p+5<len(raw):
  k,n=struct.unpack_from('<BI',raw,p);p+=5
  if not n:break
  d[k]=raw[p:p+n];p+=n
 return d
source=chunks((r/'exports/Marina Madness/chaotix-original.state').read_bytes());c=t.core('auto',0,time=0,reset_transition_loader=True);c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();b=C.create_string_buffer(n);assert c.dll.retro_serialize(b,n);engine=chunks(b.raw);maps=json.loads((r/'levels/mm-runtime-tile-remaps.json').read_text());mutable=set(maps['mutable_source_ids']);diff=[];same=0
for src,dst in maps['variants']['MM1-MD'].items():
 src=int(src)
 if src in mutable:continue
 a=source[3][src*32:(src+1)*32];b=engine[3][dst*32:(dst+1)*32]
 if a==b:same+=1
 else:diff.append(dict(source=src,runtime=dst,source_nonzero=sum(bool(v)for v in a),engine_nonzero=sum(bool(v)for v in b),different_bytes=sum(x!=y for x,y in zip(a,b))))
cram=list(struct.unpack('<64H',engine[5]));pal=list(struct.unpack('<64H',source[5]));report=dict(rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),static_tiles_equal=same,static_tiles_different=len(diff),differences=diff,native_palette_differences=[dict(slot=i,engine=a,source=b)for i,(a,b)in enumerate(zip(cram,pal))if a!=b]);(r/'exports/Marina Madness/native-source-vram-engine40.json').write_text(json.dumps(report,indent=2)+'\n');print('static',same,'different',len(diff),'first',diff[:15]);print('palette',report['native_palette_differences']);sys.stdout.flush();os._exit(0)
