Obj2_0034:
	move.b	$28(a6),d0
	bne.s	loc_89DA6A
	move.b	#1,$28(a6)
	move.w	#$3C00,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#0,$26(a6)
	clr.w	$38(a6)
	moveq	#0,d0
	move.b	$29(a6),d0
	add.w	d0,d0
	add.w	d0,d0
	move.l	off_89DAC8(pc,d0.w),$10(a6)
	move.b	#1,$10(a6)

loc_89DA6A:
	move.w	$38(a6),d0
	bne.s	loc_89DAA8
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_89DAA8
	move.w	8(a6),8(a0)
	move.w	$C(a6),d0
	subi.w	#$30,d0
	move.w	d0,$C(a0)
	move.w	#$38,6(a0)
	move.b	#0,$28(a0)
	move.b	$29(a6),$29(a0)
	move.b	#0,$2C(a0)
	move.w	a0,$38(a6)

loc_89DAA8:
	jsr	CheckObjOnScreen
	bcc.s	locret_89DAC6
	move.w	$38(a6),d0
	beq.s	loc_89DAC0
	movea.w	$38(a6),a0
	move.b	#1,$2C(a0)

loc_89DAC0:
	jsr	DespawnObject

locret_89DAC6:
	rts

; -------------------------------------------------------------------------
off_89DAC8:
	dc.l	unk_9D982A
	dc.l	unk_9D982A
	dc.l	unk_9D982A
	dc.l	unk_9D9832
	dc.l	unk_9D9832
	dc.l	unk_9D9832

; =============== S U B R O U T I N E =======================================


