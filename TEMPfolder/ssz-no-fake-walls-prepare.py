from pathlib import Path
import re
s=Path('tools/test_ssz_32x.py').read_text().replace("ROOT=Path(__file__).resolve().parents[1]","ROOT=Path(r'F:\SonLVL\Dissasemblies\Sonic Engine')")
lst=Path('32x/generated/sh2.lst').read_text();addr=int(re.search(r'^([0-9A-F]+)[^\n]*\bCollectWallMasks:',lst,re.M)[1],16)&0x3ffff
s=s.replace("em.test_rom=lambda:(ROOT/'sonic-engine.32x').read_bytes()",f"rom=bytearray((ROOT/'sonic-engine.32x').read_bytes());rom[{0xa0000+addr}:{0xa0000+addr+4}]=bytes.fromhex('000b0009');em.test_rom=lambda:bytes(rom)")
Path('TEMPfolder/ssz-no-fake-walls.py').write_text("import sys;sys.path.insert(0,'tools')\n"+s)
