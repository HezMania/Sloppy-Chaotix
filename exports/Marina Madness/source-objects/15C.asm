Obj2_015C:
	move.b	$28(a6),d0
	bne.s	loc_897480
	move.b	#1,$28(a6)
	move.w	#$8080,4(a6)
	clr.w	$26(a6)
	clr.l	$2C(a6)
	move.l	#$1000100,$3C(a6)
	clr.w	$38(a6)
	move.w	#$1030,$22(a6)
	moveq	#0,d0
	move.b	$29(a6),d0
	add.b	d0,d0
	lea	unk_897504,a0
	move.w	(a0,d0.w),$20(a6)
	add.b	d0,d0
	lea	off_897510,a0
	move.l	(a0,d0.w),$10(a6)
	move.b	#2,$10(a6)

loc_897480:
	move.w	$38(a6),d0
	bne.s	loc_897498
	move.b	$29(a6),d0
	add.b	d0,d0
	add.b	d0,d0
	lea	loc_897528,a0
	jsr	(a0,d0.w)

loc_897498:
	move.w	$38(a6),d0
	beq.s	loc_8974A8
	movea.w	$38(a6),a0
	move.b	$2C(a0),$2C(a6)

loc_8974A8:
	move.b	$2C(a6),d0
	bne.s	loc_8974DE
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

loc_8974DE:
	jsr	sub_896AE4
	jsr	sub_8B18CE
	bcc.s	locret_897502
	move.w	$38(a6),d0
	beq.s	loc_8974FC
	movea.w	$38(a6),a0
	move.b	#1,$2E(a0)

loc_8974FC:
	jsr	DespawnObject

locret_897502:
	rts
; -------------------------------------------------------------------------
unk_897504:
	dc.b	$2B
	dc.b	4
	dc.b	$2B
	dc.b	4
	dc.b	$2B
	dc.b	4
	dc.b	$2B
	dc.b	4
	dc.b	$2B
	dc.b	4
	dc.b	$2B
	dc.b	4
off_897510:
	dc.l	unk_9D9300
	dc.l	unk_9D9300
	dc.l	unk_9D9300
	dc.l	unk_9D9300
	dc.l	unk_9D9300
	dc.l	unk_9D9300
; -------------------------------------------------------------------------

loc_897528:
	bra.w	loc_897540
; -------------------------------------------------------------------------
	bra.w	loc_897570
; -------------------------------------------------------------------------
	bra.w	loc_8975A0
; -------------------------------------------------------------------------
	bra.w	loc_8975D0
; -------------------------------------------------------------------------
	bra.w	loc_897600
; -------------------------------------------------------------------------
	bra.w	loc_897630
; -------------------------------------------------------------------------

loc_897540:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_89756E
	move.w	#$E1A,8(a0)
	move.w	#$600,$C(a0)
	move.w	#$14C,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_89756E:
	rts
; -------------------------------------------------------------------------

loc_897570:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_89759E
	move.w	#$500,8(a0)
	move.w	#$6DA,$C(a0)
	move.w	#$150,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_89759E:
	rts
; -------------------------------------------------------------------------

loc_8975A0:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8975CE
	move.w	#$570,8(a0)
	move.w	#$200,$C(a0)
	move.w	#$14C,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_8975CE:
	rts
; -------------------------------------------------------------------------

loc_8975D0:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8975FE
	move.w	#$580,8(a0)
	move.w	#$57,$C(a0)
	move.w	#$154,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_8975FE:
	rts
; -------------------------------------------------------------------------

loc_897600:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_89762E
	move.w	#$594,8(a0)
	move.w	#$520,$C(a0)
	move.w	#$14C,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_89762E:
	rts
; -------------------------------------------------------------------------

loc_897630:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_89765E
	move.w	#$3A4,8(a0)
	move.w	#$400,$C(a0)
	move.w	#$14C,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_89765E:
	rts

; =============== S U B R O U T I N E =======================================


