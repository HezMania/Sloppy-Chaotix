from pathlib import Path
p=Path('tools/test_cttz_scenery.py');s=p.read_text();import re
s=re.sub(r'\belse(?=[0-9])','else ',s);s=s.replace('assert0','assert 0');p.write_text(s)
p=Path('_inc/CTTZ Scenery.asm');s=p.read_text().replace(' clr.w (v_lani0_frame).w',' bclr #0,(v_cttz_scenery+6).w\n clr.w (v_lani0_frame).w');p.write_text(s)
