Obj2_033C:
	move.b	$28(a6),d0
	bne.s	loc_8A31F2
	move.b	#1,$28(a6)
	move.l	#unk_9D93A0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$6300,$20(a6)
	move.w	#$1080,4(a6)
	move.w	#$2010,$22(a6)
	clr.w	$26(a6)
	clr.w	$2A(a6)
	clr.w	$2C(a6)
	move.b	#$80,$2E(a6)
	move.w	#$80,$30(a6)
	move.w	8(a6),$18(a6)
	move.w	$C(a6),$1A(a6)

loc_8A31F2:
	move.w	$2A(a6),d0
	jsr	loc_8A322A(pc,d0.w)
	move.b	$2E(a6),d2
	jsr	CalcSine
	muls.w	$30(a6),d0
	asl.l	#2,d0
	swap	d0
	add.w	$18(a6),d0
	move.w	d0,8(a6)
	ori.w	#$80,4(a6)
	btst	#6,5(a6)
	beq.s	locret_8A3228
	andi.w	#$FF7F,4(a6)

locret_8A3228:
	rts

; -------------------------------------------------------------------------

loc_8A322A:
	bra.w	loc_8A323A
; -------------------------------------------------------------------------
	bra.w	loc_8A3286
; -------------------------------------------------------------------------
	bra.w	loc_8A32D8
; -------------------------------------------------------------------------
	bra.w	loc_8A332E
; -------------------------------------------------------------------------

loc_8A323A:
	clr.b	$2D(a6)
	movea.w	p1_object,a0
	move.w	#1,d0
	jsr	sub_88F980
	beq.s	loc_8A3252
	addq.b	#1,$2D(a6)

loc_8A3252:
	movea.w	p2_object,a0
	move.w	#1,d0
	jsr	sub_88F980
	beq.s	loc_8A3266
	addq.b	#1,$2D(a6)

loc_8A3266:
	cmpi.b	#2,$2D(a6)
	bne.s	locret_8A3284
	move.w	#4,$2A(a6)
	move.b	#$3C,$2F(a6)
	move.b	#SFX_66,d0
	jsr	PlaySound

locret_8A3284:
	rts
; -------------------------------------------------------------------------

loc_8A3286:
	move.w	8(a6),d0
	move.w	$C(a6),d1
	addq.w	#4,d0
	subi.w	#$1C,d1
	jsr	sub_8A2F5E
	move.w	8(a6),d0
	move.w	$C(a6),d1
	subq.w	#4,d0
	subi.w	#$1C,d1
	jsr	sub_8A2F9A
	subq.b	#1,$2F(a6)
	bne.s	locret_8A32D6
	move.w	#8,$2A(a6)
	moveq	#0,d1
	cmpi.b	#$80,$2E(a6)
	seq	d1
	add.b	d1,d1
	addq.b	#1,d1
	move.b	d1,$2C(a6)
	move.b	#SFX_66,d0
	jsr	PlaySound

locret_8A32D6:
	rts
; -------------------------------------------------------------------------

loc_8A32D8:
	movea.w	p1_object,a0
	move.w	8(a6),d0
	move.w	$C(a6),d1
	addq.w	#4,d0
	subi.w	#$1C,d1
	jsr	sub_88FFEA
	movea.w	p2_object,a0
	move.w	8(a6),d0
	move.w	$C(a6),d1
	subq.w	#4,d0
	subi.w	#$1C,d1
	jsr	sub_88FFEA
	move.b	$2C(a6),d0
	add.b	d0,$2E(a6)
	beq.s	loc_8A3326
	move.b	#SFX_6a,d0
	jsr	PlaySound
	cmpi.b	#$80,$2E(a6)
	beq.s	loc_8A3326

locret_8A3324:
	rts
; -------------------------------------------------------------------------

loc_8A3326:
	move.w	#$C,$2A(a6)
	bra.s	locret_8A3324
; -------------------------------------------------------------------------

loc_8A332E:
	clr.b	$2D(a6)
	move.w	#$4040,$22(a6)
	movea.w	p1_object,a0
	jsr	CheckObjCollision
	bcc.s	loc_8A3348
	addq.b	#1,$2D(a6)

loc_8A3348:
	movea.w	p2_object,a0
	jsr	CheckObjCollision
	bcc.s	loc_8A3358
	addq.b	#1,$2D(a6)

loc_8A3358:
	move.w	#$2010,$22(a6)
	movea.w	p1_object,a0
	move.w	#1,d0
	jsr	sub_88F980
	movea.w	p2_object,a0
	move.w	#1,d0
	jsr	sub_88F980
	tst.b	$2D(a6)
	bne.s	locret_8A3386
	move.w	#0,$2A(a6)

locret_8A3386:
	rts

; =============== S U B R O U T I N E =======================================

