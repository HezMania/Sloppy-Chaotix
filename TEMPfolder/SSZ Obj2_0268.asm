Obj2_0268:
	move.b	$28(a6),d0
	bne.s	loc_8A0246
	move.b	#1,$28(a6)
	move.l	#unk_9D8F2C,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$6600,$20(a6)
	move.w	#$1080,4(a6)
	move.w	#0,$26(a6)
	move.w	#$2020,$22(a6)
	clr.w	$26(a6)
	clr.l	$2A(a6)
	clr.w	$2E(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	move.w	8(a6),$34(a6)
	move.w	$C(a6),$36(a6)
	clr.w	$3C(a6)

loc_8A0246:
	move.w	$2A(a6),d0
	jsr	loc_8A026E(pc,d0.w)
	move.w	$34(a6),d0
	move.w	$36(a6),d1
	jsr	sub_89B844
	bcc.s	locret_8A026C
	jsr	CheckObjOnScreen
	bcc.s	locret_8A026C
	jsr	DespawnObject

locret_8A026C:
	rts
; -------------------------------------------------------------------------

loc_8A026E:
	bra.w	loc_8A0286
; -------------------------------------------------------------------------
	bra.w	loc_8A02B0
; -------------------------------------------------------------------------
	bra.w	loc_8A0352
; -------------------------------------------------------------------------
	bra.w	loc_8A0392
; -------------------------------------------------------------------------
	bra.w	loc_8A03EA
; -------------------------------------------------------------------------
	bra.w	locret_8A0478
; -------------------------------------------------------------------------

loc_8A0286:
	movea.w	p1_object,a0
	moveq	#3,d0
	jsr	sub_88F980
	beq.s	loc_8A029A
	move.w	#4,$2A(a6)

loc_8A029A:
	movea.w	p2_object,a0
	moveq	#3,d0
	jsr	sub_88F980
	beq.s	locret_8A02AE
	move.w	#4,$2A(a6)

locret_8A02AE:
	rts
; -------------------------------------------------------------------------

loc_8A02B0:
	addq.w	#1,$3C(a6)
	cmpi.w	#$1E,$3C(a6)
	bne.s	loc_8A02CA
	clr.w	$3C(a6)
	move.b	#SFX_BELL,d0
	jsr	PlaySound

loc_8A02CA:
	movea.w	p1_object,a0
	moveq	#3,d0
	jsr	sub_88F980
	movea.w	p2_object,a0
	moveq	#3,d0
	jsr	sub_88F980
	lea	unk_8A0324,a0
	lea	off_8A0310,a1
	jsr	sub_89BA24
	cmpi.b	#$FF,d7
	bne.s	locret_8A030E
	move.w	#8,$2A(a6)
	move.l	#unk_9D8F24,$10(a6)
	move.b	#1,$10(a6)

locret_8A030E:
	rts
; -------------------------------------------------------------------------
off_8A0310:
	dc.l	unk_9D8F2C
	dc.l	unk_9D8F38
	dc.l	unk_9D8F44
	dc.l	unk_9D8F50
	dc.l	unk_9D8F5C
unk_8A0324:
	dc.b	8
	dc.b	0
	dc.b	8
	dc.b	1
	dc.b	8
	dc.b	2
	dc.b	8
	dc.b	1
	dc.b	8
	dc.b	0
	dc.b	8
	dc.b	3
	dc.b	8
	dc.b	4
	dc.b	8
	dc.b	3
	dc.b	8
	dc.b	0
	dc.b	8
	dc.b	1
	dc.b	8
	dc.b	2
	dc.b	8
	dc.b	1
	dc.b	8
	dc.b	0
	dc.b	8
	dc.b	3
	dc.b	8
	dc.b	4
	dc.b	8
	dc.b	3
	dc.b	8
	dc.b	0
	dc.b	8
	dc.b	1
	dc.b	$A
	dc.b	0
	dc.b	8
	dc.b	3
	dc.b	$A
	dc.b	0
	dc.b	$80
	dc.b	$FF
	dc.b	1
	dc.b	0
; -------------------------------------------------------------------------

loc_8A0352:
	addi.l	#$3800,$1C(a6)
	move.w	$1C(a6),d0
	cmpi.w	#$F,d0
	bcs.s	loc_8A036C
	move.l	#$F0000,$1C(a6)

loc_8A036C:
	move.l	$1C(a6),d0
	add.l	$C(a6),d0
	move.l	d0,$C(a6)
	movea.w	p1_object,a0
	jsr	CheckObjCollision
	bcc.s	locret_8A0390
	move.w	#$C,$2A(a6)
	move.b	#$2D,$2D(a6)

locret_8A0390:
	rts
; -------------------------------------------------------------------------

loc_8A0392:
	movea.w	p1_object,a0
	move.w	8(a6),d0
	move.w	$C(a6),d1
	jsr	sub_88FFA2
	movea.w	p2_object,a0
	move.w	8(a6),d0
	move.w	$C(a6),d1
	jsr	sub_88FFA2
	addi.l	#$3800,$1C(a6)
	move.w	$1C(a6),d0
	cmpi.w	#$F,d0
	bcs.s	loc_8A03D0
	move.l	#$F0000,$1C(a6)

loc_8A03D0:
	move.l	$1C(a6),d0
	add.l	$C(a6),d0
	move.l	d0,$C(a6)
	subq.b	#1,$2D(a6)
	bne.s	locret_8A03E8
	move.w	#$10,$2A(a6)

locret_8A03E8:
	rts
; -------------------------------------------------------------------------

loc_8A03EA:
	movea.w	p1_object,a0
	move.w	8(a6),d0
	move.w	$C(a6),d1
	jsr	sub_88FFA2
	movea.w	p2_object,a0
	move.w	8(a6),d0
	move.w	$C(a6),d1
	jsr	sub_88FFA2
	addi.l	#$3800,$1C(a6)
	move.w	$1C(a6),d0
	cmpi.w	#$F,d0
	bcs.s	loc_8A0428
	move.l	#$F0000,$1C(a6)

loc_8A0428:
	move.l	$1C(a6),d0
	add.l	$C(a6),d0
	move.l	d0,$C(a6)
	move.w	8(a6),d0
	move.w	$C(a6),d1
	addi.w	#$20,d1
	moveq	#0,d4
	jsr	sub_8F51E0
	beq.s	locret_8A0476
	subi.w	#$20,d1
	move.w	d1,$C(a6)
	move.w	#$14,$2A(a6)
	andi.w	#$FF7F,4(a6)
	jsr	sub_8A047A
	clr.l	$18(a6)
	clr.l	$1C(a6)
	move.b	#SFX_BOMB_DROP,d0
	jsr	PlaySound

locret_8A0476:
	rts
; -------------------------------------------------------------------------

locret_8A0478:
	rts

; =============== S U B R O U T I N E =======================================


sub_8A047A:
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	locret_8A04BE
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.b	#$2C,6(a0)
	move.w	#0,$28(a0)
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	locret_8A04BE
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.b	#$2C,6(a0)
	move.w	#1,$28(a0)

locret_8A04BE:
	rts

; -------------------------------------------------------------------------
