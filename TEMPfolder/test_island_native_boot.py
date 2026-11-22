from pathlib import Path
p=Path('tools/test_32x.py')
s=p.read_text().replace("(ROOT/('sonic-engine.32x' if hybrid else 's1built.bin')).read_bytes()", "(ROOT/'TEMPfolder/island-native4.bin').read_bytes()")
import sys
sys.path.insert(0,str(Path('tools').resolve()))
sys.argv=[str(p),'md']
exec(compile(s,str(p),'exec'),{'__name__':'__main__','__file__':str(p.resolve())})
