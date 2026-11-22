from pathlib import Path
import hashlib,struct,sys
base=Path(sys.argv[1]if len(sys.argv)>1 else'TEMPfolder/boss-split-phase.32x');payload=Path(sys.argv[2]if len(sys.argv)>2 else'TEMPfolder/ssz-gap-only-sh2.bin').read_bytes()
data=bytearray(base.read_bytes());assert len(payload)<=0x3f200
assert struct.unpack_from('>I',data,0x3d4)[0]==0xa0000
data[0xa0000:0xa0000+len(payload)]=payload
struct.pack_into('>I',data,0x3dc,len(payload))
struct.pack_into('>H',data,0x18e,sum(struct.unpack('>'+str((len(data)-512)//2)+'H',data[512:]))&65535)
out=Path(sys.argv[3]if len(sys.argv)>3 else'TEMPfolder/ssz-gap-diagnostic.32x');out.write_bytes(data)
print('Diagnostic only:',len(payload),'shared bytes',hashlib.sha256(data).hexdigest())
