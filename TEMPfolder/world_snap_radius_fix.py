from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text().replace('World_HoldActor:\n move.w #2872,d0\n move.w #188,d1\n jmp (CTTZ_SnapActor).l','''World_HoldActor:
 move.w #2872,d0
 ; Original sub8B4B5E interprets BC as the FOOT coordinate and subtracts
 ; each actor's radius before snapping. Passing BC as its center embeds it
 ; in the hub floor and makes the released player fall through the room.
 move.w #188,d1
 moveq #0,d2
 move.b obHeight(a1),d2
 sub.w d2,d1
 jmp (CTTZ_SnapActor).l''');p.write_text(s)
p=Path('tools/test_world_native_contracts.py');s=p.read_text().replace('blank(O);blank(P);blank(Q);c.word(P+18','blank(O);blank(P);blank(Q);c.byte(P+0x1e,19);c.byte(Q+0x1e,15);c.word(P+18').replace('(2872,188,0x1234,0xABCD)','(2872,169,0x1234,0xABCD)').replace('(2872,188,0x5678,0xEF01)','(2872,173,0x5678,0xEF01)');p.write_text(s)
