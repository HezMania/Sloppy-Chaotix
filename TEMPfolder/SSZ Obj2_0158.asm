Obj2_0158:
	move.b	$28(a6),d0
	bne.s	loc_8A19F0
	move.b	#1,$28(a6)
	move.l	#unk_9D93EC,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$2A00,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#$808,$22(a6)
	clr.w	$26(a6)
	clr.l	$2A(a6)
	move.b	#$40,$2E(a6)
	move.l	#$FFFF0000,$18(a6)
	movea.w	p1_object,a0
	move.w	8(a0),d0
	move.w	8(a6),d1
	sub.w	d0,d1
	bcc.s	loc_8A19E4
	neg.l	$18(a6)
	ori.w	#1,$20(a6)

loc_8A19E4:
	move.w	8(a6),$34(a6)
	move.w	$C(a6),$36(a6)

loc_8A19F0:
	move.w	$2A(a6),d0
	jsr	loc_8A1A66(pc,d0.w)
	jsr	sub_8A30A6
	move.b	$2D(a6),d0
	beq.s	loc_8A1A46
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8A1A26
	move.b	#$48,6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#0,$28(a0)

loc_8A1A26:
	jsr	sub_8A3160
	addi.l	#$64,score
	move.b	#SFX_BREAK_2,d0
	jsr	PlaySound
	jsr	sub_8B188A
	rts
; -------------------------------------------------------------------------

loc_8A1A46:
	move.w	$34(a6),d0
	move.w	$36(a6),d1
	jsr	sub_89B844
	bcc.s	locret_8A1A64
	jsr	CheckObjOnScreen
	bcc.s	locret_8A1A64
	jsr	DespawnObject

locret_8A1A64:
	rts

; -------------------------------------------------------------------------

loc_8A1A66:
	bra.w	loc_8A1A6E
; -------------------------------------------------------------------------
	bra.w	loc_8A1AFA
; -------------------------------------------------------------------------

loc_8A1A6E:
	addq.b	#1,$2E(a6)
	move.b	$2E(a6),d2
	jsr	CalcSine
	moveq	#0,d3
	move.w	#$FFFE,d3
	muls.w	d1,d3
	asl.l	#2,d3
	asr.l	#1,d3
	move.l	d3,$1C(a6)
	move.l	$18(a6),d0
	move.l	$1C(a6),d1
	add.l	8(a6),d0
	add.l	$C(a6),d1
	move.l	d0,8(a6)
	move.l	d1,$C(a6)
	moveq	#0,d0
	move.b	$2E(a6),d0
	andi.b	#$E0,d0
	lsr.l	#4,d0
	add.w	d0,d0
	move.l	off_8A1ADA(pc,d0.w),$10(a6)
	move.b	#1,$10(a6)
	move.b	$2E(a6),d0
	cmpi.b	#$40,d0
	bne.s	locret_8A1AD8
	move.w	#4,$2A(a6)
	neg.l	$18(a6)
	bchg	#0,$21(a6)

locret_8A1AD8:
	rts
; -------------------------------------------------------------------------
off_8A1ADA:
	dc.l	unk_9D9404
	dc.l	unk_9D93F8
	dc.l	unk_9D93F8
	dc.l	unk_9D9404
	dc.l	unk_9D9404
	dc.l	unk_9D9410
	dc.l	unk_9D9410
	dc.l	unk_9D9404
; -------------------------------------------------------------------------

loc_8A1AFA:
	addq.b	#1,$2E(a6)
	move.b	$2E(a6),d2
	jsr	CalcSine
	moveq	#0,d3
	move.w	#$FFFE,d3
	muls.w	d1,d3
	asl.l	#2,d3
	asr.l	#3,d3
	move.l	d3,$1C(a6)
	move.l	$1C(a6),d1
	add.l	$C(a6),d1
	move.l	d1,$C(a6)
	move.l	#unk_9D93EC,$10(a6)
	move.b	#1,$10(a6)
	move.b	$2E(a6),d0
	cmpi.b	#$40,d0
	bne.s	locret_8A1B42
	move.w	#0,$2A(a6)

locret_8A1B42:
	rts
; -------------------------------------------------------------------------
