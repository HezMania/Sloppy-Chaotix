; Read-only source excerpt for porting; NOT included in the engine build.
off_8B27E6:
	dc.w	sub_8B280C-*
	dc.w	loc_8B298C-*
	dc.w	sub_8B30D6-*
	dc.w	sub_8B32AA-*
	dc.w	sub_8B2FAE-*
	dc.w	sub_8B338E-*
	dc.w	sub_8B3486-*
	dc.w	sub_8B355C-*
	dc.w	sub_8B366C-*
	dc.w	sub_8B2804-*
	dc.w	sub_8B39C6-*
	dc.w	sub_8B2804-*
	dc.w	sub_8B3AAA-*
	dc.w	sub_8B3B9E-*
	dc.w	sub_8B3C86-*

; =============== S U B R O U T I N E =======================================


sub_8B2804:
	jsr	DeleteObject
	rts


; =============== S U B R O U T I N E =======================================


sub_8B280C:
	move.l	$30(a6),d0
	beq.s	loc_8B281A
	clr.l	$30(a6)
	move.l	d0,$34(a6)

loc_8B281A:
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	off_8B2828(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B2828:
	dc.w	sub_8B285C-*
	dc.w	loc_8B288E-*
	dc.w	sub_8B28A4-*
	dc.w	sub_8B28AA-*
	dc.w	sub_8B28D6-*
	dc.w	sub_8B28F8-*
	dc.w	sub_8B28EE-*
	dc.w	sub_8B28F8-*
	dc.w	sub_8B2904-*
	dc.w	sub_8B28D6-*
	dc.w	sub_8B2928-*
	dc.w	sub_8B2840-*

; =============== S U B R O U T I N E =======================================


sub_8B2840:
	move.w	$C(a6),d0
	or.w	$A(a6),d0
	bne.s	locret_8B285A
	addi.l	#$2710,score
	jsr	sub_891058
	bra.s	sub_8B2804
; -------------------------------------------------------------------------

locret_8B285A:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B285C:
	move.w	a6,word_FFFBC0
	clr.w	4(a6)
	clr.l	8(a6)
	clr.l	$C(a6)
	clr.l	$10(a6)
	bsr.w	sub_8B4B6C
	bsr.w	sub_8B2944
	lea	unk_8B2888(pc),a0
	jsr	sub_882EF8
	addq.b	#2,$25(a6)
	rts

; -------------------------------------------------------------------------
unk_8B2888:
	dc.b	$18
	dc.b	$3C
	dc.b	$6A
	dc.b	1
	dc.b	$FF
	dc.b	0
; -------------------------------------------------------------------------

loc_8B288E:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	sub_8B28A4
	move.w	6(a6),6(a0)
	move.w	#$1C00,$24(a0)

; =============== S U B R O U T I N E =======================================


sub_8B28A4:
	
	addq.b	#2,$25(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B28AA:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8B28D4
	move.w	6(a6),6(a0)
	move.w	#$1000,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$A(a6)
	clr.w	$28(a0)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)

locret_8B28D4:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B28D6:
	bclr	#7,$29(a6)
	beq.s	locret_8B28EC
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	move.b	#$3C,$12(a6)

locret_8B28EC:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B28EE:
	move.b	#1,$12(a6)
	addq.b	#2,$25(a6)


; =============== S U B R O U T I N E =======================================


sub_8B28F8:
	subq.b	#1,$12(a6)
	bne.s	locret_8B2902
	addq.b	#2,$25(a6)

locret_8B2902:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B2904:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8B2926
	move.w	6(a6),6(a0)
	move.w	#$200,$24(a0)
	move.w	a6,$2A(a0)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)

locret_8B2926:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B2928:
	movea.w	$A(a6),a5
	tst.b	$28(a5)
	bne.s	loc_8B293A
	move.b	#$80,$28(a5)
	cmp.w	d0,d0

loc_8B293A:
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B2944:
	lea	unk_892ED4,a0
	moveq	#$3F,d1
	moveq	#$3C,d0
	jmp	LoadMarsPalette

; -------------------------------------------------------------------------

loc_8B2954:
	lea	unk_892ED4,a0
	moveq	#$2A,d1
	bra.s	loc_8B2970
; -------------------------------------------------------------------------
	lea	unk_9D21DC,a0
	moveq	#$2A,d1
	bra.s	loc_8B2970
; -------------------------------------------------------------------------

loc_8B2968:
	lea	unk_9D2230,a0
	moveq	#$2A,d1

loc_8B2970:
	movea.w	word_FFFBC0,a1
	tst.l	$30(a1)
	bne.s	locret_8B298A
	move.l	a0,$30(a1)
	cmpa.l	$34(a1),a0
	beq.s	locret_8B298A
	moveq	#$3C,d0
	bra.w	sub_8B4B36
; -------------------------------------------------------------------------

locret_8B298A:
	rts
; -------------------------------------------------------------------------

loc_8B298C:
	movea.w	$2A(a6),a4
	movea.w	$2C(a6),a5
	moveq	#$7F,d0
	and.b	$25(a6),d0
	lea	off_8B2AA8(pc),a0
	adda.w	d0,a0
	adda.w	(a0),a0
	jsr	(a0)
	move.b	$25(a6),d0
	bpl.s	loc_8B29B4
	clr.w	$C(a4)
	bra.w	sub_8B2804
; -------------------------------------------------------------------------

locret_8B29B2:
	rts
; -------------------------------------------------------------------------

loc_8B29B4:
	cmpi.b	#$A,d0
	bcs.s	locret_8B29B2
	cmpi.b	#$22,d0
	bcc.s	locret_8B29B2
	move.w	$3C(a6),d0
	subi.w	#$100,d0
	bpl.s	loc_8B29CC
	neg.w	d0

loc_8B29CC:
	subi.w	#$F,d0
	bcc.w	loc_8B2A60
	movea.w	p1_object,a0
	bsr.w	sub_8B4AB8
	bcs.s	loc_8B29EE
	tst.b	$13(a4)
	beq.s	loc_8B2A60
	movea.w	p2_object,a0
	bsr.w	sub_8B4AB8
	bcc.s	loc_8B2A60

loc_8B29EE:
	tst.b	$35(a6)
	bgt.s	loc_8B2A60
	tst.b	$11(a4)
	bne.s	loc_8B2A2E
	btst	#4,$25(a0)
	beq.s	loc_8B2A2E
	moveq	#SFX_BOSS_HIT,d0
	jsr	PlaySound
	subq.b	#1,$34(a6)
	bne.s	loc_8B2A4C
	clr.b	$26(a6)
	clr.w	$2E(a6)
	clr.w	$30(a6)
	clr.w	$32(a6)
	move.b	#$22,$25(a6)
	clr.b	$35(a6)
	bra.w	loc_8B2954
; -------------------------------------------------------------------------

loc_8B2A2E:
	tst.b	$28(a5)
	bne.s	loc_8B2A3C
	move.b	#$80,$28(a5)
	cmp.w	d0,d0

loc_8B2A3C:
	move.b	#$F0,$13(a4)
	moveq	#1,d0
	jsr	sub_88FBB2
	bra.s	loc_8B2A60
; -------------------------------------------------------------------------

loc_8B2A4C:
	tst.b	$28(a5)
	bne.s	loc_8B2A5A
	move.b	#$82,$28(a5)
	cmp.w	d0,d0

loc_8B2A5A:
	move.b	#$78,$35(a6)

loc_8B2A60:
	subq.b	#1,$35(a6)
	bgt.s	loc_8B2A8A
	smi	$35(a6)
	bmi.s	locret_8B2A88
	tst.b	$28(a5)
	bne.s	loc_8B2A7A
	move.b	#$84,$28(a5)
	cmp.w	d0,d0

loc_8B2A7A:
	cmpi.l	#unk_892ED4,$34(a4)
	beq.s	locret_8B2A88
	bra.w	loc_8B2954
; -------------------------------------------------------------------------

locret_8B2A88:
	rts
; -------------------------------------------------------------------------

loc_8B2A8A:
	tst.b	$11(a4)
	bne.s	locret_8B2A88
	moveq	#3,d0
	and.b	$35(a6),d0
	bclr	#0,d0
	bne.s	locret_8B2A88
	lea	unk_8B2AA4(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
unk_8B2AA4:
	dc.b	$FE
	dc.b	$B0
	dc.b	$FE
	dc.b	$B8
off_8B2AA8:
	dc.w	loc_8B2AD6-*
	dc.w	sub_8B2B5A-*
	dc.w	sub_8B2B78-*
	dc.w	loc_8B2BAE-*
	dc.w	sub_8B2C06-*
	dc.w	loc_8B2C2E-*
	dc.w	sub_8B2CA0-*
	dc.w	sub_8B2CC4-*
	dc.w	loc_8B2C08-*
	dc.w	sub_8B2DA2-*
	dc.w	sub_8B2DCE-*
	dc.w	sub_8B2C14-*
	dc.w	sub_8B2CA0-*
	dc.w	sub_8B2CC4-*
	dc.w	loc_8B2C08-*
	dc.w	sub_8B2DA2-*
	dc.w	sub_8B2DE2-*
	dc.w	sub_8B2DF8-*
	dc.w	sub_8B2E62-*
	dc.w	sub_8B2EC4-*
	dc.w	sub_8B2F38-*
	dc.w	sub_8B2F6A-*
	dc.w	sub_8B2F84-*
; -------------------------------------------------------------------------

loc_8B2AD6:
	move.w	a6,$C(a4)
	move.w	#$8080,4(a6)
	lea	unk_9D21D4,a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	move.w	#$1800,$20(a6)
	move.w	#$800,$34(a6)
	movea.w	p1_object,a0
	move.w	#$EE0,8(a6)
	move.w	#$3B4,$C(a6)
	clr.l	$18(a6)
	move.l	#$60000,$1C(a6)
	move.w	#$2830,$22(a6)
	clr.w	$2E(a6)
	clr.b	$36(a6)
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8B2B58
	move.w	6(a6),6(a0)
	move.w	#$400,$24(a0)
	move.w	a0,$2C(a6)
	move.w	a6,$2A(a0)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)

locret_8B2B58:
	rts

; =============== S U B R O U T I N E =======================================


sub_8B2B5A:
	jsr	MoveObject
	movea.w	p1_object,a0
	move.w	#$438,d0
	sub.w	$C(a6),d0
	bpl.s	locret_8B2B76
	clr.l	$1C(a6)
	addq.b	#2,$25(a6)

locret_8B2B76:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B2B78:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8B2BAC
	move.w	6(a6),6(a0)
	move.w	#$A00,$24(a0)
	move.w	a6,$2A(a0)
	clr.w	$28(a0)
	tst.b	$28(a5)
	bne.s	loc_8B2BA4
	move.b	#$81,$28(a5)
	cmp.w	d0,d0

loc_8B2BA4:
	clr.w	$28(a6)
	addq.b	#2,$25(a6)

loc_8B2BAC:
	bra.s	loc_8B2BEE
; -------------------------------------------------------------------------

loc_8B2BAE:
	bclr	#7,$29(a6)
	beq.s	loc_8B2BEE
	lea	unk_9D21B4,a0
	move.l	a0,$10(a6)
	move.b	#2,$10(a6)
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8B2BEE
	move.w	6(a6),6(a0)
	move.w	#$E00,$24(a0)
	clr.w	$28(a0)
	move.w	a6,$2A(a0)
	addq.b	#2,$25(a6)
	move.b	#$78,$26(a6)

loc_8B2BEE:
	addq.b	#2,$2F(a6)
	move.b	$2F(a6),d2
	jsr	CalcSine
	ext.l	d1
	asr.l	#1,d1
	add.l	d1,$C(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B2C06:
	bsr.s	loc_8B2BEE

loc_8B2C08:
	subq.b	#1,$26(a6)
	bne.s	locret_8B2C12
	addq.b	#2,$25(a6)

locret_8B2C12:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B2C14:
	move.w	#$FFC0,$32(a6)
	bsr.w	sub_8B2C48
	move.w	#$FFFF,$30(a6)
	addq.b	#2,$25(a6)
	clr.b	$2E(a6)
	bra.s	sub_8B2CA0

; -------------------------------------------------------------------------

loc_8B2C2E:
	move.w	#$40,$32(a6)
	bsr.w	sub_8B2C48
	move.w	#1,$30(a6)
	addq.b	#2,$25(a6)
	clr.b	$2E(a6)
	bra.s	sub_8B2CA0

; =============== S U B R O U T I N E =======================================


sub_8B2C48:
	clr.l	$18(a6)
	clr.l	$1C(a6)
	clr.w	$A(a6)
	clr.w	$E(a6)
	move.w	$32(a6),d2
	jsr	CalcSine
	ext.l	d0
	ext.l	d1
	lsl.l	#5,d0
	lsl.l	#8,d1
	add.l	d1,d1
	clr.w	d0
	clr.w	d1
	swap	d0
	swap	d1
	addi.w	#$438,d0
	addi.w	#$EA0,d1
	move.w	$C(a6),d2
	sub.w	d2,d0
	swap	d0
	move.w	8(a6),d2
	sub.w	d2,d1
	swap	d1
	asr.l	#6,d0
	move.l	d0,$1C(a6)
	asr.l	#6,d1
	move.l	d1,$18(a6)
	move.b	#$40,$26(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B2CA0:
	
	jsr	MoveObject
	bsr.w	loc_8B2BEE
	subq.b	#1,$26(a6)
	bne.s	locret_8B2CC2
	clr.l	$18(a6)
	clr.l	$1C(a6)
	move.w	$32(a6),$2E(a6)
	addq.b	#2,$25(a6)

locret_8B2CC2:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B2CC4:
	clr.b	$36(a6)
	tst.b	$26(a6)
	beq.s	loc_8B2CE6
	cmpi.b	#$78,$26(a6)
	bcc.s	loc_8B2CE0
	cmpi.b	#$48,$26(a6)
	scc	$36(a6)

loc_8B2CE0:
	subq.b	#1,$26(a6)
	rts
; -------------------------------------------------------------------------

loc_8B2CE6:
	move.w	$2E(a6),d2
	move.w	$30(a6),d0
	bpl.s	loc_8B2D02
	cmpi.w	#$F7C0,d2
	ble.w	loc_8B2D8A
	cmpi.w	#$FE80,d2
	bgt.s	loc_8B2D12
	add.w	d0,d0
	bra.s	loc_8B2D12
; -------------------------------------------------------------------------

loc_8B2D02:
	cmpi.w	#$840,d2
	bge.w	loc_8B2D8A
	cmpi.w	#$180,d2
	blt.s	loc_8B2D12
	add.w	d0,d0

loc_8B2D12:
	moveq	#$7F,d3
	moveq	#$7F,d4
	and.w	d2,d3
	add.w	d0,d2
	move.w	d2,$2E(a6)
	and.w	d2,d4
	cmpi.w	#$40,d4
	bne.s	loc_8B2D30
	cmp.w	d3,d4
	beq.s	loc_8B2D30
	move.b	#$96,$26(a6)

loc_8B2D30:
	jsr	CalcSine
	move.w	d0,d3
	asr.w	#7,d3
	neg.w	d3
	addi.w	#$100,d3
	move.w	d3,$3C(a6)
	move.w	d3,$3E(a6)
	ext.l	d0
	lsl.l	#6,d0
	bmi.s	loc_8B2D50
	add.l	d0,d0

loc_8B2D50:
	ext.l	d1
	lsl.l	#8,d1
	add.l	d1,d1
	move.l	d1,8(a6)
	move.l	d0,$C(a6)
	addi.w	#$438,$C(a6)
	addi.w	#$EA0,8(a6)
	movea.w	p1_object,a0
	move.b	4(a0),4(a6)
	subi.b	#$40,d2
	bpl.s	loc_8B2D82
	subi.w	#$2000,4(a6)
	rts
; -------------------------------------------------------------------------

loc_8B2D82:
	addi.w	#$2000,4(a6)
	rts
; -------------------------------------------------------------------------

loc_8B2D8A:
	move.b	#$C,$26(a6)
	addq.b	#2,$25(a6)
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B2DA2:
	move.w	#$900,$2E(a6)
	movea.w	$2A(a6),a4
	movea.w	$2C(a6),a5
	tst.b	$28(a5)
	bne.s	loc_8B2DBE
	move.b	#$81,$28(a5)
	cmp.w	d0,d0

loc_8B2DBE:
	move.b	#$64,$26(a6)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B2DCE:
	clr.b	$2E(a6)
	bsr.w	loc_8B2BEE
	subq.b	#1,$26(a6)
	bne.s	locret_8B2DE0
	addq.b	#2,$25(a6)

locret_8B2DE0:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B2DE2:
	clr.b	$2E(a6)
	bsr.w	loc_8B2BEE
	subq.b	#1,$26(a6)
	bne.s	locret_8B2DF6
	move.b	#$A,$25(a6)

locret_8B2DF6:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B2DF8:
	moveq	#$FFFFFFFC,d0
	and.w	$3C(a6),d0
	cmpi.w	#$100,d0
	scc	d1
	bne.s	loc_8B2E4C
	movea.w	$2C(a5),a0
	movea.w	$2C(a0),a0
	move.b	#$80,$28(a0)
	clr.b	$26(a6)
	addq.b	#2,$25(a6)
	clr.w	$28(a6)
	tst.b	$29(a4)
	bne.s	loc_8B2E2E
	move.b	#$80,$29(a4)
	cmp.w	d0,d0

loc_8B2E2E:
	move.l	#$C000,$1C(a6)
	move.l	#$2000,$18(a6)
	cmpi.w	#$EA0,8(a6)
	blt.s	locret_8B2E4A
	neg.l	$18(a6)

locret_8B2E4A:
	rts
; -------------------------------------------------------------------------

loc_8B2E4C:
	add.b	d1,d1
	addq.b	#1,d1
	ext.w	d1
	add.w	d1,d1
	add.w	d1,d1
	add.w	d1,d0
	move.w	d0,$3C(a6)
	move.w	d0,$3E(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B2E62:
	addq.b	#1,$26(a6)
	cmpi.b	#$78,$26(a6)
	bne.s	loc_8B2E72
	addq.b	#2,$25(a6)

loc_8B2E72:
	moveq	#$F,d0
	and.w	byte_FFE004,d0
	bne.s	loc_8B2EC0
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8B2EC0
	move.w	#$3800,6(a0)
	move.w	#$202,$24(a0)
	moveq	#$FFFFFFF0,d0
	add.b	4(a6),d0
	move.b	d0,4(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	jsr	sub_8905FA
	move.w	d0,d1
	asr.b	#2,d0
	ext.w	d0
	add.w	d0,8(a0)
	rol.w	#7,d1
	asr.b	#2,d1
	ext.w	d1
	add.w	d1,$C(a0)

loc_8B2EC0:
	bra.w	sub_8B2F92


; =============== S U B R O U T I N E =======================================


sub_8B2EC4:
	jsr	MoveObject
	moveq	#7,d0
	and.w	byte_FFE004,d0
	bne.s	loc_8B2F18
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8B2F18
	move.w	#$3800,6(a0)
	move.w	#$8002,$24(a0)
	moveq	#$FFFFFFF0,d0
	add.b	4(a6),d0
	move.b	d0,4(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	jsr	sub_8905FA
	move.w	d0,d1
	asr.b	#2,d0
	ext.w	d0
	add.w	d0,8(a0)
	rol.w	#7,d1
	asr.b	#2,d1
	ext.w	d1
	add.w	d1,$C(a0)

loc_8B2F18:
	cmpi.w	#$4A8,$C(a6)
	blt.s	loc_8B2F34
	clr.l	$18(a6)
	clr.l	$1C(a6)
	bclr	#7,$29(a6)
	beq.s	loc_8B2F34
	addq.b	#2,$25(a6)

loc_8B2F34:
	bra.w	sub_8B2F92


; =============== S U B R O U T I N E =======================================


sub_8B2F38:
	bsr.w	sub_8B2F92
	cmpi.w	#$20,$3C(a6)
	ble.s	loc_8B2F4C
	subq.w	#4,$3C(a6)
	subq.w	#4,$3E(a6)

loc_8B2F4C:
	cmpi.w	#$150,$14(a6)
	bcs.s	loc_8B2F60
	bclr	#7,5(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8B2F60:
	addq.w	#8,8(a6)
	subq.w	#3,$C(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B2F6A:
	tst.b	$28(a5)
	bne.s	loc_8B2F78
	move.b	#$83,$28(a5)
	cmp.w	d0,d0

loc_8B2F78:
	clr.b	$26(a6)
	addq.b	#2,$25(a6)
	bra.w	sub_8B2F92


; =============== S U B R O U T I N E =======================================


sub_8B2F84:
	addq.b	#1,$26(a6)
	bcc.s	loc_8B2F8E
	st	$25(a6)

loc_8B2F8E:
	bra.w	sub_8B2F92


; =============== S U B R O U T I N E =======================================


sub_8B2F92:
	move.w	bottom_bound,d0
	move.w	top_bound,d1
	cmp.w	d0,d1
	beq.s	locret_8B2FAC
	sgt	d2
	add.b	d2,d2
	addq.b	#1,d2
	ext.w	d2
	add.w	d2,d1
	move.w	d1,top_bound

locret_8B2FAC:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B2FAE:
	movea.w	$2A(a6),a4
	movea.w	$2A(a4),a0
	movea.w	$2A(a0),a0
	move.l	$10(a4),$10(a6)
	move.w	$3C(a0),$3C(a6)
	move.w	$3E(a0),$3E(a6)
	move.w	4(a0),4(a6)
	move.w	8(a0),8(a6)
	move.l	#$1C00,d0
	moveq	#0,d1
	move.w	$3E(a0),d1
	divu.w	d1,d0
	add.w	$C(a0),d0
	move.w	d0,$C(a6)
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	off_8B2FFE(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	rts

; -------------------------------------------------------------------------
off_8B2FFE:
	dc.w	sub_8B3028-*
	dc.w	loc_8B303E-*
	dc.w	sub_8B3004-*

; =============== S U B R O U T I N E =======================================


sub_8B3004:
	andi.b	#$7F,5(a6)
	subq.w	#1,$18(a6)
	bne.s	locret_8B3026
	movea.w	$2A(a6),a4
	movea.w	$2A(a4),a0
	movea.w	$2A(a0),a0
	move.b	#$80,$29(a0)
	bra.w	sub_8B2804
; -------------------------------------------------------------------------

locret_8B3026:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B3028:
	clr.w	$26(a6)
	move.b	#2,$18(a6)
	clr.b	$19(a6)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)

loc_8B303E:
	bclr	#7,$28(a6)
	beq.s	loc_8B3078
	moveq	#$7F,d0
	and.b	$28(a6),d0
	subq.b	#1,d0
	bpl.s	loc_8B306A
	move.w	#$12C,$18(a6)
	move.b	#6,$12(a6)
	addq.b	#2,$25(a6)
	moveq	#SFX_31,d0
	jsr	PlaySound
	rts
; -------------------------------------------------------------------------

loc_8B306A:
	sne	d1
	add.b	d1,d1
	addq.b	#1,d1
	move.b	d1,$19(a6)
	clr.w	$28(a6)

loc_8B3078:
	subq.b	#1,$26(a6)
	bcs.s	loc_8B30A0
	rts
; -------------------------------------------------------------------------

loc_8B3080:
	clr.b	$27(a6)
	move.b	$19(a6),d1
	move.b	$18(a6),d0
	add.b	d1,d0
	bpl.s	loc_8B3094
	moveq	#0,d0
	bra.s	loc_8B309C
; -------------------------------------------------------------------------

loc_8B3094:
	cmpi.b	#8,d0
	bcs.s	loc_8B309C
	moveq	#9,d0

loc_8B309C:
	move.b	d0,$18(a6)

loc_8B30A0:
	move.b	$18(a6),$26(a6)
	moveq	#0,d0
	move.b	$27(a6),d0
	addq.b	#2,$27(a6)
	move.w	word_8B30BC(pc,d0.w),d0
	bmi.s	loc_8B3080
	move.w	d0,$20(a6)
	rts

; -------------------------------------------------------------------------
word_8B30BC:
	dc.w	$900
	dc.w	$A00
	dc.w	$B00
	dc.w	$C00
	dc.w	$D00
	dc.w	$E00
	dc.w	$F00
	dc.w	$E01
	dc.w	$D01
	dc.w	$C01
	dc.w	$B01
	dc.w	$A01
	dc.w	$FFFF

; =============== S U B R O U T I N E =======================================


sub_8B30D6:
	bsr.w	sub_8B3256
	bsr.w	loc_8B30F8
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	off_8B30EC(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B30EC:
	dc.w	sub_8B313E-*
	dc.w	loc_8B3186-*
	dc.w	sub_8B31DE-*
	dc.w	sub_8B3170-*
	dc.w	sub_8B3222-*
	dc.w	loc_8B312C-*
; -------------------------------------------------------------------------

loc_8B30F8:
	tst.b	$25(a6)
	beq.s	loc_8B311C
	bclr	#7,$28(a6)
	beq.s	loc_8B311C
	moveq	#$7F,d0
	and.b	$28(a6),d0
	lea	unk_8B3122(pc,d0.w),a0
	move.b	(a0),$25(a6)
	clr.w	$26(a6)
	clr.w	$2E(a6)

loc_8B311C:
	clr.w	$28(a6)
	rts
; -------------------------------------------------------------------------
unk_8B3122:
	dc.b	4
	dc.b	6
	dc.b	8
	dc.b	$A
	dc.b	2
	dc.b	2
	dc.b	2
	dc.b	2
	dc.b	2
	dc.b	0
; -------------------------------------------------------------------------

loc_8B312C:
	tst.b	$28(a5)
	bne.s	loc_8B313A
	move.b	#$81,$28(a5)
	cmp.w	d0,d0

loc_8B313A:
	bra.w	sub_8B2804

; =============== S U B R O U T I N E =======================================


sub_8B313E:
	move.w	word_8B3218(pc),$20(a6)
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8B316E
	move.w	6(a6),6(a0)
	move.w	#$600,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	clr.w	$28(a0)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)

locret_8B316E:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B3170:
	tst.b	$28(a5)
	bne.s	loc_8B317E
	move.b	#$80,$28(a5)
	cmp.w	d0,d0

loc_8B317E:
	bne.s	loc_8B3186
	move.b	#2,$25(a6)

loc_8B3186:
	
	cmpi.b	#$E,$25(a4)
	beq.s	loc_8B31AE
	cmpi.b	#$1A,$25(a4)
	beq.s	loc_8B31AE
	move.w	$18(a4),d0
	cmpi.w	#2,d0
	bgt.s	loc_8B31CE
	cmpi.w	#$FFFE,d0
	blt.s	loc_8B31D6

loc_8B31A6:
	move.w	#$1000,$20(a6)
	rts
; -------------------------------------------------------------------------

loc_8B31AE:
	moveq	#$FFFFFFC0,d0
	add.b	$2F(a4),d0
	move.b	d0,d1
	addq.b	#8,d1
	andi.b	#$7F,d1
	subi.b	#$11,d1
	bcs.s	loc_8B31A6
	tst.b	$30(a4)
	bpl.s	loc_8B31CA
	neg.b	d0

loc_8B31CA:
	ext.w	d0
	bpl.s	loc_8B31D6

loc_8B31CE:
	move.w	#$1100,$20(a6)
	rts
; -------------------------------------------------------------------------

loc_8B31D6:
	move.w	#$1101,$20(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B31DE:
	subq.b	#1,$26(a6)
	bcs.s	loc_8B31FC
	rts
; -------------------------------------------------------------------------

loc_8B31E6:
	clr.b	$27(a6)
	addq.w	#1,$2E(a6)
	cmpi.w	#$A,$2E(a6)
	blt.s	loc_8B31FC
	move.b	#2,$25(a6)

loc_8B31FC:
	move.b	#3,$26(a6)
	moveq	#0,d0
	move.b	$27(a6),d0
	addq.b	#2,$27(a6)
	move.w	word_8B3218(pc,d0.w),d0
	bmi.s	loc_8B31E6
	move.w	d0,$20(a6)
	rts

; -------------------------------------------------------------------------
word_8B3218:
	dc.w	$1000
	dc.w	$1200
	dc.w	$1300
	dc.w	$1200
	dc.w	$FFFF

; =============== S U B R O U T I N E =======================================


sub_8B3222:
	lea	unk_8B3246(pc),a0
	lea	unk_8B324C(pc),a1
	move.w	4(a6),-(sp)
	jsr	sub_9D1F6C
	beq.s	loc_8B323A
	move.w	(a0),$20(a6)

loc_8B323A:
	move.w	(sp)+,4(a6)
	rts

; -------------------------------------------------------------------------
	dc.b	$10
	dc.b	0
	dc.b	$11
	dc.b	0
	dc.b	$11
	dc.b	1
unk_8B3246:
	dc.b	$FF
	dc.b	$FA
	dc.b	$FF
	dc.b	$FC
	dc.b	$FF
	dc.b	$FE
unk_8B324C:
	dc.b	2
	dc.b	0
	dc.b	4
	dc.b	1
	dc.b	2
	dc.b	0
	dc.b	4
	dc.b	2
	dc.b	$80
	dc.b	$80

; =============== S U B R O U T I N E =======================================


sub_8B3256:
	movea.w	$2A(a6),a4
	movea.w	$2C(a6),a5
	move.w	$3C(a4),$3C(a6)
	move.w	$3E(a4),$3E(a6)
	clr.w	$10(a6)
	move.b	$10(a4),d0
	subq.b	#1,d0
	move.b	d0,$12(a6)
	move.b	$20(a4),$13(a6)
	move.w	4(a4),4(a6)
	subi.w	#$400,4(a6)
	move.w	8(a4),8(a6)
	move.l	#$1400,d0
	moveq	#0,d1
	move.w	$3E(a4),d1
	divu.w	d1,d0
	neg.w	d0
	add.w	$C(a4),d0
	move.w	d0,$C(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B32AA:
	bsr.w	sub_8B335A
	bsr.w	sub_8B32C8
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	off_8B32C0(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B32C0:
	dc.w	loc_8B32F4-*
	dc.w	loc_8B3324-*
	dc.w	sub_8B3342-*
	dc.w	sub_8B2804-*

; =============== S U B R O U T I N E =======================================


sub_8B32C8:
	tst.b	$25(a6)
	beq.s	loc_8B32EC
	bclr	#7,$28(a6)
	beq.s	loc_8B32EC
	moveq	#$7F,d0
	and.b	$28(a6),d0
	lea	unk_8B32F2(pc,d0.w),a0
	move.b	(a0),$25(a6)
	clr.w	$26(a6)
	clr.w	$2E(a6)

loc_8B32EC:
	clr.w	$28(a6)
	rts

; -------------------------------------------------------------------------
unk_8B32F2:
	dc.b	4
	dc.b	6
; -------------------------------------------------------------------------

loc_8B32F4:
	move.l	$10(a4),$10(a6)
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8B3324
	move.w	6(a6),6(a0)
	move.w	#$800,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	clr.w	$28(a0)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)

loc_8B3324:
	
	cmpi.b	#4,$25(a4)
	bne.s	loc_8B3334
	move.w	#$1400,$20(a6)
	rts
; -------------------------------------------------------------------------

loc_8B3334:
	move.w	$20(a4),d0
	addi.w	#$400,d0
	move.w	d0,$20(a6)
	rts

; =============== S U B R O U T I N E =======================================


sub_8B3342:
	move.w	#$1600,$20(a6)
	addq.b	#1,$26(a6)
	cmpi.b	#$C,$26(a6)
	bne.s	locret_8B3358
	subq.b	#2,$25(a6)

locret_8B3358:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B335A:
	movea.w	$2A(a6),a4
	movea.w	$2C(a6),a5
	move.l	$10(a4),$10(a6)
	move.w	$3C(a4),$3C(a6)
	move.w	$3E(a4),$3E(a6)
	move.w	4(a4),4(a6)
	subi.w	#$400,4(a6)
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B338E:
	bsr.w	sub_8B3430
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	off_8B33A0(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B33A0:
	dc.w	loc_8B33A8-*
	dc.w	loc_8B33D8-*
	dc.w	sub_8B3416-*
	dc.w	sub_8B2804-*
; -------------------------------------------------------------------------

loc_8B33A8:
	move.b	#$20,$27(a6)
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8B33D8
	move.w	6(a6),6(a0)
	move.w	#$C00,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	clr.w	$28(a0)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)

loc_8B33D8:
	
	bclr	#7,$29(a6)
	beq.s	loc_8B33F4
	subq.b	#4,$27(a6)
	bne.s	loc_8B33F0
	addq.b	#2,$25(a6)
	move.b	#$3C,$26(a6)

loc_8B33F0:
	clr.w	$28(a6)

loc_8B33F4:
	moveq	#0,d0
	move.b	$27(a6),d0
	lea	unk_8B3464(pc,d0.w),a0
	cmpi.w	#$FFFF,(a0)
	bne.s	loc_8B340A
	andi.w	#$FF7F,4(a6)

loc_8B340A:
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	rts

; =============== S U B R O U T I N E =======================================


sub_8B3416:
	subq.b	#1,$26(a6)
	bne.s	locret_8B342E
	tst.b	$29(a4)
	bne.s	loc_8B342A
	move.b	#$80,$29(a4)
	cmp.w	d0,d0

loc_8B342A:
	addq.b	#2,$25(a6)

locret_8B342E:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B3430:
	movea.w	$2A(a6),a4
	movea.w	$2C(a6),a5
	move.w	$3C(a4),$3C(a6)
	move.w	$3E(a4),$3E(a6)
	move.w	$20(a4),$20(a6)
	move.w	4(a4),4(a6)
	subi.w	#$400,4(a6)
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	rts

; -------------------------------------------------------------------------
unk_8B3464:
	dc.b	0
	dc.b	0
	dc.b	8
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	6
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	6
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	8
	dc.b	$80
	dc.b	$FF
	dc.b	$FF

; =============== S U B R O U T I N E =======================================


sub_8B3486:
	bsr.w	sub_8B3508
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	off_8B3498(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B3498:
	dc.w	loc_8B349E-*
	dc.w	loc_8B34AE-*
	dc.w	loc_8B34C0-*
; -------------------------------------------------------------------------

loc_8B349E:
	move.b	#$1C,$27(a6)
	move.b	#$12,$26(a6)
	addq.b	#2,$25(a6)

loc_8B34AE:
	andi.w	#$FF7F,4(a6)
	subq.b	#1,$26(a6)
	bne.s	locret_8B34BE
	addq.b	#2,$25(a6)

locret_8B34BE:
	rts
; -------------------------------------------------------------------------

loc_8B34C0:
	subq.b	#1,$26(a6)
	bcc.s	loc_8B34E2
	move.b	#3,$26(a6)
	moveq	#0,d0
	move.b	$27(a6),d0
	lea	unk_8B353C(pc,d0.w),a0
	move.b	$10(a6),d1
	move.l	a0,$10(a6)
	move.b	d1,$10(a6)

loc_8B34E2:
	bne.s	locret_8B3506
	tst.b	$29(a4)
	bne.s	loc_8B34F2
	move.b	#$80,$29(a4)
	cmp.w	d0,d0

loc_8B34F2:
	bne.s	locret_8B3506
	subq.b	#4,$27(a6)
	bmi.w	sub_8B2804
	move.b	#6,$26(a6)
	subq.b	#2,$25(a6)

locret_8B3506:
	rts

; =============== S U B R O U T I N E =======================================


sub_8B3508:
	movea.w	$2A(a6),a4
	movea.w	$2C(a6),a5
	move.w	$3C(a4),$3C(a6)
	move.w	$3E(a4),$3E(a6)
	move.w	$20(a4),$20(a6)
	move.w	4(a4),4(a6)
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	move.b	$10(a4),$10(a6)
	rts

; -------------------------------------------------------------------------
unk_8B353C:
	dc.b	0
	dc.b	0
	dc.b	7
	dc.b	$81
	dc.b	0
	dc.b	0
	dc.b	5
	dc.b	$81
	dc.b	0
	dc.b	0
	dc.b	3
	dc.b	$81
	dc.b	0
	dc.b	0
	dc.b	1
	dc.b	$81
	dc.b	0
	dc.b	0
	dc.b	1
	dc.b	$80
	dc.b	0
	dc.b	0
	dc.b	3
	dc.b	$80
	dc.b	0
	dc.b	0
	dc.b	5
	dc.b	$80
	dc.b	0
	dc.b	0
	dc.b	7
	dc.b	$80

; =============== S U B R O U T I N E =======================================


sub_8B355C:
	bsr.w	sub_8B361C
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	off_8B357A(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	cmpi.b	#$28,$25(a4)
	beq.w	sub_8B2804
	rts

; -------------------------------------------------------------------------
off_8B357A:
	dc.w	loc_8B3580-*
	dc.w	loc_8B35B0-*
	dc.w	sub_8B35DE-*
; -------------------------------------------------------------------------

loc_8B3580:
	clr.w	$10(a6)
	clr.w	$26(a6)
	clr.b	5(a6)
	clr.w	$28(a6)
	moveq	#6,d0
	jsr	AllocateObject
	bpl.s	loc_8B359C
	rts
; -------------------------------------------------------------------------

loc_8B359C:
	move.w	6(a6),6(a0)
	move.w	#$1800,$24(a0)
	move.w	a4,$2A(a0)
	addq.b	#2,$25(a6)

loc_8B35B0:
	lea	off_9D216C,a0
	lea	unk_9D213E,a1
	jsr	sub_9D1F6C
	beq.s	loc_8B35C8
	move.w	(a0),$20(a6)

loc_8B35C8:
	cmpi.w	#$900,$2E(a4)
	bne.s	locret_8B35DC
	clr.w	$28(a6)
	clr.w	$26(a6)
	addq.b	#2,$25(a6)

locret_8B35DC:
	rts

; =============== S U B R O U T I N E =======================================


sub_8B35DE:
	lea	off_9D216C,a0
	lea	unk_9D2156,a1
	jsr	sub_9D1F6C
	bcs.s	loc_8B35FA
	beq.s	locret_8B35F8
	move.w	(a0),$20(a6)

locret_8B35F8:
	rts
; -------------------------------------------------------------------------

loc_8B35FA:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8B361A
	move.w	6(a6),6(a0)
	move.w	#$1400,$24(a0)
	move.w	a4,$2A(a0)
	move.b	#2,$25(a6)

locret_8B361A:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B361C:
	movea.w	$2A(a6),a4
	movea.w	$2C(a6),a5
	move.b	$20(a4),$13(a6)
	move.b	4(a4),4(a6)
	subi.w	#$400,4(a6)
	move.b	$10(a4),d0
	subq.b	#1,d0
	move.b	d0,$12(a6)
	move.w	$3C(a4),$3C(a6)
	move.w	$3E(a4),$3E(a6)
	move.w	8(a4),8(a6)
	move.l	#$4000,d0
	moveq	#0,d1
	move.w	$3E(a4),d1
	divu.w	d1,d0
	neg.w	d0
	add.w	$C(a4),d0
	move.w	d0,$C(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B366C:
	movea.w	$2A(a6),a4
	movea.w	$2C(a6),a5
	bclr	#7,$28(a6)
	beq.s	loc_8B3682
	move.b	#$E,$25(a6)

loc_8B3682:
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	off_8B3690(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B3690:
	dc.w	loc_8B36AA-*
	dc.w	sub_8B36F8-*
	dc.w	loc_8B3752-*
	dc.w	loc_8B378A-*
	dc.w	loc_8B3804-*
	dc.w	loc_8B3818-*
	dc.w	loc_8B3804-*
	dc.w	loc_8B3852-*
	dc.w	loc_8B38DC-*
	dc.w	loc_8B38E6-*
	dc.w	loc_8B391A-*
	dc.w	loc_8B392C-*
	dc.w	loc_8B393E-*
; -------------------------------------------------------------------------

loc_8B36AA:
	move.w	#$1800,$20(a6)
	lea	word_FFFBC4,a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	movea.w	p2_object,a0
	move.w	4(a0),4(a6)
	subi.w	#$800,4(a6)
	move.w	8(a0),8(a6)
	move.w	#$300,$C(a6)
	move.w	#$50,$18(a6)
	move.w	#$38,$1A(a6)
	clr.w	$2E(a6)
	bsr.w	sub_8B3968
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	rts

; =============== S U B R O U T I N E =======================================


sub_8B36F8:
	btst	#0,rubberband_flags
	bne.s	loc_8B3702
	rts
; -------------------------------------------------------------------------

loc_8B3702:
	move.w	word_FFFBC0,d0
	beq.s	loc_8B3716
	movea.w	d0,a0
	tst.b	$13(a0)
	beq.s	loc_8B3716
	subq.b	#1,$13(a0)
	rts
; -------------------------------------------------------------------------

loc_8B3716:
	movea.w	p2_object,a0
	move.w	8(a0),d0
	move.w	d0,8(a6)
	move.w	$C(a0),d0
	moveq	#$24,d1
	add.w	$1C(a6),d1
	move.w	d1,d2
	add.w	$C(a6),d1
	cmp.w	d1,d0
	bcc.s	loc_8B3748
	sub.w	d2,d0
	move.w	d0,$C(a6)
	addq.b	#2,$25(a6)
	bsr.w	sub_8B3968
	bra.w	loc_8B3950
; -------------------------------------------------------------------------

loc_8B3748:
	addi.w	#$10,$C(a6)
	bra.w	sub_8B3968
; -------------------------------------------------------------------------

loc_8B3752:
	btst	#0,rubberband_flags
	seq	d0
	movea.w	word_FFFBC0,a0
	or.b	$13(a0),d0
	bne.s	loc_8B3778
	movea.w	p2_object,a0
	subq.w	#2,$1A(a6)
	move.w	$1A(a6),d0
	lsr.w	#1,d0
	cmp.b	$22(a0),d0
	bne.s	loc_8B377C

loc_8B3778:
	addq.b	#2,$25(a6)

loc_8B377C:
	bsr.w	sub_8B3968
	bra.w	loc_8B3950
; -------------------------------------------------------------------------

loc_8B3784:
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8B378A:
	btst	#0,rubberband_flags
	seq	d0
	movea.w	word_FFFBC0,a0
	or.b	$13(a0),d0
	bne.s	loc_8B3784
	move.b	$2E(a6),d0
	ext.w	d0
	add.w	d0,$18(a6)
	sne	$2E(a6)
	bsr.w	sub_8B3968
	moveq	#$FFFFFFFF,d1
	moveq	#$FFFFFFFF,d2
	cmpi.w	#$3A8,$C(a6)
	bgt.s	loc_8B37C4
	move.w	#$3A8,$C(a6)
	moveq	#0,d1
	bra.s	loc_8B37C8
; -------------------------------------------------------------------------

loc_8B37C4:
	subq.w	#4,$C(a6)

loc_8B37C8:
	cmpi.w	#$EA0,8(a6)
	sne	d2
	beq.s	loc_8B37DE
	sgt	d0
	ext.w	d0
	add.w	d0,d0
	addq.w	#1,d0
	add.w	d0,8(a6)

loc_8B37DE:
	or.b	d1,d2
	or.b	$2E(a6),d2
	bne.s	loc_8B3800
	bset	#4,byte_FFC21D
	bne.s	loc_8B3800
	movea.w	$2A(a6),a4
	tst.b	$29(a4)
	bne.s	loc_8B3800
	move.b	#$80,$29(a4)
	cmp.w	d0,d0

loc_8B3800:
	bra.w	loc_8B3950
; -------------------------------------------------------------------------

loc_8B3804:
	addq.w	#2,$1A(a6)
	cmpi.w	#$38,$1A(a6)
	blt.s	loc_8B3814
	addq.b	#2,$25(a6)

loc_8B3814:
	bra.w	sub_8B3968
; -------------------------------------------------------------------------

loc_8B3818:
	subq.w	#2,$C(a6)
	moveq	#$24,d0
	add.w	$1C(a6),d0
	add.w	$C(a6),d0
	move.w	top_bound,d1
	cmp.w	d1,d0
	bcc.s	locret_8B3850
	move.w	#$FF50,d0
	add.w	top_bound,d0
	move.w	d0,$C(a6)
	move.w	#$50,$18(a6)
	move.w	#$38,$1A(a6)
	clr.b	$2E(a6)
	move.b	#2,$25(a6)

locret_8B3850:
	rts
; -------------------------------------------------------------------------

loc_8B3852:
	moveq	#5,d7
	move.w	$24(a6),d6
	move.b	#$10,d6
	movea.l	$10(a6),a5
	moveq	#0,d5
	bra.s	loc_8B38AA
; -------------------------------------------------------------------------

loc_8B3864:
	move.w	6(a6),6(a0)
	move.w	$20(a6),$20(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.b	4(a6),4(a0)
	move.b	#$80,5(a0)
	clr.w	$28(a0)
	clr.l	$18(a0)
	clr.l	$1C(a0)
	move.w	d6,$24(a0)
	move.l	a5,$10(a0)
	adda.w	word_8B38D2(pc,d5.w),a5
	ori.b	#$80,-1(a5)
	addq.w	#2,d5
	addq.b	#2,d6

loc_8B38AA:
	moveq	#6,d0
	jsr	AllocateObject
	dbmi	d7,loc_8B3864
	bmi.s	loc_8B38C4
	pea	(a6)
	movea.w	a0,a6
	jsr	DeleteObject
	movea.l	(sp)+,a6

loc_8B38C4:
	movea.w	word_FFFBC0,a0
	move.w	#5,$A(a0)
	bra.w	sub_8B2804
; -------------------------------------------------------------------------
word_8B38D2:
	dc.w	8 
	dc.w	$10
	dc.w	4
	dc.w	4
	dc.w	0
; -------------------------------------------------------------------------

loc_8B38DC:
	addi.l	#$2000,$1C(a6)
	bra.s	loc_8B38F6
; -------------------------------------------------------------------------

loc_8B38E6:
	move.l	#$4000,$18(a6)
	addi.l	#$2800,$1C(a6)

loc_8B38F6:
	jsr	MoveObject
	move.w	$C(a6),d0
	move.w	camera_y,d1
	addi.w	#$104,d1
	cmp.w	d1,d0
	blt.s	locret_8B3918
	movea.w	word_FFFBC0,a0
	subq.w	#1,$A(a0)
	bra.w	sub_8B2804
; -------------------------------------------------------------------------

locret_8B3918:
	rts
; -------------------------------------------------------------------------

loc_8B391A:
	move.l	#$FFFF4000,$18(a6)
	addi.l	#$3400,$1C(a6)
	bra.s	loc_8B38F6
; -------------------------------------------------------------------------

loc_8B392C:
	move.l	#$C000,$18(a6)
	addi.l	#$3400,$1C(a6)
	bra.s	loc_8B38F6
; -------------------------------------------------------------------------

loc_8B393E:
	move.l	#$FFFFC000,$18(a6)
	addi.l	#$3000,$1C(a6)
	bra.s	loc_8B38F6
; -------------------------------------------------------------------------

loc_8B3950:
	movea.w	p2_object,a0
	move.w	8(a6),d0
	moveq	#$24,d1
	add.w	$C(a6),d1
	add.w	$1C(a6),d1
	jmp	sub_88FFA2


; =============== S U B R O U T I N E =======================================


sub_8B3968:
	movea.l	$10(a6),a0
	pea	$19(a0)
	lea	unk_9D218C,a1
	move.l	(a1)+,(a0)+
	move.l	(a1)+,(a0)+
	moveq	#0,d0
	move.w	$18(a6),d0
	move.l	d0,d1
	divu.w	#$A,d1
	add.w	d0,d1
	moveq	#3,d3

loc_8B398A:
	move.b	(a1)+,d2
	add.b	d0,d2
	move.b	d2,(a0)+
	move.b	(a1)+,(a0)+
	move.w	(a1)+,(a0)+
	dbf	d3,loc_8B398A
	moveq	#3,d3

loc_8B399A:
	move.b	(a1)+,d2
	add.b	d1,d2
	move.b	d2,(a0)+
	move.b	(a1)+,(a0)+
	move.w	(a1)+,(a0)+
	dbf	d3,loc_8B399A
	addi.w	#$18,d1
	move.w	d1,$1C(a6)
	movea.l	(sp)+,a0
	movea.w	p2_object,a1
	moveq	#0,d0
	move.w	$1A(a6),d0
	lsr.w	#1,d0
	sub.b	d0,(a0)
	add.b	d0,4(a0)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B39C6:
	movea.w	$2A(a6),a4
	movea.w	$2C(a6),a5
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	off_8B39DC(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B39DC:
	dc.w	loc_8B39E4-*
	dc.w	loc_8B3A12-*
	dc.w	loc_8B3A4C-*
	dc.w	loc_8B3A58-*
; -------------------------------------------------------------------------

loc_8B39E4:
	moveq	#6,d0
	jsr	AllocateObject
	bpl.s	loc_8B39F0
	rts
; -------------------------------------------------------------------------

loc_8B39F0:
	move.w	6(a6),6(a0)
	move.w	#$1402,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	move.l	#$60000,$18(a6)
	addq.b	#2,$25(a6)
	bra.s	loc_8B3A1E
; -------------------------------------------------------------------------

loc_8B3A12:
	move.l	#$FFFA0000,$18(a6)
	addq.b	#2,$25(a6)

loc_8B3A1E:
	move.w	#$1080,4(a6)
	move.w	8(a4),8(a6)
	move.w	#$3B0,$C(a6)
	move.l	#$18,$10(a6)
	clr.w	$26(a6)
	move.b	#8,$2E(a6)
	addq.b	#2,$25(a6)
	clr.w	$28(a6)
	bra.s	loc_8B3A6A
; -------------------------------------------------------------------------

loc_8B3A4C:
	cmpi.w	#$F40,8(a6)
	bge.w	sub_8B2804
	bra.s	loc_8B3A62
; -------------------------------------------------------------------------

loc_8B3A58:
	cmpi.w	#$E00,8(a6)
	ble.w	sub_8B2804

loc_8B3A62:
	move.l	$18(a6),d0
	add.l	d0,8(a6)

loc_8B3A6A:
	lea	off_9D2116,a0
	lea	unk_9D20F8,a1
	jsr	sub_9D1F6C
	beq.s	loc_8B3A82
	move.w	(a0),$20(a6)

loc_8B3A82:
	subq.b	#1,$2E(a6)
	bne.s	locret_8B3AA8
	move.b	#8,$2E(a6)
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8B3AA8
	move.w	6(a6),6(a0)
	move.w	#$1A00,$24(a0)
	move.w	a6,$2A(a0)

locret_8B3AA8:
	rts

; =============== S U B R O U T I N E =======================================


sub_8B3AAA:
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	off_8B3AB8(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B3AB8:
	dc.w	loc_8B3ABE-*
	dc.w	loc_8B3ADE-*
	dc.w	sub_8B2804-*
; -------------------------------------------------------------------------

loc_8B3ABE:
	move.w	4(a4),4(a6)
	subi.w	#$800,4(a6)
	move.l	#$18,$10(a6)
	clr.w	$26(a6)
	clr.w	$2E(a6)
	addq.b	#2,$25(a6)

loc_8B3ADE:
	movea.w	$2A(a6),a4
	cmpi.b	#$22,$25(a4)
	blt.s	loc_8B3AEE
	addq.b	#2,$25(a6)

loc_8B3AEE:
	movea.w	$2A(a4),a0
	move.b	4(a4),d0
	subq.b	#8,d0
	andi.b	#$FC,d0
	move.b	d0,4(a6)
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	move.w	$2E(a4),d0
	bpl.s	loc_8B3B14
	neg.w	d0

loc_8B3B14:
	cmpi.w	#$78F,d0
	sgt	$11(a0)
	bgt.s	loc_8B3B36
	tst.b	$36(a4)
	bne.s	loc_8B3B32
	clr.w	$2E(a6)
	bclr	#7,5(a6)
	bra.w	loc_8B2954
; -------------------------------------------------------------------------

loc_8B3B32:
	st	$11(a0)

loc_8B3B36:
	subq.b	#1,$2E(a6)
	bpl.s	loc_8B3B50
	moveq	#6,d0
	and.w	byte_FFE004,d0
	move.b	d0,$2F(a6)
	moveq	#SFX_ELECTRIC,d0
	jsr	PlaySound
	cmp.w	d0,d0

loc_8B3B50:
	bne.s	loc_8B3B70
	moveq	#$F,d0
	and.b	$2F(a6),d0
	addq.b	#1,$2F(a6)
	move.b	byte_8B3B8A(pc,d0.w),$2E(a6)
	andi.w	#1,d0
	add.w	d0,d0
	lea	off_8B3B9A(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)

loc_8B3B70:
	lea	unk_9D2078,a1
	lea	off_9D209E,a0
	jsr	sub_9D1F6C
	beq.s	locret_8B3B88
	move.w	(a0),$20(a6)

locret_8B3B88:
	rts
; -------------------------------------------------------------------------
byte_8B3B8A:
	dc.b	2 
	dc.b	5
	dc.b	2
	dc.b	5
	dc.b	2
	dc.b	5
	dc.b	2
	dc.b	5
	dc.b	2
	dc.b	5
	dc.b	2
	dc.b	$E
	dc.b	2
	dc.b	$A
	dc.b	$C
	dc.b	5
off_8B3B9A:
	dc.w	loc_8B2968-*
	dc.w	loc_8B2954-*

; =============== S U B R O U T I N E =======================================


sub_8B3B9E:
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	off_8B3BAC(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B3BAC:
	dc.w	loc_8B3BB0-*
	dc.w	loc_8B3BFC-*
; -------------------------------------------------------------------------

loc_8B3BB0:
	movea.w	$2A(a6),a4
	move.w	8(a4),8(a6)
	jsr	sub_8905FA
	andi.w	#$F,d0
	neg.w	d0
	addi.w	#$3B0,d0
	move.w	d0,$C(a6)
	move.l	#$18,$10(a6)
	movea.w	p1_object,a0
	move.b	4(a0),4(a6)
	subi.w	#$800,4(a6)
	move.b	#$80,5(a6)
	clr.w	$26(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	addq.b	#2,$25(a6)

loc_8B3BFC:
	movea.w	p1_object,a0
	move.b	4(a0),d0
	subq.b	#8,d0
	andi.b	#$FC,d0
	move.b	d0,4(a6)
	cmpi.w	#$520,$C(a6)
	bgt.w	sub_8B2804
	move.l	$C(a6),d0
	move.l	$1C(a6),d1
	add.l	d1,d0
	move.l	d0,$C(a6)
	addi.l	#$2C00,d1
	move.l	d1,$1C(a6)
	lea	unk_9D20B6,a1
	lea	off_9D20D8,a0
	jsr	sub_9D1F6C
	beq.s	loc_8B3C48
	move.w	(a0),$20(a6)

loc_8B3C48:
	movea.w	p1_object,a0
	jsr	sub_9D1FF2
	bcc.s	loc_8B3C66
	movea.w	word_FFFBC0,a1
	move.b	#$F0,$13(a1)
	moveq	#1,d0
	jmp	sub_88FBB2
; -------------------------------------------------------------------------

loc_8B3C66:
	movea.w	word_FFFBC0,a1
	tst.b	$13(a1)
	beq.s	locret_8B3C84
	movea.w	p2_object,a0
	jsr	sub_9D1FF2
	bcc.s	locret_8B3C84
	moveq	#1,d0
	jmp	sub_88FBB2
; -------------------------------------------------------------------------

locret_8B3C84:
	rts

; =============== S U B R O U T I N E =======================================


sub_8B3C86:
	movea.w	word_FFFBC0,a0
	move.w	$C(a0),d0
	beq.s	loc_8B3CA4
	movea.w	d0,a0
	tst.b	$34(a0)
	bne.s	loc_8B3CA4
	addq.w	#4,6(a6)
	move.w	#$8002,$24(a6)
	rts
; -------------------------------------------------------------------------

loc_8B3CA4:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B3CB2(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B3CB2:
	dc.w	loc_8B3CBC-*
	dc.w	loc_8B3D06-*
	dc.w	sub_8B3D1C-*
	dc.w	loc_8B3D32-*
	dc.w	loc_8B3D54-*
; -------------------------------------------------------------------------

loc_8B3CBC:
	move.l	#$6A,$10(a6)
	move.w	#0,$20(a6)
	movea.w	p1_object,a0
	move.b	4(a0),4(a6)
	move.b	#$80,5(a6)
	move.w	#$C0C,$22(a6)
	move.w	camera_x,d0
	addi.w	#$15E,d0
	move.w	d0,8(a6)
	move.w	#$480,$C(a6)
	move.w	#$EA0,$18(a6)
	move.w	#$480,$1C(a6)
	clr.w	$26(a6)
	addq.b	#2,$25(a6)

loc_8B3D06:
	movea.w	word_FFFBC0,a0
	movea.w	$A(a0),a0
	cmpi.b	#4,$25(a0)
	bne.s	locret_8B3D1A
	addq.b	#2,$25(a6)

locret_8B3D1A:
	rts

; =============== S U B R O U T I N E =======================================


sub_8B3D1C:
	subq.w	#2,8(a6)
	move.w	8(a6),d0
	move.w	$18(a6),d1
	cmp.w	d1,d0
	bgt.s	loc_8B3D30
	addq.b	#2,$25(a6)

loc_8B3D30:
	bra.s	loc_8B3D86
; -------------------------------------------------------------------------

loc_8B3D32:
	addq.w	#1,$C(a6)
	move.w	$C(a6),d0
	move.w	$1C(a6),d1
	cmp.w	d1,d0
	blt.s	loc_8B3D52
	addq.b	#2,$25(a6)
	move.w	#$40,$28(a6)
	subi.w	#$10,$1C(a6)

loc_8B3D52:
	bra.s	loc_8B3D86
; -------------------------------------------------------------------------

loc_8B3D54:
	move.w	$28(a6),d2
	addq.w	#1,$28(a6)
	jsr	CalcSine
	asr.w	#4,d0
	move.w	d0,d2
	add.w	d0,d0
	add.w	d0,d0
	add.w	d2,d0
	asr.w	#8,d0
	moveq	#$A,d3
	asr.w	d3,d1
	add.w	$18(a6),d0
	add.w	$1C(a6),d1
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	bsr.w	sub_8B3DAC

loc_8B3D86:
	subq.b	#1,$26(a6)
	bpl.s	loc_8B3D92
	clr.b	$20(a6)
	bra.s	loc_8B3DA4
; -------------------------------------------------------------------------

loc_8B3D92:
	bne.s	locret_8B3DAA
	addq.b	#1,$20(a6)
	cmpi.b	#3,$20(a6)
	blt.s	loc_8B3DA4
	clr.b	$20(a6)

loc_8B3DA4:
	move.b	#6,$26(a6)

locret_8B3DAA:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B3DAC:
	movea.w	p1_object,a0
	bsr.s	sub_8B3DC0
	movea.w	word_FFFBC0,a0
	tst.b	$13(a0)
	beq.s	locret_8B3E2A
	movea.w	p2_object,a0


; =============== S U B R O U T I N E =======================================


sub_8B3DC0:
	btst	#5,5(a0)
	beq.s	loc_8B3DCC
	sub.b	d0,d0
	rts
; -------------------------------------------------------------------------

loc_8B3DCC:
	move.w	8(a0),d0
	move.w	$C(a0),d1
	sub.w	8(a6),d0
	sub.w	$C(a6),d1
	muls.w	d0,d0
	muls.w	d1,d1
	add.l	d1,d0
	jsr	CalcSqrt
	moveq	#0,d1
	move.b	$22(a0),d1
	add.b	$22(a6),d1
	cmp.w	d1,d0
	bgt.s	locret_8B3E2A
	move.w	8(a6),d1
	move.w	$C(a6),d2
	move.w	8(a0),d3
	move.w	$C(a0),d4
	jsr	CalcAngle
	move.b	d0,d2
	jsr	CalcSine
	ext.l	d0
	ext.l	d1
	asl.l	#4,d0
	asl.l	#4,d1
	jsr	sub_88FB26
	moveq	#SFX_BUMPER,d0
	jmp	PlaySound
; -------------------------------------------------------------------------

locret_8B3E2A:
	rts

; -------------------------------------------------------------------------