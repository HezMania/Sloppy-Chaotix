from pathlib import Path
p=Path('tools/build_32x_cttz.py');s=p.read_text().replace("'128':(40,[0x9d97dc,0x9d97e6,0x9d97f0,0x9d97fa,0x9d9812])","'128':(40,[0x9d97fa,0x9d9802,0x9d980a,0x9d9812,0x9d97fa])");p.write_bytes(s.encode('ascii'))
