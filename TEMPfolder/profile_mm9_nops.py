import os,sys,struct
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
base=Path(os.environ['MM_TEST_ROM']).read_bytes()
for key in ('MM_Deform','MM_AnimateEarly','MM_PaletteCycle','BBZ_StreamPackedRow','BBZ_StreamTileColumn'):
 image=bytearray(base);at=address(key);image[at:at+2]=bytes.fromhex('4E75');struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);Path('TEMPfolder/mm9-nop-'+key+'.32x').write_bytes(image)
