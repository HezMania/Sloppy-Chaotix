"""Independent original World Entrance native pixels/collision and decoration closure."""
import hashlib,json,struct
from pathlib import Path
from audit_island import ROOT,ROM,extract,entry,L,ptr
from build_mm_stage_config import compile_rows
from build_32x_sonic import nemesis

def main():
 meta=json.loads((ROOT/'levels/world-import.json').read_text());runtime=json.loads((ROOT/'levels/world-runtime.json').read_text());art=bytes(nemesis((ROOT/'artnem/World Shared Runtime Terrain.bin').read_bytes()));actual=(ROOT/'artunc/World Shared Full Rows.bin').read_bytes();original=extract(7,0,0);arts,groups,cells,bounds=original;sourcewords=0;decopixels=0
 for side in range(2):
  defs=struct.pack('>'+str(len(groups[side]))+'H',*((v&0xf800)|((v&2047)+(len(arts[0])//32 if side else 0))for v in groups[side]));sourcechunks=struct.pack('>'+str(len(groups[side+2]))+'H',*groups[side+2]).ljust(128*256,b'\0');expected=compile_rows(defs,sourcechunks[:-128]+struct.pack('>64H',*([1]*64)));sourceart=bytes(arts[0]+arts[1])
  for old,new in meta['source_chunk_remaps'][side].items():
   old=int(old)
   for at in range(0,512,2):
    e=struct.unpack_from('>H',expected,old*512+at)[0];a=struct.unpack_from('>H',actual,new*512+at)[0];assert e&0xf800==a&0xf800,(side,old,at,hex(e),hex(a));assert sourceart[(e&2047)*32:(e&2047)*32+32]==art[(a&2047)*32:(a&2047)*32+32],(side,old,at);sourcewords+=1
 src=json.loads((ROOT/'artunc/World Scenery/native-decoration-source.json').read_text());dst=json.loads((ROOT/'artunc/World Scenery/native-decoration-runtime.json').read_text());pixels=(ROOT/'artunc/World Scenery/Native Decoration Pixels.bin').read_bytes()
 for m,n in zip(src['maps'],dst['maps']):
  assert m['source']==n['source']
  for p,q in zip(m['pieces'],n['pieces']):
   assert p['y']==q[0]and p['x']==q[2]and p['tile']&0xf800==q[1]&0xf800
   offset=(p['source_tile']-1239)*32;target=(q[1]&2047)*32;assert pixels[offset:offset+p['tiles']*32]==art[target:target+p['tiles']*32];decopixels+=p['tiles']*64
 report=dict(source_rom_sha256=hashlib.sha256(ROM).hexdigest(),source_tile_words=sourcewords,native_decoration_piece_count=sum(len(m['pieces'])for m in src['maps']),native_decoration_pixels=decopixels,runtime_tiles=len(art)//32,static_vram_end=hex(len(art)),font_vram_start='0xb000',all_exact=True)
 out=ROOT/'32x/generated/test-world-source.json';out.write_text(json.dumps(report,indent=2)+'\n');print(report)
if __name__=='__main__':main()
