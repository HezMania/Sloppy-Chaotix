from pathlib import Path
p=Path('32x/README.md');s=p.read_bytes().decode('cp1252').replace('Shield overlap masks have a separate 384-byte aligned-row cache, keyed by the','Shield overlap masks retain their existing 384-byte aligned-row cache, keyed by the');data=s.encode('cp1252');q=p.with_suffix('.md.tmp');q.write_bytes(data);q.replace(p)
