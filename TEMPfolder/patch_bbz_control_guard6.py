import os,sys,struct
from pathlib import Path
sys.path.insert(0,'tools');os.environ['ENGINE_TEST_LISTING']=str(Path('TEMPfolder/world-release6.lst').resolve());from test_32x_sonic import address
r=bytearray(Path('TEMPfolder/world-release6.32x').read_bytes());idx=address('Sonic_Index');target=address('Sonic_Control')+14;struct.pack_into('>H',r,idx+2,(target-idx)&65535);struct.pack_into('>H',r,0x18e,sum(struct.unpack('>'+str((len(r)-512)//2)+'H',r[512:]))&65535);Path('TEMPfolder/bbz-no-world-guard6.32x').write_bytes(r)
