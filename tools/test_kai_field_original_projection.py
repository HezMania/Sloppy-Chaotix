"""Compare original SH2-projected quads with the source-derived contract."""
import ctypes as C,os,struct,json,hashlib
from pathlib import Path
import test_sound as em
from kai_field_geometry import project
R=Path(__file__).resolve().parents[1]
rom=bytearray((R.parent/'chaotix-modified/out/chaotix-comparison-menu-fixed.32x').read_bytes())
for a in (0x893010,0x892B3E,0x8AB222):rom[a-0x880000:a-0x880000+2]=bytes.fromhex('4e75')
em.test_rom=lambda:bytes(rom)
c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto')
s=bytearray((R/'TEMPfolder/reference-kai-entry.state').read_bytes());p=12;ramoff=None
while p+5<len(s):
 k,n=struct.unpack_from('<BI',s,p);p+=5
 if k==36:ramoff=p;break
 p+=n
assert ramoff
code=(R/'TEMPfolder/kai-field-ref-log.bin').read_bytes()
for i,v in enumerate(code):s[ramoff+((0x45E8+i)^1)]=v
assert not any(s[ramoff+0x3E000:ramoff+0x3F000]),'Reference capture area unexpectedly used'
c.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t];c.dll.retro_unserialize.restype=C.c_bool
assert c.dll.retro_unserialize(C.create_string_buffer(bytes(s)),len(s))
field=c.word(0xE02C)
while field and c.word(field+6)!=0x80:field=c.word(field)
assert field
cases=[]
for angle,x,y,scale in ((0,-152,200,256),(32,-152,200,256),(64,-152,200,256),(128,-152,200,256),(192,-152,200,256),(7,0,0,256),(253,160,-20,300),(80,-100,150,512)):
 c.byte(field+0x13,angle);c.word(field+0x3A,x&65535);c.word(field+0x3C,y&65535);c.word(field+0x3E,scale)
 c.run(6)
 c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();b=C.create_string_buffer(n);assert c.dll.retro_serialize(b,n)
 raw=b.raw[ramoff:ramoff+262144];ram=bytearray(len(raw));ram[::2]=raw[1::2];ram[1::2]=raw[::2]
 actual=[]
 for i in range(160):
  h,*v=struct.unpack_from('>I8h',ram,0x3E000+i*20)
  actual.append(dict(color=h>>16,vertices=list(zip(v[::2],v[1::2]))))
 want=project(angle,x,y,scale,cull=False)
 errors=[dict(index=i,original=a,derived=w)for i,(a,w)in enumerate(zip(actual,want))if a!=w]
 cases.append(dict(angle=angle,anchor=[x,y],scale=scale,quads=160,matching_quads=160-len(errors),first_differences=errors[:2]))
report=dict(reference_rom_sha256=hashlib.sha256(rom).hexdigest(),original_shader='SH2 command16 at4050..417A',cases=cases,matching_quads=sum(v['matching_quads']for v in cases),total_quads=len(cases)*160,capture_changes_only='Reference RAM raster callback logs original vertices; no reference files changed')
(R/'32x/generated/kai-field-original-projection.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2),flush=True)
assert report['matching_quads']==report['total_quads'],'Original projection differs from derived integer contract'
os._exit(0)
