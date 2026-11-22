import os,sys,struct,hashlib
from pathlib import Path
sys.path.insert(0,'tools');os.environ['ENGINE_TEST_LISTING']=str(Path('TEMPfolder/world-release6.lst').resolve());from test_32x_sonic import address
r=bytearray(Path('TEMPfolder/world-release6.32x').read_bytes());code=Path('TEMPfolder/bbz-absolute-column6.bin').read_bytes();pad=0x158000;assert len(code)<0x2800 and r[pad:pad+len(code)]==bytes([255])*len(code);r[pad:pad+len(code)]=code;at=address('BBZ_StreamDictionaryColumn');r[at:at+6]=struct.pack('>HI',0x4ef9,pad);struct.pack_into('>H',r,0x18e,sum(struct.unpack('>'+str((len(r)-512)//2)+'H',r[512:]))&65535);Path('TEMPfolder/bbz-absolute-column6.32x').write_bytes(r);print(len(code),hashlib.sha256(r).hexdigest())
p=Path('TEMPfolder/profile_bbz6_stalls.py');s=p.read_text().replace("'test-bbz-profile6-'", "os.environ.get('BBZ_PROFILE_LABEL','test-bbz-profile6-')");p.write_text(s)
