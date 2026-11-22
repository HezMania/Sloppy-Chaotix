Obj2_032C:
	move.b	$28(a6),d0
	bne.s	loc_8A2A3A
	move.b	#1,$28(a6)
	move.l	#$2A,$10(a6)
	move.w	#$E00,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#$1010,$22(a6)
	clr.w	$26(a6)
	clr.w	$2A(a6)
	move.l	#$40000,$1C(a6)
	clr.l	$18(a6)

loc_8A2A3A:
	move.w	$2A(a6),d0
	jsr	loc_8A2A78(pc,d0.w)
	jsr	sub_8A2B10
	tst.b	$2D(a6)
	beq.s	locret_8A2A76
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8A2A70
	move.b	#$48,6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#0,$28(a0)

loc_8A2A70:
	jsr	DeleteObject

locret_8A2A76:
	rts

; -------------------------------------------------------------------------

loc_8A2A78:
	bra.w	loc_8A2A84
; -------------------------------------------------------------------------
	bra.w	loc_8A2ABA
; -------------------------------------------------------------------------
	bra.w	loc_8A2ADC
; -------------------------------------------------------------------------

loc_8A2A84:
	move.b	#$E,$20(a6)
	move.l	$1C(a6),d0
	addi.l	#$3800,d0
	move.l	d0,$1C(a6)
	move.l	$1C(a6),d0
	add.l	$C(a6),d0
	move.l	d0,$C(a6)
	move.w	$32(a6),d0
	cmp.w	$C(a6),d0
	bcc.s	locret_8A2AB8
	move.w	#4,$2A(a6)
	clr.w	$26(a6)

locret_8A2AB8:
	rts
; -------------------------------------------------------------------------

loc_8A2ABA:
	lea	unk_8A2BE6,a0
	jsr	sub_89B982
	cmpi.b	#$FF,d7
	bne.s	locret_8A2ADA
	move.w	#8,$2A(a6)
	clr.w	$26(a6)
	neg.l	$1C(a6)

locret_8A2ADA:
	rts
; -------------------------------------------------------------------------

loc_8A2ADC:
	move.l	$1C(a6),d0
	addi.l	#$3800,d0
	move.l	d0,$1C(a6)
	move.l	$1C(a6),d0
	add.l	$C(a6),d0
	move.l	d0,$C(a6)
	move.w	$30(a6),d0
	cmp.w	$C(a6),d0
	bcs.s	locret_8A2B0E
	move.w	#0,$2A(a6)
	move.l	#$40000,$1C(a6)

locret_8A2B0E:
	rts

; =============== S U B R O U T I N E =======================================


sub_8A2B10:
	movea.w	p1_object,a0
	jsr	CheckObjCollision
	bcc.s	loc_8A2B2A
	bsr.w	sub_8A2B46
	move.b	#SFX_BUMPER,d0
	jsr	PlaySound

loc_8A2B2A:
	movea.w	p2_object,a0
	jsr	CheckObjCollision
	bcc.s	locret_8A2B44
	bsr.w	sub_8A2B46
	move.b	#SFX_BUMPER,d0
	jsr	PlaySound

locret_8A2B44:
	rts


; =============== S U B R O U T I N E =======================================


sub_8A2B46:
	move.w	8(a6),d0
	move.w	$C(a6),d1
	move.w	8(a0),d2
	move.w	$C(a0),d3
	jsr	GetPointDistance
	add.w	d4,d4
	add.w	d4,d4
	jsr	loc_8A2B66(pc,d4.w)
	rts

; -------------------------------------------------------------------------

loc_8A2B66:
	bra.w	loc_8A2BCE
; -------------------------------------------------------------------------
	bra.w	loc_8A2BB6
; -------------------------------------------------------------------------
	bra.w	loc_8A2BCE
; -------------------------------------------------------------------------
	bra.w	loc_8A2BB6
; -------------------------------------------------------------------------
	bra.w	loc_8A2B9E
; -------------------------------------------------------------------------
	bra.w	loc_8A2B9E
; -------------------------------------------------------------------------
	bra.w	loc_8A2B86
; -------------------------------------------------------------------------
	bra.w	loc_8A2B86
; -------------------------------------------------------------------------

loc_8A2B86:
	move.l	#0,$1C(a0)
	moveq	#0,d0
	move.l	#$FFFC0000,d1
	jsr	sub_88FB26
	rts
; -------------------------------------------------------------------------

loc_8A2B9E:
	move.l	#0,$1C(a0)
	moveq	#0,d0
	move.l	#$40000,d1
	jsr	sub_88FB26
	rts
; -------------------------------------------------------------------------

loc_8A2BB6:
	move.l	#0,$1C(a0)
	move.l	#$FFFC0000,d0
	moveq	#0,d1
	jsr	sub_88FB26
	rts
; -------------------------------------------------------------------------

loc_8A2BCE:
	move.l	#0,$1C(a0)
	move.l	#$40000,d0
	moveq	#0,d1
	jsr	sub_88FB26
	rts
; -------------------------------------------------------------------------
unk_8A2BE6:
	dc.b	2
	dc.b	$E
	dc.b	2
	dc.b	$F
	dc.b	2
	dc.b	$10
	dc.b	$80
	dc.b	$FF
	dc.b	1
	dc.b	$10

; =============== S U B R O U T I N E =======================================

