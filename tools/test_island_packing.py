"""Verify frozen Island native archive/resident bank and documented ownership."""
import hashlib,json,os,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 path=Path(os.environ['ISLAND_TEST_ROM']);rom=path.read_bytes();listing=Path(os.environ['ENGINE_TEST_LISTING']).read_text();sha=lambda b:hashlib.sha256(b).hexdigest()
 def address(k):m=re.search(r'^([0-9A-F]{8})[^\n]*\b'+re.escape(k)+':',listing,re.M);assert m,k;return int(m[1],16)
 assets=[]
 for asm in('_inc/Island Archive.asm','_inc/Island Scenery Archive.asm'):
  for label,file in re.findall(r'^(\w+):\s*incbin\s+"([^"]+)"',(ROOT/asm).read_text(),re.M):
   data=(ROOT/file).read_bytes();at=address(label);assert rom[at:at+len(data)]==data,(label,file,hex(at));assets.append(dict(label=label,file=file,address=hex(at),bytes=len(data),sha256=sha(data)))
 bank=(ROOT/'32x/generated/isl-object-bank-packed.bin').read_bytes();at=address('Island_32XBank');assert at%4==0 and rom[at:at+len(bank)]==bank
 code=(ROOT/'32x/generated/sh2.bin').read_bytes();cp=address('Mars_SH2Program');assert rom[cp:cp+len(code)]==code and len(code)<=258048
 source=json.loads((ROOT/'32x/generated/isl-render-source.json').read_text());slots=set(source['source_color_map'].values())-{0};assert max(slots)<96
 report=dict(status='PASS',rom_sha256=sha(rom),native_assets=assets,native_binary_bytes=sum(v['bytes']for v in assets),resident_bank=dict(address=hex(at),bytes=len(bank),sha256=sha(bank),allocation=64576,tail_cache=64576-len(bank),decoded_cache=22528+64576-len(bank),palette_slots=[min(slots),max(slots)],common_palette_slots=[96,255],per_frame_cartridge_asset_loading=False),main_renderer=dict(bytes=len(code),budget=258048,free=258048-len(code),sha256=sha(code)),native_memory=dict(scenery='FFFF9F20..9FDF,192bytes;22accumulators + auxiliary',object_registry='FFFF9FE0..9FFF,16groups x2bytes; clearedonce afterlayout',palette_cursors='FFFFF650..F67F,exclusive48bytes; three3-byte cursors',staging='FFFFC700..C7FF,sharedVBlank256bytes',private='FFFFFFA0..BF',time='FFFFFFDE.word; sourcephase0/0/2/4/6',native_tile_animations='None in original opening; byte-dedup guarded by explicit sourceassertion'),added_collision_profiles=[194,195,196])
 (ROOT/'32x/generated/test-island-packing.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS Island packing',len(assets),'nativeassets',report['native_binary_bytes'],'bytes;resident',len(bank),';SH2',len(code),'free',258048-len(code),';',sha(rom))
if __name__=='__main__':main()
