import hashlib,re,struct,shutil,json
from pathlib import Path
r=Path('TEMPfolder/boss-all-poll-guards.32x').read_bytes();d=bytearray(r)
listing=Path('TEMPfolder/boss-all-poll-guards.lst').read_text();at=int(re.search(r'^([0-9A-F]+)[^\n]*\bCB_Bank_kai:',listing,re.M)[1],16)
old=Path('TEMPfolder/kai112-generated-backup/boss-kai-object-bank-packed.bin').read_bytes();new=Path('32x/generated/boss-kai-object-bank-packed.bin').read_bytes()
assert r[at:at+len(old)]==old and len(new)<=len(old)
d[at:at+len(old)]=new.ljust(len(old),b'\xff')
struct.pack_into('>H',d,0x18e,sum(struct.unpack('>'+str((len(d)-512)//2)+'H',d[512:]))&65535)
changed=[i for i,(a,b) in enumerate(zip(r,d))if a!=b];assert all(0x18e<=i<0x190 or at<=i<at+len(old)for i in changed)
path=Path('TEMPfolder/boss-kai112-c737.32x');path.write_bytes(d)
for suffix in('.lst','-sh2.lst'):shutil.copyfile('TEMPfolder/boss-all-poll-guards'+suffix,'TEMPfolder/boss-kai112-c737'+suffix)
symbols=Path('TEMPfolder/boss-kai112-c737-symbols');shutil.copytree('TEMPfolder/boss-all-poll-guards-symbols',symbols,dirs_exist_ok=True)
for p in Path('32x/generated').glob('boss-kai-*'):
 if p.suffix in('.lst','.json'):shutil.copy2(p,symbols/p.name)
report=dict(base_sha256=hashlib.sha256(r).hexdigest(),variant_sha256=hashlib.sha256(d).hexdigest(),source_bank_start=at,old_bytes=len(old),new_bytes=len(new),padding_bytes=len(old)-len(new),changed_bytes=len(changed),only_Kai_bank_and_checksum_changed=True,checksum=struct.unpack_from('>H',d,0x18e)[0])
Path('TEMPfolder/boss-kai112-c737-proof.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
