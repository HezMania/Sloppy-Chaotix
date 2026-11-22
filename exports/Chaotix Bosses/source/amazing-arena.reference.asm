; Read-only source excerpt for porting; NOT included in the engine build.
off_8B4B98:
	dc.w	loc_8B4BAE-*
	dc.w	loc_8B4EE2-*
	dc.w	loc_8B4CAE-*
	dc.w	loc_8B55C2-*
	dc.w	sub_8B5474-*
	dc.w	sub_8B56F0-*
	dc.w	sub_8B580E-*
	dc.w	sub_8B5B86-*
	dc.w	sub_8B5C80-*
	dc.w	sub_8B5EA6-*
	dc.w	sub_8B83FE-*
; -------------------------------------------------------------------------

loc_8B4BAE:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B4BBC(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8B4BBC:
	dc.w	loc_8B4BC2-*
	dc.w	sub_8B4C3A-*
	dc.w	sub_8B4C4A-*
; -------------------------------------------------------------------------

loc_8B4BC2:
	bsr.w	sub_8B4C64
	bsr.s	sub_8B4B6C
	bsr.w	loc_8B4C74
	moveq	#6,d0
	jsr	GetFreeObjectsLeft
	cmpi.w	#5,d0
	blt.s	locret_8B4C38
	moveq	#2,d7
	move.w	#$200,d6

loc_8B4BE0:
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	AllocateObject
	move.w	6(a6),6(a0)
	move.w	d6,$24(a0)
	addi.w	#$200,d6
	dbf	d7,loc_8B4BE0
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	AllocateObject
	move.w	6(a6),6(a0)
	move.w	#$A00,$24(a0)
	move.w	#$8000,4(a6)
	move.l	#$49,$10(a6)
	move.w	#0,$20(a6)
	move.w	#8,byte_FFFBD4
	clr.w	word_FFFBD6
	addq.b	#2,$25(a6)

locret_8B4C38:
	rts

; =============== S U B R O U T I N E =======================================


sub_8B4C3A:
	tst.w	(a6)
	bne.s	locret_8B4C48
	addq.b	#2,$25(a6)
	move.w	#$78,$26(a6)

locret_8B4C48:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B4C4A:
	subq.w	#1,$26(a6)
	bne.s	locret_8B4C62
	addi.l	#$2710,score
	jsr	sub_891058
	bra.w	loc_8B56E8
; -------------------------------------------------------------------------

locret_8B4C62:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B4C64:
	lea	unk_8B4C6E(pc),a0
	jmp	sub_882EF8

; -------------------------------------------------------------------------
unk_8B4C6E:
	dc.b	$36
	dc.b	$3C
	dc.b	$49
	dc.b	$60
	dc.b	$FF
	dc.b	0
; -------------------------------------------------------------------------

loc_8B4C74:
	bsr.w	sub_8B4C7C
	bra.w	loc_8B4C8E

; =============== S U B R O U T I N E =======================================


sub_8B4C7C:
	lea	unk_892CF6,a0
	move.w	#$3C,d0
	moveq	#$1F,d1
	jmp	LoadMarsPalette

; -------------------------------------------------------------------------

loc_8B4C8E:
	lea	unk_9D3086,a0
	move.w	#$60,d0
	moveq	#$20,d1
	bra.w	sub_8B4B36
; -------------------------------------------------------------------------

loc_8B4C9E:
	lea	unk_9D30C6,a0
	move.w	#$60,d0
	moveq	#$20,d1
	bra.w	sub_8B4B36
; -------------------------------------------------------------------------

loc_8B4CAE:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B4CBC(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8B4CBC:
	dc.w	loc_8B4CD0-*
	dc.w	loc_8B4D28-*
	dc.w	loc_8B4D6C-*
	dc.w	loc_8B4D86-*
	dc.w	loc_8B4D54-*
	dc.w	loc_8B4DAC-*
	dc.w	loc_8B4DBA-*
	dc.w	loc_8B4DDA-*
	dc.w	loc_8B4DEC-*
	dc.w	loc_8B4DF0-*
; -------------------------------------------------------------------------

loc_8B4CD0:
	move.w	a6,word_FFFBC4
	move.w	#$E00,8(a6)
	move.w	#$260,$C(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	lea	word_FFFBC8,a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$7080,4(a6)
	move.w	#$4901,$20(a6)
	lea	unk_8B4D1C(pc),a1
	moveq	#$B,d0

loc_8B4D08:
	move.b	(a1)+,(a0)+
	dbf	d0,loc_8B4D08
	clr.w	$28(a6)
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------
unk_8B4D1C:
	dc.b	0
	dc.b	0
	dc.b	7
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	8
	dc.b	1
	dc.b	$10
	dc.b	0
	dc.b	9
	dc.b	$81
; -------------------------------------------------------------------------

loc_8B4D28:
	btst	#3,byte_FFC21D
	bne.s	locret_8B4D52
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8B4D52
	move.w	6(a6),6(a0)
	move.w	#$800,$24(a0)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	clr.w	$26(a6)

locret_8B4D52:
	rts
; -------------------------------------------------------------------------

loc_8B4D54:
	movea.w	byte_FFFBC2,a0
	moveq	#0,d0
	move.b	$27(a0),d0
	add.w	d0,d0
	move.w	word_8B4D80(pc,d0.w),d0
	bsr.w	sub_8B4EB4
	bsr.w	sub_8B4ECC

loc_8B4D6C:
	bclr	#7,$28(a6)
	beq.s	locret_8B4D7E
	move.b	$28(a6),$25(a6)
	clr.w	$28(a6)

locret_8B4D7E:
	rts
; -------------------------------------------------------------------------
word_8B4D80:
	dc.w	$18
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	$10
; -------------------------------------------------------------------------

loc_8B4D86:
	lea	word_FFFBC8,a0
	moveq	#1,d0
	and.w	byte_FFE004,d0
	bne.s	loc_8B4D9E
	cmpi.b	#3,8(a0)
	beq.s	loc_8B4D9E
	subq.b	#1,8(a0)

loc_8B4D9E:
	bsr.w	sub_8B4E0C
	bne.s	loc_8B4DA8
	addq.b	#2,$25(a6)

loc_8B4DA8:
	bra.w	sub_8B4ECC
; -------------------------------------------------------------------------

loc_8B4DAC:
	bsr.w	sub_8B4E0C
	bne.s	loc_8B4DB6
	subq.b	#2,$25(a6)

loc_8B4DB6:
	bra.w	sub_8B4ECC
; -------------------------------------------------------------------------

loc_8B4DBA:
	bsr.w	sub_8B4E5E
	bne.s	loc_8B4DD6
	movea.w	byte_FFFBC2,a4
	tst.b	$29(a4)
	bne.s	loc_8B4DD2
	move.b	#$80,$29(a4)
	cmp.w	d0,d0

loc_8B4DD2:
	addq.b	#2,$25(a6)

loc_8B4DD6:
	bra.w	sub_8B4ECC
; -------------------------------------------------------------------------

loc_8B4DDA:
	bclr	#7,$28(a6)
	beq.s	loc_8B4DEC
	move.b	$28(a6),$25(a6)
	clr.w	$28(a6)

loc_8B4DEC:
	
	bra.w	sub_8B4ECC
; -------------------------------------------------------------------------

loc_8B4DF0:
	move.l	$1C(a6),d0
	add.l	d0,$C(a6)
	addi.l	#$2000,$1C(a6)
	cmpi.w	#$28C,$C(a6)
	bcc.w	loc_8B56E8
	rts

; =============== S U B R O U T I N E =======================================


sub_8B4E0C:
	lea	word_FFFBC8,a0
	subq.b	#1,$26(a6)
	bpl.s	loc_8B4E18
	cmp.w	d0,d0

loc_8B4E18:
	bne.s	locret_8B4E48
	move.b	#5,$26(a6)
	moveq	#0,d0
	moveq	#4,d2
	move.b	$27(a6),d0
	moveq	#0,d1
	movea.w	byte_FFFBC2,a1
	move.b	$27(a1),d1
	move.b	byte_8B4E5A(pc,d1.w),d1
	cmp.b	d1,d0
	lea	unk_9D3106,a1
	bne.s	loc_8B4E4A
	move.l	(a1,d0.w),d1
	move.l	d1,(a0)
	cmp.w	d0,d0

locret_8B4E48:
	rts
; -------------------------------------------------------------------------

loc_8B4E4A:
	blt.s	loc_8B4E4E
	neg.b	d2

loc_8B4E4E:
	add.b	d2,$27(a6)
	move.l	(a1,d0.w),d1
	move.l	d1,(a0)
	rts

; -------------------------------------------------------------------------
byte_8B4E5A:
	dc.b	$18
	dc.b	$20
	dc.b	$10
	dc.b	0

; =============== S U B R O U T I N E =======================================


sub_8B4E5E:
	lea	word_FFFBC8,a0
	subq.b	#1,$26(a6)
	bpl.s	loc_8B4E6C
	clr.b	$26(a6)

loc_8B4E6C:
	beq.s	loc_8B4E70
	rts
; -------------------------------------------------------------------------

loc_8B4E70:
	move.b	#5,$26(a6)
	moveq	#0,d0
	move.b	$27(a6),d0
	move.w	$14(a6),d1
	cmpi.w	#$A0,d1
	lea	unk_9D3106,a1
	bgt.s	loc_8B4EA4
	cmpi.w	#8,d0
	beq.s	loc_8B4E9C
	subq.b	#4,$27(a6)
	move.l	(a1,d0.w),(a0)
	rts
; -------------------------------------------------------------------------

loc_8B4E9C:
	move.l	(a1,d0.w),(a0)
	cmp.w	d0,d0
	rts
; -------------------------------------------------------------------------

loc_8B4EA4:
	cmpi.w	#$28,d0
	beq.s	loc_8B4E9C
	addq.b	#4,$27(a6)
	move.l	(a1,d0.w),(a0)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B4EB4:
	ext.w	d0
	move.b	d0,$27(a6)
	lea	unk_9D3106,a0
	move.l	(a0,d0.w),d1
	lea	word_FFFBC8,a0
	move.l	d1,(a0)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B4ECC:
	movea.w	byte_FFFBC2,a0
	move.w	8(a0),8(a6)
	moveq	#$28,d0
	add.w	$C(a0),d0
	move.w	d0,$C(a6)
	rts

; -------------------------------------------------------------------------

loc_8B4EE2:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B4EF0(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8B4EF0:
	dc.w	loc_8B4F22-*
	dc.w	sub_8B4F6E-*
	dc.w	sub_8B4FA4-*
	dc.w	sub_8B4FC0-*
	dc.w	sub_8B4FA4-*
	dc.w	sub_8B501A-*
	dc.w	sub_8B5074-*
	dc.w	loc_8B50AE-*
	dc.w	loc_8B50EE-*
	dc.w	loc_8B5146-*
	dc.w	loc_8B5190-*
	dc.w	loc_8B523A-*
	dc.w	loc_8B5292-*
	dc.w	loc_8B5146-*
	dc.w	loc_8B5190-*
	dc.w	loc_8B523A-*
	dc.w	loc_8B4F18-*
	dc.w	loc_8B52FA-*
	dc.w	loc_8B5350-*
	dc.w	loc_8B5364-*
; -------------------------------------------------------------------------

loc_8B4F18:
	move.b	#$10,$25(a6)
	bra.w	loc_8B50EE
; -------------------------------------------------------------------------

loc_8B4F22:
	move.w	a6,byte_FFFBC2
	move.w	#$4900,$20(a6)
	lea	unk_8B52EA(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	#0,$27(a6)
	move.w	#$E80,8(a6)
	move.w	#$200,$C(a6)
	move.w	#$7800,4(a6)
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	move.w	#$182C,$22(a6)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	rts

; =============== S U B R O U T I N E =======================================


sub_8B4F6E:
	bclr	#7,$29(a6)
	beq.s	locret_8B4FA2
	tst.b	$29(a6)
	bne.s	loc_8B4F88
	move.b	#$80,5(a6)
	clr.w	$28(a6)
	rts
; -------------------------------------------------------------------------

loc_8B4F88:
	clr.l	$18(a6)
	clr.l	$1C(a6)
	move.w	#$78,$2E(a6)
	clr.w	$26(a6)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)

locret_8B4FA2:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B4FA4:
	subq.w	#1,$2E(a6)
	bpl.s	loc_8B4FB0
	move.w	#$3B,$2E(a6)

loc_8B4FB0:
	bne.w	loc_8B4FBA
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8B4FBA:
	moveq	#4,d0
	bra.w	sub_8B545E


; =============== S U B R O U T I N E =======================================


sub_8B4FC0:
	tst.w	$18(a6)
	bne.s	loc_8B4FE8
	move.l	#$FFFF0000,$18(a6)
	lea	unk_8B52F2(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	#1,$27(a6)
	subi.w	#$C00,4(a6)

loc_8B4FE8:
	moveq	#4,d0
	bsr.w	sub_8B545E
	move.l	$18(a6),d0
	add.l	d0,8(a6)
	movea.w	word_FFFBC4,a0
	move.w	8(a6),d0
	move.w	8(a0),d1
	cmp.w	d0,d1
	bne.s	locret_8B5018
	clr.l	$18(a6)
	clr.l	$1C(a6)
	move.w	#$5A,$2E(a6)
	addq.b	#2,$25(a6)

locret_8B5018:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B501A:
	tst.l	$1C(a6)
	bne.s	loc_8B5046
	move.l	#$8000,$1C(a6)
	lea	unk_8B52EA(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	#0,$27(a6)
	movea.w	word_FFFBC6,a0
	move.b	#4,$25(a0)

loc_8B5046:
	move.l	$1C(a6),d0
	add.l	d0,$C(a6)
	move.w	$C(a6),d0
	movea.w	word_FFFBC4,a0
	moveq	#$FFFFFFD3,d1
	add.w	$C(a0),d1
	cmp.w	d0,d1
	bgt.s	locret_8B5072
	move.b	#$C,$26(a6)
	move.l	#$10000,$1C(a6)
	addq.b	#2,$25(a6)

locret_8B5072:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B5074:
	subq.b	#1,$26(a6)
	bmi.s	loc_8B507C
	rts
; -------------------------------------------------------------------------

loc_8B507C:
	move.l	$1C(a6),d0
	add.l	d0,$C(a6)
	move.w	$C(a6),d0
	movea.w	word_FFFBC4,a5
	moveq	#$FFFFFFD8,d1
	add.w	$C(a5),d1
	cmp.w	d0,d1
	bgt.s	locret_8B50AC
	tst.b	$28(a5)
	bne.s	loc_8B50A4
	move.b	#$86,$28(a5)
	cmp.w	d0,d0

loc_8B50A4:
	clr.b	$26(a6)
	addq.b	#2,$25(a6)

locret_8B50AC:
	rts

; -------------------------------------------------------------------------

loc_8B50AE:
	moveq	#4,d0
	bsr.w	sub_8B545E
	subi.l	#$C000,$C(a6)
	cmpi.w	#$1E8,$C(a6)
	ble.s	loc_8B50C6
	rts
; -------------------------------------------------------------------------

loc_8B50C6:
	clr.b	$26(a6)
	move.l	#$20000,$18(a6)
	lea	unk_8B52F6(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	#2,$27(a6)
	addq.b	#2,$25(a6)
	bra.w	loc_8B53E0
; -------------------------------------------------------------------------

loc_8B50EE:
	
	moveq	#$1F,d0
	and.b	$26(a6),d0
	bne.s	loc_8B510C
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8B510C
	move.w	6(a6),6(a0)
	move.w	#$E00,$24(a0)

loc_8B510C:
	addq.b	#1,$26(a6)
	moveq	#4,d0
	bsr.w	sub_8B545E
	move.l	$18(a6),d0
	add.l	d0,8(a6)
	cmpi.w	#$EF0,8(a6)
	bcs.s	loc_8B5142
	addq.b	#2,$25(a6)
	clr.w	$2E(a6)
	lea	unk_8B52EA(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	#0,$27(a6)

loc_8B5142:
	bra.w	loc_8B53E0
; -------------------------------------------------------------------------

loc_8B5146:
	moveq	#4,d0
	bsr.w	sub_8B545E
	subi.l	#$C000,$C(a6)
	cmpi.w	#$1D8,$C(a6)
	bgt.s	loc_8B518C
	addq.b	#2,$25(a6)
	clr.l	$1C(a6)
	clr.w	$2E(a6)
	lea	unk_8B52F2(pc),a0
	lea	unk_8B52F6(pc),a1
	moveq	#1,d0
	cmpi.w	#$A0,$14(a6)
	bgt.s	loc_8B517E
	exg.l	a0,a1
	moveq	#2,d0

loc_8B517E:
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	d0,$27(a6)

loc_8B518C:
	bra.w	loc_8B53E0
; -------------------------------------------------------------------------

loc_8B5190:
	subq.w	#1,$2E(a6)
	bpl.s	loc_8B51CC
	clr.w	$28(a6)
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8B51B4
	move.w	6(a6),6(a0)
	move.w	#$C00,$24(a0)

loc_8B51B4:
	movea.w	word_FFFBC4,a5
	tst.b	$28(a5)
	bne.s	loc_8B51C6
	move.b	#$8C,$28(a5)
	cmp.w	d0,d0

loc_8B51C6:
	move.w	#$B4,$2E(a6)

loc_8B51CC:
	bne.s	loc_8B51F0
	clr.w	$2E(a6)
	movea.w	word_FFFBC4,a5
	tst.b	$28(a5)
	bne.s	loc_8B51E4
	move.b	#$8A,$28(a5)
	cmp.w	d0,d0

loc_8B51E4:
	addq.b	#2,$25(a6)
	clr.w	$28(a6)
	bra.w	loc_8B53E0
; -------------------------------------------------------------------------

loc_8B51F0:
	bclr	#7,$29(a6)
	beq.s	loc_8B5236
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8B5236
	move.w	6(a6),6(a0)
	move.w	#$804,$24(a0)
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8B5236
	move.w	6(a6),6(a0)
	moveq	#2,d0
	and.w	byte_FFE004,d0
	move.w	#$1000,$24(a0)
	add.b	d0,$24(a0)

loc_8B5236:
	bra.w	loc_8B53E0
; -------------------------------------------------------------------------

loc_8B523A:
	tst.b	$2E(a6)
	bne.s	loc_8B525A
	cmpi.w	#$1E8,$C(a6)
	bgt.s	loc_8B525A
	addi.l	#$C000,$C(a6)
	moveq	#4,d0
	bsr.w	sub_8B545E
	bra.w	loc_8B53E0
; -------------------------------------------------------------------------

loc_8B525A:
	clr.w	$2E(a6)
	tst.w	$18(a6)
	bmi.w	loc_8B50C6
	bra.w	loc_8B526A
; -------------------------------------------------------------------------

loc_8B526A:
	clr.b	$26(a6)
	move.l	#$FFFE0000,$18(a6)
	lea	unk_8B52F2(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	#1,$27(a6)
	addq.b	#2,$25(a6)
	bra.w	loc_8B53E0
; -------------------------------------------------------------------------

loc_8B5292:
	moveq	#$1F,d0
	and.b	$26(a6),d0
	bne.s	loc_8B52B0
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8B52B0
	move.w	6(a6),6(a0)
	move.w	#$E00,$24(a0)

loc_8B52B0:
	addq.b	#1,$26(a6)
	moveq	#4,d0
	bsr.w	sub_8B545E
	move.l	$18(a6),d0
	add.l	d0,8(a6)
	cmpi.w	#$E10,8(a6)
	bcc.s	loc_8B52E6
	addq.b	#2,$25(a6)
	clr.w	$2E(a6)
	lea	unk_8B52EA(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	#0,$27(a6)

loc_8B52E6:
	bra.w	loc_8B53E0
; -------------------------------------------------------------------------
unk_8B52EA:
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$81
unk_8B52F2:
	dc.b	0
	dc.b	0
	dc.b	1
	dc.b	$80
unk_8B52F6:
	dc.b	0
	dc.b	0
	dc.b	1
	dc.b	$81
; -------------------------------------------------------------------------

loc_8B52FA:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8B533A
	move.w	6(a6),6(a0)
	move.w	#$1400,$24(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#$1F,$30(a0)
	move.w	#$3F,$32(a0)
	move.w	#$5A,$26(a0)
	move.b	#$78,$26(a6)
	move.b	4(a6),4(a0)

loc_8B533A:
	movea.w	word_FFFBC4,a5
	tst.b	$28(a5)
	bne.s	loc_8B534C
	move.b	#$92,$28(a5)
	cmp.w	d0,d0

loc_8B534C:
	addq.b	#2,$25(a6)

loc_8B5350:
	addi.l	#$2000,$C(a6)
	subq.b	#1,$26(a6)
	bne.s	locret_8B5362
	addq.b	#2,$25(a6)

locret_8B5362:
	rts
; -------------------------------------------------------------------------

loc_8B5364:
	subq.b	#1,$26(a6)
	bpl.s	loc_8B538A
	move.b	#5,$26(a6)
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	move.b	#2,$10(a6)

loc_8B538A:
	bne.s	loc_8B53B2
	move.b	#5,$26(a6)
	moveq	#0,d0
	move.b	$27(a6),d0
	move.b	byte_8B53D6(pc,d0.w),d0
	bmi.s	loc_8B53B2
	add.w	d0,d0
	lea	off_8B53DA(pc,d0.w),a0
	adda.w	(a0),a0
	move.b	$10(a6),d0
	move.l	a0,$10(a6)
	move.b	d0,$10(a6)

loc_8B53B2:
	cmpi.w	#$180,$14(a6)
	bgt.s	loc_8B53C8
	addq.w	#3,8(a6)
	subq.w	#1,$3C(a6)
	subq.w	#1,$3E(a6)
	rts
; -------------------------------------------------------------------------

loc_8B53C8:
	movea.w	word_FFFBC6,a0
	move.b	#$C,$25(a0)
	bra.w	loc_8B56E8
; -------------------------------------------------------------------------
byte_8B53D6:
	dc.b	0 
	dc.b	2
	dc.b	$FF
	dc.b	0
off_8B53DA:
	dc.w	unk_8B52EA-*
	dc.w	unk_8B52F2-*
	dc.w	unk_8B52F6-*
; -------------------------------------------------------------------------

loc_8B53E0:
	movea.w	p1_object,a0
	bsr.w	sub_8B4AB8
	bcs.s	loc_8B53FC
	movea.w	p2_object,a0
	bsr.w	sub_8B4AB8
	bcs.s	loc_8B53FC
	tst.w	word_FFFBD6
	bgt.s	loc_8B543C
	rts
; -------------------------------------------------------------------------

loc_8B53FC:
	btst	#4,$25(a0)
	bne.s	loc_8B540C
	moveq	#1,d0
	jmp	sub_88FBB2
; -------------------------------------------------------------------------

loc_8B540C:
	tst.w	word_FFFBD6
	bgt.s	loc_8B543C
	movea.w	word_FFFBC6,a0
	move.b	#8,$25(a0)
	moveq	#SFX_BOSS_HIT,d0
	jsr	PlaySound
	move.w	#$3C,word_FFFBD6
	subq.w	#1,byte_FFFBD4
	bgt.s	loc_8B543C
	move.b	#$22,$25(a6)
	clr.b	$26(a6)
	rts
; -------------------------------------------------------------------------

loc_8B543C:
	move.w	word_FFFBD6,d0
	subq.w	#1,word_FFFBD6
	move.w	word_FFFBD6,d1
	eor.w	d1,d0
	btst	#1,d0
	bne.s	loc_8B5452
	rts
; -------------------------------------------------------------------------

loc_8B5452:
	btst	#1,d1
	beq.w	loc_8B4C8E
	bra.w	loc_8B4C9E

; =============== S U B R O U T I N E =======================================


sub_8B545E:
	move.b	$26(a6),d2
	add.b	d0,$26(a6)
	jsr	CalcSine
	ext.l	d1
	add.l	d1,$C(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B5474:
	tst.w	byte_FFFBD4
	beq.w	loc_8B56E8
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B548A(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8B548A:
	dc.w	loc_8B5492-*
	dc.w	loc_8B5512-*
	dc.w	loc_8B5536-*
	dc.w	loc_8B55B2-*
; -------------------------------------------------------------------------

loc_8B5492:
	move.w	#$7480,4(a6)
	move.l	#$305,$10(a6)
	move.w	#$203,$20(a6)
	movea.w	byte_FFFBC2,a0
	move.w	8(a0),d0
	move.w	$C(a0),d1
	sub.w	cam_x_target,d0
	sub.w	cam_y_target,d1
	move.w	d0,d2
	move.w	d1,d3
	subi.w	#$28,d0
	addi.w	#$28,d2
	subi.w	#$2C,d1
	addi.w	#$2C,d3
	lea	$34(a6),a1
	move.w	d0,(a1)+
	move.w	d1,(a1)+
	move.w	d2,(a1)+
	move.w	d1,(a1)+
	move.w	d2,(a1)+
	move.w	d3,(a1)
	movea.w	word_FFFBC4,a0
	move.w	$14(a0),d0
	move.w	$16(a0),d1
	addi.w	#$1C,d0
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	move.w	#$78,$26(a6)
	movea.w	byte_FFFBC2,a4
	tst.b	$29(a4)
	bne.s	loc_8B550E
	move.b	#$80,$29(a4)
	cmp.w	d0,d0

loc_8B550E:
	addq.b	#2,$25(a6)

loc_8B5512:
	bchg	#7,5(a6)
	subq.w	#1,$26(a6)
	bne.s	locret_8B5534
	movea.w	byte_FFFBC2,a4
	tst.b	$29(a4)
	bne.s	loc_8B5530
	move.b	#$81,$29(a4)
	cmp.w	d0,d0

loc_8B5530:
	bra.w	loc_8B56E8
; -------------------------------------------------------------------------

locret_8B5534:
	rts
; -------------------------------------------------------------------------

loc_8B5536:
	move.w	#$7480,4(a6)
	move.l	#$305,$10(a6)
	move.w	#$204,$20(a6)
	lea	$2C(a6),a1
	movea.w	word_FFFBC4,a0
	moveq	#$22,d0
	moveq	#8,d1
	cmpi.w	#$73,$14(a0)
	blt.s	loc_8B5560
	neg.w	d0

loc_8B5560:
	add.w	$14(a0),d0
	add.w	$16(a0),d1
	move.w	d0,(a1)+
	move.w	d1,(a1)+
	move.w	d1,d3
	subi.w	#$24,d1
	addi.w	#$24,d3
	move.w	#$7C,d0
	move.w	#$C4,d2
	cmpi.w	#$A0,$2C(a6)
	bgt.s	loc_8B5598
	move.w	d0,(a1)+
	move.w	d1,(a1)+
	move.w	d2,(a1)+
	move.w	d1,(a1)+
	move.w	d2,(a1)+
	move.w	d3,(a1)+
	move.w	d0,(a1)+
	move.w	d3,(a1)+
	bra.s	loc_8B55A8
; -------------------------------------------------------------------------

loc_8B5598:
	move.w	d2,(a1)+
	move.w	d1,(a1)+
	move.w	d0,(a1)+
	move.w	d1,(a1)+
	move.w	d0,(a1)+
	move.w	d3,(a1)+
	move.w	d2,(a1)+
	move.w	d3,(a1)+

loc_8B55A8:
	move.w	#$78,$26(a6)
	addq.b	#2,$25(a6)

loc_8B55B2:
	bchg	#7,5(a6)
	subq.w	#1,$26(a6)
	beq.w	loc_8B56E8
	rts
; -------------------------------------------------------------------------

loc_8B55C2:
	movea.w	byte_FFFBC2,a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B55D4(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8B55D4:
	dc.w	loc_8B565A-*
	dc.w	loc_8B5670-*
	dc.w	loc_8B55E0-*
	dc.w	loc_8B560C-*
	dc.w	loc_8B5646-*
	dc.w	loc_8B56E8-*
; -------------------------------------------------------------------------

loc_8B55E0:
	clr.b	$2E(a6)
	clr.l	$1C(a6)
	move.b	#$23,$20(a6)
	move.l	#$4000,$18(a6)
	cmpi.w	#$A0,$14(a6)
	bcs.s	loc_8B5602
	neg.l	$18(a6)

loc_8B5602:
	bset	#7,5(a6)
	addq.b	#2,$25(a6)

loc_8B560C:
	addi.l	#$1C00,$1C(a6)
	jsr	MoveObject
	tst.w	$1C(a6)
	bmi.s	locret_8B5644
	moveq	#$D,d1
	add.w	$C(a6),d1
	cmpi.w	#$27C,d1
	bcs.s	loc_8B563A
	move.l	$1C(a6),d0
	asr.l	#4,d0
	neg.l	$1C(a6)
	add.l	d0,$1C(a6)

loc_8B563A:
	addq.b	#3,$2E(a6)
	bcc.s	locret_8B5644
	addq.b	#2,$25(a6)

locret_8B5644:
	rts
; -------------------------------------------------------------------------

loc_8B5646:
	move.b	#5,$12(a6)
	addq.b	#2,$25(a6)
	moveq	#SFX_31,d0
	jsr	PlaySound
	rts
; -------------------------------------------------------------------------

loc_8B565A:
	move.l	#$49,$10(a6)
	clr.w	$26(a6)
	move.b	$27(a4),$2E(a6)
	addq.b	#2,$25(a6)

loc_8B5670:
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	move.w	4(a4),4(a6)
	subi.w	#$400,4(a6)
	tst.w	byte_FFFBD4
	bne.s	loc_8B5692
	addq.b	#2,$25(a6)

loc_8B5692:
	moveq	#0,d0
	move.b	$27(a4),d0
	cmp.b	$2E(a6),d0
	beq.s	loc_8B56C0
	move.b	d0,$2E(a6)
	moveq	#$FFFFFFFE,d1
	add.b	$27(a6),d1
	ext.w	d1
	move.w	d0,d2
	add.w	d2,d2
	lea	off_9D3152,a0
	adda.w	d2,a0
	adda.w	(a0),a0
	adda.w	(a0,d1.w),a0
	move.w	(a0),$20(a6)

loc_8B56C0:
	add.w	d0,d0
	lea	off_9D3152,a0
	adda.w	d0,a0
	adda.w	(a0),a0
	lea	unk_9D313A,a1
	move.w	4(a6),-(sp)
	jsr	sub_9D1F6C
	beq.s	loc_8B56E2
	move.w	(a0),$20(a6)

loc_8B56E2:
	move.w	(sp)+,4(a6)
	rts
; -------------------------------------------------------------------------

loc_8B56E8:
	jsr	DeleteObject
	rts


; =============== S U B R O U T I N E =======================================


sub_8B56F0:
	movea.w	byte_FFFBC2,a4
	move.b	4(a4),4(a6)
	subi.w	#$400,4(a6)
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B571A(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B571A:
	dc.w	loc_8B5728-*
	dc.w	loc_8B573A-*
	dc.w	loc_8B5746-*
	dc.w	loc_8B5756-*
	dc.w	loc_8B576A-*
	dc.w	loc_8B5778-*
	dc.w	loc_8B56E8-*
; -------------------------------------------------------------------------

loc_8B5728:
	
	move.w	a6,word_FFFBC6
	move.l	#$49,$10(a6)
	move.b	#2,$25(a6)

loc_8B573A:
	move.b	$27(a4),$2E(a6)
	clr.b	5(a6)
	rts
; -------------------------------------------------------------------------

loc_8B5746:
	move.w	#$B00,$20(a6)
	move.b	#$C,$26(a6)
	addq.b	#2,$25(a6)

loc_8B5756:
	subq.b	#1,$26(a6)
	beq.s	loc_8B5728
	move.b	$27(a4),$2E(a6)
	move.b	5(a4),5(a6)
	rts
; -------------------------------------------------------------------------

loc_8B576A:
	clr.w	$26(a6)
	move.b	#$3C,$2F(a6)
	addq.b	#2,$25(a6)

loc_8B5778:
	subq.b	#1,$2F(a6)
	beq.s	loc_8B5728
	moveq	#0,d0
	move.b	$27(a4),d0
	cmp.b	$2E(a6),d0
	beq.s	loc_8B57DA
	move.b	d0,$2E(a6)
	moveq	#$FFFFFFFE,d1
	add.b	$27(a6),d1
	bmi.s	loc_8B57DA
	ext.w	d1
	move.w	d0,d2
	add.w	d2,d2
	lea	off_9D31E8,a0
	adda.w	d2,a0
	adda.w	(a0),a0
	adda.w	d1,a0
	tst.b	(a0)+
	bpl.s	loc_8B57BA
	move.b	#0,5(a6)
	move.b	#0,$30(a6)
	bra.s	loc_8B57DA
; -------------------------------------------------------------------------

loc_8B57BA:
	move.b	(a0),d1
	ext.w	d1
	add.w	d1,d1
	lea	off_9D320C,a0
	adda.w	(a0,d1.w),a0
	move.w	(a0),$20(a6)
	move.b	#$80,5(a6)
	move.b	#$80,$30(a6)

loc_8B57DA:
	add.w	d0,d0
	lea	off_9D31E8,a1
	adda.w	d0,a1
	adda.w	(a1),a1
	lea	off_9D320C,a0
	jsr	sub_9D1F6C
	beq.s	loc_8B57FE
	move.w	(a0),$20(a6)
	move.b	5(a6),$30(a6)

loc_8B57FE:
	move.b	5(a4),d0
	move.b	$30(a6),d1
	and.b	d0,d1
	move.b	d1,5(a6)
	rts

; =============== S U B R O U T I N E =======================================


sub_8B580E:
	tst.w	byte_FFFBD4
	bne.s	loc_8B5820
	addq.w	#4,6(a6)
	move.w	#0,$24(a6)
	rts
; -------------------------------------------------------------------------

loc_8B5820:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B582E(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B582E:
	dc.w	loc_8B584E-*
	dc.w	loc_8B58A2-*
	dc.w	loc_8B58E2-*
	dc.w	loc_8B58CC-*
	dc.w	loc_8B592E-*
	dc.w	loc_8B59A6-*
	dc.w	loc_8B59D2-*
	dc.w	loc_8B59F4-*
	dc.w	loc_8B5A38-*
	dc.w	loc_8B56E8-*
unk_8B5842:
	dc.b	0
	dc.b	0
	dc.b	$22
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$22
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	$21
	dc.b	0
; -------------------------------------------------------------------------

loc_8B584E:
	lea	byte_FFFBD8,a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	lea	unk_8B5842(pc),a1
	move.l	(a1)+,(a0)+
	move.l	(a1)+,(a0)+
	moveq	#7,d0

loc_8B5866:
	move.l	(a1),(a0)+
	dbf	d0,loc_8B5866
	move.b	#$80,-(a0)
	move.w	#$4900,$20(a6)
	movea.w	byte_FFFBC2,a0
	move.w	4(a0),4(a6)
	subi.w	#$800,4(a6)
	moveq	#$1C,d0
	cmpi.b	#1,$27(a0)
	beq.s	loc_8B5892
	neg.w	d0

loc_8B5892:
	move.w	d0,$30(a6)
	clr.l	$28(a6)
	clr.l	$2C(a6)
	addq.b	#2,$25(a6)

loc_8B58A2:
	move.w	$2C(a6),d0
	cmpi.w	#$40,d0
	bne.s	loc_8B58B6
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8B58B6:
	addq.w	#2,$2C(a6)
	bsr.w	sub_8B5A8E
	bsr.w	sub_8B5ABE
	move.b	byte_FFFBDC,byte_FFFBD8
	bra.w	sub_8B5A70
; -------------------------------------------------------------------------

loc_8B58CC:
	subq.w	#1,$26(a6)
	bpl.s	loc_8B58D8
	move.w	#$14,$26(a6)

loc_8B58D8:
	bne.s	loc_8B58DE
	addq.b	#2,$25(a6)

loc_8B58DE:
	bra.w	sub_8B5A70
; -------------------------------------------------------------------------

loc_8B58E2:
	addq.b	#8,$26(a6)
	move.b	$26(a6),d2
	cmpi.b	#$81,d2
	bcs.s	loc_8B58F6
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8B58F6:
	jsr	CalcSine
	moveq	#9,d3
	asr.w	d3,d1
	tst.w	$30(a6)
	bmi.s	loc_8B5908
	neg.w	d1

loc_8B5908:
	move.w	d1,$28(a6)
	asr.w	#8,d0
	move.w	d0,$2C(a6)
	bsr.w	sub_8B5A8E
	bsr.w	sub_8B5ABE
	move.b	byte_FFFBDC,byte_FFFBD8
	bsr.w	sub_8B5AEC
	move.b	byte_FFFBDD,byte_FFFBD9
	bra.w	sub_8B5A70
; -------------------------------------------------------------------------

loc_8B592E:
	movea.w	byte_FFFBC2,a0
	move.w	8(a0),d0
	move.w	$C(a0),d1
	add.w	$30(a6),d0
	subq.w	#6,d1
	add.w	d0,$28(a6)
	add.w	d1,$2C(a6)
	movea.w	p1_object,a0
	btst	#1,rubberband_flags
	beq.s	loc_8B5960
	cmpi.b	#$14,7(a0)
	bne.s	loc_8B5960
	movea.w	p2_object,a0

loc_8B5960:
	move.w	8(a0),d0
	move.w	$C(a0),d1
	sub.w	$28(a6),d0
	sub.w	$2C(a6),d1
	move.w	d0,d2
	bpl.s	loc_8B5976
	neg.w	d2

loc_8B5976:
	cmpi.w	#$100,d2
	bcs.s	loc_8B5988
	move.w	#$FF,d2
	tst.w	d0
	bpl.s	loc_8B5986
	neg.w	d2

loc_8B5986:
	move.w	d2,d0

loc_8B5988:
	swap	d0
	swap	d1
	clr.w	d0
	clr.w	d1
	asr.l	#5,d0
	asr.l	#5,d1
	move.l	d0,$18(a6)
	move.l	d1,$1C(a6)
	move.w	#$20,$26(a6)
	addq.b	#2,$25(a6)

loc_8B59A6:
	move.l	$18(a6),d0
	add.l	d0,$28(a6)
	move.l	$1C(a6),d0
	add.l	d0,$2C(a6)
	bsr.w	sub_8B5B08
	move.w	$28(a6),d0
	move.w	$2C(a6),d1
	bsr.w	loc_8B5E16
	subq.w	#1,$26(a6)
	bne.s	locret_8B59D0
	addq.b	#2,$25(a6)

locret_8B59D0:
	rts
; -------------------------------------------------------------------------

loc_8B59D2:
	subq.w	#1,$26(a6)
	bpl.s	loc_8B59DE
	move.w	#$14,$26(a6)

loc_8B59DE:
	bne.s	loc_8B59E4
	addq.b	#2,$25(a6)

loc_8B59E4:
	bsr.w	sub_8B5B08
	move.w	$28(a6),d0
	move.w	$2C(a6),d1
	bra.w	loc_8B5E16
; -------------------------------------------------------------------------

loc_8B59F4:
	movea.w	byte_FFFBC2,a0
	move.w	8(a0),d0
	move.w	$C(a0),d1
	add.w	$30(a6),d0
	subq.w	#6,d1
	sub.w	d0,$28(a6)
	sub.w	d1,$2C(a6)
	move.w	$28(a6),d0
	move.w	$2C(a6),d1
	neg.w	d0
	neg.w	d1
	swap	d0
	swap	d1
	clr.w	d0
	clr.w	d1
	asr.l	#5,d0
	asr.l	#5,d1
	move.l	d0,$18(a6)
	move.l	d1,$1C(a6)
	move.w	#$20,$26(a6)
	addq.b	#2,$25(a6)

loc_8B5A38:
	move.l	$18(a6),d0
	add.l	d0,$28(a6)
	move.l	$1C(a6),d0
	add.l	d0,$2C(a6)
	bsr.w	sub_8B5A8E
	bsr.w	sub_8B5ABE
	move.b	byte_FFFBDC,byte_FFFBD8
	bsr.w	sub_8B5AEC
	move.b	byte_FFFBDD,byte_FFFBD9
	bsr.w	sub_8B5A70
	subq.w	#1,$26(a6)
	bne.s	locret_8B5A6E
	addq.b	#2,$25(a6)

locret_8B5A6E:
	rts

; =============== S U B R O U T I N E =======================================


sub_8B5A70:
	movea.w	byte_FFFBC2,a0
	move.w	$30(a6),d0
	moveq	#$FFFFFFFA,d1
	add.w	8(a0),d0
	add.w	$C(a0),d1
	add.w	$28(a6),d0
	add.w	$2C(a6),d1
	bra.w	loc_8B5E16


; =============== S U B R O U T I N E =======================================


sub_8B5A8E:
	movea.w	byte_FFFBC2,a0
	move.w	8(a0),d0
	move.w	$28(a6),d1
	asr.w	#1,d1
	move.w	$30(a6),d2
	add.w	d0,d2
	add.w	d1,d2
	move.w	d2,8(a6)
	move.w	$C(a0),d0
	move.w	$2C(a6),d1
	asr.w	#1,d1
	moveq	#$FFFFFFFA,d2
	add.w	d0,d2
	add.w	d1,d2
	move.w	d2,$C(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B5ABE:
	move.w	$2C(a6),d7
	swap	d7
	clr.w	d7
	move.l	d7,d6
	asr.l	#3,d6
	move.w	$2C(a6),d5
	asr.w	#1,d5
	moveq	#4,d4
	moveq	#8,d3
	lea	byte_FFFBDC,a0

loc_8B5AD8:
	swap	d7
	move.w	d7,d2
	swap	d7
	sub.w	d5,d2
	move.b	d2,(a0)
	sub.l	d6,d7
	adda.w	d4,a0
	dbf	d3,loc_8B5AD8
	rts


; =============== S U B R O U T I N E =======================================


sub_8B5AEC:
	move.w	$28(a6),d7
	swap	d7
	clr.w	d7
	move.l	d7,d6
	asr.l	#3,d6
	move.w	$28(a6),d5
	asr.w	#1,d5
	moveq	#4,d4
	moveq	#8,d3
	lea	byte_FFFBDD,a0
	bra.s	loc_8B5AD8


; =============== S U B R O U T I N E =======================================


sub_8B5B08:
	movea.w	byte_FFFBC2,a0
	move.w	8(a0),d0
	add.w	$30(a6),d0
	move.w	d0,d6
	add.w	$28(a6),d0
	asr.w	#1,d0
	move.w	d0,8(a6)
	move.w	$C(a0),d0
	subq.w	#6,d0
	move.w	d0,d7
	add.w	$2C(a6),d0
	asr.w	#1,d0
	move.w	d0,$C(a6)
	move.w	$28(a6),d4
	sub.w	d6,d4
	swap	d4
	clr.w	d4
	move.l	d4,d6
	asr.l	#3,d6
	asr.l	#1,d4
	move.w	$2C(a6),d5
	sub.w	d7,d5
	swap	d5
	clr.w	d5
	move.l	d5,d7
	asr.l	#3,d7
	asr.l	#1,d5
	moveq	#8,d3
	lea	byte_FFFBDD,a0
	lea	byte_FFFBDC,a1
	lea	4,a2

loc_8B5B60:
	swap	d4
	move.b	d4,(a0)
	swap	d4
	sub.l	d6,d4
	adda.w	a2,a0
	swap	d5
	move.b	d5,(a1)
	swap	d5
	sub.l	d7,d5
	adda.w	a2,a1
	dbf	d3,loc_8B5B60
	move.b	byte_FFFBDC,byte_FFFBD8
	move.b	byte_FFFBDD,byte_FFFBD9
	rts


; =============== S U B R O U T I N E =======================================


sub_8B5B86:
	tst.w	byte_FFFBD4
	bne.s	loc_8B5B98
	addq.w	#4,6(a6)
	move.w	#$400,$24(a6)
	rts
; -------------------------------------------------------------------------

loc_8B5B98:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B5BA6(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B5BA6:
	dc.w	loc_8B5BCA-*
	dc.w	loc_8B5C06-*
unk_8B5BAA:
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$80
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	0
	dc.b	$80
	dc.b	0
	dc.b	$F8
	dc.b	0
	dc.b	$80
	dc.b	0
	dc.b	$FE
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	8
	dc.b	0
unk_8B5BC2:
	dc.b	0
	dc.b	0
	dc.b	$22
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$22
	dc.b	$81
; -------------------------------------------------------------------------

loc_8B5BCA:
	move.w	#$4900,$20(a6)
	lea	unk_8B5BC2(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	movea.w	byte_FFFBC2,a0
	moveq	#0,d0
	move.b	$27(a0),d0
	beq.w	loc_8B56E8
	lsl.w	#3,d0
	lea	unk_8B5BAA(pc,d0.w),a1
	move.w	(a1)+,$2E(a6)
	move.w	(a1)+,$30(a6)
	move.w	(a1)+,$32(a6)
	move.w	(a1),$34(a6)
	addq.b	#2,$25(a6)

loc_8B5C06:
	movea.w	byte_FFFBC2,a0
	move.w	4(a0),4(a6)
	move.w	$34(a6),d0
	move.b	$2E(a6),d2
	cmpi.b	#$40,d2
	ble.s	loc_8B5C20
	neg.w	d0

loc_8B5C20:
	add.w	d0,4(a6)
	cmp.b	$32(a6),d2
	beq.w	loc_8B56E8
	move.w	8(a0),8(a6)
	move.w	$C(a0),$C(a6)
	subq.w	#6,$C(a6)
	jsr	CalcSine
	moveq	#9,d2
	asr.w	d2,d0
	add.w	d0,8(a6)
	asr.w	#8,d1
	move.w	d1,d0
	asr.w	#2,d0
	add.w	d0,d1
	add.w	d1,$C(a6)
	move.w	$30(a6),d0
	add.w	d0,$2E(a6)
	movea.w	p1_object,a0
	jsr	sub_9D1FF2
	bcs.s	loc_8B5C78
	movea.w	p2_object,a0
	jsr	sub_9D1FF2
	bcs.s	loc_8B5C78
	rts
; -------------------------------------------------------------------------

loc_8B5C78:
	moveq	#1,d0
	jmp	sub_88FBB2

; =============== S U B R O U T I N E =======================================


sub_8B5C80:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B5C98(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	tst.w	byte_FFFBD4
	beq.w	loc_8B5D78
	rts
; -------------------------------------------------------------------------
off_8B5C98:
	dc.w	loc_8B5CA2-*
	dc.w	loc_8B5CE8-*
	dc.w	loc_8B5CFA-*
	dc.w	loc_8B5D2A-*
	dc.w	loc_8B5D50-*
; -------------------------------------------------------------------------

loc_8B5CA2:
	move.w	#$3600,$20(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	move.w	cam_x_target,d0
	addi.w	#$A0,d0
	move.w	d0,8(a6)
	move.w	d0,$2E(a6)
	movea.w	word_FFFBC4,a0
	move.w	$C(a0),d0
	addi.w	#$1B,d0
	move.w	d0,$C(a6)
	move.w	#$A0D,$22(a6)
	move.w	#$8080,4(a6)
	clr.w	$26(a6)
	bsr.w	sub_8B5E46
	addq.b	#2,$25(a6)

loc_8B5CE8:
	movea.w	2(a6),a0
	cmpi.b	#8,$24(a0)
	beq.s	locret_8B5CF8
	addq.b	#2,$25(a6)

locret_8B5CF8:
	rts
; -------------------------------------------------------------------------

loc_8B5CFA:
	move.l	$1C(a6),d0
	add.l	d0,$C(a6)
	addi.l	#$2000,$1C(a6)
	move.w	8(a6),d0
	moveq	#$C,d1
	add.w	$C(a6),d1
	jsr	sub_8F51E0
	beq.s	locret_8B5D28
	subi.w	#$C,d1
	move.w	d1,$C(a6)
	addq.b	#2,$25(a6)

locret_8B5D28:
	rts
; -------------------------------------------------------------------------

loc_8B5D2A:
	move.w	#$12C,$2C(a6)
	clr.l	$1C(a6)
	move.l	#$C000,$18(a6)
	movea.w	p1_object,a0
	cmpi.w	#$A0,$14(a0)
	bgt.s	loc_8B5D4C
	neg.l	$18(a6)

loc_8B5D4C:
	addq.b	#2,$25(a6)

loc_8B5D50:
	subq.w	#1,$2C(a6)
	beq.s	loc_8B5D78
	cmpi.w	#$1E,$2C(a6)
	bgt.s	loc_8B5D64
	bchg	#7,5(a6)

loc_8B5D64:
	bsr.w	sub_8B5D88
	bsr.w	sub_8B5E46
	bsr.w	sub_8B5DB2
	tst.w	$2C(a6)
	beq.s	loc_8B5D78
	rts
; -------------------------------------------------------------------------

loc_8B5D78:
	movea.w	byte_FFFBC2,a4
	addq.w	#4,6(a6)
	move.w	#$200,$24(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B5D88:
	move.w	$2E(a6),d0
	move.w	8(a6),d1
	sub.w	d0,d1
	bpl.s	loc_8B5D96
	neg.w	d1

loc_8B5D96:
	cmpi.w	#$80,d1
	bcs.s	loc_8B5DA0
	neg.l	$18(a6)

loc_8B5DA0:
	move.l	$18(a6),d0
	add.l	d0,8(a6)
	clr.w	d0
	rol.l	#1,d0
	move.b	d0,$21(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B5DB2:
	bsr.s	sub_8B5DFA
	bcc.s	loc_8B5DB8
	rts
; -------------------------------------------------------------------------

loc_8B5DB8:
	movea.w	p1_object,a0
	jsr	CheckObjCollision
	bcs.s	loc_8B5DD2
	movea.w	p2_object,a0
	jsr	CheckObjCollision
	bcs.s	loc_8B5DD2
	rts
; -------------------------------------------------------------------------

loc_8B5DD2:
	btst	#4,$25(a0)
	beq.s	loc_8B5DE6
	jsr	sub_8A304E
	clr.w	$2C(a6)
	rts
; -------------------------------------------------------------------------

loc_8B5DE6:
	moveq	#1,d0
	jmp	sub_88FBB2

; -------------------------------------------------------------------------
word_8B5DEE:
	dc.w	$FFFE
	dc.w	$FFD8
	dc.w	$FFE0
	dc.w	$FFE0
	dc.w	$FFD8
	dc.w	0

; =============== S U B R O U T I N E =======================================


sub_8B5DFA:
	moveq	#0,d0
	move.b	$2A(a6),d0
	movem.w	word_8B5DEE(pc,d0.w),d0-d1
	tst.w	$18(a6)
	bmi.s	loc_8B5E0E
	neg.w	d0

loc_8B5E0E:
	add.w	8(a6),d0
	add.w	$C(a6),d1

loc_8B5E16:
	movem.w	d0-d1,-(sp)
	movea.w	p1_object,a0
	jsr	sub_9D2038
	movem.w	(sp)+,d0-d1
	bcs.s	loc_8B5E38
	movea.w	p2_object,a0
	jsr	sub_9D2038
	bcs.s	loc_8B5E38
	rts
; -------------------------------------------------------------------------

loc_8B5E38:
	moveq	#1,d0
	jsr	sub_88FBB2
	ori	#1,ccr
	rts


; =============== S U B R O U T I N E =======================================


sub_8B5E46:
	lea	off_8B5E88(pc),a0
	lea	unk_8B5E76(pc),a1
	jsr	sub_9D1F6C
	bcs.s	loc_8B5E64
	beq.s	locret_8B5E62
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)

locret_8B5E62:
	rts
; -------------------------------------------------------------------------

loc_8B5E64:
	beq.s	loc_8B5E70
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)

loc_8B5E70:
	move.b	d0,$2A(a6)
	rts

; -------------------------------------------------------------------------
unk_8B5E76:
	dc.b	$82
	dc.b	0
	dc.b	$3C
	dc.b	0
	dc.b	$82
	dc.b	4
	dc.b	5
	dc.b	1
	dc.b	$82
	dc.b	8
	dc.b	$A
	dc.b	2
	dc.b	$82
	dc.b	4
	dc.b	5
	dc.b	1
	dc.b	$80
	dc.b	$80
off_8B5E88:
	dc.w	unk_8B5E8E-off_8B5E88
	dc.w	unk_8B5E96-off_8B5E88
	dc.w	unk_8B5E9E-off_8B5E88
unk_8B5E8E:
	dc.b	$EC
	dc.b	$10
	dc.b	3
	dc.b	1
	dc.b	$EC
	dc.b	$10
	dc.b	2
	dc.b	$81
unk_8B5E96:
	dc.b	$EC
	dc.b	$10
	dc.b	4
	dc.b	1
	dc.b	$EC
	dc.b	$10
	dc.b	2
	dc.b	$81
unk_8B5E9E:
	dc.b	$EC
	dc.b	$10
	dc.b	5
	dc.b	1
	dc.b	$EC
	dc.b	$10
	dc.b	2
	dc.b	$81

; =============== S U B R O U T I N E =======================================


sub_8B5EA6:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B5EB4(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B5EB4:
	dc.w	loc_8B5EBE-*
	dc.w	loc_8B5F38-*
	dc.w	loc_8B5F4C-*
	dc.w	loc_8B5F94-*
	dc.w	loc_8B5FD8-*
; -------------------------------------------------------------------------

loc_8B5EBE:
	move.w	cam_x_target,d0
	addi.w	#$A0,d0
	move.w	d0,8(a6)
	move.w	d0,$2E(a6)
	movea.w	word_FFFBC4,a0
	move.w	$C(a0),d0
	addq.w	#8,d0
	move.w	d0,$C(a6)
	move.w	#$C10,$22(a6)
	move.w	#$3600,$20(a6)
	bsr.w	sub_8B610E
	clr.l	$18(a6)
	clr.l	$1C(a6)
	clr.w	$1E(a6)
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8B5F24
	move.w	6(a6),6(a0)
	move.b	$24(a6),$24(a0)
	move.b	#8,$25(a0)
	clr.w	$18(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$1E(a6)

loc_8B5F24:
	lea	$34(a6),a0
	move.b	#$10,0(a0)
	move.w	#$8080,4(a6)
	addq.b	#2,$25(a6)

loc_8B5F38:
	movea.w	2(a6),a0
	cmpi.b	#8,$24(a0)
	beq.s	loc_8B5F48
	addq.b	#2,$25(a6)

loc_8B5F48:
	bra.w	loc_8B5FBA
; -------------------------------------------------------------------------

loc_8B5F4C:
	cmpi.b	#$40,$34(a6)
	beq.s	loc_8B5F5E
	moveq	#1,d0
	and.w	byte_FFE004,d0
	add.b	d0,$34(a6)

loc_8B5F5E:
	cmpi.w	#$228,$C(a6)
	blt.s	loc_8B5F8A
	addq.b	#2,$25(a6)
	move.w	#$12C,$2C(a6)
	move.l	#$10000,$18(a6)
	movea.w	p2_object,a0
	cmpi.w	#$A0,$14(a0)
	bgt.s	locret_8B5F88
	neg.l	$18(a6)

locret_8B5F88:
	rts
; -------------------------------------------------------------------------

loc_8B5F8A:
	addi.l	#$6000,$C(a6)
	bra.s	loc_8B5FBA
; -------------------------------------------------------------------------

loc_8B5F94:
	bsr.w	sub_8B6138
	subq.w	#1,$2C(a6)
	beq.s	loc_8B5FC0
	cmpi.w	#$1E,$2C(a6)
	bgt.s	loc_8B5FAC
	bchg	#7,5(a6)

loc_8B5FAC:
	bsr.w	sub_8B60E6
	bsr.w	sub_8B6062
	bne.s	loc_8B5FC0
	bsr.w	sub_8B609C

loc_8B5FBA:
	tst.w	byte_FFFBD4
	bne.s	locret_8B5FD6

loc_8B5FC0:
	movea.w	$1E(a6),a0
	clr.w	$2A(a0)
	movea.w	byte_FFFBC2,a4
	addq.w	#4,6(a6)
	move.w	#$200,$24(a6)

locret_8B5FD6:
	rts
; -------------------------------------------------------------------------

loc_8B5FD8:
	move.w	$2A(a6),d0
	beq.s	loc_8B5FEA
	movea.w	d0,a0
	move.w	6(a0),d0
	cmp.w	6(a6),d0
	beq.s	sub_8B5FF6

loc_8B5FEA:
	addq.w	#4,6(a6)
	move.w	#$200,$24(a6)
	rts

; =============== S U B R O U T I N E =======================================


sub_8B5FF6:
	bset	#7,$18(a6)
	bne.s	loc_8B600C
	move.l	#$23E,$10(a6)
	move.w	#$203,$20(a6)

loc_8B600C:
	move.w	4(a0),4(a6)
	addi.w	#$400,4(a6)
	move.w	8(a0),8(a6)
	move.w	$C(a0),$C(a6)
	move.w	8(a0),d0
	move.w	$C(a0),d1
	sub.w	cam_x_target,d0
	sub.w	cam_y_target,d1
	move.w	d0,$38(a6)
	move.w	d1,$3A(a6)
	lea	$34(a0),a0
	move.b	1(a0),d2
	ext.w	d2
	add.w	d2,d0
	add.w	d2,8(a6)
	move.b	0(a0),d2
	ext.w	d2
	add.w	d2,$C(a6)
	add.w	d2,d1
	move.w	d0,$3C(a6)
	move.w	d1,$3E(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B6062:
	movea.w	p1_object,a0
	bsr.w	sub_8B6072
	beq.s	loc_8B606E
	rts
; -------------------------------------------------------------------------

loc_8B606E:
	movea.w	p2_object,a0


; =============== S U B R O U T I N E =======================================


sub_8B6072:
	jsr	CheckObjCollision
	bcc.s	loc_8B6098
	btst	#4,$25(a0)
	beq.s	loc_8B6090
	jsr	sub_8A304E
	move.w	#1,$2C(a6)
	rts
; -------------------------------------------------------------------------

loc_8B6090:
	moveq	#1,d0
	jsr	sub_88FBB2

loc_8B6098:
	cmp.w	d0,d0
	rts


; =============== S U B R O U T I N E =======================================


sub_8B609C:
	lea	$34(a6),a1
	move.b	1(a1),d0
	move.b	0(a1),d1
	ext.w	d0
	ext.w	d1
	add.w	8(a6),d0
	add.w	$C(a6),d1
	movem.w	d0-d1,-(sp)
	movea.w	p1_object,a0
	jsr	sub_9D2038
	movem.w	(sp)+,d0-d1
	bcc.s	loc_8B60D0
	moveq	#1,d0
	jmp	sub_88FBB2
; -------------------------------------------------------------------------

loc_8B60D0:
	movea.w	p2_object,a0
	jsr	sub_9D2038
	bcs.s	loc_8B60DE
	rts
; -------------------------------------------------------------------------

loc_8B60DE:
	moveq	#1,d0
	jmp	sub_88FBB2


; =============== S U B R O U T I N E =======================================


sub_8B60E6:
	moveq	#8,d0
	bsr.w	sub_8B545E
	move.w	$2E(a6),d0
	move.w	8(a6),d1
	sub.w	d0,d1
	bpl.s	loc_8B60FA
	neg.w	d1

loc_8B60FA:
	cmpi.w	#$80,d1
	bcs.s	loc_8B6104
	neg.l	$18(a6)

loc_8B6104:
	move.l	$18(a6),d0
	add.l	d0,8(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B610E:
	lea	$30(a6),a1
	move.l	a1,$10(a6)
	move.b	#1,$10(a6)
	lea	unk_9D3224,a0
	move.l	(a0),$30(a6)
	move.l	4(a0),$34(a6)
	clr.w	$38(a6)
	move.w	#$200,$2A(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B6138:
	moveq	#0,d0
	tst.w	$18(a6)
	bpl.s	loc_8B6142
	moveq	#8,d0

loc_8B6142:
	lea	unk_9D3224,a0
	adda.w	d0,a0
	move.l	(a0),$30(a6)
	move.l	4(a0),$34(a6)
	move.w	$2A(a6),d0
	add.w	d0,$38(a6)
	moveq	#$20,d1
	move.b	$38(a6),d2
	bmi.s	loc_8B6166
	neg.w	d1

loc_8B6166:
	add.w	d1,$2A(a6)
	addi.b	#$40,d2
	jsr	CalcSine
	asr.w	#8,d0
	asr.w	#8,d1
	lea	$34(a6),a0
	move.b	d1,0(a0)
	move.b	d0,1(a0)
	rts


; =============== S U B R O U T I N E =======================================


Obj2_0290:
	moveq	#0,d0
	move.b	$28(a6),d0
	lea	off_8B6194(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B6194:
	dc.w	sub_8B6198-*
	dc.w	sub_8B61E8-*

; =============== S U B R O U T I N E =======================================


sub_8B6198:
	move.w	#$3600,$20(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	move.w	8(a6),$2E(a6)
	move.w	$C(a6),$30(a6)
	move.w	#$A0D,$22(a6)
	move.w	#$8080,4(a6)
	clr.w	$26(a6)
	move.w	#1,$2C(a6)
	move.l	#$C000,$18(a6)
	movea.w	p1_object,a0
	move.w	8(a6),d0
	move.w	8(a0),d1
	cmp.w	d0,d1
	bcc.s	loc_8B61E4
	neg.l	$18(a6)

loc_8B61E4:
	addq.b	#2,$28(a6)


; =============== S U B R O U T I N E =======================================


sub_8B61E8:
	bsr.w	sub_8B5D88
	bsr.w	sub_8B5E46
	bsr.w	sub_8B5DB2
	tst.w	$2C(a6)
	bne.s	loc_8B6238
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8B621A
	move.b	#$48,6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	clr.w	$28(a0)

loc_8B621A:
	addi.l	#100,score
	move.b	#SFX_BREAK_2,d0
	jsr	PlaySound
	jsr	sub_8A3160
	jmp	sub_8B188A
; -------------------------------------------------------------------------

loc_8B6238:
	move.w	$2E(a6),d0
	move.w	$30(a6),d1
	jsr	sub_89B844
	bcc.s	locret_8B6256
	jsr	CheckObjOnScreen
	bcc.s	locret_8B6256
	jmp	DespawnObject
; -------------------------------------------------------------------------

locret_8B6256:
	rts

; -------------------------------------------------------------------------

Obj2_028C:
	moveq	#0,d0
	move.b	$28(a6),d0
	lea	off_8B6266(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8B6266:
	dc.w	loc_8B626C-*
	dc.w	loc_8B62D0-*
	dc.w	sub_8B6360-*
; -------------------------------------------------------------------------

loc_8B626C:
	move.w	#$C10,$22(a6)
	move.w	#$8080,4(a6)
	move.w	#1,$2C(a6)
	move.w	8(a6),$2E(a6)
	move.w	$C(a6),$3A(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	tst.b	$29(a6)
	bne.s	loc_8B62A0
	move.l	#$10000,$18(a6)

loc_8B62A0:
	move.w	#$3600,$20(a6)
	bsr.w	sub_8B610E
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8B62CC
	move.w	6(a6),6(a0)
	move.b	#4,$28(a0)
	clr.w	$18(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$1E(a6)

loc_8B62CC:
	addq.b	#2,$28(a6)

loc_8B62D0:
	bsr.w	sub_8B6138
	bsr.w	sub_8B60E6
	bsr.w	sub_8B6062
	bne.s	loc_8B6312
	bsr.w	sub_8B609C
	move.w	$2E(a6),d0
	move.w	$3A(a6),d1
	jsr	sub_89B844
	bcc.s	locret_8B6310
	jsr	CheckObjOnScreen
	bcc.s	locret_8B6310
	clr.w	6(a6)
	move.w	$1E(a6),d0
	beq.s	loc_8B630A
	movea.w	d0,a0
	clr.w	$2A(a0)

loc_8B630A:
	jmp	DespawnObject
; -------------------------------------------------------------------------

locret_8B6310:
	rts
; -------------------------------------------------------------------------

loc_8B6312:
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8B6332
	move.b	#$48,6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	clr.w	$28(a0)

loc_8B6332:
	addi.l	#$64,score
	move.b	#SFX_BREAK_2,d0
	jsr	PlaySound
	clr.w	6(a6)
	move.w	$1E(a6),d0
	beq.s	loc_8B6354
	movea.w	d0,a0
	clr.w	$2A(a0)

loc_8B6354:
	jsr	sub_8A3160
	jmp	sub_8B188A

; =============== S U B R O U T I N E =======================================


sub_8B6360:
	move.w	$2A(a6),d0
	beq.s	loc_8B6374
	movea.w	d0,a0
	move.w	6(a0),d0
	cmp.w	6(a6),d0
	beq.w	sub_8B5FF6

loc_8B6374:
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8B6394

loc_8B637E:
	move.b	#$48,6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	clr.w	$28(a0)

loc_8B6394:
	jsr	DeleteObject


; =============== S U B R O U T I N E =======================================


nullsub_13:
	rts

; -------------------------------------------------------------------------