Obj2_01B0:
	move.b	$28(a6),d0
	bne.s	loc_8A4D32
	move.b	#1,$28(a6)
	move.l	#$1F,$10(a6)
	move.w	#1,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#0,$26(a6)
	move.w	#$1010,$22(a6)
	clr.w	$2A(a6)
	move.w	#$1FF,$2E(a6)
	clr.w	$2C(a6)
	move.b	#$FF,$35(a6)
	move.w	8(a6),d0
	move.w	d0,d1
	subi.w	#$80,d0
	addi.w	#$80,d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	move.l	#$20000,$18(a6)

loc_8A4D32:
	subq.w	#1,$2E(a6)
	bpl.s	loc_8A4D3C
	clr.w	$2E(a6)

loc_8A4D3C:
	move.w	$2A(a6),d0
	jsr	loc_8A4DA2(pc,d0.w)
	jsr	sub_8A30A6
	move.b	$2D(a6),d0
	beq.s	loc_8A4D92
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8A4D72
	move.b	#$48,6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#0,$28(a0)

loc_8A4D72:
	addi.l	#100,score
	jsr	sub_8A3160
	move.b	#SFX_BREAK_2,d0
	jsr	PlaySound
	jsr	sub_8B188A
	rts
; -------------------------------------------------------------------------

loc_8A4D92:
	jsr	CheckObjOnScreen
	bcc.s	locret_8A4DA0
	jsr	DespawnObject

locret_8A4DA0:
	rts
; -------------------------------------------------------------------------

loc_8A4DA2:
	bra.w	loc_8A4DAA
; -------------------------------------------------------------------------
	bra.w	loc_8A4E26
; -------------------------------------------------------------------------

loc_8A4DAA:
	move.l	8(a6),d0
	add.l	$18(a6),d0
	move.l	d0,8(a6)
	move.w	8(a6),d0
	move.w	$30(a6),d1
	move.w	$32(a6),d2
	jsr	sub_8B17FC
	bcc.s	loc_8A4DDE
	move.l	$18(a6),d0
	neg.l	d0
	move.l	d0,$18(a6)
	addq.b	#1,$2C(a6)
	andi.b	#1,$2C(a6)

loc_8A4DDE:
	andi.w	#$FFFE,$20(a6)
	move.b	$2C(a6),d0
	bne.s	loc_8A4DF0
	ori.w	#1,$20(a6)

loc_8A4DF0:
	lea	unk_8A4E76,a0
	jsr	sub_89B982
	movea.w	p1_object,a0
	move.w	8(a6),d0
	sub.w	8(a0),d0
	bpl.s	loc_8A4E0C
	neg.w	d0

loc_8A4E0C:
	cmpi.w	#$20,d0
	bcc.s	locret_8A4E24
	move.w	$2E(a6),d0
	bne.s	locret_8A4E24
	move.w	#4,$2A(a6)
	move.w	#$3FF,$2E(a6)

locret_8A4E24:
	rts
; -------------------------------------------------------------------------

loc_8A4E26:
	lea	unk_8A4E7E,a0
	jsr	sub_89B982
	cmpi.b	#$FF,$35(a6)
	bne.s	loc_8A4E64
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8A4E64
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#$1C0,6(a0)
	clr.w	$28(a0)
	move.l	$18(a6),d0
	asr.l	#1,d0
	move.l	d0,$18(a0)

loc_8A4E64:
	subq.b	#1,$35(a6)
	bne.s	locret_8A4E74
	clr.w	$2A(a6)
	move.b	#$FF,$35(a6)

locret_8A4E74:
	rts
; -------------------------------------------------------------------------
unk_8A4E76:
	dc.b	2
	dc.b	2
	dc.b	2
	dc.b	3
	dc.b	$81
	dc.b	0
	dc.b	1
	dc.b	2
unk_8A4E7E:
	dc.b	2
	dc.b	0
	dc.b	2
	dc.b	1
	dc.b	$81
	dc.b	0
	dc.b	1
	dc.b	0
; -------------------------------------------------------------------------

