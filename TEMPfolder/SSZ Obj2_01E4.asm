Obj2_01E4:
	move.b	$28(a6),d0
	bne.s	loc_895CB2
	move.b	#1,$28(a6)
	move.l	#$17,$10(a6)
	move.w	#$100,$20(a6)
	move.w	#$3080,4(a6)
	move.w	#0,$26(a6)
	move.b	#$10,$22(a6)
	clr.w	$2C(a6)
	clr.b	$2E(a6)
	clr.l	$38(a6)

loc_895CB2:
	move.b	$2C(a6),d0
	bne.s	loc_895D0C
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_895D0C
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	subq.w	#8,$C(a0)
	move.w	#$1E8,6(a0)
	move.w	#1,$28(a0)
	move.w	a0,$3A(a6)
	move.b	#1,$2C(a6)
	clr.b	$34(a0)
	clr.w	$36(a0)
	move.w	a6,$38(a0)
	move.w	8(a6),$30(a0)
	move.w	$C(a6),$32(a0)
	move.w	#$100,$3C(a0)
	move.w	#$100,$3E(a0)

loc_895D0C:
	move.b	$2D(a6),d0
	bne.s	loc_895D66
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_895D66
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#$1EC,6(a0)
	clr.b	$28(a0)
	move.b	#9,$29(a0)
	move.w	a0,$38(a6)
	clr.b	$34(a0)
	clr.w	$36(a0)
	move.b	#1,$2D(a6)
	move.w	a6,$38(a0)
	move.w	8(a6),$30(a0)
	move.w	$C(a6),$32(a0)
	move.w	#$100,$3C(a0)
	move.w	#$100,$3E(a0)

loc_895D66:
	moveq	#0,d0
	moveq	#0,d1
	moveq	#0,d2
	addq.b	#1,$2E(a6)
	move.b	$2E(a6),d2
	jsr	CalcSine
	ext.l	d0
	ext.l	d1
	lsl.l	#2,d0
	lsl.l	#2,d1
	asr.l	#8,d0
	asr.l	#8,d1
	moveq	#0,d2
	moveq	#0,d3
	move.b	#$10,d2
	move.b	#$10,d3
	muls.w	d0,d2
	muls.w	d1,d3
	asl.l	#8,d2
	asl.l	#8,d3
	move.l	d2,$18(a6)
	move.l	d3,$1C(a6)
	move.w	#1,d1
	move.l	$1C(a6),d0
	swap	d0
	muls.w	d0,d1
	move.w	d1,$36(a6)
	tst.w	$3A(a6)
	beq.s	loc_895DCE
	movea.w	$3A(a6),a0
	move.l	$18(a6),$18(a0)
	move.l	$1C(a6),$1C(a0)
	move.w	$36(a6),$36(a0)

loc_895DCE:
	tst.w	$38(a6)
	beq.s	loc_895DEA
	movea.w	$38(a6),a0
	move.l	$18(a6),$18(a0)
	move.l	$1C(a6),$1C(a0)
	move.w	$36(a6),$36(a0)

loc_895DEA:
	jsr	CheckObjOnScreen
	bcc.s	locret_895E18
	tst.w	$3A(a6)
	beq.s	loc_895E02
	movea.w	$3A(a6),a0
	move.b	#1,$34(a0)

loc_895E02:
	tst.w	$38(a6)
	beq.s	loc_895E12
	movea.w	$38(a6),a0
	move.b	#1,$34(a0)

loc_895E12:
	jsr	DespawnObject

locret_895E18:
	rts


; =============== S U B R O U T I N E =======================================

