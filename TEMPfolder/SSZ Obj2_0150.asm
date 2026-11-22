Obj2_0150:
	move.b	$28(a6),d0
	bne.s	loc_89BE60
	move.b	#1,$28(a6)
	move.l	#$24,$10(a6)
	move.w	#$1700,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#$610,$22(a6)
	clr.w	$26(a6)
	clr.l	$2C(a6)
	clr.w	$38(a6)

loc_89BE60:
	clr.b	$2D(a6)
	movea.w	p1_object,a0
	move.w	#3,d0
	jsr	sub_88F980
	beq.s	loc_89BE9E
	move.w	8(a6),d0
	move.w	$C(a6),d1
	move.w	8(a0),d2
	move.w	$C(a0),d3
	jsr	GetPointDistance
	cmpi.w	#2,d4
	beq.s	loc_89BE98
	cmpi.w	#0,d4
	beq.s	loc_89BE98
	bra.s	loc_89BE9E
; -------------------------------------------------------------------------

loc_89BE98:
	move.w	#$101,$2C(a6)

loc_89BE9E:
	movea.w	p2_object,a0
	move.w	#3,d0
	jsr	sub_88F980
	beq.s	loc_89BED8
	move.w	8(a6),d0
	move.w	$C(a6),d1
	move.w	8(a0),d2
	move.w	$C(a0),d3
	jsr	GetPointDistance
	cmpi.w	#2,d4
	beq.s	loc_89BED2
	cmpi.w	#0,d4
	beq.s	loc_89BED2
	bra.s	loc_89BED8
; -------------------------------------------------------------------------

loc_89BED2:
	move.w	#$101,$2C(a6)

loc_89BED8:
	move.w	#$1700,$20(a6)
	move.b	$2D(a6),d0
	beq.s	loc_89BEF4
	move.w	#$1800,$20(a6)
	move.b	#SFX_SWITCH,d0
	jsr	PlaySound

loc_89BEF4:
	move.b	$2E(a6),d0
	beq.s	locret_89BF00
	jsr	DeleteObject

locret_89BF00:
	rts


; =============== S U B R O U T I N E =======================================

