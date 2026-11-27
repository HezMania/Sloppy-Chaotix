"""Create an isolated Egg1 owned-FIFO policy control; shipping sources untouched."""
import hashlib,json,os,struct
from pathlib import Path
from test_32x_sonic import address
R=Path(__file__).resolve().parents[1]
base=Path(os.environ['ENGINE_TEST_ROM']);raw=base.read_bytes();sha=hashlib.sha256(raw).hexdigest();assert sha=='8cbd73cc2b50ba27c6ee2f55ca99f99956ab01c7fff30aa7d7e0680a13c188b1'
lo=address('BPN_UploadSlot');sites=[]
for p in range(lo,lo+512,2):
 if raw[p:p+6]==bytes.fromhex('0c380001ff8d')and raw[p+6]==0x67:
  displacement=struct.unpack_from('>b',raw,p+7)[0];target=p+8+displacement
  if raw[target:target+4]==bytes.fromhex('303c6005'):sites.append((p+6,target))
assert len(sites)==1,sites
site,target=sites[0];out=bytearray(raw);before=out[site:site+2].hex();out[site:site+2]=bytes.fromhex('4e71');struct.pack_into('>H',out,0x18e,sum(struct.unpack('>'+str((len(out)-512)//2)+'H',out[512:]))&65535)
path=R/'TEMPfolder/boss-egg-owned-fifo-control.32x';path.write_bytes(out)
report=dict(base=str(base),base_sha256=sha,control_sha256=hashlib.sha256(out).hexdigest(),only_policy_patch=dict(address=hex(site),before=before,after='4e71',old_pairs_target=hex(target)),checksum_updated=True,source_unchanged=True,primary_unchanged=True,UseFIFO0_legacy_pairs_unchanged=True,dirty_writer_and_FullRecordFlag_unchanged=True)
path.with_suffix('.json').write_text(json.dumps(report,indent=2));print(json.dumps(report))
