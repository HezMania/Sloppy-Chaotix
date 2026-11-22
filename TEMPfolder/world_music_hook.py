from pathlib import Path
p=Path('_inc/World Scenery.asm');s=p.read_text();s=s.replace('World_GetScenery:','World_GetMusic:\n move.w (v_world_time).w,d0\n andi.w #6,d0\n lsr.w #1,d0\n addi.w #$94,d0\n rts\nWorld_GetScenery:',1);p.write_text(s)
