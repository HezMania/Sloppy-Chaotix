Obj2_0004:
	move.b	$28(a6),d0
	bne.s	loc_89F610
	move.b	#1,$28(a6)
	move.w	#$8000,4(a6)
	clr.l	$2A(a6)
	clr.w	$30(a6)
	clr.l	$38(a6)
	clr.w	$3C(a6)
	move.w	time_of_day,$2E(a6)
	andi.w	#7,$2E(a6)
	move.w	$2E(a6),d0
	add.w	d0,d0
	lea	unk_89F69E,a0
	move.w	(a0,d0.w),$30(a6)
	move.w	$2E(a6),d0
	addq.w	#1,d0
	andi.w	#7,d0
	add.w	d0,d0
	move.w	(a0,d0.w),$32(a6)
	jsr	GetObjectState
	andi.b	#$F0,d0
	beq.s	loc_89F610
	move.w	#8,$2A(a6)
	move.b	#1,$2C(a6)

loc_89F610:
	move.w	$38(a6),d0
	bne.s	loc_89F61C
	jsr	sub_89F75C

loc_89F61C:
	move.w	$3A(a6),d0
	bne.s	loc_89F628
	jsr	sub_89F6F8

loc_89F628:
	move.w	$3C(a6),d0
	bne.s	loc_89F634
	jsr	sub_89F72A

loc_89F634:
	move.w	$2A(a6),d0
	jsr	loc_89F692(pc,d0.w)
	jsr	CheckObjOnScreen
	bcc.s	locret_89F690
	move.b	$2C(a6),d0
	beq.s	loc_89F65A
	jsr	GetObjectState
	ori.b	#$10,d0
	jsr	SetObjectState

loc_89F65A:
	tst.w	$38(a6)
	beq.s	loc_89F66A
	movea.w	$38(a6),a0
	move.b	#1,$2E(a0)

loc_89F66A:
	tst.w	$3A(a6)
	beq.s	loc_89F67A
	movea.w	$3A(a6),a0
	move.b	#1,$2C(a0)

loc_89F67A:
	tst.w	$3C(a6)
	beq.s	loc_89F68A
	movea.w	$3C(a6),a0
	move.b	#1,$2C(a0)

loc_89F68A:
	jsr	DespawnObject

locret_89F690:
	rts
; -------------------------------------------------------------------------

loc_89F692:
	bra.w	loc_89F6AE
; -------------------------------------------------------------------------
	bra.w	loc_89F6DE
; -------------------------------------------------------------------------
	bra.w	locret_89F6F6
; -------------------------------------------------------------------------
unk_89F69E:
	dc.b	$E0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	$40
	dc.b	0
	dc.b	$60
	dc.b	0
	dc.b	$80
	dc.b	0
	dc.b	$A0
	dc.b	0
	dc.b	$C0
	dc.b	0
; -------------------------------------------------------------------------

loc_89F6AE:
	btst	#5,byte_FFC21D
	beq.s	loc_89F6C6
	move.w	$38(a6),d0
	beq.s	loc_89F6C6
	movea.w	$38(a6),a0
	move.b	$2C(a0),$2C(a6)

loc_89F6C6:
	move.b	$2C(a6),d0
	beq.s	locret_89F6DC
	move.w	#4,$2A(a6)
	addq.w	#1,time_of_day
	jsr	sub_89FA74

locret_89F6DC:
	rts
; -------------------------------------------------------------------------

loc_89F6DE:
	addi.w	#$10,$30(a6)
	move.w	$32(a6),d0
	cmp.w	$30(a6),d0
	bne.s	locret_89F6F4
	move.w	#8,$2A(a6)

locret_89F6F4:
	rts
; -------------------------------------------------------------------------

locret_89F6F6:
	rts

; =============== S U B R O U T I N E =======================================


sub_89F6F8:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_89F728
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#0,6(a0)
	move.w	#0,$28(a0)
	move.b	#0,$2C(a0)
	move.w	a0,$3A(a6)
	move.w	a6,$30(a0)

locret_89F728:
	rts


; =============== S U B R O U T I N E =======================================


sub_89F72A:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_89F75A
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#$24C,6(a0)
	move.w	#0,$28(a0)
	move.b	#0,$2C(a0)
	move.w	a0,$3C(a6)
	move.w	a6,$30(a0)

locret_89F75A:
	rts


; =============== S U B R O U T I N E =======================================


sub_89F75C:
	moveq	#0,d0
	move.b	$29(a6),d0
	add.w	d0,d0
	add.w	d0,d0
	jsr	loc_89F76C(pc,d0.w)
	rts

; -------------------------------------------------------------------------

loc_89F76C:
	bra.w	loc_89F780
; -------------------------------------------------------------------------
	bra.w	loc_89F7B4
; -------------------------------------------------------------------------
	bra.w	loc_89F7E8
; -------------------------------------------------------------------------
	bra.w	loc_89F81C
; -------------------------------------------------------------------------
	bra.w	loc_89F850
; -------------------------------------------------------------------------

loc_89F780:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_89F7B2
	move.w	#$790,8(a0)
	move.w	#$A80,$C(a0)
	move.w	#$240,6(a0)
	move.w	#0,$28(a0)
	move.b	#0,$2C(a0)
	move.b	#0,$2E(a0)
	move.w	a0,$38(a6)

locret_89F7B2:
	rts
; -------------------------------------------------------------------------

loc_89F7B4:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_89F7E6
	move.w	#$900,8(a0)
	move.w	#$876,$C(a0)
	move.w	#$248,6(a0)
	move.w	#0,$28(a0)
	move.b	#0,$2C(a0)
	move.b	#0,$2E(a0)
	move.w	a0,$38(a6)

locret_89F7E6:
	rts
; -------------------------------------------------------------------------

loc_89F7E8:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_89F81A
	move.w	#$5EA,8(a0)
	move.w	#$E80,$C(a0)
	move.w	#$23C,6(a0)
	move.w	#0,$28(a0)
	move.b	#0,$2C(a0)
	move.b	#0,$2E(a0)
	move.w	a0,$38(a6)

locret_89F81A:
	rts
; -------------------------------------------------------------------------

loc_89F81C:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_89F84E
	move.w	#$900,8(a0)
	move.w	#$CE4,$C(a0)
	move.w	#$244,6(a0)
	move.w	#0,$28(a0)
	move.b	#0,$2C(a0)
	move.b	#0,$2E(a0)
	move.w	a0,$38(a6)

locret_89F84E:
	rts
; -------------------------------------------------------------------------

loc_89F850:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_89F882
	move.w	#$41A,8(a0)
	move.w	#$E00,$C(a0)
	move.w	#$240,6(a0)
	move.w	#0,$28(a0)
	move.b	#0,$2C(a0)
	move.b	#0,$2E(a0)
	move.w	a0,$38(a6)

locret_89F882:
	rts
; -------------------------------------------------------------------------

