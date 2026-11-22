from pathlib import Path
p=Path('_inc/CTTZ Scenery.asm');s=p.read_text().replace(' move.w (v_framecount).w,198(a3)\n move.w #1,200(a3)',' move.w (v_framecount).w,198(a3)\n subq.w #1,198(a3)\n move.w #1,200(a3)');p.write_text(s)
