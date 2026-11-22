"""Original Chaotix SH2 command16 (sprite mode0B) immutable geometry/projection."""
from pathlib import Path
import struct,json,hashlib
R=Path(__file__).resolve().parents[1]
def tables():
 b=(R.parent/'chaotix-master/src/mars/sh2_program.bin').read_bytes()
 return dict(sectors=[struct.unpack_from('>3h',b,0x417C+i*6)for i in range(8)],quads=[struct.unpack_from('>Ihh',b,0x41AC+i*8)for i in range(20)],depths=[struct.unpack_from('>2h',b,0x4250+i*4)for i in range(20)],sine=list(struct.unpack_from('>256h',b,0x3BC8)))
def project(angle,x,y,scale,cull=True):
 t=tables();s=t['sine'];a=(-angle)&255;sn=s[a];cs=s[(a+64)&255];out=[]
 q=[(65536//(scale+z0),65536//(scale+z1))for z0,z1 in t['depths']]
 for ox,oy,da in t['sectors']:
  bx=-x*256+ox*cs+oy*sn;by=-y*256+oy*cs-ox*sn
  aa=(a+da)&255;cx=s[(aa+64)&255];cy=-s[aa]
  for (header,u0,u1),(z0,z1)in zip(t['quads'],q):
   v=[]
   for u,z in ((u0,z0),(u0,z1),(u1,z1),(u1,z0)):
    xx=160+((bx+u*cx)*z>>16);yy=112+((by+u*cy)*z>>16)
    v.append((xx,yy))
   if cull and (max(xx for xx,yy in v)<0 or min(xx for xx,yy in v)>319 or max(yy for xx,yy in v)<0 or min(yy for xx,yy in v)>223):continue
   out.append(dict(color=header>>16,vertices=v))
 return out
if __name__=='__main__':
 t=tables();out=R/'32x/generated/kai-field-tables.bin';out.write_bytes(b''.join(struct.pack('>3h',*v)for v in t['sectors'])+b''.join(struct.pack('>Ihh',*v)for v in t['quads'])+bytes(4)+b''.join(struct.pack('>2h',*v)for v in t['depths'])+struct.pack('>256h',*t['sine']))
 print(json.dumps(dict(bytes=out.stat().st_size,sha256=hashlib.sha256(out.read_bytes()).hexdigest(),visible_reference_quads=project(0,-152,200,256)),indent=2))
