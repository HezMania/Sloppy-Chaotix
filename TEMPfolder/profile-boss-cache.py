import os,sys
from pathlib import Path
sys.path.insert(0,'tools')
source=Path('tools/test_boss_encounter_entry.py').read_text()
source=source.replace('import test_sound as em','import test_sound as em\nfrom test_ssz_32x import sh2_long')
source=source.replace('longest=max(longest,held);previous=current',"longest=max(longest,held);previous=current\n        if frame%4==0:print('CACHE',frame,current,held,sh2_long(state,'SSZCachedCount'),sh2_long(state,'SSZCachedEnd'),flush=True)")
sys.argv=['tools/test_boss_encounter_entry.py','3','1','120']
exec(compile(source,'tools/test_boss_encounter_entry.py','exec'),{'__name__':'__main__','__file__':str(Path('tools/test_boss_encounter_entry.py').resolve())})
