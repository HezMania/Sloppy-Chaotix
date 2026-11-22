from pathlib import Path
import sys
sys.path.insert(0,'tools');p=Path('tools/test_32x.py');s=p.read_text();s=s.replace("(ROOT/('sonic-engine.32x' if hybrid else 's1built.bin')).read_bytes()", "Path('TEMPfolder/mm-native43.bin').read_bytes()");sys.argv=[str(p),'md'];exec(compile(s,str(p),'exec'),{'__name__':'__main__','__file__':str(p)})
