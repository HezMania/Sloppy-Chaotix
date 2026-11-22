Obj2_026C:
	move.b	$28(a6),d0
	bne.s	loc_8A3F4E
	move.b	#1,$28(a6)
	move.l	#unk_8A4044,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$6700,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#$2020,$22(a6)
	clr.w	$26(a6)
	clr.w	$2A(a6)

loc_8A3F4E:
	move.w	$2A(a6),d0
	jsr	loc_8A3F58(pc,d0.w)
	rts
; -------------------------------------------------------------------------

loc_8A3F58:
	bra.w	loc_8A3F64
; -------------------------------------------------------------------------
	bra.w	loc_8A3F96
; -------------------------------------------------------------------------
	bra.w	loc_8A3FBA
; -------------------------------------------------------------------------

loc_8A3F64:
	subi.w	#$40,$C(a6)
	movea.w	p1_object,a0
	jsr	CheckObjCollision
	bcc.s	loc_8A3F7C
	move.w	#4,$2A(a6)

loc_8A3F7C:
	movea.w	p2_object,a0
	jsr	CheckObjCollision
	bcc.s	loc_8A3F8E
	move.w	#4,$2A(a6)

loc_8A3F8E:
	addi.w	#$40,$C(a6)
	rts
; -------------------------------------------------------------------------

loc_8A3F96:
	lea	unk_8A4038,a0
	lea	off_8A4028,a1
	jsr	sub_89BA24
	cmpi.b	#$FF,d7
	bne.s	locret_8A3FB8
	move.w	#8,$2A(a6)
	clr.w	$26(a6)

locret_8A3FB8:
	rts
; -------------------------------------------------------------------------

loc_8A3FBA:
	subi.w	#$40,$C(a6)
	movea.w	p1_object,a0
	jsr	CheckObjCollision
	bcc.s	loc_8A3FE4
	moveq	#0,d0
	move.l	#$FFF10000,d1
	jsr	sub_88FB26
	move.b	#SFX_52,d0
	jsr	PlaySound

loc_8A3FE4:
	movea.w	p2_object,a0
	jsr	CheckObjCollision
	bcc.s	loc_8A4008
	moveq	#0,d0
	move.l	#$FFF10000,d1
	jsr	sub_88FB26
	move.b	#SFX_52,d0
	jsr	PlaySound

loc_8A4008:
	addi.w	#$40,$C(a6)
	move.w	#0,$2A(a6)
	clr.w	$26(a6)
	move.l	#unk_8A4044,$10(a6)
	move.b	#1,$10(a6)
	rts
; -------------------------------------------------------------------------
off_8A4028:
	dc.l	unk_8A4044
	dc.l	unk_8A4058
	dc.l	unk_8A406C
	dc.l	unk_8A4080
unk_8A4038:
	dc.b	$A
	dc.b	1
	dc.b	$14
	dc.b	2
	dc.b	4
	dc.b	3
	dc.b	1
	dc.b	0
	dc.b	$80
	dc.b	$FF
	dc.b	1
	dc.b	0
unk_8A4044:
	dc.b	$E7
	dc.b	$F0
	dc.b	1
	dc.b	0
	dc.b	$E7
	dc.b	$F8
	dc.b	5
	dc.b	0
	dc.b	$E0
	dc.b	$E0
	dc.b	0
	dc.b	0
	dc.b	$E0
	dc.b	$20
	dc.b	0
	dc.b	1
	dc.b	$EF
	dc.b	$F0
	dc.b	2
	dc.b	$80
unk_8A4058:
	dc.b	$EF
	dc.b	$F0
	dc.b	1
	dc.b	0
	dc.b	$E7
	dc.b	$F8
	dc.b	4
	dc.b	0
	dc.b	$E0
	dc.b	$E0
	dc.b	0
	dc.b	0
	dc.b	$E0
	dc.b	$20
	dc.b	0
	dc.b	1
	dc.b	$F7
	dc.b	$F0
	dc.b	2
	dc.b	$80
unk_8A406C:
	dc.b	$FF
	dc.b	$F0
	dc.b	1
	dc.b	0
	dc.b	$E7
	dc.b	$F8
	dc.b	3
	dc.b	0
	dc.b	$E0
	dc.b	$E0
	dc.b	0
	dc.b	0
	dc.b	$E0
	dc.b	$20
	dc.b	0
	dc.b	1
	dc.b	$FE
	dc.b	$F0
	dc.b	2
	dc.b	$80
unk_8A4080:
	dc.b	$E0
	dc.b	$F0
	dc.b	1
	dc.b	0
	dc.b	$E7
	dc.b	$F8
	dc.b	6
	dc.b	0
	dc.b	$E0
	dc.b	$E0
	dc.b	0
	dc.b	0
	dc.b	$E0
	dc.b	$20
	dc.b	0
	dc.b	1
	dc.b	$E8
	dc.b	$F0
	dc.b	2
	dc.b	$80
; -------------------------------------------------------------------------
