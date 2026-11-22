from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text().replace(' sub.w $44(a0),obY(a0)',' move.w $44(a0),d2\n sub.w d2,obY(a0)',1);p.write_text(s)
