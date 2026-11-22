Obj2_0278:
	move.b	$28(a6),d0
	bne.s	loc_8A45D6
	move.b	#1,$28(a6)
	move.l	#unk_8A4680,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$3200,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#0,$26(a6)
	move.w	#$1010,$22(a6)
	clr.l	$2A(a6)
	clr.l	$34(a6)
	move.b	$29(a6),d0
	beq.s	loc_8A45B8
	ori.w	#1,$20(a6)

loc_8A45B8:
	move.w	$C(a6),d0
	move.w	d0,d1
	subi.w	#$40,d0
	addi.w	#$40,d1
	move.w	d0,$34(a6)
	move.w	d1,$36(a6)
	move.l	#$FFFF0000,$1C(a6)

loc_8A45D6:
	move.l	$1C(a6),d0
	add.l	$C(a6),d0
	move.l	d0,$C(a6)
	move.w	$C(a6),d0
	move.w	$34(a6),d1
	move.w	$36(a6),d2
	jsr	sub_8B17FC
	bcc.s	loc_8A4600
	neg.l	$1C(a6)
	bchg	#1,$21(a6)

loc_8A4600:
	lea	unk_8A4678,a0
	lea	off_8A4670,a1
	jsr	sub_89BA24
	jsr	sub_8A30A6
	move.b	$2D(a6),d0
	beq.s	loc_8A4660
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8A4640
	move.b	#$48,6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#0,$28(a0)

loc_8A4640:
	addi.l	#100,score
	jsr	sub_8A3160
	move.b	#SFX_BREAK_2,d0
	jsr	PlaySound
	jsr	sub_8B188A
	rts
; -------------------------------------------------------------------------

loc_8A4660:
	jsr	CheckObjOnScreen
	bcc.s	locret_8A466E
	jsr	DespawnObject

locret_8A466E:
	rts
; -------------------------------------------------------------------------
off_8A4670:
	dc.l	unk_8A4680
	dc.l	unk_8A4684
unk_8A4678:
	dc.b	4
	dc.b	0
	dc.b	4
	dc.b	1
	dc.b	$81
	dc.b	0
	dc.b	4
	dc.b	0
unk_8A4680:
	dc.b	0
	dc.b	0
	dc.b	9
	dc.b	$80
unk_8A4684:
	dc.b	0
	dc.b	1
	dc.b	9
	dc.b	$80
; -------------------------------------------------------------------------

