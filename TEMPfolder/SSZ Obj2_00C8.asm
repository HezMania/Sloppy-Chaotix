Obj2_00C8:
	move.b	$28(a6),d0
	bne.s	loc_8A1BBC
	move.b	#1,$28(a6)
	move.l	#unk_9D98E6,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$1500,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#$1010,$22(a6)
	clr.w	$26(a6)
	clr.l	$2A(a6)
	move.w	8(a6),d0
	move.w	d0,d1
	addi.w	#$80,d0
	subi.w	#$80,d1
	move.w	d1,$1C(a6)
	move.w	d0,$1E(a6)
	move.l	#$FFFF0000,$18(a6)
	movea.w	p1_object,a0
	move.w	8(a0),d0
	move.w	8(a6),d1
	sub.w	d0,d1
	bcc.s	loc_8A1BB0
	neg.l	$18(a6)
	ori.w	#1,$20(a6)

loc_8A1BB0:
	move.w	8(a6),$34(a6)
	move.w	$C(a6),$36(a6)

loc_8A1BBC:
	move.w	$2A(a6),d0
	jsr	loc_8A1C32(pc,d0.w)
	jsr	sub_8A30A6
	move.b	$2D(a6),d0
	beq.s	loc_8A1C12
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8A1BF2
	move.b	#$48,6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#0,$28(a0)

loc_8A1BF2:
	jsr	sub_8A3160
	addi.l	#$64,score
	move.b	#SFX_BREAK_2,d0
	jsr	PlaySound
	jsr	sub_8B188A
	rts
; -------------------------------------------------------------------------

loc_8A1C12:
	move.w	$34(a6),d0
	move.w	$36(a6),d1
	jsr	sub_89B844
	bcc.s	locret_8A1C30
	jsr	CheckObjOnScreen
	bcc.s	locret_8A1C30
	jsr	DespawnObject

locret_8A1C30:
	rts
; -------------------------------------------------------------------------

loc_8A1C32:
	bra.w	loc_8A1C46
; -------------------------------------------------------------------------
	bra.w	loc_8A1CA6
; -------------------------------------------------------------------------
	bra.w	loc_8A1CCA
; -------------------------------------------------------------------------
	bra.w	loc_8A1D06
; -------------------------------------------------------------------------
	bra.w	locret_8A1D14
; -------------------------------------------------------------------------

loc_8A1C46:
	move.l	$18(a6),d0
	add.l	8(a6),d0
	move.l	d0,8(a6)
	move.w	8(a6),d0
	move.w	$1C(a6),d1
	move.w	$1E(a6),d2
	jsr	sub_8B17FC
	bcc.s	loc_8A1C70
	neg.l	$18(a6)
	bchg	#0,$21(a6)

loc_8A1C70:
	lea	unk_9D98CE,a0
	lea	off_9D98B6,a1
	jsr	sub_89BA24
	movea.w	p1_object,a0
	move.w	8(a0),d0
	move.w	8(a6),d1
	sub.w	d0,d1
	bpl.s	loc_8A1C94
	neg.w	d1

loc_8A1C94:
	cmpi.w	#$40,d1
	bcc.s	locret_8A1CA4
	move.w	#4,$2A(a6)
	clr.w	$26(a6)

locret_8A1CA4:
	rts
; -------------------------------------------------------------------------

loc_8A1CA6:
	lea	unk_9D98DC,a0
	lea	off_9D98C2,a1
	jsr	sub_89BA24
	cmpi.b	#$FF,d7
	bne.s	locret_8A1CC8
	move.w	#8,$2A(a6)
	clr.l	$1C(a6)

locret_8A1CC8:
	rts
; -------------------------------------------------------------------------

loc_8A1CCA:
	move.l	$1C(a6),d0
	addi.l	#$3800,d0
	move.l	d0,$1C(a6)
	add.l	$C(a6),d0
	move.l	d0,$C(a6)
	move.w	$C(a6),d1
	addi.w	#$10,d1
	move.w	8(a6),d0
	moveq	#0,d4
	jsr	sub_8F51E0
	beq.s	locret_8A1D04
	subi.w	#$10,d1
	move.w	d1,$C(a6)
	move.w	#$C,$2A(a6)

locret_8A1D04:
	rts
; -------------------------------------------------------------------------

loc_8A1D06:
	jsr	sub_8A1DAA
	move.w	#$10,$2A(a6)
	rts
; -------------------------------------------------------------------------

locret_8A1D14:
	rts

; =============== S U B R O U T I N E =======================================

