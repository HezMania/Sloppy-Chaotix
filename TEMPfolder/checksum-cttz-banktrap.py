from pathlib import Path
import struct
p=Path('TEMPfolder/cttz-banktrap.32x');b=bytearray(p.read_bytes());struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);p.write_bytes(b)
