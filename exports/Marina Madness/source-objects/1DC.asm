Obj2_01DC:
	move.b	$28(a6),d0
	bne.s	loc_8A4246
	move.b	#1,$28(a6)
	move.l	#unk_8A4344,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$3200,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#0,$26(a6)
	move.w	#$808,$22(a6)
	clr.w	$2C(a6)
	move.w	8(a6),$34(a6)
	move.w	$C(a6),$36(a6)
	movea.w	p1_object,a0
	move.w	8(a0),d0
	move.w	8(a6),d1
	move.l	#$30000,d2
	sub.w	d1,d0
	bpl.s	loc_8A423A
	neg.l	d2

loc_8A423A:
	move.l	d2,$18(a6)
	bmi.s	loc_8A4246
	ori.w	#1,$20(a6)

loc_8A4246:
	move.l	8(a6),d0
	add.l	$18(a6),d0
	move.l	d0,8(a6)
	lea	unk_8A4338,a0
	lea	off_8A432C,a1
	jsr	sub_89BA24
	movea.w	p1_object,a0
	jsr	CheckObjCollision
	bcc.w	loc_8A4294
	move.w	$24(a0),d0
	btst	#4,d0
	beq.s	loc_8A428C
	move.b	#1,$2C(a6)
	jsr	sub_8A304E
	bra.w	loc_8A42C4
; -------------------------------------------------------------------------

loc_8A428C:
	moveq	#1,d0
	jsr	sub_88FBB2

loc_8A4294:
	movea.w	p2_object,a0
	jsr	CheckObjCollision
	bcc.w	loc_8A42C4
	move.w	$24(a0),d0
	btst	#4,d0
	beq.s	loc_8A42BC
	move.b	#1,$2C(a6)
	jsr	sub_8A304E
	bra.w	loc_8A42C4
; -------------------------------------------------------------------------

loc_8A42BC:
	moveq	#1,d0
	jsr	sub_88FBB2

loc_8A42C4:
	move.w	$2C(a6),d0
	beq.s	loc_8A430C
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8A42EC
	move.b	#$48,6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#0,$28(a0)

loc_8A42EC:
	addi.l	#$64,score
	jsr	sub_8A3160
	move.b	#SFX_BREAK_2,d0
	jsr	PlaySound
	jsr	sub_8B188A
	rts
; -------------------------------------------------------------------------

loc_8A430C:
	move.w	$34(a6),d0
	move.w	$36(a6),d1
	jsr	sub_89B844
	bcc.s	locret_8A432A
	jsr	CheckObjOnScreen
	bcc.s	locret_8A432A
	jsr	DespawnObject

locret_8A432A:
	rts

; -------------------------------------------------------------------------
off_8A432C:
	dc.l	unk_8A4344
	dc.l	unk_8A434C
	dc.l	unk_8A4350
unk_8A4338:
	dc.b	2
	dc.b	0
	dc.b	2
	dc.b	1
	dc.b	2
	dc.b	2
	dc.b	2
	dc.b	1
	dc.b	$81
	dc.b	0
	dc.b	2
	dc.b	0
unk_8A4344:
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	3
	dc.b	$23
	dc.b	5
	dc.b	$80
unk_8A434C:
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
unk_8A4350:
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	3
	dc.b	$23
	dc.b	5
	dc.b	$82
; -------------------------------------------------------------------------

