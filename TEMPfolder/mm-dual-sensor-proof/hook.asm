 include "Constants.asm"
 include "Variables.asm"
AngleMap: equ $44ED2
CollArray1: equ $44FD2
CollArray2: equ $45FD2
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
        move.b (a4),d7
        move.w d7,-(sp)
        moveq #0,d7
        bsr.w MM_FastFindFloor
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
        move.b (a4),d7
        move.w d7,-(sp)
        moveq #0,d7
        bsr.w MM_FastFindWall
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

Hook:
 movem.l d0-d7/a0-a6,-(sp)
 move.l #$1B0D0,(a0)
 move.l (v_mm_motion).w,-(sp)
 clr.l ($FFFFF5C0).w
 clr.w ($FFFFF5E0).w
 moveq #0,d7
Loop:
 move.w d7,d0
 lsr.w #7,d0
 andi.w #7,d0
 lsl.w #2,d0
 lea Translations(pc),a1
 move.l (a1,d0.w),(v_mm_motion).w
 tst.w ($FFFFF5EC).w
 bne.w Synthetic
 move.w d7,d2
 mulu.w #157,d2
 andi.w #$FFF,d2
 subi.w #128,d2
 move.w d7,d3
 mulu.w #73,d3
 andi.w #$1FFF,d3
 subi.w #256,d3
 bra.w Sensor
Synthetic:
 clr.l (v_mm_motion).w
 move.w d7,d4
 lsr.w #8,d4
 andi.w #$FF,d4
 move.w d7,d0
 lsr.w #6,d0
 andi.w #3,d0
 lsl.w #8,d0
 lsl.w #2,d0
 or.w d0,d4
 btst #3,($FFFFF5EF).w
 beq.s AllSolid
 move.w d7,d0
 lsr.w #8,d0
 andi.w #15,d0
 ror.w #4,d0
 or.w d0,d4
 bra.s SolidReady
AllSolid:
 ori.w #$F000,d4
SolidReady:
 lea ($FF4000).l,a1
 moveq #63,d0
FillFG:
 move.w d4,(a1)+
 dbf d0,FillFG
 addi.b #37,d4
 eori.w #$C00,d4
 moveq #63,d0
FillBG:
 move.w d4,(a1)+
 dbf d0,FillBG
 move.w d7,d3
 lsr.w #2,d3
 andi.w #15,d3
 addi.w #16,d3
 move.w d7,d0
 andi.w #3,d0
 lea Phases(pc),a1
 move.b (a1,d0.w),d2
 ext.w d2
 addi.w #32,d2
Sensor:
 movea.l #$FFFFD000,a0
 move.b #4,obRender(a0)
 btst #2,($FFFFF5EF).w
 beq.s Primary
 bset #6,obRender(a0)
Primary:
 moveq #13,d5
 btst #0,($FFFFF5EF).w
 beq.s TopSolid
 moveq #14,d5
TopSolid:
 moveq #0,d6
 movea.w #16,a3
 btst #1,($FFFFF5EF).w
 beq.s Forward
 move.w #$1800,d6
 movea.w #-16,a3
Forward:
 lea (v_anglebuffer).w,a4
 movea.l #$FF0100,a5
 movea.l #$FF7FF0,a6
 move.b #$AA,(a4)
 movem.l d0-d7/a0-a6,-(sp)
 btst #0,($FFFFF5EF).w
 bne.s RefWall
 jsr ($297BC).l
 bra.s RefDone
RefWall:
 jsr ($297CE).l
RefDone:
 move.w d1,($FFFFF5D0).w
 move.l a1,($FFFFF5D4).w
 move.b (a4),($FFFFF5D8).w
 movem.l (sp),d0-d7/a0-a6
 btst #0,($FFFFF5EF).w
 bne.s FastWall
 bsr.w MM_FindFloorDual
 bra.s FastDone
FastWall:
 bsr.w MM_FindWallDual
FastDone:
 cmp.w ($FFFFF5D0).w,d1
 bne.w FailDistance
 cmpa.l ($FFFFF5D4).w,a1
 bne.w FailPointer
 move.b (a4),d0
 cmp.b ($FFFFF5D8).w,d0
 bne.w FailAngle
 cmp.l 8(sp),d2
 bne.w FailABI
 cmp.l 12(sp),d3
 bne.w FailABI
 cmp.l 20(sp),d5
 bne.w FailABI
 cmp.l 24(sp),d6
 bne.w FailABI
 cmp.l 28(sp),d7
 bne.w FailABI
 cmpa.l 44(sp),a3
 bne.w FailABI
 cmpa.l 48(sp),a4
 bne.w FailABI
 cmpa.l 52(sp),a5
 bne.w FailABI
 cmpa.l 56(sp),a6
 bne.w FailABI
 lea 60(sp),sp
 move.l ($FFFFF5C0).w,d0
 rol.l #1,d0
 eor.w d1,d0
 move.l d0,($FFFFF5C0).w
 addq.w #1,d7
 tst.w ($FFFFF5EC).w
 bne.s SyntheticLimit
 cmpi.w #4096,d7
 blo.w Loop
 bra.s Done
SyntheticLimit:
 tst.w d7
 bne.w Loop
Done:
 move.w #1,($FFFFF5E0).w
 bra.s Finish
FailDistance:
 moveq #-1,d0
 bra.s Failed
FailPointer:
 moveq #-2,d0
 bra.s Failed
FailAngle:
 moveq #-3,d0
 bra.s Failed
FailABI:
 moveq #-4,d0
Failed:
 move.w d0,($FFFFF5E0).w
 move.w d7,($FFFFF5E2).w
 move.w d1,($FFFFF5E4).w
 move.l a1,($FFFFF5E8).w
 lea 60(sp),sp
Finish:
 move.l (sp)+,(v_mm_motion).w
 movem.l (sp)+,d0-d7/a0-a6
 rts
Translations: dc.w 0,0,16,0,-16,0,0,16,0,-16,128,-128,-256,256,640,32
Phases: dc.b -1,0,7,15
 even
