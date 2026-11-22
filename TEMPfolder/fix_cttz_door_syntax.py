from pathlib import Path
import re
p=Path('tools/test_cttz_door_busy.py');s=p.read_text();s=re.sub(r'\b(else|if|and|or)(?=[0-9])',r'\1 ',s);p.write_text(s)
