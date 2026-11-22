import os,sys
from pathlib import Path
sys.path.insert(0,'tools')
for k in ['ENGINE_TEST_ROM','MM_TEST_ROM']:os.environ[k]=str(Path('TEMPfolder/knuckles-f.32x').resolve())
os.environ['ENGINE_TEST_LISTING']=str(Path('TEMPfolder/knuckles-f.lst').resolve());os.environ['ENGINE_TEST_SH2_LISTING']=str(Path('TEMPfolder/knuckles-f-sh2.lst').resolve())
s=Path('tools/test_water_pixels.py').read_text();s=s.replace('  return pixels(c)',"  c.save_frame(str(ROOT/f'TEMPfolder/water-diagnostic-{visible}-{height}.png'));return pixels(c)")
exec(s.split("if __name__")[0]);scenario('pal',2,1)
