Obj2_0148:
	move.b	$28(a6),d0
	bne.s	loc_89BCB8
	move.b	#1,$28(a6)
	move.l	#$24,$10(a6)
	move.w	#$1500,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#$1006,$22(a6)
	clr.w	$26(a6)
	clr.w	$2C(a6)
	clr.w	$38(a6)

loc_89BCB8:
	clr.b	$2D(a6)
	movea.w	p1_object,a0
	move.w	#3,d0
	jsr	sub_88F980
	beq.s	loc_89BCF6
	move.w	8(a6),d0
	move.w	$C(a6),d1
	move.w	8(a0),d2
	move.w	$C(a0),d3
	jsr	GetPointDistance
	cmpi.w	#7,d4
	beq.s	loc_89BCF0
	cmpi.w	#6,d4
	beq.s	loc_89BCF0
	bra.s	loc_89BCF6
; -------------------------------------------------------------------------

loc_89BCF0:
	move.w	#$101,$2C(a6)

loc_89BCF6:
	movea.w	p2_object,a0
	move.w	#3,d0
	jsr	sub_88F980
	beq.s	loc_89BD30
	move.w	8(a6),d0
	move.w	$C(a6),d1
	move.w	8(a0),d2
	move.w	$C(a0),d3
	jsr	GetPointDistance
	cmpi.w	#7,d4
	beq.s	loc_89BD2A
	cmpi.w	#6,d4
	beq.s	loc_89BD2A
	bra.s	loc_89BD30
; -------------------------------------------------------------------------

loc_89BD2A:
	move.w	#$101,$2C(a6)

loc_89BD30:
	move.w	#$1500,$20(a6)
	move.b	$2D(a6),d0
	beq.s	loc_89BD4C
	move.w	#$1600,$20(a6)
	move.b	#SFX_SWITCH,d0
	jsr	PlaySound

loc_89BD4C:
	move.b	$2E(a6),d0
	beq.s	locret_89BD58
	jsr	DeleteObject

locret_89BD58:
	rts


; =============== S U B R O U T I N E =======================================

