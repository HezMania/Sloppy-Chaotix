Obj2_0140:
	move.b	$28(a6),d0
	bne.s	loc_89854A
	move.b	#1,$28(a6)
	move.w	#$8080,4(a6)
	clr.w	$26(a6)
	clr.w	$2A(a6)
	move.w	#$3C,$2C(a6)
	moveq	#0,d0
	move.b	$29(a6),d0
	add.b	d0,d0
	lea	unk_89857E,a0
	move.w	(a0,d0.w),$22(a6)
	lea	unk_898586,a0
	move.w	(a0,d0.w),$20(a6)
	add.b	d0,d0
	lea	off_89856E,a0
	move.l	(a0,d0.w),$10(a6)
	move.b	#1,$10(a6)

loc_89854A:
	move.w	$2A(a6),d0
	jsr	loc_898562(pc,d0.w)
	jsr	CheckObjOnScreen
	bcc.s	locret_898560
	jsr	DespawnObject

locret_898560:
	rts
; -------------------------------------------------------------------------

loc_898562:
	bra.w	loc_89858E
; -------------------------------------------------------------------------
	bra.w	loc_8985BC
; -------------------------------------------------------------------------
	bra.w	loc_8985F6
; -------------------------------------------------------------------------
off_89856E:
	dc.l	unk_9D9188
	dc.l	unk_9D91B8
	dc.l	unk_9D91C0
	dc.l	unk_9D91A8
unk_89857E:
	dc.b	$40
	dc.b	$10
	dc.b	$40
	dc.b	$10
	dc.b	$40
	dc.b	$10
	dc.b	$40
	dc.b	$10
unk_898586:
	dc.b	$28
	dc.b	0
	dc.b	$29
	dc.b	0
	dc.b	$60
	dc.b	0
	dc.b	$2B
	dc.b	0
; -------------------------------------------------------------------------

loc_89858E:
	movea.w	p1_object,a0
	move.w	#1,d0
	jsr	sub_88F980
	beq.s	loc_8985A4
	move.w	#4,$2A(a6)

loc_8985A4:
	movea.w	p2_object,a0
	move.w	#1,d0
	jsr	sub_88F980
	beq.s	locret_8985BA
	move.w	#4,$2A(a6)

locret_8985BA:
	rts
; -------------------------------------------------------------------------

loc_8985BC:
	movea.w	p1_object,a0
	move.w	#1,d0
	jsr	sub_88F980
	movea.w	p2_object,a0
	move.w	#1,d0
	jsr	sub_88F980
	subq.w	#1,$2C(a6)
	bne.s	locret_8985F4
	move.w	#8,$2A(a6)
	move.b	#3,$10(a6)
	move.b	#SFX_31,d0
	jsr	PlaySound

locret_8985F4:
	rts
; -------------------------------------------------------------------------

loc_8985F6:
	andi.w	#$FF7F,4(a6)
	move.b	#1,$10(a6)
	rts
; -------------------------------------------------------------------------

