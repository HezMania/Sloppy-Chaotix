import os,sys
from pathlib import Path
sys.path.insert(0,'tools')
os.environ['ENGINE_TEST_ROM']=str(Path('TEMPfolder/knuckles-pair-b.32x').resolve());os.environ['ENGINE_TEST_LISTING']=str(Path('TEMPfolder/knuckles-pair-b.lst').resolve());os.environ['ENGINE_TEST_SH2_LISTING']=str(Path('TEMPfolder/knuckles-pair-b-sh2.lst').resolve());os.environ['KNUCKLES_TEST_MODE']='5'
s=Path('tools/test_knuckles.py').read_text().replace('seed_grounded_spawn(c,2010,1830);c.run(1);','seed_grounded_spawn(c,2010,1830);c.run(30);')
exec(s.split("if __name__")[0]);print(busy('auto'))
