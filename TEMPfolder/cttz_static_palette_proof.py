from pathlib import Path
p=Path('tools/test_cttz_source.py');s=p.read_text().replace("n,t=stage['level'],stage['time'];assert stage['raster']", "n,t=stage['level'],stage['time'];assert stage['palette']==list(struct.unpack_from('>64H',ROM,entry('StagePalettes',n,t)));assert stage['raster']");p.write_text(s)
