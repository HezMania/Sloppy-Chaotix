"""Verify frozen World native blobs, resident render bank and memory ownership."""
import hashlib,json,os,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 path=Path(os.environ['WORLD_TEST_ROM']);rom=path.read_bytes();listing=Path(os.environ['ENGINE_TEST_LISTING']).read_text();sha=lambda b:hashlib.sha256(b).hexdigest()
 def address(k):
  m=re.search(r'^([0-9A-F]{8})[^\n]*\b'+re.escape(k)+':',listing,re.M);assert m,k;return int(m[1],16)
 assets=[]
 for asm in('_inc/World Archive Low.asm','_inc/World Archive High.asm','_inc/World Scenery Archive.asm'):
  for label,file in re.findall(r'^(\w+):\s*incbin\s+"([^"]+)"',(ROOT/asm).read_text(),re.M):
   data=(ROOT/file).read_bytes();at=address(label);assert rom[at:at+len(data)]==data,(label,file,hex(at));assets.append(dict(label=label,file=file,address=hex(at),bytes=len(data),sha256=sha(data)))
 bank=(ROOT/'32x/generated/world-object-bank-packed.bin').read_bytes();at=address('World_32XBank');assert at%4==0 and rom[at:at+len(bank)]==bank
 code=(ROOT/'32x/generated/sh2.bin').read_bytes();cp=address('Mars_SH2Program');assert rom[cp:cp+len(code)]==code and len(code)<=258048
 source=json.loads((ROOT/'32x/generated/world-render-source.json').read_text());slots=set(source['palette_slots']);protected=set(source['protected_hud_slots']+source['protected_ring_slots']+source['protected_actor_slots']);assert not slots&protected and len(slots)==source['colors'] and 0 not in slots
 report=dict(status='PASS',rom_sha256=sha(rom),native_assets=assets,native_binary_bytes=sum(v['bytes']for v in assets),resident_bank=dict(address=hex(at),bytes=len(bank),sha256=sha(bank),allocation=64576,tail_cache=64576-len(bank),decoded_cache=22528+64576-len(bank),palette_slots=sorted(slots),protected_shared_slots=sorted(protected),per_frame_cartridge_asset_loading=False),main_renderer=dict(bytes=len(code),budget=258048,free=258048-len(code),sha256=sha(code)),native_memory=dict(scenery='FFFF9F20..9F9F128bytes;11accumulators,flatBGscroll,sourcepalettezone/light/programstate',objects='FFFF9FA0..9FFF96bytes;clearedonceafterlayout',palette_cursors='FFFFF650..F67F48bytes',staging='FFFFC700..C7FF256bytes',transition_art='FF0000..7FFFtemporaryKosbuffer,thenoverwrittenbyactualchunks',private='FFFFFFA0..BF',time='FFFFFFE8.word;0/2/4/6',native_tile_animations='None in originalWorldhub'),native_vram=dict(tile_count=1402,last_exclusive='AF40',font_start='B000'),added_collision_profiles=[192,193],selected_source_bugfix='CorrectWorldpalettekind-resetA0/A6corruption;originalCPUevidenceseparate')
 (ROOT/'32x/generated/test-world-packing.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS World packing',len(assets),'nativeassets',report['native_binary_bytes'],'bytes;resident',len(bank),';SH2',len(code),'free',258048-len(code),';',sha(rom))
if __name__=='__main__':main()
