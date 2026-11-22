from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text().replace('World_Display:\n bsr.w World_Draw\n jmp (CTTZ_Unload).l','''World_Display:
 bsr.w World_Draw
 bra.w World_Unload
; World reuses the native128px-frontier placement loader. Keep the union of
; every possible loader window in the current cell, so unloading cannot leave
; its remember bit set after a short turn within the same scan cell. Source
; static UI is unaffected while visible; no other zone's loader is changed.
World_Unload:
 move.w (v_screenposx).w,d1
 andi.w #$FF80,d1
 subi.w #128,d1
 move.w (v_screenposy).w,d3
 andi.w #$FF80,d3
 subi.w #128,d3
 move.w $20(a0),d0
 sub.w d1,d0
 cmpi.w #896,d0
 bhs.w @current
 move.w $26(a0),d0
 sub.w d3,d0
 cmpi.w #608,d0
 blo.w @keep
@current:
 move.w obX(a0),d0
 sub.w d1,d0
 cmpi.w #896,d0
 bhs.w World_Delete
 move.w obY(a0),d0
 sub.w d3,d0
 cmpi.w #608,d0
 bhs.w World_Delete
@keep:rts''');s=s.replace(' jmp (CTTZ_Unload).l',' bra.w World_Unload');p.write_text(s)
