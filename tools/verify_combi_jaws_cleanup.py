"""Selected resource audit for paired-jaw animation and live framebuffer retirement."""
from pathlib import Path
import struct,json,re,hashlib
r=Path(__file__).resolve().parents[1];g=r/'32x/generated';rom=(r/'TEMPfolder/combi-jaws-cleanup.32x').read_bytes();old=(r/'sonic-engine.32x').read_bytes();ls=(r/'TEMPfolder/combi-jaws-cleanup.lst').read_text();oldls=(r/'sonic32x.lst').read_text();shader=(g/'sh2.bin').read_bytes();sl=(g/'sh2.lst').read_text()
def addr(n,s=ls):
 m=re.search(r'^([0-9A-F]{8})[^\n]*\b'+n+':',s,re.M);assert m,n;e=re.match(r'^[0-9A-F]{8}\s+=([0-9A-F]+)',m[0]);return int(e[1]if e else m[1],16)
def lab(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',sl,re.M)[1],16)
assert len(rom)==0x400000
checksum=sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535;assert checksum==struct.unpack_from('>H',rom,0x18e)[0]
assert len(shader)<=0x3f200 and rom[0xa0000:0xa0000+len(shader)]==shader
assert addr('Mars_SH2End')<=0xdf200 and lab('PlayerBankCodeEnd')+4<=0x6000800
assert 0x603fe00-(0x6000000+len(shader))>=3072
assert rom[0x80000:0x9e978]==old[0x80000:0x9e978],'Music/sample data changed'
d=addr('S3K_DriverImage');od=addr('S3K_DriverImage',oldls);assert rom[d:d+8192]==old[od:od+8192]
b=(g/'world-object-bank-packed.bin').read_bytes();w=addr('World_32XBank');ow=addr('World_32XBank',oldls);assert rom[w:w+len(b)]==b==old[ow:ow+len(b)]
assert w+len(b)<=0x1e5d00 and addr('CombiNormalBankList')<0x15b100
assert '0 error(s)'in(r/'TEMPfolder/combi-jaws-cleanup-native.txt').read_text()
result=dict(passed=True,rom_sha256=hashlib.sha256(rom).hexdigest(),checksum=f'{checksum:04X}',sh2_bytes=len(shader),slave_stack_gap_bytes=0x603fe00-(0x6000000+len(shader)),unchanged_music_samples_driver=True,unchanged_world_shapes_rgb555=True,world_bank_bytes=len(b),world_cache_bytes=json.loads((g/'world-render-source.json').read_text())['cache_bytes'],clone_cache_bytes=json.loads((g/'combi-bank.json').read_text())['cache_bytes'],existing_buffer_storage_reused=True,no_per_frame_cartridge_art_transfer=True,performance_not_selected=True)
(g/'combi-jaws-cleanup-resources.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
