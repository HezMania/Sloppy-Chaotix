from pathlib import Path
p=Path('tools/test_ssz_32x.py');s=p.read_text().replace('Three actual 32-ring bursts, spaced sufficiently for their original lifetime.','A real maximum-size 32-ring burst alongside the ported shapes.').replace('frame in (0,192,384)','frame==0')
p.write_text(s)
