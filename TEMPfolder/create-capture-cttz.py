from pathlib import Path
p=Path('tools/capture_marina_madness_reference.py');s=p.read_text().replace('Marina Madness','Chaotix Techno Tower').replace('(0xdff2,4)','(0xdff2,3)');Path('tools/capture_cttz_reference.py').write_bytes(s.encode('utf-8'))
