Obj2_0260:
	move.b	$28(a6),d0
	bne.s	loc_897F00
	move.b	#1,$28(a6)
	move.l	#unk_897F80,$10(a6)
	move.b	#2,$10(a6)
	move.w	#$6200,$20(a6)
	move.w	#$2080,4(a6)
	move.w	#0,$26(a6)
	move.w	#$1010,$22(a6)
	clr.w	$2A(a6)
	move.l	#$1000100,$3C(a6)
	clr.w	$30(a6)

loc_897F00:
	move.w	$2A(a6),d0
	jsr	loc_897F28(pc,d0.w)
	lea	unk_897F3C,a0
	lea	off_897F34,a1
	jsr	sub_89BA24
	move.b	$2C(a6),d0
	beq.s	locret_897F26
	jsr	DeleteObject

locret_897F26:
	rts

; -------------------------------------------------------------------------

loc_897F28:
	bra.w	locret_897F44
; -------------------------------------------------------------------------
	bra.w	loc_897F46
; -------------------------------------------------------------------------
	bra.w	loc_897F66
; -------------------------------------------------------------------------
off_897F34:
	dc.l	unk_897F80
	dc.l	unk_897F84
unk_897F3C:
	dc.b	1
	dc.b	0
	dc.b	1
	dc.b	1
	dc.b	$81
	dc.b	0
	dc.b	1
	dc.b	0
; -------------------------------------------------------------------------

locret_897F44:
	rts
; -------------------------------------------------------------------------

loc_897F46:
	move.w	$30(a6),d0
	add.w	d0,d0
	move.w	word_897F88(pc,d0.w),d0
	move.w	d0,$3E(a6)
	addq.w	#1,$30(a6)
	cmpi.w	#7,$30(a6)
	bne.s	locret_897F64
	clr.w	$2A(a6)

locret_897F64:
	rts
; -------------------------------------------------------------------------

loc_897F66:
	move.w	$30(a6),d0
	add.w	d0,d0
	move.w	word_897F88(pc,d0.w),d0
	move.w	d0,$3E(a6)
	subq.w	#1,$30(a6)
	bne.s	locret_897F7E
	clr.w	$2A(a6)

locret_897F7E:
	rts
; -------------------------------------------------------------------------
unk_897F80:
	dc.b	0
	dc.b	$FC
	dc.b	2
	dc.b	$80
unk_897F84:
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	$81
word_897F88:
	dc.w	$100
	dc.b	0
	dc.b	$80
	dc.b	0
	dc.b	$40
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	4

; =============== S U B R O U T I N E =======================================

