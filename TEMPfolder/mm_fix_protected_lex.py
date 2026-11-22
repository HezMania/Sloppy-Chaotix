from pathlib import Path
p=Path('tools/test_mm_protected_ring_candidates.py');s=p.read_text()
for n in('0','1','2','4'):s=s.replace('else'+n,'else '+n)
p.write_text(s)
