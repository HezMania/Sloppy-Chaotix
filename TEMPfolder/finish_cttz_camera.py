from pathlib import Path
p=Path('_inc/CTTZ Scenery.asm');s=p.read_text().replace(' clr.w d2\n move.l d2,d0',' clr.w d2\n tst.w d7\n beq.s @cameraDone\n move.l d2,d0');p.write_text(s)
p=Path('tools/test_cttz_scenery.py');s=p.read_text().replace("  c.word(0xfe30,0);c.word(0xfe02,1);c.run(480)\n  for tick", "  deleted_pose=c.byte(0xf7b0);c.run(8);assert c.byte(0xf7b0)==deleted_pose,'Deleted source animator revived'\n  c.word(0xfe30,0);c.word(0xfe02,1);c.run(480)\n  for tick");p.write_text(s)
