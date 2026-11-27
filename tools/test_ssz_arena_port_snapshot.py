"""Compare captured port VRAM planes against arena mappings proven against retail."""
import json,struct,hashlib,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def main(folder):
 p=Path(folder);v=(p/'vdp3.bin').read_bytes();v=bytes(b for i in range(0,len(v),2)for b in v[i:i+2][::-1]);a=R/'artunc/Chaotix Boss Arenas';art=(a/'SSZ Art.bin').read_bytes();assert v[:len(art)]==art, 'Resident VRAM art differs'
 lay=(a/'SSZ Layout.bin').read_bytes();blocks=struct.unpack('>'+str((a/'SSZ Blocks.bin').stat().st_size//2)+'H',(a/'SSZ Blocks.bin').read_bytes());chunks=struct.unpack('>'+str((a/'SSZ Chunks.bin').stat().st_size//2)+'H',(a/'SSZ Chunks.bin').read_bytes());meta=json.loads((p/'report.json').read_text());counts=[]
 def expected(side,tx,ty):
  row=struct.unpack_from('>H',lay,8+(ty//16)*4+side*2)[0]-0x8000;ci=lay[row+tx//16];cw=chunks[ci*64+(ty%16//2)*8+tx%16//2];xx=tx%2^int(bool(cw&0x400));yy=ty%2^int(bool(cw&0x800));return blocks[(cw&1023)*4+yy*2+xx]^((cw&0xc00)<<1)
 for side in range(2):
  count=0;x,y=meta['camera']if not side else(0,0)
  for ty in range(y//8,y//8+28):
   for tx in range(x//8,x//8+40):
    e=expected(side,tx,ty);q=struct.unpack_from('>H',v,(0xc000 if not side else 0xe000)+((ty%32)*64+tx%64)*2)[0];assert e==q,('Plane mapping',side,tx,ty,e,q);count+=1
  counts.append(count)
 result=dict(passed=True,rom_sha256=meta['sha256'],resident_tiles=len(art)//32,visible_plane_tilewords=counts,all_tile_palette_priority_flip_bits_exact=True,retail_provenance_report='TEMPfolder/ssz-retail-arena-mapping.json',image=str(p/'frame.png'),scope='Arena planes and resident tile payload; different camera/HUD/boss phase precludes complete composite pixel parity; no timing claim')
 (p/'plane-proof.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
if __name__=='__main__':main(sys.argv[1])
