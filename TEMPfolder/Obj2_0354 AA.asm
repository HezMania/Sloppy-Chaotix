Obj2_0354:
	move.b	$28(a6),d0
	bne.s	loc_897B4E
	move.b	#1,$28(a6)
	move.w	#$8080,4(a6)
	clr.w	$26(a6)
	clr.l	$2C(a6)
	move.l	#$1000100,$3C(a6)
	clr.w	$38(a6)
	move.w	#$1040,$22(a6)
	moveq	#0,d0
	move.b	$29(a6),d0
	add.b	d0,d0
	lea	unk_897BD2,a0
	move.w	(a0,d0.w),$20(a6)
	add.b	d0,d0
	lea	off_897BDA,a0
	move.l	(a0,d0.w),$10(a6)
	move.b	#2,$10(a6)

loc_897B4E:
	move.w	$38(a6),d0
	bne.s	loc_897B66
	move.b	$29(a6),d0
	add.b	d0,d0
	add.b	d0,d0
	lea	loc_897BEA,a0
	jsr	(a0,d0.w)

loc_897B66:
	move.w	$38(a6),d0
	beq.s	loc_897B76
	movea.w	$38(a6),a0
	move.b	$2C(a0),$2C(a6)

loc_897B76:
	move.b	$2C(a6),d0
	bne.s	loc_897BAC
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

loc_897BAC:
	jsr	sub_896AE4
	jsr	sub_8B18CE
	bcc.s	locret_897BD0
	move.w	$38(a6),d0
	beq.s	loc_897BCA
	movea.w	$38(a6),a0
	move.b	#1,$2E(a0)

loc_897BCA:
	jsr	DespawnObject

locret_897BD0:
	rts

; -------------------------------------------------------------------------
unk_897BD2:
	dc.b	$29
	dc.b	0
	dc.b	$29
	dc.b	0
	dc.b	$29
	dc.b	0
	dc.b	$29
	dc.b	0
off_897BDA:
	dc.l	unk_9D9318
	dc.l	unk_9D9318
	dc.l	unk_9D9318
	dc.l	unk_9D9318
; -------------------------------------------------------------------------

loc_897BEA:
	bra.w	loc_897BFA
; -------------------------------------------------------------------------
	bra.w	loc_897C2A
; -------------------------------------------------------------------------
	bra.w	loc_897C5A
; -------------------------------------------------------------------------
	bra.w	loc_897C8A
; -------------------------------------------------------------------------

loc_897BFA:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_897C28
	move.w	#$870,8(a0)
	move.w	#$B00,$C(a0)
	move.w	#$14C,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_897C28:
	rts
; -------------------------------------------------------------------------

loc_897C2A:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_897C58
	move.w	#$7D0,8(a0)
	move.w	#$880,$C(a0)
	move.w	#$14C,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_897C58:
	rts
; -------------------------------------------------------------------------

loc_897C5A:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_897C88
	move.w	#$8D0,8(a0)
	move.w	#$D80,$C(a0)
	move.w	#$14C,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_897C88:
	rts
; -------------------------------------------------------------------------

loc_897C8A:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_897CB8
	move.w	#$2D0,8(a0)
	move.w	#$E80,$C(a0)
	move.w	#$14C,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_897CB8:
	rts

; =============== S U B R O U T I N E =======================================


