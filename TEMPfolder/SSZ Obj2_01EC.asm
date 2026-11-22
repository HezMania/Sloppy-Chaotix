Obj2_01EC:
	move.b	$28(a6),d0
	bne.s	loc_896004
	move.b	#1,$28(a6)
	move.l	#$117,$10(a6)
	subq.w	#8,$C(a6)
	move.w	#0,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#$1010,$22(a6)
	move.w	#0,$26(a6)
	clr.w	$2C(a6)
	clr.b	$2E(a6)
	clr.w	$3A(a6)

loc_896004:
	move.b	$29(a6),d0
	add.b	d0,d0
	add.b	d0,d0
	move.l	$1C(a6),d1
	bpl.s	loc_896014
	neg.b	d0

loc_896014:
	addi.b	#$30,d0
	move.b	d0,4(a6)
	moveq	#0,d0
	move.b	$29(a6),d0
	move.l	$18(a6),d1
	jsr	sub_895F4E
	moveq	#0,d0
	move.w	$30(a6),d0
	swap	d0
	add.l	d0,d2
	move.l	d2,8(a6)
	moveq	#0,d0
	move.b	#4,d0
	moveq	#0,d1
	move.w	$36(a6),d1
	jsr	sub_895F4E
	addi.w	#$100,d2
	move.w	d2,$3C(a6)
	move.w	d2,$3E(a6)
	moveq	#0,d0
	movea.w	$38(a6),a1
	move.b	$2E(a1),d0
	move.w	#8,d1
	move.w	#$78,d2
	jsr	sub_8B17FC
	bcc.s	loc_896090
	moveq	#0,d0
	movea.w	$38(a6),a1
	move.b	$2E(a1),d0
	move.w	#$88,d1
	move.w	#$E8,d2
	jsr	sub_8B17FC
	bcc.s	loc_896090
	bsr.w	sub_8960B2

loc_896090:
	ori.w	#$80,4(a6)
	btst	#6,5(a6)
	beq.s	loc_8960A4
	andi.w	#$FF7F,4(a6)

loc_8960A4:
	move.b	$34(a6),d0
	beq.s	locret_8960B0
	jsr	DeleteObject

locret_8960B0:
	rts


; =============== S U B R O U T I N E =======================================


sub_8960B2:
	movea.w	p1_object,a0
	jsr	CheckObjCollision
	bcc.s	loc_8960C6
	moveq	#1,d0
	jsr	sub_88FBB2

loc_8960C6:
	movea.w	p2_object,a0
	jsr	CheckObjCollision
	bcc.s	locret_8960DA
	moveq	#1,d0
	jsr	sub_88FBB2

locret_8960DA:
	rts


; =============== S U B R O U T I N E =======================================

