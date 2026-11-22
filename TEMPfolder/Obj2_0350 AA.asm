Obj2_0350:
	move.b	$28(a6),d0
	bne.s	loc_8977F8
	move.b	#1,$28(a6)
	move.w	#$8080,4(a6)
	clr.w	$26(a6)
	clr.l	$2C(a6)
	move.l	#$1000100,$3C(a6)
	clr.w	$38(a6)
	move.w	#$1020,$22(a6)
	moveq	#0,d0
	move.b	$29(a6),d0
	add.b	d0,d0
	lea	unk_89787C,a0
	move.w	(a0,d0.w),$20(a6)
	add.b	d0,d0
	lea	off_897892,a0
	move.l	(a0,d0.w),$10(a6)
	move.b	#2,$10(a6)

loc_8977F8:
	move.w	$38(a6),d0
	bne.s	loc_897810
	move.b	$29(a6),d0
	add.b	d0,d0
	add.b	d0,d0
	lea	loc_8978BE,a0
	jsr	(a0,d0.w)

loc_897810:
	move.w	$38(a6),d0
	beq.s	loc_897820
	movea.w	$38(a6),a0
	move.b	$2C(a0),$2C(a6)

loc_897820:
	move.b	$2C(a6),d0
	bne.s	loc_897856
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

loc_897856:
	jsr	sub_896AE4
	jsr	sub_8B18CE
	bcc.s	locret_89787A
	move.w	$38(a6),d0
	beq.s	loc_897874
	movea.w	$38(a6),a0
	move.b	#1,$2E(a0)

loc_897874:
	jsr	DespawnObject

locret_89787A:
	rts

; -------------------------------------------------------------------------
unk_89787C:
	dc.b	$29
	dc.b	0
	dc.b	$29
	dc.b	0
	dc.b	$29
	dc.b	0
	dc.b	$29
	dc.b	0
	dc.b	$29
	dc.b	0
	dc.b	$29
	dc.b	0
	dc.b	$29
	dc.b	0
	dc.b	$29
	dc.b	0
	dc.b	$29
	dc.b	0
	dc.b	$29
	dc.b	0
	dc.b	$29
	dc.b	0
off_897892:
	dc.l	unk_9D9308
	dc.l	unk_9D9308
	dc.l	unk_9D9308
	dc.l	unk_9D9308
	dc.l	unk_9D9308
	dc.l	unk_9D9308
	dc.l	unk_9D9308
	dc.l	unk_9D9308
	dc.l	unk_9D9308
	dc.l	unk_9D9308
	dc.l	unk_9D9308
; -------------------------------------------------------------------------

loc_8978BE:
	bra.w	loc_8978EA
; -------------------------------------------------------------------------
	bra.w	loc_89791A
; -------------------------------------------------------------------------
	bra.w	loc_89794A
; -------------------------------------------------------------------------
	bra.w	loc_89797A
; -------------------------------------------------------------------------
	bra.w	loc_8979AA
; -------------------------------------------------------------------------
	bra.w	loc_8979DA
; -------------------------------------------------------------------------
	bra.w	loc_897A0A
; -------------------------------------------------------------------------
	bra.w	loc_897A3A
; -------------------------------------------------------------------------
	bra.w	loc_897A6A
; -------------------------------------------------------------------------
	bra.w	loc_897A9A
; -------------------------------------------------------------------------
	bra.w	loc_897ACA
; -------------------------------------------------------------------------

loc_8978EA:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_897918
	move.w	#$180,8(a0)
	move.w	#$A30,$C(a0)
	move.w	#$150,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_897918:
	rts
; -------------------------------------------------------------------------

loc_89791A:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_897948
	move.w	#$700,8(a0)
	move.w	#$DD0,$C(a0)
	move.w	#$154,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_897948:
	rts
; -------------------------------------------------------------------------

loc_89794A:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_897978
	move.w	#$280,8(a0)
	move.w	#$990,$C(a0)
	move.w	#$150,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_897978:
	rts
; -------------------------------------------------------------------------

loc_89797A:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8979A8
	move.w	#$6F0,8(a0)
	move.w	#$880,$C(a0)
	move.w	#$14C,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_8979A8:
	rts
; -------------------------------------------------------------------------

loc_8979AA:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8979D8
	move.w	#$A70,8(a0)
	move.w	#$400,$C(a0)
	move.w	#$14C,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_8979D8:
	rts
; -------------------------------------------------------------------------

loc_8979DA:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_897A08
	move.w	#$640,8(a0)
	move.w	#$940,$C(a0)
	move.w	#$14C,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_897A08:
	rts
; -------------------------------------------------------------------------

loc_897A0A:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_897A38
	move.w	#$5A0,8(a0)
	move.w	#$800,$C(a0)
	move.w	#$14C,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_897A38:
	rts
; -------------------------------------------------------------------------

loc_897A3A:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_897A68
	move.w	#$480,8(a0)
	move.w	#$E10,$C(a0)
	move.w	#$154,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_897A68:
	rts
; -------------------------------------------------------------------------

loc_897A6A:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_897A98
	move.w	#$900,8(a0)
	move.w	#$D10,$C(a0)
	move.w	#$154,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_897A98:
	rts
; -------------------------------------------------------------------------

loc_897A9A:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_897AC8
	move.w	#$D80,8(a0)
	move.w	#$A90,$C(a0)
	move.w	#$150,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_897AC8:
	rts
; -------------------------------------------------------------------------

loc_897ACA:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_897AF8
	move.w	#$A40,8(a0)
	move.w	#$340,$C(a0)
	move.w	#$14C,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_897AF8:
	rts

; =============== S U B R O U T I N E =======================================


