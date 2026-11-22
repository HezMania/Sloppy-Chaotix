 include "Constants.asm"
 include "Variables.asm"
AngleMap equ $44ED2
CollArray2 equ $45FD2
 org $7F000
 jmp (MM_FindWallDual).l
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
MM_FastFindWall:
		tst.w d7
        beq.s MM_FastWall1_FG
        move.w (v_lvllayout+6).w,d0
        lsl.w #7,d0
        cmp.w d0,d2
        bhs.s MM_FastWall1_Outside
        move.w (v_lvllayout+2).w,d0
        lsl.w #7,d0
        cmp.w d0,d3
        bhs.s MM_FastWall1_Outside
MM_FastWall1_FG:
        move.w d2,d1
        lsr.w #5,d1
        andi.w #$7C,d1
        move.w d3,d0
        lsr.w #7,d0
        andi.w #$FF,d0
        cmp.w -8(a6),d0
        bhs.s MM_FastWall1_ZeroChunk
        movea.w (a6,d1.w),a1
        moveq #0,d1
        move.b (a1,d0.w),d1
        bra.s MM_FastWall1_Offset
MM_FastWall1_ZeroChunk:
        moveq #0,d1
MM_FastWall1_Offset:
        lsl.w #7,d1
        move.w d2,d0
        andi.w #$70,d0
        add.w d0,d1
        move.w d3,d0
        lsr.w #3,d0
        andi.w #$E,d0
        add.w d0,d1
        lea (v_128x128).l,a1
        adda.w d1,a1
        bra.s MM_FastWall1_Raw
MM_FastWall1_Outside:
        lea (v_128x128).l,a1
MM_FastWall1_Raw:
        move.w (a1),d4
        btst d5,d4
        beq.w MM_Fast_loc_14B1E
        move.w d4,d0
        andi.w #$3FF,d0
        beq.w MM_Fast_loc_14B1E
        move.b (a5,d0.w),d0
        andi.w #$FF,d0
        bne.w MM_Fast_loc_14B2C

MM_Fast_loc_14B1E:
		add.w	a3,d3
		bsr.w	MM_FastFindWall2
		sub.w	a3,d3
		addi.w	#$10,d1
		rts	
; ===========================================================================

MM_Fast_loc_14B2C:
		lea	(AngleMap).l,a2
		move.b	(a2,d0.w),(a4)
		lsl.w	#4,d0
		move.w	d2,d1
		btst	#$B,d4
		beq.s	MM_Fast_loc_14B5A
		not.w	d1
		addi.b	#$40,(a4)
		neg.b	(a4)
		subi.b	#$40,(a4)

MM_Fast_loc_14B5A:
		btst	#$A,d4
		beq.s	MM_Fast_loc_14B62
		neg.b	(a4)

MM_Fast_loc_14B62:
		andi.w	#$F,d1
		add.w	d0,d1
		lea	(CollArray2).l,a2
		move.b	(a2,d1.w),d0
		ext.w	d0
		eor.w	d6,d4
		btst	#$A,d4
		beq.s	MM_Fast_loc_14B7E
		neg.w	d0

MM_Fast_loc_14B7E:
		tst.w	d0
		beq.s	MM_Fast_loc_14B1E
		bmi.s	MM_Fast_loc_14B9A
		cmpi.b	#$10,d0
		beq.s	MM_Fast_loc_14BA6
		move.w	d3,d1
		andi.w	#$F,d1
		add.w	d1,d0
		move.w	#$F,d1
		sub.w	d0,d1
		rts	
; ===========================================================================

MM_Fast_loc_14B9A:
		move.w	d3,d1
		andi.w	#$F,d1
		add.w	d1,d0
		bpl.w	MM_Fast_loc_14B1E

MM_Fast_loc_14BA6:
		sub.w	a3,d3
		bsr.w	MM_FastFindWall2
		add.w	a3,d3
		subi.w	#$10,d1
		rts	
; End of function MM_FastFindWall


; ||||||||||||||| S U B	R O U T	I N E |||||||||||||||||||||||||||||||||||||||


MM_FastFindWall2:
		tst.w d7
        beq.s MM_FastWall2_FG
        move.w (v_lvllayout+6).w,d0
        lsl.w #7,d0
        cmp.w d0,d2
        bhs.s MM_FastWall2_Outside
        move.w (v_lvllayout+2).w,d0
        lsl.w #7,d0
        cmp.w d0,d3
        bhs.s MM_FastWall2_Outside
MM_FastWall2_FG:
        move.w d2,d1
        lsr.w #5,d1
        andi.w #$7C,d1
        move.w d3,d0
        lsr.w #7,d0
        andi.w #$FF,d0
        cmp.w -8(a6),d0
        bhs.s MM_FastWall2_ZeroChunk
        movea.w (a6,d1.w),a1
        moveq #0,d1
        move.b (a1,d0.w),d1
        bra.s MM_FastWall2_Offset
MM_FastWall2_ZeroChunk:
        moveq #0,d1
MM_FastWall2_Offset:
        lsl.w #7,d1
        move.w d2,d0
        andi.w #$70,d0
        add.w d0,d1
        move.w d3,d0
        lsr.w #3,d0
        andi.w #$E,d0
        add.w d0,d1
        lea (v_128x128).l,a1
        adda.w d1,a1
        bra.s MM_FastWall2_Raw
MM_FastWall2_Outside:
        lea (v_128x128).l,a1
MM_FastWall2_Raw:
        move.w (a1),d4
        btst d5,d4
        beq.w MM_Fast_loc_14BC6
        move.w d4,d0
        andi.w #$3FF,d0
        beq.w MM_Fast_loc_14BC6
        move.b (a5,d0.w),d0
        andi.w #$FF,d0
        bne.w MM_Fast_loc_14BD4

MM_Fast_loc_14BC6:
		move.w	#$F,d1
		move.w	d3,d0
		andi.w	#$F,d0
		sub.w	d0,d1
		rts	
; ===========================================================================

MM_Fast_loc_14BD4:
		lea	(AngleMap).l,a2
		move.b	(a2,d0.w),(a4)
		lsl.w	#4,d0
		move.w	d2,d1
		btst	#$B,d4
		beq.s	MM_Fast_loc_14C02
		not.w	d1
		addi.b	#$40,(a4)
		neg.b	(a4)
		subi.b	#$40,(a4)

MM_Fast_loc_14C02:
		btst	#$A,d4
		beq.s	MM_Fast_loc_14C0A
		neg.b	(a4)

MM_Fast_loc_14C0A:
		andi.w	#$F,d1
		add.w	d0,d1
		lea	(CollArray2).l,a2
		move.b	(a2,d1.w),d0
		ext.w	d0
		eor.w	d6,d4
		btst	#$A,d4
		beq.s	MM_Fast_loc_14C26
		neg.w	d0

MM_Fast_loc_14C26:
		tst.w	d0
		beq.s	MM_Fast_loc_14BC6
		bmi.s	MM_Fast_loc_14C3C
		move.w	d3,d1
		andi.w	#$F,d1
		add.w	d1,d0
		move.w	#$F,d1
		sub.w	d0,d1
		rts	
; ===========================================================================

MM_Fast_loc_14C3C:
		move.w	d3,d1
		andi.w	#$F,d1
		add.w	d1,d0
		bpl.w	MM_Fast_loc_14BC6
		not.w	d1
		rts	
; End of function MM_FastFindWall2

