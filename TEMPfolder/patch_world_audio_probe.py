import sys,os,struct,hashlib
from pathlib import Path
sys.path.insert(0,'tools');os.environ['ENGINE_TEST_LISTING']=str(Path('TEMPfolder/world-release2.lst').resolve());from test_32x_sonic import address
p=Path('TEMPfolder/world-release2.32x');data=bytearray(p.read_bytes());base=address('S3K_CommandMap');assert data[base+0x94:base+0x98]==bytes(4);data[base+0x94:base+0x98]=bytes((0x14,0x15,0x16,0x17));struct.pack_into('>H',data,0x18e,sum(struct.unpack('>'+str((len(data)-512)//2)+'H',data[512:]))&65535);Path('TEMPfolder/world-audio-map-probe2.32x').write_bytes(data);print(hashlib.sha256(data).hexdigest())
