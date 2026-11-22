Obj2_027C:
	move.b	$28(a6),d0
	bne.s	loc_8A46EC
	move.b	#1,$28(a6)
	move.l	#unk_8A4796,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$3200,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#0,$26(a6)
	move.w	#$1010,$22(a6)
	clr.l	$2A(a6)
	clr.l	$34(a6)
	move.b	$29(a6),d0
	beq.s	loc_8A46CE
	ori.w	#2,$20(a6)

loc_8A46CE:
	move.w	8(a6),d0
	move.w	d0,d1
	subi.w	#$40,d0
	addi.w	#$40,d1
	move.w	d0,$34(a6)
	move.w	d1,$36(a6)
	move.l	#$FFFF0000,$18(a6)

loc_8A46EC:
	move.l	$18(a6),d0
	add.l	8(a6),d0
	move.l	d0,8(a6)
	move.w	8(a6),d0
	move.w	$34(a6),d1
	move.w	$36(a6),d2
	jsr	sub_8B17FC
	bcc.s	loc_8A4716
	neg.l	$18(a6)
	bchg	#0,$21(a6)

loc_8A4716:
	lea	unk_8A478E,a0
	lea	off_8A4786,a1
	jsr	sub_89BA24
	jsr	sub_8A30A6
	move.b	$2D(a6),d0
	beq.s	loc_8A4776
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8A4756
	move.b	#$48,6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#0,$28(a0)

loc_8A4756:
	addi.l	#100,score
	jsr	sub_8A3160
	move.b	#SFX_BREAK_2,d0
	jsr	PlaySound
	jsr	sub_8B188A
	rts
; -------------------------------------------------------------------------

loc_8A4776:
	jsr	CheckObjOnScreen
	bcc.s	locret_8A4784
	jsr	DespawnObject

locret_8A4784:
	rts
; -------------------------------------------------------------------------
off_8A4786:
	dc.l	unk_8A4796
	dc.l	unk_8A479A
unk_8A478E:
	dc.b	4
	dc.b	0
	dc.b	4
	dc.b	1
	dc.b	$81
	dc.b	0
	dc.b	4
	dc.b	0
unk_8A4796:
	dc.b	0
	dc.b	0
	dc.b	6
	dc.b	$80
unk_8A479A:
	dc.b	1
	dc.b	0
	dc.b	6
	dc.b	$80
; -------------------------------------------------------------------------

