from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text().replace('World_DrawMD:\n move.w obY(a0),-(sp)','World_DrawMD:\n tst.w $44(a0)\n bne.w @biased\n jmp (DisplaySprite).l\n@biased:\n move.w obY(a0),-(sp)');p.write_text(s)
