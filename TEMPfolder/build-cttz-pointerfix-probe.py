from pathlib import Path
import struct
r=Path.cwd();rom=bytearray((r/'TEMPfolder/cttz-release1.32x').read_bytes());shader=(r/'TEMPfolder/cttz-pointerfix-sh2.bin').read_bytes();rom[0xa0000:0xa0000+len(shader)]=shader;struct.pack_into('>I',rom,0x3dc,len(shader));struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);(r/'TEMPfolder/cttz-pointerfix.32x').write_bytes(rom)
p=r/'TEMPfolder/debug_cttz_menu.py';s=p.read_text().replace('TEMPfolder/cttz-release1.32x','TEMPfolder/cttz-pointerfix.32x');(r/'TEMPfolder/debug_cttz_pointerfix.py').write_text(s)
