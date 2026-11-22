 include "Constants.asm"
 include "Variables.asm"
AngleMap: equ $43AD2
CollArray1: equ $43BD2
CollArray2: equ $44BD2
 org $7F000
MM_FindFloorDual:
        movem.l d2-d3/d5-d7/a5-a6,-(sp)
        movea.l (v_collindex).w,a5
        subq.w #1,d5
        lsr.w #1,d6
        btst #6,obRender(a0)
        beq.s @primary
        cmpa.w #v_player,a0
        beq.s @secondary
        cmpa.w #v_tails,a0
        bne.s @primary
@secondary:
        movea.l (v_collindex2).w,a5
        addq.w #2,d5
@primary:
        lea (v_lvllayout+8).w,a6
        moveq #0,d7
        move.b (a4),d7
        move.w d7,-(sp)
        moveq #0,d7
        bsr.w MM_FastFindFloor
        moveq #0,d7
        move.b (a4),d7
        move.w d7,-(sp)
        movem.l d0-d1/d4/a1-a2,-(sp)
        move.b 23(sp),(a4)
        sub.w (v_mm_motion+2).w,d2
        sub.w (v_mm_motion).w,d3
        lea (v_lvllayout+10).w,a6
        moveq #-1,d7
        bsr.w MM_FastFindFloor
        cmp.w 6(sp),d1
        blt.s @background
        movem.l (sp)+,d0-d1/d4/a1-a2
        move.w (sp)+,d7
        move.b d7,(a4)
        bra.s @restore
@background:
        lea 22(sp),sp
@restore:
        addq.l #2,sp
        movem.l (sp)+,d2-d3/d5-d7/a5-a6
        tst.w d1
        rts
MM_FindWallDual:
        movem.l d2-d3/d5-d7/a5-a6,-(sp)
        movea.l (v_collindex).w,a5
        subq.w #1,d5
        lsr.w #1,d6
        btst #6,obRender(a0)
        beq.s @primary
        cmpa.w #v_player,a0
        beq.s @secondary
        cmpa.w #v_tails,a0
        bne.s @primary
@secondary:
        movea.l (v_collindex2).w,a5
        addq.w #2,d5
@primary:
        lea (v_lvllayout+8).w,a6
        moveq #0,d7
        move.b (a4),d7
        move.w d7,-(sp)
        moveq #0,d7
        bsr.w MM_FastFindWall
        moveq #0,d7
        move.b (a4),d7
        move.w d7,-(sp)
        movem.l d0-d1/d4/a1-a2,-(sp)
        move.b 23(sp),(a4)
        sub.w (v_mm_motion+2).w,d2
        sub.w (v_mm_motion).w,d3
        lea (v_lvllayout+10).w,a6
        moveq #-1,d7
        bsr.w MM_FastFindWall
        cmp.w 6(sp),d1
        blt.s @background
        movem.l (sp)+,d0-d1/d4/a1-a2
        move.w (sp)+,d7
        move.b d7,(a4)
        bra.s @restore
@background:
        lea 22(sp),sp
@restore:
        addq.l #2,sp
        movem.l (sp)+,d2-d3/d5-d7/a5-a6
        tst.w d1
        rts
 include "_inc/MM Fast Sensors.asm"
