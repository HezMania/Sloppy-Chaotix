Obj2_0328:
	move.b	$28(a6),d0
	bne.s	loc_8A27E2
	move.b	#1,$28(a6)
	move.l	#unk_8A29F4,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$2A00,$20(a6)
	move.w	#$1080,4(a6)
	move.w	#$1010,$22(a6)
	move.w	#$40,$2E(a6)
	clr.w	$26(a6)
	clr.l	$2A(a6)
	clr.l	$38(a6)
	move.l	#$FFFE0000,$18(a6)
	clr.l	$1C(a6)

loc_8A27E2:
	move.w	$38(a6),d0
	bne.s	loc_8A27EE
	jsr	sub_8A2952

loc_8A27EE:
	move.w	$3A(a6),d0
	bne.s	loc_8A27FA
	jsr	sub_8A2996

loc_8A27FA:
	lea	unk_8A29DC,a0
	lea	off_8A29E8,a1
	jsr	sub_89BA24
	move.w	$2A(a6),d0
	lea	loc_8A2890,a0
	jsr	(a0,d0.w)
	jsr	sub_8A2898
	jsr	sub_8A30A6
	move.b	$2D(a6),d0
	beq.s	loc_8A287A
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8A284E
	move.b	#$48,6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#0,$28(a0)

loc_8A284E:
	jsr	sub_8B0C34
	jsr	sub_8A3160
	addi.l	#100,score
	move.b	#SFX_BREAK_2,d0
	jsr	PlaySound
	jsr	sub_8A28F2
	jsr	sub_8B188A
	rts
; -------------------------------------------------------------------------

loc_8A287A:
	jsr	CheckObjOnScreen
	bcc.s	locret_8A288E
	jsr	sub_8A28F2
	jsr	DespawnObject

locret_8A288E:
	rts

; -------------------------------------------------------------------------

loc_8A2890:
	bra.w	sub_8A2914
; -------------------------------------------------------------------------
	bra.w	loc_8A293E

; =============== S U B R O U T I N E =======================================


sub_8A2898:
	tst.w	$38(a6)
	beq.s	loc_8A28C4
	movea.w	$38(a6),a0
	btst	#0,$21(a6)
	bne.s	loc_8A28B8
	move.w	8(a6),d0
	addi.w	#$20,d0
	move.w	d0,8(a0)
	bra.s	loc_8A28C4
; -------------------------------------------------------------------------

loc_8A28B8:
	move.w	8(a6),d0
	addi.w	#$10,d0
	move.w	d0,8(a0)

loc_8A28C4:
	tst.w	$3A(a6)
	beq.s	locret_8A28F0
	movea.w	$3A(a6),a0
	btst	#0,$21(a6)
	bne.s	loc_8A28E4
	move.w	8(a6),d0
	subi.w	#$10,d0
	move.w	d0,8(a0)
	bra.s	locret_8A28F0
; -------------------------------------------------------------------------

loc_8A28E4:
	move.w	8(a6),d0
	subi.w	#$20,d0
	move.w	d0,8(a0)

locret_8A28F0:
	rts


; =============== S U B R O U T I N E =======================================


sub_8A28F2:
	tst.w	$38(a6)
	beq.s	loc_8A2902
	movea.w	$38(a6),a0
	move.b	#1,$2D(a0)

loc_8A2902:
	tst.w	$3A(a6)
	beq.s	locret_8A2912
	movea.w	$3A(a6),a0
	move.b	#1,$2D(a0)

locret_8A2912:
	rts


; =============== S U B R O U T I N E =======================================


sub_8A2914:
	move.l	$18(a6),d0
	add.l	8(a6),d0
	move.l	d0,8(a6)
	subq.w	#1,$2E(a6)
	bne.s	locret_8A293C
	move.w	#4,$2A(a6)
	bchg	#0,$21(a6)
	neg.l	$18(a6)
	move.w	#$3C,$2E(a6)

locret_8A293C:
	rts

; -------------------------------------------------------------------------

loc_8A293E:
	subq.w	#1,$2E(a6)
	bne.s	locret_8A2950
	move.w	#0,$2A(a6)
	move.w	#$40,$2E(a6)

locret_8A2950:
	rts

; =============== S U B R O U T I N E =======================================


sub_8A2952:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8A2994
	move.w	8(a6),8(a0)
	addi.w	#$10,8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#$2CC,6(a0)
	move.w	#0,$28(a0)
	move.w	$C(a6),$30(a0)
	move.w	$C(a6),d0
	addi.w	#$40,d0
	move.w	d0,$32(a0)
	clr.w	$2C(a0)
	move.w	a0,$38(a6)

locret_8A2994:
	rts


; =============== S U B R O U T I N E =======================================


sub_8A2996:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8A29DA
	move.w	8(a6),8(a0)
	subi.w	#$10,8(a0)
	move.w	$C(a6),d0
	move.w	d0,$C(a0)
	move.w	#$2CC,6(a0)
	move.w	#0,$28(a0)
	move.w	$C(a6),$30(a0)
	move.w	$C(a6),d0
	addi.w	#$40,d0
	move.w	d0,$32(a0)
	clr.w	$2C(a0)
	move.w	a0,$3A(a6)

locret_8A29DA:
	rts

; -------------------------------------------------------------------------
unk_8A29DC:
	dc.b	6
	dc.b	0
	dc.b	3
	dc.b	1
	dc.b	6
	dc.b	2
	dc.b	3
	dc.b	1
	dc.b	$81
	dc.b	0
	dc.b	1
	dc.b	1
off_8A29E8:
	dc.l	unk_8A29F4
	dc.l	unk_8A29F8
	dc.l	unk_8A29FC
unk_8A29F4:
	dc.b	0
	dc.b	0
	dc.b	$B
	dc.b	$80
unk_8A29F8:
	dc.b	0
	dc.b	0
	dc.b	$C
	dc.b	$80
unk_8A29FC:
	dc.b	0
	dc.b	0
	dc.b	$D
	dc.b	$80

; =============== S U B R O U T I N E =======================================

