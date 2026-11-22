Obj2_0144:
	move.b	$28(a6),d0
	bne.s	loc_89865C
	move.b	#1,$28(a6)
	move.w	#$8080,4(a6)
	clr.w	$26(a6)
	clr.w	$2A(a6)
	moveq	#0,d0
	move.b	$29(a6),d0
	add.b	d0,d0
	lea	unk_8986C8,a0
	move.w	(a0,d0.w),$22(a6)
	lea	unk_8986DA,a0
	move.w	(a0,d0.w),$20(a6)
	add.b	d0,d0
	lea	off_8986A4,a0
	move.l	(a0,d0.w),$10(a6)
	move.b	#1,$10(a6)
	move.w	#0,$2C(a6)
	clr.w	$38(a6)

loc_89865C:
	move.w	$38(a6),d0
	bne.s	loc_898670
	moveq	#0,d0
	move.b	$29(a6),d0
	add.w	d0,d0
	add.w	d0,d0
	jsr	loc_8986EC(pc,d0.w)

loc_898670:
	move.w	$2A(a6),d0
	jsr	loc_898698(pc,d0.w)
	jsr	sub_8B18CE
	bcc.s	locret_898696
	move.w	$38(a6),d0
	beq.s	loc_898690
	movea.w	$38(a6),a0
	move.b	#1,$2E(a0)

loc_898690:
	jsr	DespawnObject

locret_898696:
	rts
; -------------------------------------------------------------------------

loc_898698:
	bra.w	loc_898710
; -------------------------------------------------------------------------
	bra.w	loc_898756
; -------------------------------------------------------------------------
	bra.w	loc_898774
; -------------------------------------------------------------------------
off_8986A4:
	dc.l	unk_9D9198
	dc.l	unk_9D9198
	dc.l	unk_9D9198
	dc.l	unk_9D9198
	dc.l	unk_9D9198
	dc.l	unk_9D91D0
	dc.l	unk_9D91D0
	dc.l	unk_9D91D0
	dc.l	unk_9D91D0
unk_8986C8:
	dc.b	$40
	dc.b	$10
	dc.b	$40
	dc.b	$10
	dc.b	$40
	dc.b	$10
	dc.b	$40
	dc.b	$10
	dc.b	$40
	dc.b	$10
	dc.b	$40
	dc.b	$10
	dc.b	$40
	dc.b	$10
	dc.b	$40
	dc.b	$10
	dc.b	$40
	dc.b	$10
unk_8986DA:
	dc.b	$28
	dc.b	0
	dc.b	$28
	dc.b	0
	dc.b	$28
	dc.b	0
	dc.b	$28
	dc.b	0
	dc.b	$28
	dc.b	0
	dc.b	$60
	dc.b	0
	dc.b	$60
	dc.b	0
	dc.b	$60
	dc.b	0
	dc.b	$60
	dc.b	0
; -------------------------------------------------------------------------

loc_8986EC:
	bra.w	loc_898782
; -------------------------------------------------------------------------
	bra.w	loc_8987B2
; -------------------------------------------------------------------------
	bra.w	loc_8987E2
; -------------------------------------------------------------------------
	bra.w	loc_898812
; -------------------------------------------------------------------------
	bra.w	loc_898842
; -------------------------------------------------------------------------
	bra.w	loc_898872
; -------------------------------------------------------------------------
	bra.w	loc_8988A2
; -------------------------------------------------------------------------
	bra.w	loc_8988D2
; -------------------------------------------------------------------------
	bra.w	loc_898902
; -------------------------------------------------------------------------

loc_898710:
	move.w	$38(a6),d0
	beq.s	loc_898726
	movea.w	$38(a6),a0
	move.b	$2D(a0),d0
	beq.s	loc_898726
	move.b	#1,$2C(a6)

loc_898726:
	movea.w	p1_object,a0
	move.w	#1,d0
	jsr	sub_88F980
	movea.w	p2_object,a0
	move.w	#1,d0
	jsr	sub_88F980
	move.b	$2C(a6),d0
	beq.s	locret_898754
	move.w	#4,$2A(a6)
	move.b	#3,$10(a6)

locret_898754:
	rts
; -------------------------------------------------------------------------

loc_898756:
	andi.w	#$FF7F,4(a6)
	move.b	#1,$10(a6)
	move.b	#SFX_31,d0
	jsr	PlaySound
	move.w	#8,$2A(a6)
	rts
; -------------------------------------------------------------------------

loc_898774:
	andi.w	#$FF7F,4(a6)
	move.b	#1,$10(a6)
	rts
; -------------------------------------------------------------------------

loc_898782:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8987B0
	move.w	#$8BB,8(a0)
	move.w	#$A10,$C(a0)
	move.w	#$188,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_8987B0:
	rts
; -------------------------------------------------------------------------

loc_8987B2:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8987E0
	move.w	#$8BB,8(a0)
	move.w	#$A10,$C(a0)
	move.w	#$188,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_8987E0:
	rts
; -------------------------------------------------------------------------

loc_8987E2:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_898810
	move.w	#$870,8(a0)
	move.w	#$A10,$C(a0)
	move.w	#$188,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_898810:
	rts
; -------------------------------------------------------------------------

loc_898812:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_898840
	move.w	#$8C5,8(a0)
	move.w	#$9B0,$C(a0)
	move.w	#$188,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_898840:
	rts
; -------------------------------------------------------------------------

loc_898842:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_898870
	move.w	#$8C0,8(a0)
	move.w	#$790,$C(a0)
	move.w	#$188,6(a0)
	move.w	#0,$28(a0)
	clr.w	$2C(a0)
	clr.b	$2E(a0)
	move.w	a0,$38(a6)

locret_898870:
	rts
; -------------------------------------------------------------------------

loc_898872:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8988A0
	move.w	#$8F0,8(a0)
	move.w	#$660,$C(a0)
	move.w	#$148,6(a0)
	move.w	#0,$28(a0)
	clr.b	$2E(a0)
	clr.w	$2C(a0)
	move.w	a0,$38(a6)

locret_8988A0:
	rts
; -------------------------------------------------------------------------

loc_8988A2:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8988D0
	move.w	#$160,8(a0)
	move.w	#$880,$C(a0)
	move.w	#$14C,6(a0)
	move.w	#0,$28(a0)
	clr.b	$2E(a0)
	clr.w	$2C(a0)
	move.w	a0,$38(a6)

locret_8988D0:
	rts
; -------------------------------------------------------------------------

loc_8988D2:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_898900
	move.w	#$780,8(a0)
	move.w	#$590,$C(a0)
	move.w	#$150,6(a0)
	move.w	#0,$28(a0)
	clr.b	$2E(a0)
	clr.w	$2C(a0)
	move.w	a0,$38(a6)

locret_898900:
	rts
; -------------------------------------------------------------------------

loc_898902:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_898930
	move.w	#$D70,8(a0)
	move.w	#$220,$C(a0)
	move.w	#$14C,6(a0)
	move.w	#0,$28(a0)
	clr.b	$2E(a0)
	clr.w	$2C(a0)
	move.w	a0,$38(a6)

locret_898930:
	rts
; -------------------------------------------------------------------------
