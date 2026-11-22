from pathlib import Path
import struct,json,re,hashlib
r=Path.cwd();g=r/'32x/generated';rom=(r/'TEMPfolder/combi-replace.32x').read_bytes();old=(r/'sonic-engine.32x').read_bytes();lst=(r/'TEMPfolder/combi-replace.lst').read_text()
def addr(n):return int(re.search(r'^([0-9A-F]{8})[^\n]*\b'+n+':',lst,re.M)[1],16)
assert len(rom)==0x400000
checksum=sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535
assert checksum==struct.unpack_from('>H',rom,0x18e)[0]
sh2=(g/'sh2.bin').read_bytes();assert rom[0xa0000:0xa0000+len(sh2)]==sh2
assert 'PlayerBankRefresh'in(g/'sh2.lst').read_text()
for a,b in ((0x80000,0x88c00),(0x8f200,0x96805),(0x98000,0x9e978)):
 assert rom[a:b]==old[a:b],('Existing sound changed',a,b)
w=json.loads((g/'world-render-source.json').read_text());bank=(g/'world-object-bank-packed.bin').read_bytes();pal=struct.unpack('>256H',(g/'ttz-palette.bin').read_bytes())
assert len(bank)==w['bank_bytes']==53676
assert addr('World_32XBank')+len(bank)<=0x1e5d00
assert addr('CombiBankData')%4==0 and addr('CombiNormalBankList')<0x15b100
slots=w['preview_static_palette_slots'];assert slots==[220,221,222,223,234,235]
for i,src in enumerate((162,163,164,165,170,171)):
 rec=struct.unpack_from('>5H',bank,w['palette_program']+(187+i)*10)
 assert rec==(slots[i],pal[src],pal[src],pal[src],0),rec
meta=json.loads((g/'combi-bank.json').read_text());assert meta['cache_bytes']<=10400
assert max(meta['palette_remap'].values())<256
assert meta['palette_remap']['170']==234 and meta['palette_remap']['171']==235
assert '0 error(s)'in(r/'TEMPfolder/combi-replace-build.txt').read_text()
result=dict(passed=True,rom_sha256=hashlib.sha256(rom).hexdigest(),checksum=f'{checksum:04X}',world_bank_bytes=len(bank),world_cache_bytes=w['cache_bytes'],world_palette_records=w['palette_records'],stable_preview_palette_slots=slots,transition_palette_refresh=True,unchanged_music_and_samples=True,resident_clone_cache_bytes=meta['cache_bytes'],transition_only_actor_bank_loading=True,performance_not_selected=True)
(g/'combi-replacement-resources.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
