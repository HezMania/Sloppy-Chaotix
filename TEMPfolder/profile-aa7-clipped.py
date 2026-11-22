import sys,os,struct
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
rom=bytearray(t.ROM.read_bytes());payload=Path('TEMPfolder/sh2-clipped.bin').read_bytes();rom[0xa0000:0xa0000+len(payload)]=payload
at=rom.index(b'SONIC ENGINE 32X');struct.pack_into('>I',rom,at+28,len(payload));struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
p=Path('TEMPfolder/aa7-clipped.32x');p.write_bytes(rom);t.ROM=p
for act in(0,1):
 try:r=t.busy('auto',act,1,True)
 except AssertionError as e:r=e.args[0]
 print(r,flush=True)
os._exit(0)
