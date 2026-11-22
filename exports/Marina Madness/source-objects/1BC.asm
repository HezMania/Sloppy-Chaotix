Obj2_01BC:
	move.b	$28(a6),d0
	bne.s	loc_8A4EE6
	move.b	#1,$28(a6)
	move.l	#unk_9D941C,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$2104,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#0,$26(a6)
	move.w	#$1818,$22(a6)
	clr.w	$2A(a6)
	clr.b	$2D(a6)
	move.b	#$50,$35(a6)
	clr.b	$2C(a6)
	move.w	#$F0,$2E(a6)
	move.w	8(a6),d0
	move.w	d0,d1
	subi.w	#$80,d0
	addi.w	#$80,d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)

loc_8A4EE6:
	move.w	$2A(a6),d0
	jsr	loc_8A4F4C(pc,d0.w)
	jsr	sub_8A30A6
	move.b	$2D(a6),d0
	beq.s	loc_8A4F3C
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8A4F1C
	move.b	#$48,6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#0,$28(a0)

loc_8A4F1C:
	addi.l	#100,score
	jsr	sub_8A3160
	move.b	#SFX_BREAK_2,d0
	jsr	PlaySound
	jsr	sub_8B188A
	rts
; -------------------------------------------------------------------------

loc_8A4F3C:
	jsr	CheckObjOnScreen
	bcc.s	locret_8A4F4A
	jsr	DespawnObject

locret_8A4F4A:
	rts
; -------------------------------------------------------------------------

loc_8A4F4C:
	bra.w	loc_8A4F5C
; -------------------------------------------------------------------------
	bra.w	loc_8A4FD0
; -------------------------------------------------------------------------
	bra.w	loc_8A4FF2
; -------------------------------------------------------------------------
	bra.w	loc_8A5062
; -------------------------------------------------------------------------

loc_8A4F5C:
	lea	unk_8A4FC0,a0
	lea	off_8A508C,a1
	jsr	sub_89BA24
	movea.w	p1_object,a0
	move.w	8(a6),d0
	sub.w	8(a0),d0
	bpl.s	loc_8A4F7E
	neg.w	d0

loc_8A4F7E:
	cmpi.w	#$40,d0
	bcc.s	locret_8A4FBE
	move.w	#4,$2A(a6)
	clr.w	$26(a6)
	andi.w	#$FFFE,$20(a6)
	moveq	#0,d0
	move.w	8(a0),d0
	sub.w	8(a6),d0
	scs	d0
	move.b	d0,$2C(a6)
	bne.s	loc_8A4FAC
	ori.w	#1,$20(a6)

loc_8A4FAC:
	move.l	#$20000,$18(a6)
	move.b	$2C(a6),d0
	beq.s	locret_8A4FBE
	neg.l	$18(a6)

locret_8A4FBE:
	rts
; -------------------------------------------------------------------------
unk_8A4FC0:
	dc.b	8
	dc.b	0
	dc.b	8
	dc.b	1
	dc.b	8
	dc.b	2
	dc.b	8
	dc.b	2
	dc.b	8
	dc.b	1
	dc.b	8
	dc.b	0
	dc.b	$81
	dc.b	0
	dc.b	1
	dc.b	0
; -------------------------------------------------------------------------

loc_8A4FD0:
	move.l	$C(a6),d0
	subi.l	#$4000,d0
	move.l	d0,$C(a6)
	subq.b	#1,$35(a6)
	bne.s	locret_8A4FF0
	move.b	#$50,$35(a6)
	move.w	#8,$2A(a6)

locret_8A4FF0:
	rts
; -------------------------------------------------------------------------

loc_8A4FF2:
	move.l	8(a6),d0
	add.l	$18(a6),d0
	move.l	d0,8(a6)
	move.w	8(a6),d0
	move.w	$30(a6),d1
	move.w	$32(a6),d2
	jsr	sub_8B17FC
	bcc.s	loc_8A5026
	move.l	$18(a6),d0
	neg.l	d0
	move.l	d0,$18(a6)
	addq.b	#1,$2C(a6)
	andi.b	#1,$2C(a6)

loc_8A5026:
	andi.w	#$FFFE,$20(a6)
	move.b	$2C(a6),d0
	bne.s	loc_8A5038
	ori.w	#1,$20(a6)

loc_8A5038:
	lea	unk_8A5084,a0
	lea	off_8A508C,a1
	jsr	sub_89BA24
	subq.w	#1,$2E(a6)
	bne.s	locret_8A5060
	move.w	#$C,$2A(a6)
	clr.w	$26(a6)
	move.w	#$F0,$2E(a6)

locret_8A5060:
	rts
; -------------------------------------------------------------------------

loc_8A5062:
	move.l	$C(a6),d0
	addi.l	#$4000,d0
	move.l	d0,$C(a6)
	subq.b	#1,$35(a6)
	bne.s	locret_8A5082
	move.b	#$50,$35(a6)
	move.w	#0,$2A(a6)

locret_8A5082:
	rts
; -------------------------------------------------------------------------
unk_8A5084:
	dc.b	2
	dc.b	3
	dc.b	2
	dc.b	4
	dc.b	$81
	dc.b	0
	dc.b	1
	dc.b	3
off_8A508C:
	dc.l	unk_9D941C
	dc.l	unk_9D9424
	dc.l	unk_9D942C
	dc.l	unk_9D9434
	dc.l	unk_9D9440

; =============== S U B R O U T I N E =======================================


