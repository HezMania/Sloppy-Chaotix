from pathlib import Path
s=Path('TEMPfolder/test-chaotix-comparison2.py').read_text().replace('chaotix-compare2.32x','chaotix-compare3.32x').replace('chaotix-comparison2-','chaotix-comparison3-').replace('or 0x396a<=i<0x3970','or 0x3d32<=i<0x3d36 or 0x396a<=i<0x3970');Path('TEMPfolder/test-chaotix-comparison3.py').write_text(s)
