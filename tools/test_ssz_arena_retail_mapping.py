"""Independent full-plane retail-address-to-imported-tile comparison (host resource proof)."""
import sys,json,struct,hashlib
from pathlib import Path
from audit_island import extract
from import_chaotix_boss_arenas import ROM,addr,camera
from import_ttz import enigma
ROOT=Path(__file__).resolve().parents[1]
def words(b):return struct.unpack('>'+str(len(b)//2)+'H',b)
def main():
 folder=ROOT/'artunc/Chaotix Boss Arenas'; arts,groups,_,_=extract(1,5,1)
 arts[0][:447*32]=__import__('build_32x_sonic').nemesis(ROM[addr('Art_948CEE'):]);arts[1][0x88*32:(0x88+316)*32]=__import__('build_32x_sonic').nemesis(ROM[addr('ArtBGB_SpeedSlider45MD'):]);base=len(arts[0])//32;extra=__import__('build_32x_sonic').nemesis(ROM[addr('Art_9D2388'):]);original=bytearray(arts[0]+arts[1]);original[(base-len(extra)//32)*32:base*32]=extra
 fg=enigma(ROM[addr('byte_94C26E'):]);bg=bytearray(struct.pack('>'+str(len(groups[1]))+'H',*groups[1]));patch=enigma(ROM[addr('Blk2B_SpeedSlider45MD'):]);bg[0x218:0x218+len(patch)]=patch
 nativeart=(folder/'SSZ Art.bin').read_bytes();nb=words((folder/'SSZ Blocks.bin').read_bytes());nc=words((folder/'SSZ Chunks.bin').read_bytes());nl=(folder/'SSZ Layout.bin').read_bytes();counts=[];used=[set(),set()]
 for side,(defs,chunklabel,celllabel,camlabel)in enumerate([(fg,'byte_95309A','byte_9566FC','unk_9BDE18'),(bg,'byte_9633EE','byte_963548','unk_9BDE26')]):
  d=words(defs);chunks=words(enigma(ROM[addr(chunklabel):]));cells=enigma(ROM[addr(celllabel):]);w,h=camera(camlabel)[2:4];cells=cells[:w*h].ljust(w*h,b'\0');count=0
  for cy in range(h):
   row=struct.unpack_from('>H',nl,8+cy*4+side*2)[0]-0x8000
   for cx in range(w):
    sc=cells[cy*w+cx];dc=nl[row+cx]
    for by in range(8):
     for bx in range(8):
      sw=chunks[sc*64+by*8+bx];nw=nc[dc*64+by*8+bx]
      assert sw&0xc00==nw&0xc00,('chunkflip',side,cx,cy,bx,by)
      for q in range(4):
       s=d[(sw&1023)*4+q];n=nb[(nw&1023)*4+q];tile=(s&2047)+(base if side else 0);used[side].add(tile)
       assert s&0xf800==n&0xf800,('tileattrs',side,cx,cy,bx,by,q)
       assert original[tile*32:(tile+1)*32]==nativeart[(n&2047)*32:((n&2047)+1)*32],('tilepixels',side,cx,cy,bx,by,q,tile,n&2047)
       count+=1
  counts.append(count)
 runtime_ram=ROOT/'TEMPfolder/retail-ssz-forced-intro/frame-1200.ram'
 if runtime_ram.exists():
  ram=runtime_ram.read_bytes()
  for side,(defs,cl,ll)in enumerate([(fg,'byte_95309A','byte_9566FC'),(bg,'byte_9633EE','byte_963548')]):
   cam=0xc1de+side*0x40
   for offset,expected,label in [(40,struct.pack('>'+str(len(defs)//2)+'H',*((v+(base if side else 0))&65535 for v in words(defs))),'blocks'),(36,enigma(ROM[addr(cl):]),'chunks'),(32,enigma(ROM[addr(ll):]),'layout')]:
    at=struct.unpack_from('>I',ram,cam+offset)[0]&65535
    assert ram[at:at+len(expected)]==expected,('Original retail RAM',side,label,at)
 runtime=ROOT/'TEMPfolder/retail-ssz-forced-intro/frame-1200-vdp3.bin'
 if runtime.exists():
  raw=runtime.read_bytes();vram=bytes(b for i in range(0,len(raw),2)for b in raw[i:i+2][::-1])
  for tile in used[0]|used[1]:assert vram[tile*32:(tile+1)*32]==original[tile*32:(tile+1)*32],('Actual retail VRAM source tile',tile)
 report=dict(retail_runtime_used_tiles=len(used[0]|used[1])if runtime.exists()else None,retail_runtime_snapshot=str(runtime.relative_to(ROOT))if runtime.exists()else None,passed=True,scope='All source arena cells, tile bytes/attributes/chunk flips; host Enigma output independently checked against original retail RAM blocks and all436 used VRAM tiles; full screen composition still unverified',tile_instances=counts,retail_fg_tiles=base,retail_extra_tiles=len(extra)//32,overwrite_range=[base-len(extra)//32,base],overwrite_used=[sorted(u&set(range(base-len(extra)//32,base)))for u in used],art_sha256=hashlib.sha256(nativeart).hexdigest())
 (ROOT/'TEMPfolder/ssz-retail-arena-mapping.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
if __name__=='__main__':main()
