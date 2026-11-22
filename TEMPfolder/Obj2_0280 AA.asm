Obj2_0280:
	move.b	$28(a6),d0
	bne.s	loc_8A0520
	move.b	#1,$28(a6)
	move.l	#unk_9D98AE,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$4800,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#0,$26(a6)
	move.w	#$808,$22(a6)
	clr.l	$2A(a6)
	move.w	8(a6),d0
	move.w	d0,d1
	subi.w	#$40,d0
	addi.w	#$40,d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	move.l	#$FFFE0000,$18(a6)
	move.w	8(a6),$34(a6)
	move.w	$C(a6),$36(a6)

loc_8A0520:
	move.w	$2A(a6),d0
	jsr	loc_8A0596(pc,d0.w)
	jsr	sub_8A30A6
	move.b	$2D(a6),d0
	beq.s	loc_8A0576
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8A0556
	move.b	#$48,6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#0,$28(a0)

loc_8A0556:
	jsr	sub_8A3160
	addi.l	#$64,score
	move.b	#SFX_BREAK_2,d0
	jsr	PlaySound
	jsr	sub_8B188A
	rts
; -------------------------------------------------------------------------

loc_8A0576:
	move.w	$34(a6),d0
	move.w	$36(a6),d1
	jsr	sub_89B844
	bcc.s	locret_8A0594
	jsr	CheckObjOnScreen
	bcc.s	locret_8A0594
	jsr	DespawnObject

locret_8A0594:
	rts
; -------------------------------------------------------------------------

loc_8A0596:
	bra.w	loc_8A059E
; -------------------------------------------------------------------------
	bra.w	loc_8A05DC
; -------------------------------------------------------------------------

loc_8A059E:
	movea.w	p1_object,a0
	move.w	8(a0),d0
	move.w	$30(a6),d1
	move.w	$32(a6),d2
	jsr	sub_8B17FC
	bcs.s	loc_8A05BC
	move.w	#4,$2A(a6)

loc_8A05BC:
	movea.w	p2_object,a0
	move.w	8(a0),d0
	move.w	$30(a6),d1
	move.w	$32(a6),d2
	jsr	sub_8B17FC
	bcs.s	locret_8A05DA
	move.w	#4,$2A(a6)

locret_8A05DA:
	rts
; -------------------------------------------------------------------------

loc_8A05DC:
	move.l	$18(a6),d0
	add.l	8(a6),d0
	move.l	d0,8(a6)
	moveq	#0,d2
	move.w	$18(a6),d0
	smi	d2
	ext.w	d2
	addq.w	#1,d2
	add.w	d2,d2
	lea	unk_8A066A,a0
	move.w	(a0,d2.w),d3
	move.w	d3,$38(a6)
	move.w	8(a6),d0
	add.w	$38(a6),d0
	move.w	$C(a6),d1
	moveq	#0,d4
	jsr	sub_8F52A4
	beq.s	loc_8A0630
	sub.w	$38(a6),d0
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	neg.l	$18(a6)
	bchg	#0,$21(a6)

loc_8A0630:
	move.w	8(a6),d0
	add.w	$38(a6),d0
	move.w	$C(a6),d1
	addi.w	#$20,d1
	moveq	#0,d4
	jsr	sub_8F5380
	tst.w	d3
	bne.s	loc_8A0656
	neg.l	$18(a6)
	bchg	#0,$21(a6)

loc_8A0656:
	lea	unk_9D988A,a0
	lea	off_9D987A,a1
	jsr	sub_89BA24
	rts
; -------------------------------------------------------------------------
unk_8A066A:
	dc.b	$FF
	dc.b	$F8
	dc.b	0
	dc.b	8
; -------------------------------------------------------------------------

