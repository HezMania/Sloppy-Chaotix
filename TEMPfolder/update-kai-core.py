from pathlib import Path
p=Path('_inc/Chaotix Kai.asm');s=p.read_text().replace(' move.w #$C,$26(a6)\n clr.w $27(a6)',' move.w #$C00,$26(a6)');p.write_text(s)
p=Path('_inc/Chaotix Bosses.asm');s=p.read_text().replace(' tst.b 8+$24(a1)\n beq.w @duplicate',' cmpi.b #7,(v_egg_encounter).w\n bne.s @ordinaryRoot\n cmpi.w #$10,8+6(a1)\n beq.w @duplicate\n@ordinaryRoot:\n tst.b 8+$24(a1)\n beq.w @duplicate');p.write_text(s)
