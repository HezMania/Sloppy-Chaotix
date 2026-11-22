from pathlib import Path
p=Path('tools/test_world_packing.py');s=p.read_text().replace('len(slots)==188','len(slots)==source[\'colors\']');p.write_text(s)
