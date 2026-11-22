Obj2_0338:
	move.b	$28(a6),d0
	bne.s	loc_8A2D28
	move.b	#1,$28(a6)
	move.w	#$6000,$20(a6)
	move.w	#$8080,4(a6)
	clr.w	$26(a6)
	clr.l	$2E(a6)
	moveq	#0,d0
	move.b	$29(a6),d0
	add.w	d0,d0
	lea	word_8A2DB6,a0
	move.w	(a0,d0.w),$22(a6)
	add.w	d0,d0
	move.w	d0,$2A(a6)
	move.w	$2A(a6),d0
	lea	off_8A2F36,a0
	move.l	(a0,d0.w),$10(a6)
	move.b	#2,$10(a6)
	move.w	$2A(a6),d0
	lea	unk_8A2F4E,a0
	move.l	(a0,d0.w),$3C(a6)

loc_8A2D28:
	move.w	$2A(a6),d0
	jsr	loc_8A2D86(pc,d0.w)
	move.w	$2A(a6),d0
	jsr	loc_8A2D96(pc,d0.w)
	move.w	$2A(a6),d0
	jsr	loc_8A2DA6(pc,d0.w)
	move.b	$2E(a6),d0
	bne.s	loc_8A2D76
	moveq	#0,d0
	move.b	$23(a6),d0
	add.w	d0,$C(a6)
	movea.w	p1_object,a0
	move.w	#3,d0
	jsr	sub_88F980
	movea.w	p2_object,a0
	move.w	#3,d0
	jsr	sub_88F980
	moveq	#0,d0
	move.b	$23(a6),d0
	sub.w	d0,$C(a6)

loc_8A2D76:
	jsr	CheckObjOnScreen
	bcc.s	locret_8A2D84
	jsr	DespawnObject

locret_8A2D84:
	rts

; -------------------------------------------------------------------------

loc_8A2D86:
	bra.w	loc_8A2DBE
; -------------------------------------------------------------------------
	bra.w	loc_8A2DBE
; -------------------------------------------------------------------------
	bra.w	loc_8A2DD2
; -------------------------------------------------------------------------
	bra.w	loc_8A2DD2
; -------------------------------------------------------------------------

loc_8A2D96:
	bra.w	loc_8A2DE6
; -------------------------------------------------------------------------
	bra.w	loc_8A2DE6
; -------------------------------------------------------------------------
	bra.w	loc_8A2E34
; -------------------------------------------------------------------------
	bra.w	loc_8A2E34
; -------------------------------------------------------------------------

loc_8A2DA6:
	bra.w	loc_8A2E82
; -------------------------------------------------------------------------
	bra.w	loc_8A2ED4
; -------------------------------------------------------------------------
	bra.w	loc_8A2E82
; -------------------------------------------------------------------------
	bra.w	loc_8A2ED4
; -------------------------------------------------------------------------
word_8A2DB6:
	dc.w	$1428
	dc.w	$1438
	dc.w	$1428
	dc.w	$1438
; -------------------------------------------------------------------------

loc_8A2DBE:
	lea	unk_8A2F46,a0
	lea	off_8A2F26,a1
	jsr	sub_89BA24
	rts
; -------------------------------------------------------------------------

loc_8A2DD2:
	lea	unk_8A2F46,a0
	lea	off_8A2F2E,a1
	jsr	sub_89BA24
	rts
; -------------------------------------------------------------------------

loc_8A2DE6:
	clr.b	$2E(a6)
	movea.w	p1_object,a0
	move.w	8(a0),d0
	move.w	8(a6),d1
	move.w	d1,d2
	addi.w	#$10,d2
	subi.w	#$40,d1
	jsr	sub_8B17FC
	bcs.s	loc_8A2E0E
	move.b	#1,$2E(a6)

loc_8A2E0E:
	movea.w	p2_object,a0
	move.w	8(a0),d0
	move.w	8(a6),d1
	move.w	d1,d2
	addi.w	#$10,d2
	subi.w	#$40,d1
	jsr	sub_8B17FC
	bcs.s	locret_8A2E32
	move.b	#1,$2E(a6)

locret_8A2E32:
	rts
; -------------------------------------------------------------------------

loc_8A2E34:
	clr.b	$2E(a6)
	movea.w	p1_object,a0
	move.w	8(a0),d0
	move.w	8(a6),d1
	move.w	d1,d2
	subi.w	#$10,d1
	addi.w	#$40,d2
	jsr	sub_8B17FC
	bcs.s	loc_8A2E5C
	move.b	#1,$2E(a6)

loc_8A2E5C:
	movea.w	p2_object,a0
	move.w	8(a0),d0
	move.w	8(a6),d1
	move.w	d1,d2
	subi.w	#$10,d1
	addi.w	#$40,d2
	jsr	sub_8B17FC
	bcs.s	locret_8A2E80
	move.b	#1,$2E(a6)

locret_8A2E80:
	rts
; -------------------------------------------------------------------------

loc_8A2E82:
	move.b	$2E(a6),d0
	beq.s	loc_8A2E9A
	move.w	$30(a6),d0
	cmpi.w	#$E,d0
	beq.s	locret_8A2EA6
	jsr	sub_8A2EA8
	bra.s	locret_8A2EA6
; -------------------------------------------------------------------------

loc_8A2E9A:
	move.w	$30(a6),d0
	beq.s	locret_8A2EA6
	jsr	sub_8A2EA8

locret_8A2EA6:
	rts

; =============== S U B R O U T I N E =======================================


sub_8A2EA8:
	moveq	#0,d0
	move.b	$2E(a6),d0
	add.w	d0,d0
	subq.w	#1,d0
	add.w	d0,d0
	add.w	$30(a6),d0
	move.w	d0,$30(a6)
	move.w	word_8A2EC4(pc,d0.w),$3E(a6)
	rts

; -------------------------------------------------------------------------
word_8A2EC4:
	dc.w	$66
	dc.w	$75
	dc.w	$88
	dc.w	$A3
	dc.w	$CC
	dc.w	$111
	dc.w	$199
	dc.w	$333
; -------------------------------------------------------------------------

loc_8A2ED4:
	move.b	$2E(a6),d0
	beq.s	loc_8A2EEC
	move.w	$30(a6),d0
	cmpi.w	#$E,d0
	beq.s	locret_8A2EF8
	jsr	sub_8A2EFA
	bra.s	locret_8A2EF8
; -------------------------------------------------------------------------

loc_8A2EEC:
	move.w	$30(a6),d0
	beq.s	locret_8A2EF8
	jsr	sub_8A2EFA

locret_8A2EF8:
	rts

; =============== S U B R O U T I N E =======================================


sub_8A2EFA:
	moveq	#0,d0
	move.b	$2E(a6),d0
	add.w	d0,d0
	subq.w	#1,d0
	add.w	d0,d0
	add.w	$30(a6),d0
	move.w	d0,$30(a6)
	move.w	word_8A2F16(pc,d0.w),$3E(a6)
	rts

; -------------------------------------------------------------------------
word_8A2F16:
	dc.w	$49
	dc.w	$53
	dc.w	$61
	dc.w	$75
	dc.w	$92
	dc.w	$C3
	dc.w	$124
	dc.w	$249
off_8A2F26:
	dc.l	unk_9D9380
	dc.l	unk_9D9388
off_8A2F2E:
	dc.l	unk_9D9390
	dc.l	unk_9D9398
off_8A2F36:
	dc.l	unk_9D9380
	dc.l	unk_9D9380
	dc.l	unk_9D9390
	dc.l	unk_9D9390
unk_8A2F46:
	dc.b	1
	dc.b	0
	dc.b	1
	dc.b	1
	dc.b	$81
	dc.b	0
	dc.b	1
	dc.b	0
unk_8A2F4E:
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	$66
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	$49
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	$66
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	$49

; =============== S U B R O U T I N E =======================================


sub_8A2F5E:
	movea.w	p1_object,a0
	moveq	#0,d2
	moveq	#0,d3
	move.w	8(a0),d4
	cmp.w	d0,d4
	beq.s	loc_8A2F76
	scc	d2
	ext.w	d2
	add.w	d2,d2
	addq.w	#1,d2

loc_8A2F76:
	move.w	$C(a0),d5
	cmp.w	d1,d5
	beq.s	loc_8A2F86
	scc	d3
	ext.w	d3
	add.w	d3,d3
	addq.w	#1,d3

loc_8A2F86:
	move.w	8(a0),d0
	move.w	$C(a0),d1
	add.w	d2,d0
	add.w	d3,d1
	jsr	sub_88FFEA
	rts


; =============== S U B R O U T I N E =======================================


sub_8A2F9A:
	movea.w	p2_object,a0
	moveq	#0,d2
	moveq	#0,d3
	move.w	8(a0),d4
	cmp.w	d0,d4
	beq.s	loc_8A2FB2
	scc	d2
	ext.w	d2
	add.w	d2,d2
	addq.w	#1,d2

loc_8A2FB2:
	move.w	$C(a0),d5
	cmp.w	d1,d5
	beq.s	loc_8A2FC2
	scc	d3
	ext.w	d3
	add.w	d3,d3
	addq.w	#1,d3

loc_8A2FC2:
	move.w	8(a0),d0
	move.w	$C(a0),d1
	add.w	d2,d0
	add.w	d3,d1
	jsr	sub_88FFEA
	rts

; -------------------------------------------------------------------------
	movea.w	p1_object,a0
	moveq	#0,d2
	moveq	#0,d3
	move.w	8(a0),d4
	cmp.w	d0,d4
	beq.s	loc_8A2FEE
	scc	d2
	ext.w	d2
	add.w	d2,d2
	addq.w	#1,d2

loc_8A2FEE:
	move.w	$C(a0),d5
	cmp.w	d1,d5
	beq.s	loc_8A2FFE
	scc	d3
	ext.w	d3
	add.w	d3,d3
	addq.w	#1,d3

loc_8A2FFE:
	move.w	8(a0),d0
	move.w	$C(a0),d1
	add.w	d2,d0
	add.w	d3,d1
	jsr	sub_88FFA2
	rts
; -------------------------------------------------------------------------
	movea.w	p2_object,a0
	moveq	#0,d2
	moveq	#0,d3
	move.w	8(a0),d4
	cmp.w	d0,d4
	beq.s	loc_8A302A
	scc	d2
	ext.w	d2
	add.w	d2,d2
	addq.w	#1,d2

loc_8A302A:
	move.w	$C(a0),d5
	cmp.w	d1,d5
	beq.s	loc_8A303A
	scc	d3
	ext.w	d3
	add.w	d3,d3
	addq.w	#1,d3

loc_8A303A:
	move.w	8(a0),d0
	move.w	$C(a0),d1
	add.w	d2,d0
	add.w	d3,d1
	jsr	sub_88FFA2
	rts

; =============== S U B R O U T I N E =======================================


sub_8A304E:
	move.w	obj.x(a6),d0
	move.w	obj.y(a6),d1
	move.w	obj.x(a0),d2
	move.w	obj.y(a0),d3
	jsr	GetPointDistance
	add.w	d4,d4
	add.w	d4,d4
	jsr	loc_8A306E(pc,d4.w)
	rts
; -------------------------------------------------------------------------

loc_8A306E:
	bra.w	nullsub_18
; -------------------------------------------------------------------------
	bra.w	nullsub_18
; -------------------------------------------------------------------------
	bra.w	nullsub_18
; -------------------------------------------------------------------------
	bra.w	nullsub_18
; -------------------------------------------------------------------------
	bra.w	nullsub_18
; -------------------------------------------------------------------------
	bra.w	nullsub_18
; -------------------------------------------------------------------------
	bra.w	sub_8A3090
; -------------------------------------------------------------------------
	bra.w	sub_8A3090


; =============== S U B R O U T I N E =======================================


nullsub_18:
	rts


; =============== S U B R O U T I N E =======================================


sub_8A3090:
	moveq	#0,d0
	move.l	obj.y_speed(a0),d1
	neg.l	d1
	addi.l	#-$4000,d1
	jsr	sub_88FB26
	rts


; =============== S U B R O U T I N E =======================================


sub_8A30A6:
	movea.w	p1_object,a0
	jsr	CheckObjCollision
	bcc.s	loc_8A30C4
	move.w	$24(a0),d0
	btst	#4,d0
	bne.s	loc_8A30E4
	moveq	#1,d0
	jsr	sub_88FBB2

loc_8A30C4:
	movea.w	p2_object,a0
	jsr	CheckObjCollision
	bcc.s	locret_8A30E2
	move.w	$24(a0),d0
	btst	#4,d0
	bne.s	loc_8A30E4
	moveq	#1,d0
	jsr	sub_88FBB2

locret_8A30E2:
	rts
; -------------------------------------------------------------------------

loc_8A30E4:
	move.b	#1,$2D(a6)
	jsr	sub_8A304E
	rts


; =============== S U B R O U T I N E =======================================


sub_8A30F2:
	movea.w	p1_object,a0
	jsr	CheckObjCollision
	bcc.s	loc_8A3110
	movea.w	$3A(a0),a1
	tst.w	$32(a1)
	bne.s	loc_8A3130
	moveq	#1,d0
	jsr	sub_88FBB2

loc_8A3110:
	movea.w	p2_object,a0
	jsr	CheckObjCollision
	bcc.s	locret_8A312E
	movea.w	$3A(a0),a1
	tst.w	$32(a1)
	bne.s	loc_8A3130
	moveq	#1,d0
	jsr	sub_88FBB2

locret_8A312E:
	rts
; -------------------------------------------------------------------------

loc_8A3130:
	move.b	#1,$2D(a6)
	jsr	sub_8A304E
	rts

; -------------------------------------------------------------------------
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8A315E
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#$21C,6(a0)
	move.w	d4,$28(a0)

locret_8A315E:
	rts

; =============== S U B R O U T I N E =======================================


sub_8A3160:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8A31A0
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#$2D0,6(a0)
	move.w	#0,$28(a0)
	moveq	#0,d2
	movea.w	p1_object,a1
	move.w	8(a1),d0
	move.w	8(a6),d1
	sub.w	d0,d1
	scc	d2
	add.b	d2,d2
	addq.b	#1,d2
	ext.w	d2
	swap	d2
	move.l	d2,$18(a0)

locret_8A31A0:
	rts


; =============== S U B R O U T I N E =======================================

