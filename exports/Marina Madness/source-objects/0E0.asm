Obj2_00E0:
	move.b	$28(a6),d0
	bne.s	loc_8A40F4
	move.b	#1,$28(a6)
	move.l	#$32,$10(a6)
	move.w	#0,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#0,$26(a6)
	move.w	#$808,$22(a6)
	clr.w	$2C(a6)
	move.w	8(a6),$34(a6)
	move.w	$C(a6),$36(a6)
	movea.w	p1_object,a0
	move.w	8(a0),d0
	move.w	8(a6),d1
	move.l	#$20000,d2
	sub.w	d1,d0
	bpl.s	loc_8A40E8
	neg.l	d2

loc_8A40E8:
	move.l	d2,$18(a6)
	bmi.s	loc_8A40F4
	ori.w	#1,$20(a6)

loc_8A40F4:
	move.l	8(a6),d0
	add.l	$18(a6),d0
	move.l	d0,8(a6)
	lea	unk_8A41D4,a0
	jsr	sub_89B982
	movea.w	p1_object,a0
	jsr	CheckObjCollision
	bcc.w	loc_8A413C
	move.w	$24(a0),d0
	btst	#4,d0
	beq.s	loc_8A4134
	move.b	#1,$2C(a6)
	jsr	sub_8A304E
	bra.w	loc_8A416C
; -------------------------------------------------------------------------

loc_8A4134:
	moveq	#1,d0
	jsr	sub_88FBB2

loc_8A413C:
	movea.w	p2_object,a0
	jsr	CheckObjCollision
	bcc.w	loc_8A416C
	move.w	$24(a0),d0
	btst	#4,d0
	beq.s	loc_8A4164
	move.b	#1,$2C(a6)
	jsr	sub_8A304E
	bra.w	loc_8A416C
; -------------------------------------------------------------------------

loc_8A4164:
	moveq	#1,d0
	jsr	sub_88FBB2

loc_8A416C:
	move.w	$2C(a6),d0
	beq.s	loc_8A41B4
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8A4194
	move.b	#$48,6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#0,$28(a0)

loc_8A4194:
	addi.l	#100,score
	jsr	sub_8A3160
	move.b	#SFX_BREAK_2,d0
	jsr	PlaySound
	jsr	sub_8B188A
	rts
; -------------------------------------------------------------------------

loc_8A41B4:
	move.w	$34(a6),d0
	move.w	$36(a6),d1
	jsr	sub_89B844
	bcc.s	locret_8A41D2
	jsr	CheckObjOnScreen
	bcc.s	locret_8A41D2
	jsr	DespawnObject

locret_8A41D2:
	rts
; -------------------------------------------------------------------------
unk_8A41D4:
	dc.b	5
	dc.b	0
	dc.b	5
	dc.b	1
	dc.b	5
	dc.b	2
	dc.b	5
	dc.b	3
	dc.b	$81
	dc.b	0
	dc.b	5
	dc.b	0

; =============== S U B R O U T I N E =======================================


