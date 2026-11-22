from pathlib import Path
p=Path('tools/find_cttz_busy_sites.py');s=p.read_text().replace('angle==0','angle in(0,255)').replace('if distance or c.byte(0xa3f2):','if distance or c.byte(0xa3f2)not in(0,255):');p.write_text(s)
