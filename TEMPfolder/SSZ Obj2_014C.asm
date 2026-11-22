Obj2_014C:
	move.b	$28(a6),d0
	bne.s	loc_89BD8C
	move.b	#1,$28(a6)
	move.l	#$24,$10(a6)
	move.w	#$1502,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#$1006,$22(a6)
	clr.w	$26(a6)
	clr.w	$2C(a6)
	clr.w	$38(a6)

loc_89BD8C:
	clr.b	$2D(a6)
	movea.w	p1_object,a0
	move.w	#3,d0
	jsr	sub_88F980
	beq.s	loc_89BDCA
	move.w	8(a6),d0
	move.w	$C(a6),d1
	move.w	8(a0),d2
	move.w	$C(a0),d3
	jsr	GetPointDistance
	cmpi.w	#5,d4
	beq.s	loc_89BDC4
	cmpi.w	#4,d4
	beq.s	loc_89BDC4
	bra.s	loc_89BDCA
; -------------------------------------------------------------------------

loc_89BDC4:
	move.w	#$101,$2C(a6)

loc_89BDCA:
	movea.w	p2_object,a0
	move.w	#3,d0
	jsr	sub_88F980
	beq.s	loc_89BE04
	move.w	8(a6),d0
	move.w	$C(a6),d1
	move.w	8(a0),d2
	move.w	$C(a0),d3
	jsr	GetPointDistance
	cmpi.w	#5,d4
	beq.s	loc_89BDFE
	cmpi.w	#4,d4
	beq.s	loc_89BDFE
	bra.s	loc_89BE04
; -------------------------------------------------------------------------

loc_89BDFE:
	move.w	#$101,$2C(a6)

loc_89BE04:
	move.w	#$1502,$20(a6)
	move.b	$2D(a6),d0
	beq.s	loc_89BE20
	move.w	#$1602,$20(a6)
	move.b	#SFX_SWITCH,d0
	jsr	PlaySound

loc_89BE20:
	move.b	$2E(a6),d0
	beq.s	locret_89BE2C
	jsr	DeleteObject

locret_89BE2C:
	rts


; =============== S U B R O U T I N E =======================================

