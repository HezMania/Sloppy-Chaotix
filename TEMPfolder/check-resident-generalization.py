import sys
from pathlib import Path
sys.path.insert(0,'tools');import build_32x_ssz
p=Path('32x/generated/ssz-object-bank.bin');old=p.read_bytes();build_32x_ssz.main();new=p.read_bytes();assert old[:28]==new[:28] and old[32:]==new[32:], 'SSZ bank format regression';print('Only SSZ unused header word28 changed to packed-size metadata')
