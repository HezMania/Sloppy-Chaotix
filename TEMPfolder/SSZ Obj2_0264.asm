Obj2_0264:
	move.b	$28(a6),d0
	bne.s	loc_8A3D8E
	move.b	#1,$28(a6)
	move.l	#unk_9D984A,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$6000,$20(a6)
	move.w	#$8080,4(a6)
	clr.w	$26(a6)
	clr.w	$2C(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	move.w	#$180C,$22(a6)
	move.w	8(a6),d0
	move.w	d0,d1
	subi.w	#$20,d0
	addi.w	#$20,d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	move.w	$C(a6),d0
	move.w	d0,d1
	subi.w	#$20,d0
	addi.w	#$20,d1
	move.w	d0,$34(a6)
	move.w	d1,$36(a6)

loc_8A3D8E:
	addq.b	#1,$29(a6)
	cmpi.b	#$3C,$29(a6)
	bne.s	loc_8A3DB6
	clr.b	$29(a6)
	jsr	sub_8905FA
	ext.l	d0
	move.l	d0,$18(a6)
	jsr	sub_8905FA
	ext.l	d0
	move.l	d0,$1C(a6)

loc_8A3DB6:
	move.l	8(a6),d0
	add.l	$18(a6),d0
	move.l	d0,8(a6)
	move.l	$C(a6),d0
	add.l	$1C(a6),d0
	move.l	d0,$C(a6)
	move.w	8(a6),d0
	move.w	$30(a6),d1
	cmp.w	d1,d0
	bge.s	loc_8A3DE2
	move.w	$30(a6),8(a6)
	bra.s	loc_8A3DF4
; -------------------------------------------------------------------------

loc_8A3DE2:
	move.w	8(a6),d0
	move.w	$32(a6),d1
	cmp.w	d1,d0
	blt.s	loc_8A3DF4
	move.w	$32(a6),8(a6)

loc_8A3DF4:
	move.w	$C(a6),d0
	move.w	$34(a6),d1
	cmp.w	d1,d0
	bge.s	loc_8A3E08
	move.w	$34(a6),$C(a6)
	bra.s	loc_8A3E1A
; -------------------------------------------------------------------------

loc_8A3E08:
	move.w	$C(a6),d0
	move.w	$36(a6),d1
	cmp.w	d1,d0
	blt.s	loc_8A3E1A
	move.w	$36(a6),$C(a6)

loc_8A3E1A:
	movea.w	p1_object,a0
	jsr	CheckObjCollision
	bcc.s	loc_8A3E36
	jsr	sub_8A3E62
	move.b	#SFX_52,d0
	jsr	PlaySound

loc_8A3E36:
	movea.w	p2_object,a0
	jsr	CheckObjCollision
	bcc.s	loc_8A3E52
	jsr	sub_8A3E62
	move.b	#SFX_52,d0
	jsr	PlaySound

loc_8A3E52:
	jsr	CheckObjOnScreen
	bcc.s	locret_8A3E60
	jsr	DespawnObject

locret_8A3E60:
	rts

; =============== S U B R O U T I N E =======================================


sub_8A3E62:
	move.w	8(a6),d0
	move.w	$C(a6),d1
	move.w	8(a0),d2
	move.w	$C(a0),d3
	jsr	GetPointDistance
	add.w	d4,d4
	add.w	d4,d4
	jsr	loc_8A3E82(pc,d4.w)
	rts

; -------------------------------------------------------------------------

loc_8A3E82:
	bra.w	loc_8A3EFC
; -------------------------------------------------------------------------
	bra.w	loc_8A3EDE
; -------------------------------------------------------------------------
	bra.w	loc_8A3EFC
; -------------------------------------------------------------------------
	bra.w	loc_8A3EDE
; -------------------------------------------------------------------------
	bra.w	loc_8A3EC0
; -------------------------------------------------------------------------
	bra.w	loc_8A3EC0
; -------------------------------------------------------------------------
	bra.w	loc_8A3EA2
; -------------------------------------------------------------------------
	bra.w	loc_8A3EA2
; -------------------------------------------------------------------------

loc_8A3EA2:
	move.l	#0,$1C(a0)
	moveq	#0,d0
	move.l	#-$A0000,d1
	jsr	sub_88FB26
	move.b	#1,$2D(a6)
	rts
; -------------------------------------------------------------------------

loc_8A3EC0:
	move.l	#0,$1C(a0)
	moveq	#0,d0
	move.l	#$60000,d1
	jsr	sub_88FB26
	move.b	#1,$2D(a6)
	rts
; -------------------------------------------------------------------------

loc_8A3EDE:
	move.l	#0,$1C(a0)
	move.l	#-$A0000,d0
	moveq	#0,d1
	jsr	sub_88FB26
	move.b	#1,$2D(a6)
	rts
; -------------------------------------------------------------------------

loc_8A3EFC:
	move.l	#0,$1C(a0)
	move.l	#$60000,d0
	moveq	#0,d1
	jsr	sub_88FB26
	move.b	#1,$2D(a6)
	rts
; -------------------------------------------------------------------------
