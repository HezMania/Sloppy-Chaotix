from pathlib import Path
p=Path('tools/test_mm_executor_equivalence.py');s=p.read_text()
for n in('0','1','2','5','127'):s=s.replace('else'+n,'else '+n)
p.write_text(s)
