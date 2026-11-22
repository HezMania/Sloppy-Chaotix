"""Independent original-ROM Island pixels, flags, layouts, solid profiles and pair dictionary."""
import json,re,struct
from pathlib import Path
from audit_island import ROOT,ROM,extract,entry
from merge_collision import NAMES,to_sonic1_angles
from build_32x_sonic import nemesis
from convert_ghz_chunks import kos_decode

def main():
 m=json.loads((ROOT/'levels/island-import.json').read_text());cm={int(k):v for k,v in m['source_chunk_remap'].items()};blocks=(ROOT/'map16/Island Shared Full.bin').read_bytes();chunks=(ROOT/'map128/Island Shared Full.bin').read_bytes();rows=(ROOT/'artunc/Island Shared Full Rows.bin').read_bytes();pairs=(ROOT/'artunc/Island Shared Row Pairs.bin').read_bytes();asm=(ROOT/'_inc/Island Archive.asm').read_text();art=nemesis((ROOT/'artnem/Island Shared Runtime Terrain.bin').read_bytes());runtime=json.loads((ROOT/'levels/island-runtime.json').read_text());tiles=runtime['source_tile_remap'];globalprofiles=[(ROOT/'collide'/n).read_bytes()for n in NAMES];original=to_sonic1_angles([bytes(16-v for v in ROM[0x22d000:0x22e000]),bytes(16-v for v in ROM[0x22c000:0x22d000]),ROM[0x22e000:0x22e100]])
 headers=re.findall(r'Island_RowChunk\d+:\n        dc.l (.*)',asm);assert len(headers)==m['chunks'];reconstructed=b''.join(pairs[int(p):int(p)+64]for h in headers for p in re.findall(r'Island_RowPairs\+(\d+)',h));assert reconstructed==rows
 pixels=contacts=0
 for phase in range(5):
  sourceart,g,c,b=extract(6,phase,max(0,phase-1));info=m['levels'][phase*2];layout=(ROOT/f'levels/island{phase+1}-md.bin').read_bytes();assert struct.unpack_from('>4H',layout)==(b[0][2],b[1][2],b[0][3],b[1][3])
  for side in(0,1):
   width,height=b[side][2:4];actual=[]
   for y in range(height):p=struct.unpack_from('>H',layout,8+y*4+side*2)[0]&4095;actual.extend(layout[p:p+width])
   assert actual==[cm[v]for v in c[side].ljust(width*height,b'\0')]
   for old in set(c[side]):
    native=cm[old]
    for j,sw in enumerate(g[2+side][old*64:(old+1)*64]):
     nw=struct.unpack_from('>H',chunks,native*128+j*2)[0];assert nw&0xfc00==((sw&0xc00)|((sw&0xc000)>>2)|((sw&0x3000)<<2))
     block=g[side][(sw&1023)*4:(sw&1023)*4+4]
     for y in range(2):
      for x in range(2):
       value=block[(1-y if sw&0x800 else y)*2+(1-x if sw&0x400 else x)]^((sw&0xc00)<<1);at=native*512+((j//8*2+y)*16+j%8*2+x)*2;got=struct.unpack_from('>H',rows,at)[0];assert got&0xf800==value&0xf800 and art[(got&2047)*32:(got&2047)*32+32]==sourceart[0][(value&2047)*32:(value&2047)*32+32];pixels+=1
     col=ROM[(__import__('audit_island').ptr(__import__('audit_island').L(entry('StageCollisionIndex',6,phase,0)))):][:2048]
     for plane,flag in((0,0xc000),(1,0x3000)):
      if not sw&flag:continue
      originalidx=col[(sw&1023)+plane*1024];idx=(ROOT/f'collide/Island {("Primary","Secondary")[plane]}.bin').read_bytes()[nw&1023]
      assert(not originalidx and not idx)or(original[0][originalidx*16:originalidx*16+16]==globalprofiles[0][idx*16:idx*16+16]and original[1][originalidx*16:originalidx*16+16]==globalprofiles[1][idx*16:idx*16+16]and original[2][originalidx]==globalprofiles[2][idx]);contacts+=1
  for time,name in enumerate(('Morning','Day','Evening','Night')):p=entry('StagePalettes',6,phase,time);assert(ROOT/f'palette/Isolated Island {phase+1} {name}.bin').read_bytes()==ROM[p:p+128]
 report=dict(status='PASS',sections=5,source_pixel_flag_words=pixels,source_solid_profile_checks=contacts,row_dictionary_words=len(rows)//2,source_camera_widths=[64,64,32,8,16],source_camera_heights=[8,8,16,32,16],added_profiles=[194,195,196]);(ROOT/'32x/generated/test-island-source.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
if __name__=='__main__':main()
