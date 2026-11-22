Obj2_0284:
	move.b	$28(a6),d0
	bne.s	loc_8A06D8
	move.b	#1,$28(a6)
	move.l	#unk_8A0824,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$4800,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#0,$26(a6)
	clr.w	$2C(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	move.w	#$808,$22(a6)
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

loc_8A06D8:
	addq.b	#1,$29(a6)
	cmpi.b	#$3C,$29(a6)
	bne.s	loc_8A0700
	clr.b	$29(a6)
	jsr	sub_8905FA
	ext.l	d0
	move.l	d0,$18(a6)
	jsr	sub_8905FA
	ext.l	d0
	move.l	d0,$1C(a6)

loc_8A0700:
	move.l	8(a6),d0
	add.l	$18(a6),d0
	move.l	d0,8(a6)
	move.l	$C(a6),d0
	add.l	$1C(a6),d0
	move.l	d0,$C(a6)
	move.w	8(a6),d0
	move.w	$30(a6),d1
	cmp.w	d1,d0
	bge.s	loc_8A072C
	move.w	$30(a6),8(a6)
	bra.s	loc_8A073E
; -------------------------------------------------------------------------

loc_8A072C:
	move.w	8(a6),d0
	move.w	$32(a6),d1
	cmp.w	d1,d0
	blt.s	loc_8A073E
	move.w	$32(a6),8(a6)

loc_8A073E:
	move.w	$C(a6),d0
	move.w	$34(a6),d1
	cmp.w	d1,d0
	bge.s	loc_8A0752
	move.w	$34(a6),$C(a6)
	bra.s	loc_8A0764
; -------------------------------------------------------------------------

loc_8A0752:
	move.w	$C(a6),d0
	move.w	$36(a6),d1
	cmp.w	d1,d0
	blt.s	loc_8A0764
	move.w	$36(a6),$C(a6)

loc_8A0764:
	lea	unk_8A081C,a0
	lea	off_8A0814,a1
	jsr	sub_89BA24
	andi.w	#$FFFE,$20(a6)
	move.l	$18(a6),d0
	bmi.s	loc_8A0788
	ori.w	#1,$20(a6)

loc_8A0788:
	addi.w	#$10,$C(a6)
	jsr	sub_8A30A6
	subi.w	#$10,$C(a6)
	move.b	$2D(a6),d0
	bne.s	loc_8A07D8
	movea.w	p1_object,a0
	jsr	CheckObjCollision
	bcc.s	loc_8A07B4
	moveq	#1,d0
	jsr	sub_88FBB2

loc_8A07B4:
	movea.w	p2_object,a0
	jsr	CheckObjCollision
	bcc.s	loc_8A07C8
	moveq	#1,d0
	jsr	sub_88FBB2

loc_8A07C8:
	jsr	CheckObjOnScreen
	bcc.s	locret_8A07D6
	jsr	DespawnObject

locret_8A07D6:
	rts
; -------------------------------------------------------------------------

loc_8A07D8:
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8A07FA
	move.b	#$48,6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#0,$28(a0)

loc_8A07FA:
	addi.l	#$64,score
	move.b	#SFX_BREAK_2,d0
	jsr	PlaySound
	jsr	sub_8B188A
	rts
; -------------------------------------------------------------------------
off_8A0814:
	dc.l	unk_8A0824
	dc.l	unk_8A082C
unk_8A081C:
	dc.b	1
	dc.b	0
	dc.b	1
	dc.b	1
	dc.b	$81
	dc.b	0
	dc.b	1
	dc.b	0
unk_8A0824:
	dc.b	0
	dc.b	0
	dc.b	7
	dc.b	0
	dc.b	0
	dc.b	$F8
	dc.b	8
	dc.b	$80
unk_8A082C:
	dc.b	0
	dc.b	0
	dc.b	7
	dc.b	0
	dc.b	$FF
	dc.b	$F8
	dc.b	8
	dc.b	$80
; -------------------------------------------------------------------------

