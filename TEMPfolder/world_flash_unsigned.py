from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text().replace(' moveq #$80,d0\n bsr.w World_SpawnProgram',' move.w #$80,d0\n bsr.w World_SpawnProgram');p.write_text(s)
