Obj2_0258:
	move.b	$28(a6),d0
	bne.s	loc_89FE4E
	move.b	#1,$28(a6)
	move.l	#unk_8A0138,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$6200,$20(a6)
	move.w	#$1080,4(a6)
	move.w	#0,$26(a6)
	move.w	#$180C,$22(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	clr.l	$2A(a6)
	clr.w	$2E(a6)
	clr.l	$30(a6)
	clr.l	$34(a6)
	clr.l	$38(a6)
	moveq	#0,d0
	move.b	$29(a6),d0
	add.b	d0,d0
	add.b	d0,d0
	lea	off_89FEBE,a0
	move.l	(a0,d0.w),$34(a6)

loc_89FE4E:
	move.w	$2A(a6),d0
	lea	loc_89FED6,a0
	jsr	(a0,d0.w)
	move.w	$38(a6),d0
	beq.s	loc_89FE72
	movea.w	$38(a6),a0
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)

loc_89FE72:
	move.w	$3A(a6),d0
	beq.s	loc_89FE8E
	movea.w	$3A(a6),a0
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	addi.w	#-$4C,$C(a0)

loc_89FE8E:
	jsr	CheckObjOnScreen
	bcc.s	locret_89FEBC
	move.w	$38(a6),d0
	beq.s	loc_89FEA6
	movea.w	$38(a6),a0
	move.b	#1,$2C(a0)

loc_89FEA6:
	move.w	$3A(a6),d0
	beq.s	loc_89FEB6
	movea.w	$3A(a6),a0
	move.b	#1,$2C(a0)

loc_89FEB6:
	jsr	DespawnObject

locret_89FEBC:
	rts

; -------------------------------------------------------------------------
off_89FEBE:
	dc.l	unk_8A013C
	dc.l	unk_8A015A
	dc.l	unk_8A0178
	dc.l	unk_8A0196
	dc.l	unk_8A01B4
	dc.l	unk_8A01D2
; -------------------------------------------------------------------------

loc_89FED6:
	bra.w	loc_89FEEE
; -------------------------------------------------------------------------
	bra.w	loc_89FF90
; -------------------------------------------------------------------------
	bra.w	loc_89FFE4
; -------------------------------------------------------------------------
	bra.w	loc_8A0022
; -------------------------------------------------------------------------
	bra.w	loc_8A00E0
; -------------------------------------------------------------------------
	bra.w	loc_8A010A
; -------------------------------------------------------------------------

loc_89FEEE:
	move.w	$3A(a6),d0
	bne.s	loc_89FF1E
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_89FF1E
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#$260,6(a0)
	move.w	#0,$28(a0)
	clr.b	$2C(a0)
	move.w	a0,$3A(a6)

loc_89FF1E:
	move.w	$38(a6),d0
	bne.s	loc_89FF4E
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_89FF4E
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#$25C,6(a0)
	move.w	#0,$28(a0)
	clr.b	$2C(a0)
	move.w	a0,$38(a6)

loc_89FF4E:
	clr.b	$2C(a6)
	movea.w	p1_object,a0
	move.w	#3,d0
	jsr	sub_88F980
	beq.s	loc_89FF66
	addq.b	#1,$2C(a6)

loc_89FF66:
	movea.w	p2_object,a0
	move.w	#3,d0
	jsr	sub_88F980
	beq.s	loc_89FF7A
	addq.b	#1,$2C(a6)

loc_89FF7A:
	cmpi.b	#2,$2C(a6)
	bne.s	locret_89FF8E
	move.w	#4,$2A(a6)
	move.w	#$3C,$2E(a6)

locret_89FF8E:
	rts
; -------------------------------------------------------------------------

loc_89FF90:
	move.w	8(a6),d0
	move.w	$C(a6),d1
	addq.w	#8,d0
	subi.w	#$1C,d1
	movea.w	p1_object,a0
	jsr	sub_88FFEA
	move.w	8(a6),d0
	move.w	$C(a6),d1
	subq.w	#8,d0
	subi.w	#$1C,d1
	movea.w	p2_object,a0
	jsr	sub_88FFEA
	subq.w	#1,$2E(a6)
	bne.s	locret_89FFE2
	move.w	#8,$2A(a6)
	move.w	$3A(a6),d0
	beq.s	loc_89FFDC
	movea.w	$3A(a6),a0
	move.w	#4,$2A(a0)

loc_89FFDC:
	move.w	#$3C,$2E(a6)

locret_89FFE2:
	rts
; -------------------------------------------------------------------------

loc_89FFE4:
	movea.w	p1_object,a0
	move.w	8(a6),d0
	move.w	$C(a6),d1
	addq.w	#8,d0
	subi.w	#$1C,d1
	jsr	sub_88FFEA
	movea.w	p2_object,a0
	move.w	8(a6),d0
	move.w	$C(a6),d1
	subq.w	#8,d0
	subi.w	#$1C,d1
	jsr	sub_88FFEA
	subq.w	#1,$2E(a6)
	bne.s	locret_8A0020
	move.w	#$C,$2A(a6)

locret_8A0020:
	rts
; -------------------------------------------------------------------------

loc_8A0022:
	move.b	#SFX_66,d0
	jsr	PlaySound
	move.l	$18(a6),d0
	move.l	$1C(a6),d1
	add.l	8(a6),d0
	add.l	$C(a6),d1
	move.l	d0,8(a6)
	move.l	d1,$C(a6)
	movea.w	p1_object,a0
	move.l	8(a0),d0
	move.l	$C(a0),d1
	move.l	$18(a6),d2
	move.l	$1C(a6),d3
	add.l	d2,d0
	add.l	d3,d1
	swap	d0
	swap	d1
	jsr	sub_88FFEA
	movea.w	p2_object,a0
	move.l	8(a0),d0
	move.l	$C(a0),d1
	move.l	$18(a6),d2
	move.l	$1C(a6),d3
	add.l	d2,d0
	add.l	d3,d1
	swap	d0
	swap	d1
	jsr	sub_88FFEA
	movea.w	p1_object,a0
	move.w	#3,d0
	jsr	sub_88F980
	movea.w	p2_object,a0
	move.w	#3,d0
	jsr	sub_88F980
	movea.l	$34(a6),a0
	jsr	sub_89BB62
	cmpi.b	#$FF,d7
	bne.s	locret_8A00DE
	move.w	#$10,$2A(a6)
	clr.w	$26(a6)
	move.w	$3A(a6),d0
	beq.s	loc_8A00D8
	movea.w	$3A(a6),a0
	move.w	#8,$2A(a0)
	move.b	#SFX_6a,d0
	jsr	PlaySound

loc_8A00D8:
	move.w	#$3C,$2E(a6)

locret_8A00DE:
	rts
; -------------------------------------------------------------------------

loc_8A00E0:
	movea.w	p1_object,a0
	move.w	#1,d0
	jsr	sub_88F980
	movea.w	p2_object,a0
	move.w	#1,d0
	jsr	sub_88F980
	subq.w	#1,$2E(a6)
	bne.s	locret_8A0108
	move.w	#$14,$2A(a6)

locret_8A0108:
	rts
; -------------------------------------------------------------------------

loc_8A010A:
	clr.b	$2C(a6)
	movea.w	p1_object,a0
	move.w	#1,d0
	jsr	sub_88F980
	beq.s	loc_8A0122
	addq.b	#1,$2C(a6)

loc_8A0122:
	movea.w	p2_object,a0
	move.w	#1,d0
	jsr	sub_88F980
	beq.s	locret_8A0136
	addq.b	#1,$2C(a6)

locret_8A0136:
	rts
; -------------------------------------------------------------------------
unk_8A0138:
	dc.b	$D0
	dc.b	$FC
	dc.b	0
	dc.b	$80
unk_8A013C:
	dc.b	1
	dc.b	$68
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$FF
	dc.b	$FF
	dc.b	0
	dc.b	0
	dc.b	$80
	dc.b	3
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	1
	dc.b	$4A
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
unk_8A015A:
	dc.b	1
	dc.b	$68
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$FF
	dc.b	$FF
	dc.b	0
	dc.b	0
	dc.b	$80
	dc.b	3
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	1
	dc.b	$4A
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
unk_8A0178:
	dc.b	3
	dc.b	$68
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$FF
	dc.b	$FF
	dc.b	0
	dc.b	0
	dc.b	$80
	dc.b	3
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	1
	dc.b	$4A
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
unk_8A0196:
	dc.b	2
	dc.b	$E8
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$FF
	dc.b	$FF
	dc.b	0
	dc.b	0
	dc.b	$80
	dc.b	3
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	1
	dc.b	$4A
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
unk_8A01B4:
	dc.b	1
	dc.b	$D1
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	$80
	dc.b	3
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	1
	dc.b	$4A
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	0
	dc.b	0
unk_8A01D2:
	dc.b	2
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	$80
	dc.b	3
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	1
	dc.b	$4A
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	0
	dc.b	0
; -------------------------------------------------------------------------
