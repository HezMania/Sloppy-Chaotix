from pathlib import Path
import re
p=Path('tools/test_cttz_scenery.py');s=p.read_text();s=re.sub(r'\b(if|or|and)(?=[0-9])',r'\1 ',s);p.write_text(s)
