Obj2_0324:
	move.b	$28(a6),d0
	bne.s	loc_8A26D0
	move.b	#1,$28(a6)
	move.l	#unk_8A2770,$10(a6)
	move.b	#2,$10(a6)
	move.w	#$2A00,$20(a6)
	move.w	#$1080,4(a6)
	clr.w	$26(a6)
	clr.w	$2A(a6)
	move.l	#$40004000,$3C(a6)
	move.b	#SFX_SHRINK,d0
	jsr	PlaySound

loc_8A26D0:
	move.w	$2A(a6),d0
	jsr	loc_8A26F6(pc,d0.w)
	movea.w	p1_object,a0
	move.w	8(a0),8(a6)
	move.w	$C(a0),$C(a6)
	move.b	$2D(a6),d0
	beq.s	locret_8A26F4
	jsr	DeleteObject

locret_8A26F4:
	rts

; -------------------------------------------------------------------------

loc_8A26F6:
	bra.w	loc_8A2706
; -------------------------------------------------------------------------
	bra.w	loc_8A2730
; -------------------------------------------------------------------------
	bra.w	loc_8A2744
; -------------------------------------------------------------------------
	bra.w	loc_8A2758
; -------------------------------------------------------------------------

loc_8A2706:
	lea	unk_8A2778,a0
	lea	off_8A2780,a1
	jsr	sub_89BA24
	move.w	$3C(a6),d0
	cmpi.w	#$100,d0
	beq.s	locret_8A272E
	subi.w	#$80,d0
	move.w	d0,$3C(a6)
	move.w	d0,$3E(a6)

locret_8A272E:
	rts
; -------------------------------------------------------------------------

loc_8A2730:
	lea	unk_8A2778,a0
	lea	off_8A2780,a1
	jsr	sub_89BA24
	rts
; -------------------------------------------------------------------------

loc_8A2744:
	lea	unk_8A2778,a0
	lea	off_8A2780,a1
	jsr	sub_89BA24
	rts
; -------------------------------------------------------------------------

loc_8A2758:
	move.w	$3C(a6),d0
	cmpi.w	#$4000,d0
	beq.s	locret_8A276E
	addi.w	#$80,d0
	move.w	d0,$3C(a6)
	move.w	d0,$3E(a6)

locret_8A276E:
	rts
; -------------------------------------------------------------------------
unk_8A2770:
	dc.b	$E0
	dc.b	0
	dc.b	$16
	dc.b	$80
unk_8A2774:
	dc.b	$E0
	dc.b	0
	dc.b	$16
	dc.b	$81
unk_8A2778:
	dc.b	1
	dc.b	0
	dc.b	1
	dc.b	1
	dc.b	$81
	dc.b	0
	dc.b	1
	dc.b	0
off_8A2780:
	dc.l	unk_8A2770
	dc.l	unk_8A2774
	dc.b	$E0
	dc.b	0
	dc.b	$16
	dc.b	$80
	dc.b	$E1
	dc.b	0
	dc.b	$16
	dc.b	$80
	dc.b	0
	dc.b	$8A
	dc.b	$27
	dc.b	$88
	dc.b	0
	dc.b	$8A
	dc.b	$27
	dc.b	$8C

; =============== S U B R O U T I N E =======================================

