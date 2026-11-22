import sys,os,struct
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
rom=bytearray(t.ROM.read_bytes());a=t.address('BBZ_StreamTileRow');assert rom[a:a+2]==bytes.fromhex('0c38')
rom[a+6:a+10]=bytes.fromhex('4e714e71');struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
p=Path('TEMPfolder/aa-stream-control.32x');p.write_bytes(rom);t.ROM=p
for act in(0,1):
 try:r=t.busy('auto',act,1,True)
 except AssertionError as e:r=e.args[0]
 print(r,flush=True)
os._exit(0)
