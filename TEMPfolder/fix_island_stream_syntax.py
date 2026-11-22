from pathlib import Path
import re
p=Path('tools/test_island_stream.py');s=p.read_text();s=re.sub(r'\b(else|if|or|and)(?=[0-9])',r'\1 ',s);p.write_text(s)
