from pathlib import Path
p=Path('_inc/MM Objects.asm');s=p.read_text();start=s.index('MM_Display:');end=s.index('MM_ChildDisplay:');s=s[:start]+'''MM_QueueStageSprite: macro
 if Hybrid32X
 jsr (Mars_QueueMMObject).l
 else
 jsr (DisplaySprite).l
 endc
 endm
MM_Display:
 MM_QueueStageSprite
 bra.w MM_Unload
MM_DisplayCurrent:
 MM_QueueStageSprite
 bra.w MM_UnloadCurrent
MM_DisplayOuter:
 MM_QueueStageSprite
 bra.w MM_UnloadOuter

; Original sub_8B1786/sub_89B844/CheckObjOnScreen use inclusive point
; rectangles, not the bitmap visible flag. Preserve their word arithmetic
; and clamping even at unsigned coordinate wrap.
MM_SetSpawnBounds:
 move.w (v_screenposx).w,d1
 addi.w #160,d1
 move.w d1,d2
 addi.w #320,d2
 subi.w #320,d1
 bcc.s @left
 moveq #0,d1
@left:
 sub.w d1,d2
 move.w (v_screenposy).w,d3
 addi.w #112,d3
 move.w d3,d4
 addi.w #224,d4
 subi.w #224,d3
 bcc.s @top
 moveq #0,d3
@top:
 sub.w d3,d4
 rts
MM_Unload:
 bsr.w MM_SetSpawnBounds
 move.w $34(a0),d0
 sub.w d1,d0
 cmp.w d2,d0
 bhi.s MM_CheckCurrentPoint
 move.w $36(a0),d0
 sub.w d3,d0
 cmp.w d4,d0
 bls.s MM_KeepSourceObject
 bra.s MM_CheckCurrentPoint
MM_UnloadCurrent:
 bsr.w MM_SetSpawnBounds
 bra.s MM_CheckCurrentPoint
MM_UnloadOuter:
 bsr.w MM_SetSpawnBounds
 add.w d1,d2
 addi.w #160,d2
 subi.w #320,d1
 bcc.s @left
 moveq #0,d1
@left:
 sub.w d1,d2
 add.w d3,d4
 addi.w #112,d4
 subi.w #224,d3
 bcc.s @top
 moveq #0,d3
@top:
 sub.w d3,d4
MM_CheckCurrentPoint:
 move.w obX(a0),d0
 sub.w d1,d0
 cmp.w d2,d0
 bhi.w MM_Delete
 move.w obY(a0),d0
 sub.w d3,d0
 cmp.w d4,d0
 bhi.w MM_Delete
MM_KeepSourceObject:
 rts
''' +s[end:]
for first,last,label in [('MM_Obj1B0:','MM_Projectile1C0:','MM_DisplayCurrent'),('MM_Obj278:','MM_Obj27C:','MM_DisplayCurrent'),('MM_Obj27C:','MM_Obj15C:','MM_DisplayCurrent'),('MM_Obj15C:','MM_SpawnButton:','MM_DisplayOuter')]:
 if first not in s or last not in s:print('MISSING',first,last);continue
 a,b=s.index(first),s.index(last);s=s[:a]+s[a:b].replace('bra.w MM_Display','bra.w '+label).replace('bne.w MM_Display','bne.w '+label).replace('bhs.w MM_Display','bhs.w '+label)+s[b:]
p.write_text(s)
