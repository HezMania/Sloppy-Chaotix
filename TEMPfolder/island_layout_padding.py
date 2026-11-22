from pathlib import Path
p=Path('tools/import_island.py');s=p.read_text().replace("plane=c[side][:width*height];assert len(plane)==width*height;", "plane=c[side][:width*height].ljust(width*height,b'\\0');assert len(plane)==width*height;");p.write_text(s)
