"""Bind existing CPU/native proofs to a strictly renderer-bank-only change."""
import hashlib,json,re,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 old=ROOT/'TEMPfolder/cttz-release5.32x';new=ROOT/'TEMPfolder/cttz-release6.32x';a=old.read_bytes();b=new.read_bytes()
 listing=(ROOT/'TEMPfolder/cttz-release6.lst').read_text();start=int(re.search(r'^([0-9A-F]{8})[^\n]*CTTZ_32XBank:',listing,re.M)[1],16)
 length=struct.unpack_from('>I',b,start+28)[0];assert length==62472 and start+length<=0x3d3b00
 changed=[i for i,(x,y)in enumerate(zip(a,b))if x!=y];assert len(a)==len(b)==0x400000
 assert all(i in(0x18e,0x18f)or start<=i<start+length for i in changed),'Non-renderer-bank bytes changed'
 assert a[0x200:0x80000]==b[0x200:0x80000]
 assert a[0xa0000:0xdf000]==b[0xa0000:0xdf000]
 reports=['exports/Chaotix Techno Tower/release5-object-gameplay-attestation.json','exports/Chaotix Techno Tower/release5-scenery-attestation.json','32x/generated/test-cttz5-regressions.json']
 report=dict(rom_sha256=hashlib.sha256(b).hexdigest(),baseline_sha256=hashlib.sha256(a).hexdigest(),changed_bytes=len(changed),only_changes='Checksum and CTTZ renderer-bank pixels/geometry/PIC',renderer_bank_start=start,renderer_bank_bytes=length,all_native_code_and_data_identical=True,all_permanent_sh2_code_and_data_identical=True,all_other_zone_banks_identical=True,all_sound_and_vram_assets_identical=True,source_report_sha256={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest()for p in reports},requires_fresh_cttz_gpu_and_timing_validation=True)
 (ROOT/'32x/generated/test-cttz6-native-code-carry.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS exact native/permanent renderer carry',len(changed),'changed bytes confined to new bank/checksum')
if __name__=='__main__':main()
