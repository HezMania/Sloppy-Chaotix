from pathlib import Path
r=Path.cwd();s=(r/'TEMPfolder/mm-long-unmasked.asm').read_text().replace('TEMPfolder/mm-long-clipped.asm','32x/clipped-object.asm');(r/'32x/object-unmasked.asm').write_bytes(s.encode('ascii'));(r/'32x/clipped-object.asm').write_bytes((r/'TEMPfolder/mm-long-clipped.asm').read_bytes())
