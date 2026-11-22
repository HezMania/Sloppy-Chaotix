Obj2_0008:
	move.b	$28(a6),d0
	bne.s	loc_898A00
	move.w	#$1080,4(a6)
	move.b	#1,$28(a6)
	move.b	#0,$2A(a6)
	moveq	#0,d0
	move.b	$29(a6),d0
	add.w	d0,d0
	move.w	word_898A5E(pc,d0.w),$20(a6)
	move.w	word_898A56(pc,d0.w),$22(a6)
	add.w	d0,d0
	move.l	dword_898A46(pc,d0.w),$10(a6)

loc_898A00:
	andi.b	#$F7,$21(a6)
	clr.b	$2A(a6)
	movea.w	p1_object,a0
	jsr	CheckObjCollision
	bcc.s	loc_898A1C
	move.b	#8,$2A(a6)

loc_898A1C:
	movea.w	p2_object,a0
	jsr	CheckObjCollision
	bcc.s	loc_898A2E
	move.b	#8,$2A(a6)

loc_898A2E:
	move.b	$2A(a6),d0
	or.b	d0,$21(a6)
	jsr	CheckObjOnScreen
	bcc.s	locret_898A44
	jsr	DespawnObject

locret_898A44:
	rts
; -------------------------------------------------------------------------
dword_898A46:
	dc.l	$60
	dc.l	$29
	dc.l	$28
	dc.l	$2B
word_898A56:
	dc.w	$4040
	dc.w	$4020
	dc.w	$4838
	dc.w	$4022
word_898A5E:
	dc.w	$200
	dc.w	$1400
	dc.w	$2D00
	dc.w	$700

; =============== S U B R O U T I N E =======================================

