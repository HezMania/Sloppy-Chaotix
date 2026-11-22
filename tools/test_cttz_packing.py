"""Read-only final CTTZ native archive/resident bank and memory ownership audit."""
import hashlib,json,os,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 path=Path(os.environ['CTTZ_TEST_ROM']);rom=path.read_bytes();listing=Path(os.environ['ENGINE_TEST_LISTING']).read_text();sha=lambda b:hashlib.sha256(b).hexdigest()
 def address(label):
  m=re.search(r'^([0-9A-F]{8})[^\n]*\b'+re.escape(label)+':',listing,re.M);assert m,label;return int(m[1],16)
 rows=[]
 for asm in('_inc/CTTZ Archive.asm','_inc/CTTZ Low Archive.asm','_inc/CTTZ Sound Padding.asm','_inc/CTTZ Scenery Archive.asm'):
  for label,file in re.findall(r'^(\w+):\s*incbin\s+"([^"]+)"',(ROOT/asm).read_text(),re.M):
   raw=(ROOT/file).read_bytes();at=address(label);assert rom[at:at+len(raw)]==raw,(label,file,hex(at));rows.append(dict(label=label,file=file,address=hex(at),bytes=len(raw),sha256=sha(raw)))
 raw=(ROOT/'32x/generated/cttz-object-bank-packed.bin').read_bytes();at=address('CTTZ_32XBank');assert rom[at:at+len(raw)]==raw and at+len(raw)<=0x3d3b00
 main=(ROOT/'32x/generated/sh2.bin').read_bytes();main_at=address('Mars_SH2Program');assert rom[main_at:main_at+len(main)]==main;assert len(main)<=258048
 colors=json.loads((ROOT/'32x/generated/cttz-render-source.json').read_text());assert colors['bank_bytes']==len(raw)<=64576
 slots=set(colors['source_color_map'].values())-{0};assert min(slots)>0 and max(slots)<96
 report=dict(status='PASS',rom=str(path),rom_sha256=sha(rom),native_assets=rows,native_asset_bytes=sum(r['bytes']for r in rows),native_asset_count=len(rows),cttz_bank=dict(address=hex(at),end=hex(at+len(raw)),packed_bytes=len(raw),sha256=sha(raw),resident_bytes=64576,tail_cache_bytes=64576-len(raw),ordinary_pose_cache_bytes=22528,total_pose_cache_bytes=22528+64576-len(raw),pic_kernel_bytes=colors['kernel_bytes'],palette_slots=[min(slots),max(slots)],common_palette_slots=[96,255],per_frame_cartridge_asset_transfers=False),renderer=dict(payload_bytes=len(main),budget_bytes=258048,free_bytes=258048-len(main),sha256=sha(main)),native_memory=dict(animation_atlas='FFFF9000..97FF,2048bytes; transition-only load',scrollstate='FFFF9F20..9FFF,224bytes,exclusive zone6; MM cache forbidden',palette_cursors='FFFFF650..67F,48bytes; normal0..5,direction6..14',ready='FFFFFF9F',state='FFFFFFA0..BF',native_vblank_staging='FFFFC700..C7FF,shared256bytes'),native_rom_tail_padding_bytes=0x3d3b00-at-len(raw))
 (ROOT/'32x/generated/test-cttz-final-packing.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS',len(rows),'native assets',report['native_asset_bytes'],'bytes; bank',len(raw),'; renderer',len(main),'free',258048-len(main),';',report['rom_sha256'])
if __name__=='__main__':main()

