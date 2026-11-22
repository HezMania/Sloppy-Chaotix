from pathlib import Path
p=Path('tools/test_cttz_packing.py');s=p.read_text().replace("main=(ROOT/'32x/generated/sh2.bin').read_bytes();assert len(main)<=258048", "main=(ROOT/'32x/generated/sh2.bin').read_bytes();main_at=address('Mars_SH2Program');assert rom[main_at:main_at+len(main)]==main;assert len(main)<=258048");p.write_text(s)
