Obj2_0320:
	move.b	$28(a6),d0
	bne.s	loc_8A22EC
	move.b	#1,$28(a6)
	move.l	#unk_8A2664,$10(a6)
	move.b	#2,$10(a6)
	move.w	#$2A00,$20(a6)
	move.w	#$880,4(a6)
	move.w	#$808,$22(a6)
	clr.l	$18(a6)
	clr.l	$18(a6)
	clr.w	$26(a6)
	clr.l	$2A(a6)
	clr.l	$2E(a6)
	move.w	8(a6),$34(a6)
	move.w	$C(a6),$36(a6)
	clr.w	$38(a6)
	move.w	#$80,$2E(a6)
	move.l	#$400040,$3C(a6)

loc_8A22EC:
	move.w	$2A(a6),d0
	lea	loc_8A23BA,a0
	jsr	(a0,d0.w)
	move.b	#1,$10(a6)
	cmpi.w	#$100,$3C(a6)
	beq.s	loc_8A2318
	addq.w	#1,$3C(a6)
	move.w	$3C(a6),$3E(a6)
	move.b	#2,$10(a6)

loc_8A2318:
	move.b	$10(a6),d0
	subq.b	#1,d0
	bne.s	loc_8A2332
	subi.w	#$20,$C(a6)
	jsr	sub_8A30A6
	addi.w	#$20,$C(a6)

loc_8A2332:
	move.b	$2D(a6),d0
	beq.s	loc_8A238A
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8A235A
	move.b	#$48,6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#0,$28(a0)

loc_8A235A:
	jsr	sub_8A3160
	addi.l	#$64,score
	move.b	#SFX_BREAK_2,d0
	jsr	PlaySound
	tst.w	$38(a6)
	beq.s	loc_8A2382
	movea.w	$38(a6),a1
	move.b	#1,$2D(a1)

loc_8A2382:
	jsr	sub_8B188A
	rts
; -------------------------------------------------------------------------

loc_8A238A:
	move.w	$34(a6),d0
	move.w	$36(a6),d1
	jsr	sub_89B844
	bcc.s	locret_8A23B8
	jsr	CheckObjOnScreen
	bcc.s	locret_8A23B8
	tst.w	$38(a6)
	beq.s	loc_8A23B2
	movea.w	$38(a6),a1
	move.b	#1,$2D(a1)

loc_8A23B2:
	jsr	DespawnObject

locret_8A23B8:
	rts

; -------------------------------------------------------------------------

loc_8A23BA:
	bra.w	loc_8A23CE
; -------------------------------------------------------------------------
	bra.w	loc_8A24AC
; -------------------------------------------------------------------------
	bra.w	loc_8A24F2
; -------------------------------------------------------------------------
	bra.w	loc_8A252C
; -------------------------------------------------------------------------
	bra.w	loc_8A25EC
; -------------------------------------------------------------------------

loc_8A23CE:
	movea.w	p1_object,a0
	move.w	8(a6),d0
	move.w	$C(a6),d1
	move.w	8(a0),d2
	move.w	$C(a0),d3
	subi.w	#$20,d3
	jsr	GetPointDistance
	add.w	d4,d4
	add.w	d4,d4
	lea	sub_8A122C,a0
	jsr	(a0,d4.w)
	move.l	$18(a6),d1
	bmi.s	loc_8A2410
	cmpi.l	#$30000,d1
	bcs.s	loc_8A241E
	move.l	#$30000,d1
	bra.s	loc_8A241E
; -------------------------------------------------------------------------

loc_8A2410:
	cmpi.l	#-$30000,d1
	bcc.s	loc_8A241E
	move.l	#-$30000,d1

loc_8A241E:
	move.l	d1,$18(a6)
	move.l	$1C(a6),d1
	bmi.s	loc_8A2438
	cmpi.l	#$30000,d1
	bcs.s	loc_8A2446
	move.l	#$30000,d1
	bra.s	loc_8A2446
; -------------------------------------------------------------------------

loc_8A2438:
	cmpi.l	#-$30000,d1
	bcc.s	loc_8A2446
	move.l	#-$30000,d1

loc_8A2446:
	move.l	d1,$1C(a6)
	move.l	$18(a6),d0
	add.l	8(a6),d0
	move.l	d0,8(a6)
	move.l	$1C(a6),d0
	add.l	$C(a6),d0
	move.l	d0,$C(a6)
	lea	unk_8A264E,a0
	lea	off_8A2658,a1
	jsr	sub_89BA24
	movea.w	p1_object,a0
	move.w	8(a0),d0
	sub.w	8(a6),d0
	bpl.s	loc_8A2484
	neg.w	d0

loc_8A2484:
	move.w	$C(a0),d1
	sub.w	$C(a6),d1
	bpl.s	loc_8A2490
	neg.w	d1

loc_8A2490:
	add.w	d0,d1
	cmpi.w	#$10,d1
	bcc.s	locret_8A24AA
	move.w	#4,$2A(a6)
	move.w	#$B4,$2E(a6)
	jsr	sub_8A2620

locret_8A24AA:
	rts
; -------------------------------------------------------------------------

loc_8A24AC:
	movea.w	p1_object,a0
	move.w	8(a0),8(a6)
	move.w	$C(a0),$C(a6)
	lea	unk_8A264E,a0
	lea	off_8A2658,a1
	jsr	sub_89BA24
	subq.w	#1,$2E(a6)
	bne.s	locret_8A24F0
	move.w	#8,$2A(a6)
	move.w	#$B4,$2E(a6)
	tst.w	$38(a6)
	beq.s	locret_8A24F0
	movea.w	$38(a6),a0
	move.w	#4,$2A(a0)

locret_8A24F0:
	rts
; -------------------------------------------------------------------------

loc_8A24F2:
	movea.w	p1_object,a0
	move.w	8(a0),8(a6)
	move.w	$C(a0),$C(a6)
	subq.w	#1,$2E(a6)
	bne.s	locret_8A252A
	move.w	#$C,$2A(a6)
	move.w	#$5DC,$2E(a6)
	tst.w	$38(a6)
	beq.s	locret_8A252A
	movea.w	$38(a6),a0
	move.w	#8,$2A(a0)
	move.w	#$5A,$30(a6)

locret_8A252A:
	rts
; -------------------------------------------------------------------------

loc_8A252C:
	subq.w	#1,$30(a6)
	bne.s	loc_8A254C
	move.w	rings,d0
	beq.s	loc_8A254C
	subq.w	#1,rings
	move.w	#$5A,$30(a6)
	move.b	#SFX_RING_LEFT,d0
	jsr	PlaySound

loc_8A254C:
	moveq	#0,d0
	movea.w	p1_object,a0
	move.b	$2A(a0),d0
	andi.b	#$F0,d0
	lsr.l	#4,d0
	add.w	d0,d0
	add.w	d0,d0
	move.l	off_8A25AC(pc,d0.w),$10(a6)
	move.b	#1,$10(a6)
	move.w	8(a0),8(a6)
	move.w	$C(a0),$C(a6)
	subq.w	#1,$2E(a6)
	bne.s	locret_8A25AA
	move.w	#$10,$2A(a6)
	clr.w	$26(a6)
	move.w	#$B4,$2E(a6)
	tst.w	$38(a6)
	beq.s	loc_8A259E
	movea.w	$38(a6),a0
	move.w	#$C,$2A(a0)

loc_8A259E:
	move.l	#$40000,$18(a6)
	clr.l	$1C(a6)

locret_8A25AA:
	rts
; -------------------------------------------------------------------------
off_8A25AC:
	dc.l	unk_8A2670
	dc.l	unk_8A2674
	dc.l	unk_8A2674
	dc.l	unk_8A2678
	dc.l	unk_8A2678
	dc.l	unk_8A267C
	dc.l	unk_8A267C
	dc.l	unk_8A2680
	dc.l	unk_8A2680
	dc.l	unk_8A2684
	dc.l	unk_8A2684
	dc.l	unk_8A2688
	dc.l	unk_8A2688
	dc.l	unk_8A268C
	dc.l	unk_8A268C
	dc.l	unk_8A2670
; -------------------------------------------------------------------------

loc_8A25EC:
	subi.l	#$2000,$1C(a6)
	move.l	$18(a6),d0
	add.l	8(a6),d0
	move.l	d0,8(a6)
	move.l	$1C(a6),d0
	add.l	$C(a6),d0
	move.l	d0,$C(a6)
	lea	unk_8A264E,a0
	lea	off_8A2658,a1
	jsr	sub_89BA24
	rts

; =============== S U B R O U T I N E =======================================


sub_8A2620:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8A264C
	movea.w	p1_object,a1
	move.w	8(a1),8(a0)
	move.w	$C(a1),$C(a0)
	move.w	#$2C4,6(a0)
	clr.w	$28(a0)
	clr.w	$2C(a0)
	move.w	a0,$38(a6)

locret_8A264C:
	rts

; -------------------------------------------------------------------------
unk_8A264E:
	dc.b	5
	dc.b	0
	dc.b	5
	dc.b	1
	dc.b	5
	dc.b	2
	dc.b	$81
	dc.b	0
	dc.b	1
	dc.b	0
off_8A2658:
	dc.l	unk_8A2664
	dc.l	unk_8A2668
	dc.l	unk_8A266C
unk_8A2664:
	dc.b	$DC
	dc.b	1
	dc.b	$11
	dc.b	$80
unk_8A2668:
	dc.b	$DC
	dc.b	1
	dc.b	$12
	dc.b	$80
unk_8A266C:
	dc.b	$DC
	dc.b	1
	dc.b	$13
	dc.b	$80
unk_8A2670:
	dc.b	$DC
	dc.b	1
	dc.b	$11
	dc.b	$80
unk_8A2674:
	dc.b	$E3
	dc.b	$1A
	dc.b	$14
	dc.b	$81
unk_8A2678:
	dc.b	$FF
	dc.b	$24
	dc.b	$15
	dc.b	$81
unk_8A267C:
	dc.b	$1D
	dc.b	$1A
	dc.b	$14
	dc.b	$83
unk_8A2680:
	dc.b	$24
	dc.b	$FF
	dc.b	$11
	dc.b	$82
unk_8A2684:
	dc.b	$1D
	dc.b	$E6
	dc.b	$14
	dc.b	$82
unk_8A2688:
	dc.b	$FF
	dc.b	$DC
	dc.b	$15
	dc.b	$80
unk_8A268C:
	dc.b	$E3
	dc.b	$E6
	dc.b	$14
	dc.b	$80

; =============== S U B R O U T I N E =======================================

