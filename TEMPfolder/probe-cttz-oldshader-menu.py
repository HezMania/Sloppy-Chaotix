from pathlib import Path
p=Path('TEMPfolder/debug_cttz_menu.py');s=p.read_text().replace('TEMPfolder/cttz-release1.32x','TEMPfolder/cttz1-old76shader.32x');Path('TEMPfolder/debug_cttz_oldshader.py').write_text(s)
