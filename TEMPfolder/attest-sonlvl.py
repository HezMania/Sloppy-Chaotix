from pathlib import Path
import hashlib,json,subprocess,sys
r=Path('.');e=r/'SonLVL INI Files';h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def editor_hashes():return {str(p):h(p)for p in e.rglob('*')if p.is_file()and p.suffix.lower()in('.cs','.ini','.spr','.xml','.asm','.md')and 'dllcache'not in p.parts}
before=editor_hashes();subprocess.run([sys.executable,'tools/build_sonlvl_objects.py'],check=True);after=editor_hashes();assert before==after,'Editor generation must be repeatable'
audit=json.loads((r/'32x/generated/sonlvl-object-audit.json').read_text(encoding='utf-8-sig'));assert len(audit)==220 and all(v['loaded']and not v['objectErrors']and not v['missing']and not v['placeholders']for v in audit)
roundtrip=json.loads((r/'32x/generated/sonlvl-roundtrip.json').read_text(encoding='utf-8-sig'));preview=json.loads((r/'32x/generated/sonlvl-preview-audit.json').read_text(encoding='utf-8-sig'));assert roundtrip['status']==preview['status']=='PASS'
assert h(r/'sonic-engine.32x')==h(r/'TEMPfolder/sonlvl-unchanged.32x')=='6c44136dbbb2bac90a92799bf0fdca318934785e1bcfdc5a91dc1c127ea97fc7'
assert h(r/'s1built.bin')==h(r/'TEMPfolder/sonlvl-unchanged.bin')=='b7b8229aac6e19a7f25b153d5ce2436fb41d13459ee80533805f4f29484f8b7e'
manifest=dict(status='PASS',profiles=2,levels_per_profile=110,level_load_checks=220,object_initialization_errors=0,missing_placed_ids=0,name_only_definitions=0,roundtrip=roundtrip,preview=preview,editor_generation_repeatable=True,editor_source_aggregate_sha256=hashlib.sha256(json.dumps(after,sort_keys=True).encode()).hexdigest(),rom_32x_sha256=h(r/'sonic-engine.32x'),rom_native_sha256=h(r/'s1built.bin'),both_reassembled_roms_byte_identical=True,runtime_assets_and_timing_unchanged=True)
(r/'32x/generated/sonlvl-final-verification.json').write_text(json.dumps(manifest,indent=2)+'\n');print(json.dumps({k:v for k,v in manifest.items()if k not in('roundtrip','preview')}))
