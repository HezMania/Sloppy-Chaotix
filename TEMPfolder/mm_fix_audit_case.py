from pathlib import Path
p=Path('tools/audit_mm_oscillator_dependencies.py');s=p.read_text().replace("path!='_inc/Object pointers.asm'","path.lower()!='_inc/object pointers.asm'");p.write_text(s)
