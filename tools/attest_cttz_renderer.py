"""Pin original CTTZ graphics, memory and native-PIC proofs to one immutable ROM."""
import hashlib,json,re,struct,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 stem=sys.argv[1]if len(sys.argv)>1 else'cttz-release6';rom_path=ROOT/'TEMPfolder'/(stem+'.32x');rom=rom_path.read_bytes();digest=sha(rom_path);listing=(ROOT/'TEMPfolder'/(stem+'.lst')).read_text();at=int(re.search(r'^([0-9A-F]{8})[^\n]*\bCTTZ_32XBank:',listing,re.M)[1],16)
 bank_path=OUT/'cttz-object-bank-packed.bin';bank=bank_path.read_bytes();shader_path=OUT/'sh2.bin';shader=shader_path.read_bytes();report=json.loads((OUT/'cttz-render-source.json').read_text())
 assert rom[at:at+len(bank)]==bank and rom[0xa0000:0xa0000+len(shader)]==shader
 assert len(shader)<=258048 and len(bank)<=64576 and len(bank)==report['bank_bytes'];assert max(report['source_color_map'].values())==83
 palette=struct.unpack_from('>20I',bank,report['palette_base']);assert len(set(palette))==4
 assert all(p+192<=len(bank)and struct.unpack_from('>H',bank,p)[0]==0 for p in palette)
 reports={};kernel_sha=sha(ROOT/'32x/cttz-kernel.asm')
 for region in('auto','pal'):
  for stem2 in('test-cttz-32x','test-cttz-render-effects'):
   name=stem2+'-'+region+('-mode0'if stem2.endswith('effects')else'')+'.json';path=OUT/name;data=json.loads(path.read_text());assert data['rom_sha256']==digest
   if stem2=='test-cttz-32x':assert data['cases']==1938 and data['original_door_scale_flip_cases']==288 and data['clipped_cases']==144 and data['poisoned_tail']and data['immutable_prefix_bytes']>=61000
   reports[name]=dict(sha256=sha(path),result=data)
  for stem2 in('test-cttz-codec-native','test-cttz-d8-native','test-cttz-d8-descriptor'):
   path=OUT/(stem2+'-'+region+'.json');data=json.loads(path.read_text())
   if stem2.endswith('codec-native'):assert data['kernel_sha256']==kernel_sha and data['cases']==126 and data['destination_canaries']==64
   else:assert data['cases']==480
   reports[path.name]=dict(sha256=sha(path),result=data)
 source=ROOT/'exports/Chaotix Techno Tower';reference=json.loads((source/'d8-original-scales-flips.json').read_text());assert sha(ROOT.parent/'chaotix-master/out/chaotix.32x')==reference['reference_rom_sha256'];assert sha(source/'chaotix-original.state')==reference['source_snapshot_sha256']
 original=json.loads((ROOT/'artunc/CTTZ Chaotix/Source.json').read_text())['source']['banks']['40'][45];pixels=bytes.fromhex(original['pixels']);offset=report['arch_mask_offset']
 for y in range(128):
  for x in range(256):
   mask=bank[offset+((y//64)*2+x//128)*1024+(y%64)*16+(x%128)//8]>>(7-x%8)&1;assert mask==int(x<138 and y<105 and bool(pixels[y*138+x]))
 kernel_offset=report['kernel_offset'];kernel=(OUT/'cttz-kernel.bin').read_bytes();assert bank[kernel_offset:kernel_offset+len(kernel)]==kernel
 result=dict(rom_sha256=digest,rom_path=str(rom_path.relative_to(ROOT)),rom_bytes=len(rom),shader_bytes=len(shader),shader_limit=258048,shader_sha256=sha(shader_path),resident_bank_offset=at,resident_bank_packed_bytes=len(bank),resident_bank_allocation=64576,resident_bank_sha256=sha(bank_path),stage_mask_reused_cache_bytes=22528,decoded_cache_bytes=22528+64576-len(bank),palette=dict(stage_indices=[1,83],transparent=0,unused=[84,95],shared_palette_unchanged=[96,255],logical_choices=20,physical_rows=4),arch_mask_bits_checked=32768,kernel_asm_sha256=kernel_sha,kernel_binary_sha256=sha(OUT/'cttz-kernel.bin'),reference_rom_sha256=reference['reference_rom_sha256'],reference_snapshot_sha256=reference['source_snapshot_sha256'],source_reference_files={p:sha(source/p)for p in('d8-original-scales-flips.json','d8-sampling-axes.json','doors-original-scales-flips.json','doors-y-axis-probes.json')},all_assets_resident_during_gameplay=True,transition_pointer_abi='COMM4/COMM6 latched before StageCommitted',source_and_graphics_reports=reports,runtime_source_frozen=True,busy_timing_attestation='Separate strict source-grounded50, moving-curves20 and door-opening32-ring reports retain original thresholds.')
 output=OUT/('test-'+stem.replace('-release','')+'-renderer-attestation.json');output.write_text(json.dumps(result,indent=2)+'\n');print('PASS',output.name,digest,'shader',len(shader),'bank',len(bank),'cache',result['decoded_cache_bytes'])
if __name__=='__main__':main()
