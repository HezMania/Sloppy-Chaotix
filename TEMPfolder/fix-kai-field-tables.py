from pathlib import Path
p=Path('tools/kai_field_geometry.py');s=p.read_text().replace("for v in t['quads'])+b''.join", "for v in t['quads'])+bytes(4)+b''.join");p.write_text(s)
p=Path('32x/kai-field-kernel.asm');s=p.read_text().replace('mov.w #208','mov.w #212').replace('mov.w #288','mov.w #292');p.write_text(s)
