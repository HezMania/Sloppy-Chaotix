Obj2_0220:
	move.b	$28(a6),d0
	bne.s	loc_89B358
	move.b	#1,$28(a6)
	move.w	#$8000,4(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	clr.w	$2E(a6)
	clr.l	$30(a6)
	clr.l	$34(a6)
	move.w	8(a6),$18(a6)
	move.w	$C(a6),$1C(a6)
	moveq	#0,d0
	move.b	$29(a6),d0
	add.b	d0,d0
	move.w	word_89B326(pc,d0.w),$22(a6)
	bra.s	loc_89B358
; -------------------------------------------------------------------------
word_89B326:
	dc.w	$6809
	dc.w	$D209
	dc.w	$8909
	dc.w	$4109
	dc.w	$C809
	dc.w	$B809
	dc.w	$BC09
	dc.w	$8009
	dc.w	$7C09
	dc.w	$8409
	dc.w	$4809
	dc.w	$FC09
	dc.w	$818
	dc.w	$820
	dc.w	$FF09
	dc.w	$F409
	dc.w	$9009
	dc.w	$5009
	dc.w	$6409
	dc.w	$7209
	dc.w	$E409
	dc.w	$D609
	dc.w	$F609
	dc.w	$3809
	dc.w	$3C09
; -------------------------------------------------------------------------

loc_89B358:
	btst	#6,5(a6)
	bne.w	loc_89B3E6
	move.w	$18(a6),d0
	move.w	$1C(a6),d1
	add.w	word_FFE1AE,d0
	add.w	word_FFE1B0,d1
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	moveq	#0,d0
	move.w	word_FFE1AE,d0
	move.w	$2E(a6),d2
	sub.w	d2,d0
	swap	d0
	move.l	d0,$30(a6)
	move.w	word_FFE1AE,$2E(a6)
	moveq	#0,d1
	move.w	word_FFC22E,d1
	move.w	word_FFC230,d2
	sub.w	d2,d1
	add.w	d1,d1
	swap	d1
	move.l	d1,$34(a6)
	movea.w	p1_object,a0
	move.w	#1,d0
	jsr	sub_88F980
	beq.s	loc_89B3C6
	move.l	$30(a6),d0
	move.l	#$20000,d1
	jsr	sub_88FB00

loc_89B3C6:
	movea.w	p2_object,a0
	move.w	#1,d0
	jsr	sub_88F980
	beq.s	loc_89B3E6
	move.l	$30(a6),d0
	move.l	#$20000,d1
	jsr	sub_88FB00

loc_89B3E6:
	jsr	CheckObjOnScreen
	bcc.s	locret_89B3F4
	jsr	DespawnObject

locret_89B3F4:
	rts


; =============== S U B R O U T I N E =======================================


