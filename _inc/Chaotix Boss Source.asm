; Generated original Chaotix zone boss state machines and animation tables.
; Regenerate with tools/import_chaotix_bosses.py. Runtime adapters: Chaotix Bosses.asm.
CB_off_8B27E6:
	dc.w	CB_sub_8B280C-*
	dc.w	CB_loc_8B298C-*
	dc.w	CB_sub_8B30D6-*
	dc.w	CB_sub_8B32AA-*
	dc.w	CB_sub_8B2FAE-*
	dc.w	CB_sub_8B338E-*
	dc.w	CB_sub_8B3486-*
	dc.w	CB_sub_8B355C-*
	dc.w	CB_sub_8B366C-*
	dc.w	CB_sub_8B2804-*
	dc.w	CB_sub_8B39C6-*
	dc.w	CB_sub_8B2804-*
	dc.w	CB_sub_8B3AAA-*
	dc.w	CB_sub_8B3B9E-*
	dc.w	CB_sub_8B3C86-*
CB_sub_8B2804:
	jsr	CB_Delete
	rts
CB_sub_8B280C:
	move.l	$30(a6),d0
	beq.s	CB_loc_8B281A
	clr.l	$30(a6)
	move.l	d0,$34(a6)
CB_loc_8B281A:
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	CB_off_8B2828(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B2828:
	dc.w	CB_sub_8B285C-*
	dc.w	CB_loc_8B288E-*
	dc.w	CB_sub_8B28A4-*
	dc.w	CB_sub_8B28AA-*
	dc.w	CB_sub_8B28D6-*
	dc.w	CB_sub_8B28F8-*
	dc.w	CB_sub_8B28EE-*
	dc.w	CB_sub_8B28F8-*
	dc.w	CB_sub_8B2904-*
	dc.w	CB_sub_8B28D6-*
	dc.w	CB_sub_8B2928-*
	dc.w	CB_sub_8B2840-*
CB_sub_8B2840:
	move.w	$C(a6),d0
	or.w	$A(a6),d0
	bne.s	CB_locret_8B285A
	move.w #1000,d0
	jsr AddPoints
	jsr	CB_Finish
	bra.s	CB_sub_8B2804
CB_locret_8B285A:
	rts
CB_sub_8B285C:
	move.w	a6,(CB_Work+$0)
	clr.w	4(a6)
	clr.l	8(a6)
	clr.l	$C(a6)
	clr.l	$10(a6)
	jsr CB_ClearEntranceObjects
	bsr.w	CB_sub_8B2944
	lea	CB_unk_8B2888(pc),a0
	jsr	CB_LoadResources
	addq.b	#2,$25(a6)
	rts
CB_unk_8B2888:
	dc.b	$18
	dc.b	$3C
	dc.b	$6A
	dc.b	1
	dc.b	$FF
	dc.b	0
CB_loc_8B288E:
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_sub_8B28A4
	move.w	6(a6),6(a0)
	move.w	#$1C00,$24(a0)
CB_sub_8B28A4:
	addq.b	#2,$25(a6)
	rts
CB_sub_8B28AA:
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8B28D4
	move.w	6(a6),6(a0)
	move.w	#$1000,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$A(a6)
	clr.w	$28(a0)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
CB_locret_8B28D4:
	rts
CB_sub_8B28D6:
	bclr	#7,$29(a6)
	beq.s	CB_locret_8B28EC
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	move.b	#$3C,$12(a6)
CB_locret_8B28EC:
	rts
CB_sub_8B28EE:
	move.b	#1,$12(a6)
	addq.b	#2,$25(a6)
CB_sub_8B28F8:
	subq.b	#1,$12(a6)
	bne.s	CB_locret_8B2902
	addq.b	#2,$25(a6)
CB_locret_8B2902:
	rts
CB_sub_8B2904:
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8B2926
	move.w	6(a6),6(a0)
	move.w	#$200,$24(a0)
	move.w	a6,$2A(a0)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
CB_locret_8B2926:
	rts
CB_sub_8B2928:
	movea.w	$A(a6),a5
	tst.b	$28(a5)
	bne.s	CB_loc_8B293A
	move.b	#$80,$28(a5)
	cmp.w	d0,d0
CB_loc_8B293A:
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	rts
CB_sub_8B2944:
	lea	CB_unk_892ED4,a0
	moveq	#$3F,d1
	moveq	#$3C,d0
	jmp	CB_LoadPalette
CB_loc_8B2954:
	lea	CB_unk_892ED4,a0
	moveq	#$2A,d1
	bra.s	CB_loc_8B2970
CB_loc_8B295E:
	lea	CB_unk_9D21DC,a0
	moveq	#$2A,d1
	bra.s	CB_loc_8B2970
CB_loc_8B2968:
	lea	CB_unk_9D2230,a0
	moveq	#$2A,d1
CB_loc_8B2970:
	movea.w	(CB_Work+$0),a1
	tst.l	$30(a1)
	bne.s	CB_locret_8B298A
	move.l	a0,$30(a1)
	cmpa.l	$34(a1),a0
	beq.s	CB_locret_8B298A
	moveq	#$3C,d0
	jmp CB_QueuePalette
CB_locret_8B298A:
	rts
CB_loc_8B298C:
	movea.w	$2A(a6),a4
	movea.w	$2C(a6),a5
	moveq	#$7F,d0
	and.b	$25(a6),d0
	lea	CB_off_8B2AA8(pc),a0
	adda.w	d0,a0
	adda.w	(a0),a0
	jsr	(a0)
	move.b	$25(a6),d0
	bpl.s	CB_loc_8B29B4
	clr.w	$C(a4)
	bra.w	CB_sub_8B2804
CB_locret_8B29B2:
	rts
CB_loc_8B29B4:
	cmpi.b	#$A,d0
	bcs.s	CB_locret_8B29B2
	cmpi.b	#$22,d0
	bcc.s	CB_locret_8B29B2
	move.w	$3C(a6),d0
	subi.w	#$100,d0
	bpl.s	CB_loc_8B29CC
	neg.w	d0
CB_loc_8B29CC:
	subi.w	#$F,d0
	bcc.w	CB_loc_8B2A60
	movea.w	CB_PlayerPointer,a0
	jsr CB_OverlapBounce
	bcs.s	CB_loc_8B29EE
	tst.b	$13(a4)
	beq.w CB_loc_8B2A60
	movea.w	CB_PartnerPointer,a0
	jsr CB_OverlapBounce
	bcc.s	CB_loc_8B2A60
CB_loc_8B29EE:
	tst.b	$35(a6)
	bgt.s	CB_loc_8B2A60
	tst.b	$11(a4)
	bne.s	CB_loc_8B2A2E
	btst	#4,$25(a0)
	beq.s	CB_loc_8B2A2E
	moveq	#$40,d0
	jsr	CB_Sound
	subq.b	#1,$34(a6)
	bne.s	CB_loc_8B2A4C
	clr.b	$26(a6)
	clr.w	$2E(a6)
	clr.w	$30(a6)
	clr.w	$32(a6)
	move.b	#$22,$25(a6)
	clr.b	$35(a6)
	bra.w	CB_loc_8B2954
CB_loc_8B2A2E:
	tst.b	$28(a5)
	bne.s	CB_loc_8B2A3C
	move.b	#$80,$28(a5)
	cmp.w	d0,d0
CB_loc_8B2A3C:
	move.b	#$F0,$13(a4)
	moveq	#1,d0
	jsr	CB_Hurt
	bra.s	CB_loc_8B2A60
CB_loc_8B2A4C:
	tst.b	$28(a5)
	bne.s	CB_loc_8B2A5A
	move.b	#$82,$28(a5)
	cmp.w	d0,d0
CB_loc_8B2A5A:
	move.b	#$78,$35(a6)
CB_loc_8B2A60:
	subq.b	#1,$35(a6)
	bgt.s	CB_loc_8B2A8A
	smi	$35(a6)
	bmi.s	CB_locret_8B2A88
	tst.b	$28(a5)
	bne.s	CB_loc_8B2A7A
	move.b	#$84,$28(a5)
	cmp.w	d0,d0
CB_loc_8B2A7A:
	cmpi.l	#CB_unk_892ED4,$34(a4)
	beq.s	CB_locret_8B2A88
	bra.w	CB_loc_8B2954
CB_locret_8B2A88:
	rts
CB_loc_8B2A8A:
	tst.b	$11(a4)
	bne.s	CB_locret_8B2A88
	moveq	#3,d0
	and.b	$35(a6),d0
	bclr	#0,d0
	bne.s	CB_locret_8B2A88
	lea	CB_unk_8B2AA4(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_unk_8B2AA4:
	dc.w CB_loc_8B2954-*
	dc.w CB_loc_8B295E-*
CB_off_8B2AA8:
	dc.w	CB_loc_8B2AD6-*
	dc.w	CB_sub_8B2B5A-*
	dc.w	CB_sub_8B2B78-*
	dc.w	CB_loc_8B2BAE-*
	dc.w	CB_sub_8B2C06-*
	dc.w	CB_loc_8B2C2E-*
	dc.w	CB_sub_8B2CA0-*
	dc.w	CB_sub_8B2CC4-*
	dc.w	CB_loc_8B2C08-*
	dc.w	CB_sub_8B2DA2-*
	dc.w	CB_sub_8B2DCE-*
	dc.w	CB_sub_8B2C14-*
	dc.w	CB_sub_8B2CA0-*
	dc.w	CB_sub_8B2CC4-*
	dc.w	CB_loc_8B2C08-*
	dc.w	CB_sub_8B2DA2-*
	dc.w	CB_sub_8B2DE2-*
	dc.w	CB_sub_8B2DF8-*
	dc.w	CB_sub_8B2E62-*
	dc.w	CB_sub_8B2EC4-*
	dc.w	CB_sub_8B2F38-*
	dc.w	CB_sub_8B2F6A-*
	dc.w	CB_sub_8B2F84-*
CB_loc_8B2AD6:
	move.w	a6,$C(a4)
	move.w	#$8080,4(a6)
	lea	CB_unk_9D21D4,a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	move.w	#$1800,$20(a6)
	move.w	#$800,$34(a6)
	movea.w	CB_PlayerPointer,a0
	move.w	#$EE0,8(a6)
	move.w	#$3B4,$C(a6)
	clr.l	$18(a6)
	move.l	#$60000,$1C(a6)
	move.w	#$2830,$22(a6)
	clr.w	$2E(a6)
	clr.b	$36(a6)
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8B2B58
	move.w	6(a6),6(a0)
	move.w	#$400,$24(a0)
	move.w	a0,$2C(a6)
	move.w	a6,$2A(a0)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
CB_locret_8B2B58:
	rts
CB_sub_8B2B5A:
	jsr	CB_Move
	movea.w	CB_PlayerPointer,a0
	move.w	#$438,d0
	sub.w	$C(a6),d0
	bpl.s	CB_locret_8B2B76
	clr.l	$1C(a6)
	addq.b	#2,$25(a6)
CB_locret_8B2B76:
	rts
CB_sub_8B2B78:
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B2BAC
	move.w	6(a6),6(a0)
	move.w	#$A00,$24(a0)
	move.w	a6,$2A(a0)
	clr.w	$28(a0)
	tst.b	$28(a5)
	bne.s	CB_loc_8B2BA4
	move.b	#$81,$28(a5)
	cmp.w	d0,d0
CB_loc_8B2BA4:
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
CB_loc_8B2BAC:
	bra.s	CB_loc_8B2BEE
CB_loc_8B2BAE:
	bclr	#7,$29(a6)
	beq.s	CB_loc_8B2BEE
	lea	CB_unk_9D21B4,a0
	move.l	a0,$10(a6)
	move.b	#2,$10(a6)
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B2BEE
	move.w	6(a6),6(a0)
	move.w	#$E00,$24(a0)
	clr.w	$28(a0)
	move.w	a6,$2A(a0)
	addq.b	#2,$25(a6)
	move.b	#$78,$26(a6)
CB_loc_8B2BEE:
	addq.b	#2,$2F(a6)
	move.b	$2F(a6),d2
	jsr	CB_Sine
	ext.l	d1
	asr.l	#1,d1
	add.l	d1,$C(a6)
	rts
CB_sub_8B2C06:
	bsr.s	CB_loc_8B2BEE
CB_loc_8B2C08:
	subq.b	#1,$26(a6)
	bne.s	CB_locret_8B2C12
	addq.b	#2,$25(a6)
CB_locret_8B2C12:
	rts
CB_sub_8B2C14:
	move.w	#$FFC0,$32(a6)
	bsr.w	CB_sub_8B2C48
	move.w	#$FFFF,$30(a6)
	addq.b	#2,$25(a6)
	clr.b	$2E(a6)
	bra.s	CB_sub_8B2CA0
CB_loc_8B2C2E:
	move.w	#$40,$32(a6)
	bsr.w	CB_sub_8B2C48
	move.w	#1,$30(a6)
	addq.b	#2,$25(a6)
	clr.b	$2E(a6)
	bra.s	CB_sub_8B2CA0
CB_sub_8B2C48:
	clr.l	$18(a6)
	clr.l	$1C(a6)
	clr.w	$A(a6)
	clr.w	$E(a6)
	move.w	$32(a6),d2
	jsr	CB_Sine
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
CB_sub_8B2CA0:
	jsr	CB_Move
	bsr.w	CB_loc_8B2BEE
	subq.b	#1,$26(a6)
	bne.s	CB_locret_8B2CC2
	clr.l	$18(a6)
	clr.l	$1C(a6)
	move.w	$32(a6),$2E(a6)
	addq.b	#2,$25(a6)
CB_locret_8B2CC2:
	rts
CB_sub_8B2CC4:
	clr.b	$36(a6)
	tst.b	$26(a6)
	beq.s	CB_loc_8B2CE6
	cmpi.b	#$78,$26(a6)
	bcc.s	CB_loc_8B2CE0
	cmpi.b	#$48,$26(a6)
	scc	$36(a6)
CB_loc_8B2CE0:
	subq.b	#1,$26(a6)
	rts
CB_loc_8B2CE6:
	move.w	$2E(a6),d2
	move.w	$30(a6),d0
	bpl.s	CB_loc_8B2D02
	cmpi.w	#$F7C0,d2
	ble.w	CB_loc_8B2D8A
	cmpi.w	#$FE80,d2
	bgt.s	CB_loc_8B2D12
	add.w	d0,d0
	bra.s	CB_loc_8B2D12
CB_loc_8B2D02:
	cmpi.w	#$840,d2
	bge.w	CB_loc_8B2D8A
	cmpi.w	#$180,d2
	blt.s	CB_loc_8B2D12
	add.w	d0,d0
CB_loc_8B2D12:
	moveq	#$7F,d3
	moveq	#$7F,d4
	and.w	d2,d3
	add.w	d0,d2
	move.w	d2,$2E(a6)
	and.w	d2,d4
	cmpi.w	#$40,d4
	bne.s	CB_loc_8B2D30
	cmp.w	d3,d4
	beq.s	CB_loc_8B2D30
	move.b	#$96,$26(a6)
CB_loc_8B2D30:
	jsr	CB_Sine
	move.w	d0,d3
	asr.w	#7,d3
	neg.w	d3
	addi.w	#$100,d3
	move.w	d3,$3C(a6)
	move.w	d3,$3E(a6)
	ext.l	d0
	lsl.l	#6,d0
	bmi.s	CB_loc_8B2D50
	add.l	d0,d0
CB_loc_8B2D50:
	ext.l	d1
	lsl.l	#8,d1
	add.l	d1,d1
	move.l	d1,8(a6)
	move.l	d0,$C(a6)
	addi.w	#$438,$C(a6)
	addi.w	#$EA0,8(a6)
	movea.w	CB_PlayerPointer,a0
	move.b	4(a0),4(a6)
	subi.b	#$40,d2
	bpl.s	CB_loc_8B2D82
	subi.w	#$2000,4(a6)
	rts
CB_loc_8B2D82:
	addi.w	#$2000,4(a6)
	rts
CB_loc_8B2D8A:
	move.b	#$C,$26(a6)
	addq.b	#2,$25(a6)
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	rts
CB_sub_8B2DA2:
	move.w	#$900,$2E(a6)
	movea.w	$2A(a6),a4
	movea.w	$2C(a6),a5
	tst.b	$28(a5)
	bne.s	CB_loc_8B2DBE
	move.b	#$81,$28(a5)
	cmp.w	d0,d0
CB_loc_8B2DBE:
	move.b	#$64,$26(a6)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	rts
CB_sub_8B2DCE:
	clr.b	$2E(a6)
	bsr.w	CB_loc_8B2BEE
	subq.b	#1,$26(a6)
	bne.s	CB_locret_8B2DE0
	addq.b	#2,$25(a6)
CB_locret_8B2DE0:
	rts
CB_sub_8B2DE2:
	clr.b	$2E(a6)
	bsr.w	CB_loc_8B2BEE
	subq.b	#1,$26(a6)
	bne.s	CB_locret_8B2DF6
	move.b	#$A,$25(a6)
CB_locret_8B2DF6:
	rts
CB_sub_8B2DF8:
	moveq	#$FFFFFFFC,d0
	and.w	$3C(a6),d0
	cmpi.w	#$100,d0
	scc	d1
	bne.s	CB_loc_8B2E4C
	movea.w	$2C(a5),a0
	movea.w	$2C(a0),a0
	move.b	#$80,$28(a0)
	clr.b	$26(a6)
	addq.b	#2,$25(a6)
	clr.w	$28(a6)
	tst.b	$29(a4)
	bne.s	CB_loc_8B2E2E
	move.b	#$80,$29(a4)
	cmp.w	d0,d0
CB_loc_8B2E2E:
	move.l	#$C000,$1C(a6)
	move.l	#$2000,$18(a6)
	cmpi.w	#$EA0,8(a6)
	blt.s	CB_locret_8B2E4A
	neg.l	$18(a6)
CB_locret_8B2E4A:
	rts
CB_loc_8B2E4C:
	add.b	d1,d1
	addq.b	#1,d1
	ext.w	d1
	add.w	d1,d1
	add.w	d1,d1
	add.w	d1,d0
	move.w	d0,$3C(a6)
	move.w	d0,$3E(a6)
	rts
CB_sub_8B2E62:
	addq.b	#1,$26(a6)
	cmpi.b	#$78,$26(a6)
	bne.s	CB_loc_8B2E72
	addq.b	#2,$25(a6)
CB_loc_8B2E72:
	moveq	#$F,d0
	and.w	v_framecount,d0
	bne.s	CB_loc_8B2EC0
	moveq	#8,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B2EC0
	move.w	#$3800,6(a0)
	move.w	#$202,$24(a0)
	moveq	#$FFFFFFF0,d0
	add.b	4(a6),d0
	move.b	d0,4(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	jsr	RandomNumber
	move.w	d0,d1
	asr.b	#2,d0
	ext.w	d0
	add.w	d0,8(a0)
	rol.w	#7,d1
	asr.b	#2,d1
	ext.w	d1
	add.w	d1,$C(a0)
CB_loc_8B2EC0:
	bra.w	CB_sub_8B2F92
CB_sub_8B2EC4:
	jsr	CB_Move
	moveq	#7,d0
	and.w	v_framecount,d0
	bne.s	CB_loc_8B2F18
	moveq	#8,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B2F18
	move.w	#$3800,6(a0)
	move.w	#$8002,$24(a0)
	moveq	#$FFFFFFF0,d0
	add.b	4(a6),d0
	move.b	d0,4(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	jsr	RandomNumber
	move.w	d0,d1
	asr.b	#2,d0
	ext.w	d0
	add.w	d0,8(a0)
	rol.w	#7,d1
	asr.b	#2,d1
	ext.w	d1
	add.w	d1,$C(a0)
CB_loc_8B2F18:
	cmpi.w	#$4A8,$C(a6)
	blt.s	CB_loc_8B2F34
	clr.l	$18(a6)
	clr.l	$1C(a6)
	bclr	#7,$29(a6)
	beq.s	CB_loc_8B2F34
	addq.b	#2,$25(a6)
CB_loc_8B2F34:
	bra.w	CB_sub_8B2F92
CB_sub_8B2F38:
	bsr.w	CB_sub_8B2F92
	cmpi.w	#$20,$3C(a6)
	ble.s	CB_loc_8B2F4C
	subq.w	#4,$3C(a6)
	subq.w	#4,$3E(a6)
CB_loc_8B2F4C:
	cmpi.w	#$150,$14(a6)
	bcs.s	CB_loc_8B2F60
	bclr	#7,5(a6)
	addq.b	#2,$25(a6)
	rts
CB_loc_8B2F60:
	addq.w	#8,8(a6)
	subq.w	#3,$C(a6)
	rts
CB_sub_8B2F6A:
	tst.b	$28(a5)
	bne.s	CB_loc_8B2F78
	move.b	#$83,$28(a5)
	cmp.w	d0,d0
CB_loc_8B2F78:
	clr.b	$26(a6)
	addq.b	#2,$25(a6)
	bra.w	CB_sub_8B2F92
CB_sub_8B2F84:
	addq.b	#1,$26(a6)
	bcc.s	CB_loc_8B2F8E
	st	$25(a6)
CB_loc_8B2F8E:
	bra.w	CB_sub_8B2F92
CB_sub_8B2F92:
	move.w	(CB_CameraProxy+$C),d0
	move.w	(CB_CameraProxy+$E),d1
	cmp.w	d0,d1
	beq.s	CB_locret_8B2FAC
	sgt	d2
	add.b	d2,d2
	addq.b	#1,d2
	ext.w	d2
	add.w	d2,d1
	move.w	d1,(CB_CameraProxy+$E)
CB_locret_8B2FAC:
	rts
CB_sub_8B2FAE:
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
	lea	CB_off_8B2FFE(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	rts
CB_off_8B2FFE:
	dc.w	CB_sub_8B3028-*
	dc.w	CB_loc_8B303E-*
	dc.w	CB_sub_8B3004-*
CB_sub_8B3004:
	andi.b	#$7F,5(a6)
	subq.w	#1,$18(a6)
	bne.s	CB_locret_8B3026
	movea.w	$2A(a6),a4
	movea.w	$2A(a4),a0
	movea.w	$2A(a0),a0
	move.b	#$80,$29(a0)
	bra.w	CB_sub_8B2804
CB_locret_8B3026:
	rts
CB_sub_8B3028:
	clr.w	$26(a6)
	move.b	#2,$18(a6)
	clr.b	$19(a6)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
CB_loc_8B303E:
	bclr	#7,$28(a6)
	beq.s	CB_loc_8B3078
	moveq	#$7F,d0
	and.b	$28(a6),d0
	subq.b	#1,d0
	bpl.s	CB_loc_8B306A
	move.w	#$12C,$18(a6)
	move.b	#6,$12(a6)
	addq.b	#2,$25(a6)
	moveq	#$31,d0
	jsr	CB_Sound
	rts
CB_loc_8B306A:
	sne	d1
	add.b	d1,d1
	addq.b	#1,d1
	move.b	d1,$19(a6)
	clr.w	$28(a6)
CB_loc_8B3078:
	subq.b	#1,$26(a6)
	bcs.s	CB_loc_8B30A0
	rts
CB_loc_8B3080:
	clr.b	$27(a6)
	move.b	$19(a6),d1
	move.b	$18(a6),d0
	add.b	d1,d0
	bpl.s	CB_loc_8B3094
	moveq	#0,d0
	bra.s	CB_loc_8B309C
CB_loc_8B3094:
	cmpi.b	#8,d0
	bcs.s	CB_loc_8B309C
	moveq	#9,d0
CB_loc_8B309C:
	move.b	d0,$18(a6)
CB_loc_8B30A0:
	move.b	$18(a6),$26(a6)
	moveq	#0,d0
	move.b	$27(a6),d0
	addq.b	#2,$27(a6)
	move.w	CB_word_8B30BC(pc,d0.w),d0
	bmi.s	CB_loc_8B3080
	move.w	d0,$20(a6)
	rts
CB_word_8B30BC:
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
CB_sub_8B30D6:
	bsr.w	CB_sub_8B3256
	bsr.w	CB_loc_8B30F8
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	CB_off_8B30EC(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B30EC:
	dc.w	CB_sub_8B313E-*
	dc.w	CB_loc_8B3186-*
	dc.w	CB_sub_8B31DE-*
	dc.w	CB_sub_8B3170-*
	dc.w	CB_sub_8B3222-*
	dc.w	CB_loc_8B312C-*
CB_loc_8B30F8:
	tst.b	$25(a6)
	beq.s	CB_loc_8B311C
	bclr	#7,$28(a6)
	beq.s	CB_loc_8B311C
	moveq	#$7F,d0
	and.b	$28(a6),d0
	lea	CB_unk_8B3122(pc,d0.w),a0
	move.b	(a0),$25(a6)
	clr.w	$26(a6)
	clr.w	$2E(a6)
CB_loc_8B311C:
	clr.w	$28(a6)
	rts
CB_unk_8B3122:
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
CB_loc_8B312C:
	tst.b	$28(a5)
	bne.s	CB_loc_8B313A
	move.b	#$81,$28(a5)
	cmp.w	d0,d0
CB_loc_8B313A:
	bra.w	CB_sub_8B2804
CB_sub_8B313E:
	move.w	CB_word_8B3218(pc),$20(a6)
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8B316E
	move.w	6(a6),6(a0)
	move.w	#$600,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	clr.w	$28(a0)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
CB_locret_8B316E:
	rts
CB_sub_8B3170:
	tst.b	$28(a5)
	bne.s	CB_loc_8B317E
	move.b	#$80,$28(a5)
	cmp.w	d0,d0
CB_loc_8B317E:
	bne.s	CB_loc_8B3186
	move.b	#2,$25(a6)
CB_loc_8B3186:
	cmpi.b	#$E,$25(a4)
	beq.s	CB_loc_8B31AE
	cmpi.b	#$1A,$25(a4)
	beq.s	CB_loc_8B31AE
	move.w	$18(a4),d0
	cmpi.w	#2,d0
	bgt.s	CB_loc_8B31CE
	cmpi.w	#$FFFE,d0
	blt.s	CB_loc_8B31D6
CB_loc_8B31A6:
	move.w	#$1000,$20(a6)
	rts
CB_loc_8B31AE:
	moveq	#$FFFFFFC0,d0
	add.b	$2F(a4),d0
	move.b	d0,d1
	addq.b	#8,d1
	andi.b	#$7F,d1
	subi.b	#$11,d1
	bcs.s	CB_loc_8B31A6
	tst.b	$30(a4)
	bpl.s	CB_loc_8B31CA
	neg.b	d0
CB_loc_8B31CA:
	ext.w	d0
	bpl.s	CB_loc_8B31D6
CB_loc_8B31CE:
	move.w	#$1100,$20(a6)
	rts
CB_loc_8B31D6:
	move.w	#$1101,$20(a6)
	rts
CB_sub_8B31DE:
	subq.b	#1,$26(a6)
	bcs.s	CB_loc_8B31FC
	rts
CB_loc_8B31E6:
	clr.b	$27(a6)
	addq.w	#1,$2E(a6)
	cmpi.w	#$A,$2E(a6)
	blt.s	CB_loc_8B31FC
	move.b	#2,$25(a6)
CB_loc_8B31FC:
	move.b	#3,$26(a6)
	moveq	#0,d0
	move.b	$27(a6),d0
	addq.b	#2,$27(a6)
	move.w	CB_word_8B3218(pc,d0.w),d0
	bmi.s	CB_loc_8B31E6
	move.w	d0,$20(a6)
	rts
CB_word_8B3218:
	dc.w	$1000
	dc.w	$1200
	dc.w	$1300
	dc.w	$1200
	dc.w	$FFFF
CB_sub_8B3222:
	lea	CB_unk_8B3246(pc),a0
	lea	CB_unk_8B324C(pc),a1
	move.w	4(a6),-(sp)
	jsr	CB_sub_9D1F6C
	beq.s	CB_loc_8B323A
	move.w	(a0),$20(a6)
CB_loc_8B323A:
	move.w	(sp)+,4(a6)
	rts
	dc.b	$10
	dc.b	0
	dc.b	$11
	dc.b	0
	dc.b	$11
	dc.b	1
CB_unk_8B3246:
	dc.b	$FF
	dc.b	$FA
	dc.b	$FF
	dc.b	$FC
	dc.b	$FF
	dc.b	$FE
CB_unk_8B324C:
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
CB_sub_8B3256:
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
CB_sub_8B32AA:
	bsr.w	CB_sub_8B335A
	bsr.w	CB_sub_8B32C8
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	CB_off_8B32C0(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B32C0:
	dc.w	CB_loc_8B32F4-*
	dc.w	CB_loc_8B3324-*
	dc.w	CB_sub_8B3342-*
	dc.w	CB_sub_8B2804-*
CB_sub_8B32C8:
	tst.b	$25(a6)
	beq.s	CB_loc_8B32EC
	bclr	#7,$28(a6)
	beq.s	CB_loc_8B32EC
	moveq	#$7F,d0
	and.b	$28(a6),d0
	lea	CB_unk_8B32F2(pc,d0.w),a0
	move.b	(a0),$25(a6)
	clr.w	$26(a6)
	clr.w	$2E(a6)
CB_loc_8B32EC:
	clr.w	$28(a6)
	rts
CB_unk_8B32F2:
	dc.b	4
	dc.b	6
CB_loc_8B32F4:
	move.l	$10(a4),$10(a6)
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B3324
	move.w	6(a6),6(a0)
	move.w	#$800,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	clr.w	$28(a0)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
CB_loc_8B3324:
	cmpi.b	#4,$25(a4)
	bne.s	CB_loc_8B3334
	move.w	#$1400,$20(a6)
	rts
CB_loc_8B3334:
	move.w	$20(a4),d0
	addi.w	#$400,d0
	move.w	d0,$20(a6)
	rts
CB_sub_8B3342:
	move.w	#$1600,$20(a6)
	addq.b	#1,$26(a6)
	cmpi.b	#$C,$26(a6)
	bne.s	CB_locret_8B3358
	subq.b	#2,$25(a6)
CB_locret_8B3358:
	rts
CB_sub_8B335A:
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
CB_sub_8B338E:
	bsr.w	CB_sub_8B3430
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	CB_off_8B33A0(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B33A0:
	dc.w	CB_loc_8B33A8-*
	dc.w	CB_loc_8B33D8-*
	dc.w	CB_sub_8B3416-*
	dc.w	CB_sub_8B2804-*
CB_loc_8B33A8:
	move.b	#$20,$27(a6)
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B33D8
	move.w	6(a6),6(a0)
	move.w	#$C00,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	clr.w	$28(a0)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
CB_loc_8B33D8:
	bclr	#7,$29(a6)
	beq.s	CB_loc_8B33F4
	subq.b	#4,$27(a6)
	bne.s	CB_loc_8B33F0
	addq.b	#2,$25(a6)
	move.b	#$3C,$26(a6)
CB_loc_8B33F0:
	clr.w	$28(a6)
CB_loc_8B33F4:
	moveq	#0,d0
	move.b	$27(a6),d0
	lea	CB_unk_8B3464(pc,d0.w),a0
	cmpi.w	#$FFFF,(a0)
	bne.s	CB_loc_8B340A
	andi.w	#$FF7F,4(a6)
CB_loc_8B340A:
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	rts
CB_sub_8B3416:
	subq.b	#1,$26(a6)
	bne.s	CB_locret_8B342E
	tst.b	$29(a4)
	bne.s	CB_loc_8B342A
	move.b	#$80,$29(a4)
	cmp.w	d0,d0
CB_loc_8B342A:
	addq.b	#2,$25(a6)
CB_locret_8B342E:
	rts
CB_sub_8B3430:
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
CB_unk_8B3464:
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
CB_sub_8B3486:
	bsr.w	CB_sub_8B3508
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	CB_off_8B3498(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B3498:
	dc.w	CB_loc_8B349E-*
	dc.w	CB_loc_8B34AE-*
	dc.w	CB_loc_8B34C0-*
CB_loc_8B349E:
	move.b	#$1C,$27(a6)
	move.b	#$12,$26(a6)
	addq.b	#2,$25(a6)
CB_loc_8B34AE:
	andi.w	#$FF7F,4(a6)
	subq.b	#1,$26(a6)
	bne.s	CB_locret_8B34BE
	addq.b	#2,$25(a6)
CB_locret_8B34BE:
	rts
CB_loc_8B34C0:
	subq.b	#1,$26(a6)
	bcc.s	CB_loc_8B34E2
	move.b	#3,$26(a6)
	moveq	#0,d0
	move.b	$27(a6),d0
	lea	CB_unk_8B353C(pc,d0.w),a0
	move.b	$10(a6),d1
	move.l	a0,$10(a6)
	move.b	d1,$10(a6)
CB_loc_8B34E2:
	bne.s	CB_locret_8B3506
	tst.b	$29(a4)
	bne.s	CB_loc_8B34F2
	move.b	#$80,$29(a4)
	cmp.w	d0,d0
CB_loc_8B34F2:
	bne.s	CB_locret_8B3506
	subq.b	#4,$27(a6)
	bmi.w	CB_sub_8B2804
	move.b	#6,$26(a6)
	subq.b	#2,$25(a6)
CB_locret_8B3506:
	rts
CB_sub_8B3508:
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
CB_unk_8B353C:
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
CB_sub_8B355C:
	bsr.w	CB_sub_8B361C
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	CB_off_8B357A(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	cmpi.b	#$28,$25(a4)
	beq.w	CB_sub_8B2804
	rts
CB_off_8B357A:
	dc.w	CB_loc_8B3580-*
	dc.w	CB_loc_8B35B0-*
	dc.w	CB_sub_8B35DE-*
CB_loc_8B3580:
	clr.w	$10(a6)
	clr.w	$26(a6)
	clr.b	5(a6)
	clr.w	$28(a6)
	moveq	#6,d0
	jsr	CB_Allocate
	bpl.s	CB_loc_8B359C
	rts
CB_loc_8B359C:
	move.w	6(a6),6(a0)
	move.w	#$1800,$24(a0)
	move.w	a4,$2A(a0)
	addq.b	#2,$25(a6)
CB_loc_8B35B0:
	lea	CB_off_9D216C,a0
	lea	CB_unk_9D213E,a1
	jsr	CB_sub_9D1F6C
	beq.s	CB_loc_8B35C8
	move.w	(a0),$20(a6)
CB_loc_8B35C8:
	cmpi.w	#$900,$2E(a4)
	bne.s	CB_locret_8B35DC
	clr.w	$28(a6)
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
CB_locret_8B35DC:
	rts
CB_sub_8B35DE:
	lea	CB_off_9D216C,a0
	lea	CB_unk_9D2156,a1
	jsr	CB_sub_9D1F6C
	bcs.s	CB_loc_8B35FA
	beq.s	CB_locret_8B35F8
	move.w	(a0),$20(a6)
CB_locret_8B35F8:
	rts
CB_loc_8B35FA:
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8B361A
	move.w	6(a6),6(a0)
	move.w	#$1400,$24(a0)
	move.w	a4,$2A(a0)
	move.b	#2,$25(a6)
CB_locret_8B361A:
	rts
CB_sub_8B361C:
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
CB_sub_8B366C:
	movea.w	$2A(a6),a4
	movea.w	$2C(a6),a5
	bclr	#7,$28(a6)
	beq.s	CB_loc_8B3682
	move.b	#$E,$25(a6)
CB_loc_8B3682:
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	CB_off_8B3690(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B3690:
	dc.w	CB_loc_8B36AA-*
	dc.w	CB_sub_8B36F8-*
	dc.w	CB_loc_8B3752-*
	dc.w	CB_loc_8B378A-*
	dc.w	CB_loc_8B3804-*
	dc.w	CB_loc_8B3818-*
	dc.w	CB_loc_8B3804-*
	dc.w	CB_loc_8B3852-*
	dc.w	CB_loc_8B38DC-*
	dc.w	CB_loc_8B38E6-*
	dc.w	CB_loc_8B391A-*
	dc.w	CB_loc_8B392C-*
	dc.w	CB_loc_8B393E-*
CB_loc_8B36AA:
	move.w	#$1800,$20(a6)
	lea	(CB_Work+$4),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	movea.w	CB_PartnerPointer,a0
	move.w	4(a0),4(a6)
	subi.w	#$800,4(a6)
	move.w	8(a0),8(a6)
	move.w	#$300,$C(a6)
	move.w	#$50,$18(a6)
	move.w	#$38,$1A(a6)
	clr.w	$2E(a6)
	bsr.w	CB_sub_8B3968
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	rts
CB_sub_8B36F8:
	btst #0,CB_LinkFlags
	bne.s CB_loc_8B3702
	jmp CB_BBZ_EmptyGrab
CB_loc_8B3702:
	move.w	(CB_Work+$0),d0
	beq.s	CB_loc_8B3716
	movea.w	d0,a0
	tst.b	$13(a0)
	beq.s	CB_loc_8B3716
	subq.b	#1,$13(a0)
	rts
CB_loc_8B3716:
	movea.w	CB_PartnerPointer,a0
	move.w	8(a0),d0
	move.w	d0,8(a6)
	move.w	$C(a0),d0
	moveq	#$24,d1
	add.w	$1C(a6),d1
	move.w	d1,d2
	add.w	$C(a6),d1
	cmp.w	d1,d0
	bcc.s	CB_loc_8B3748
	sub.w	d2,d0
	move.w	d0,$C(a6)
	addq.b	#2,$25(a6)
	bsr.w	CB_sub_8B3968
	bra.w	CB_loc_8B3950
CB_loc_8B3748:
	addi.w	#$10,$C(a6)
	bra.w	CB_sub_8B3968
CB_loc_8B3752:
	btst	#0,CB_LinkFlags
	seq	d0
	movea.w	(CB_Work+$0),a0
	or.b	$13(a0),d0
	bne.s	CB_loc_8B3778
	movea.w	CB_PartnerPointer,a0
	subq.w	#2,$1A(a6)
	move.w	$1A(a6),d0
	lsr.w	#1,d0
	cmp.b	$22(a0),d0
	bne.s	CB_loc_8B377C
CB_loc_8B3778:
	addq.b	#2,$25(a6)
CB_loc_8B377C:
	bsr.w	CB_sub_8B3968
	bra.w	CB_loc_8B3950
CB_loc_8B3784:
	addq.b	#2,$25(a6)
	rts
CB_loc_8B378A:
	btst	#0,CB_LinkFlags
	seq	d0
	movea.w	(CB_Work+$0),a0
	or.b	$13(a0),d0
	bne.s	CB_loc_8B3784
	move.b	$2E(a6),d0
	ext.w	d0
	add.w	d0,$18(a6)
	sne	$2E(a6)
	bsr.w	CB_sub_8B3968
	moveq	#$FFFFFFFF,d1
	moveq	#$FFFFFFFF,d2
	cmpi.w	#$3A8,$C(a6)
	bgt.s	CB_loc_8B37C4
	move.w	#$3A8,$C(a6)
	moveq	#0,d1
	bra.s	CB_loc_8B37C8
CB_loc_8B37C4:
	subq.w	#4,$C(a6)
CB_loc_8B37C8:
	cmpi.w	#$EA0,8(a6)
	sne	d2
	beq.s	CB_loc_8B37DE
	sgt	d0
	ext.w	d0
	add.w	d0,d0
	addq.w	#1,d0
	add.w	d0,8(a6)
CB_loc_8B37DE:
	or.b	d1,d2
	or.b	$2E(a6),d2
	bne.s	CB_loc_8B3800
	bset	#4,CB_SceneFlags
	bne.s	CB_loc_8B3800
	movea.w	$2A(a6),a4
	tst.b	$29(a4)
	bne.s	CB_loc_8B3800
	move.b	#$80,$29(a4)
	cmp.w	d0,d0
CB_loc_8B3800:
	bra.w	CB_loc_8B3950
CB_loc_8B3804:
	addq.w	#2,$1A(a6)
	cmpi.w	#$38,$1A(a6)
	blt.s	CB_loc_8B3814
	addq.b	#2,$25(a6)
CB_loc_8B3814:
	bra.w	CB_sub_8B3968
CB_loc_8B3818:
	subq.w	#2,$C(a6)
	moveq	#$24,d0
	add.w	$1C(a6),d0
	add.w	$C(a6),d0
	move.w	(CB_CameraProxy+$E),d1
	cmp.w	d1,d0
	bcc.s	CB_locret_8B3850
	move.w	#$FF50,d0
	add.w	(CB_CameraProxy+$E),d0
	move.w	d0,$C(a6)
	move.w	#$50,$18(a6)
	move.w	#$38,$1A(a6)
	clr.b	$2E(a6)
	move.b	#2,$25(a6)
CB_locret_8B3850:
	rts
CB_loc_8B3852:
	moveq	#5,d7
	move.w	$24(a6),d6
	move.b	#$10,d6
	movea.l	$10(a6),a5
	moveq	#0,d5
	bra.s	CB_loc_8B38AA
CB_loc_8B3864:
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
	adda.w	CB_word_8B38D2(pc,d5.w),a5
	ori.b	#$80,-1(a5)
	addq.w	#2,d5
	addq.b	#2,d6
CB_loc_8B38AA:
	moveq	#6,d0
	jsr	CB_Allocate
	dbmi	d7,CB_loc_8B3864
	bmi.s	CB_loc_8B38C4
	pea	(a6)
	movea.w	a0,a6
	jsr	CB_Delete
	movea.l	(sp)+,a6
CB_loc_8B38C4:
	movea.w	(CB_Work+$0),a0
	move.w	#5,$A(a0)
	bra.w	CB_sub_8B2804
CB_word_8B38D2:
	dc.w	8 
	dc.w	$10
	dc.w	4
	dc.w	4
	dc.w	0
CB_loc_8B38DC:
	addi.l	#$2000,$1C(a6)
	bra.s	CB_loc_8B38F6
CB_loc_8B38E6:
	move.l	#$4000,$18(a6)
	addi.l	#$2800,$1C(a6)
CB_loc_8B38F6:
	jsr	CB_Move
	move.w	$C(a6),d0
	move.w	(CB_CameraProxy+$10),d1
	addi.w	#$104,d1
	cmp.w	d1,d0
	blt.s	CB_locret_8B3918
	movea.w	(CB_Work+$0),a0
	subq.w	#1,$A(a0)
	bra.w	CB_sub_8B2804
CB_locret_8B3918:
	rts
CB_loc_8B391A:
	move.l	#$FFFF4000,$18(a6)
	addi.l	#$3400,$1C(a6)
	bra.s	CB_loc_8B38F6
CB_loc_8B392C:
	move.l	#$C000,$18(a6)
	addi.l	#$3400,$1C(a6)
	bra.s	CB_loc_8B38F6
CB_loc_8B393E:
	move.l	#$FFFFC000,$18(a6)
	addi.l	#$3000,$1C(a6)
	bra.s	CB_loc_8B38F6
CB_loc_8B3950:
	movea.w	CB_PartnerPointer,a0
	move.w	8(a6),d0
	moveq	#$24,d1
	add.w	$C(a6),d1
	add.w	$1C(a6),d1
	jmp	CB_HoldPlayer
CB_sub_8B3968:
	movea.l	$10(a6),a0
	pea	$19(a0)
	lea	CB_unk_9D218C,a1
	move.l	(a1)+,(a0)+
	move.l	(a1)+,(a0)+
	moveq	#0,d0
	move.w	$18(a6),d0
	move.l	d0,d1
	divu.w	#$A,d1
	add.w	d0,d1
	moveq	#3,d3
CB_loc_8B398A:
	move.b	(a1)+,d2
	add.b	d0,d2
	move.b	d2,(a0)+
	move.b	(a1)+,(a0)+
	move.w	(a1)+,(a0)+
	dbf	d3,CB_loc_8B398A
	moveq	#3,d3
CB_loc_8B399A:
	move.b	(a1)+,d2
	add.b	d1,d2
	move.b	d2,(a0)+
	move.b	(a1)+,(a0)+
	move.w	(a1)+,(a0)+
	dbf	d3,CB_loc_8B399A
	addi.w	#$18,d1
	move.w	d1,$1C(a6)
	movea.l	(sp)+,a0
	movea.w	CB_PartnerPointer,a1
	moveq	#0,d0
	move.w	$1A(a6),d0
	lsr.w	#1,d0
	sub.b	d0,(a0)
	add.b	d0,4(a0)
	rts
CB_sub_8B39C6:
	movea.w	$2A(a6),a4
	movea.w	$2C(a6),a5
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	CB_off_8B39DC(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B39DC:
	dc.w	CB_loc_8B39E4-*
	dc.w	CB_loc_8B3A12-*
	dc.w	CB_loc_8B3A4C-*
	dc.w	CB_loc_8B3A58-*
CB_loc_8B39E4:
	moveq	#6,d0
	jsr	CB_Allocate
	bpl.s	CB_loc_8B39F0
	rts
CB_loc_8B39F0:
	move.w	6(a6),6(a0)
	move.w	#$1402,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	move.l	#$60000,$18(a6)
	addq.b	#2,$25(a6)
	bra.s	CB_loc_8B3A1E
CB_loc_8B3A12:
	move.l	#$FFFA0000,$18(a6)
	addq.b	#2,$25(a6)
CB_loc_8B3A1E:
	move.w	#$1080,4(a6)
	move.w	8(a4),8(a6)
	move.w	#$3B0,$C(a6)
	move.l	#$18,$10(a6)
	clr.w	$26(a6)
	move.b	#8,$2E(a6)
	addq.b	#2,$25(a6)
	clr.w	$28(a6)
	bra.s	CB_loc_8B3A6A
CB_loc_8B3A4C:
	cmpi.w	#$F40,8(a6)
	bge.w	CB_sub_8B2804
	bra.s	CB_loc_8B3A62
CB_loc_8B3A58:
	cmpi.w	#$E00,8(a6)
	ble.w	CB_sub_8B2804
CB_loc_8B3A62:
	move.l	$18(a6),d0
	add.l	d0,8(a6)
CB_loc_8B3A6A:
	lea	CB_off_9D2116,a0
	lea	CB_unk_9D20F8,a1
	jsr	CB_sub_9D1F6C
	beq.s	CB_loc_8B3A82
	move.w	(a0),$20(a6)
CB_loc_8B3A82:
	subq.b	#1,$2E(a6)
	bne.s	CB_locret_8B3AA8
	move.b	#8,$2E(a6)
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8B3AA8
	move.w	6(a6),6(a0)
	move.w	#$1A00,$24(a0)
	move.w	a6,$2A(a0)
CB_locret_8B3AA8:
	rts
CB_sub_8B3AAA:
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	CB_off_8B3AB8(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B3AB8:
	dc.w	CB_loc_8B3ABE-*
	dc.w	CB_loc_8B3ADE-*
	dc.w	CB_sub_8B2804-*
CB_loc_8B3ABE:
	move.w	4(a4),4(a6)
	subi.w	#$800,4(a6)
	move.l	#$18,$10(a6)
	clr.w	$26(a6)
	clr.w	$2E(a6)
	addq.b	#2,$25(a6)
CB_loc_8B3ADE:
	movea.w	$2A(a6),a4
	cmpi.b	#$22,$25(a4)
	blt.s	CB_loc_8B3AEE
	addq.b	#2,$25(a6)
CB_loc_8B3AEE:
	movea.w	$2A(a4),a0
	move.b	4(a4),d0
	subq.b	#8,d0
	andi.b	#$FC,d0
	move.b	d0,4(a6)
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	move.w	$2E(a4),d0
	bpl.s	CB_loc_8B3B14
	neg.w	d0
CB_loc_8B3B14:
	cmpi.w	#$78F,d0
	sgt	$11(a0)
	bgt.s	CB_loc_8B3B36
	tst.b	$36(a4)
	bne.s	CB_loc_8B3B32
	clr.w	$2E(a6)
	bclr	#7,5(a6)
	bra.w	CB_loc_8B2954
CB_loc_8B3B32:
	st	$11(a0)
CB_loc_8B3B36:
	subq.b	#1,$2E(a6)
	bpl.s	CB_loc_8B3B50
	moveq	#6,d0
	and.w	v_framecount,d0
	move.b	d0,$2F(a6)
	moveq	#$49,d0
	jsr	CB_Sound
	cmp.w	d0,d0
CB_loc_8B3B50:
	bne.s	CB_loc_8B3B70
	moveq	#$F,d0
	and.b	$2F(a6),d0
	addq.b	#1,$2F(a6)
	move.b	CB_byte_8B3B8A(pc,d0.w),$2E(a6)
	andi.w	#1,d0
	add.w	d0,d0
	lea	CB_off_8B3B9A(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
CB_loc_8B3B70:
	lea	CB_unk_9D2078,a1
	lea	CB_off_9D209E,a0
	jsr	CB_sub_9D1F6C
	beq.s	CB_locret_8B3B88
	move.w	(a0),$20(a6)
CB_locret_8B3B88:
	rts
CB_byte_8B3B8A:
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
CB_off_8B3B9A:
	dc.w	CB_loc_8B2968-*
	dc.w	CB_loc_8B2954-*
CB_sub_8B3B9E:
	moveq	#0,d0
	move.b	$25(a6),d0
	lea	CB_off_8B3BAC(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B3BAC:
	dc.w	CB_loc_8B3BB0-*
	dc.w	CB_loc_8B3BFC-*
CB_loc_8B3BB0:
	movea.w	$2A(a6),a4
	move.w	8(a4),8(a6)
	jsr	RandomNumber
	andi.w	#$F,d0
	neg.w	d0
	addi.w	#$3B0,d0
	move.w	d0,$C(a6)
	move.l	#$18,$10(a6)
	movea.w	CB_PlayerPointer,a0
	move.b	4(a0),4(a6)
	subi.w	#$800,4(a6)
	move.b	#$80,5(a6)
	clr.w	$26(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	addq.b	#2,$25(a6)
CB_loc_8B3BFC:
	movea.w	CB_PlayerPointer,a0
	move.b	4(a0),d0
	subq.b	#8,d0
	andi.b	#$FC,d0
	move.b	d0,4(a6)
	cmpi.w	#$520,$C(a6)
	bgt.w	CB_sub_8B2804
	move.l	$C(a6),d0
	move.l	$1C(a6),d1
	add.l	d1,d0
	move.l	d0,$C(a6)
	addi.l	#$2C00,d1
	move.l	d1,$1C(a6)
	lea	CB_unk_9D20B6,a1
	lea	CB_off_9D20D8,a0
	jsr	CB_sub_9D1F6C
	beq.s	CB_loc_8B3C48
	move.w	(a0),$20(a6)
CB_loc_8B3C48:
	movea.w	CB_PlayerPointer,a0
	jsr	CB_sub_9D1FF2
	bcc.s	CB_loc_8B3C66
	movea.w	(CB_Work+$0),a1
	move.b	#$F0,$13(a1)
	moveq	#1,d0
	jmp	CB_Hurt
CB_loc_8B3C66:
	movea.w	(CB_Work+$0),a1
	tst.b	$13(a1)
	beq.s	CB_locret_8B3C84
	movea.w	CB_PartnerPointer,a0
	jsr	CB_sub_9D1FF2
	bcc.s	CB_locret_8B3C84
	moveq	#1,d0
	jmp	CB_Hurt
CB_locret_8B3C84:
	rts
CB_sub_8B3C86:
	movea.w	(CB_Work+$0),a0
	move.w	$C(a0),d0
	beq.s	CB_loc_8B3CA4
	movea.w	d0,a0
	tst.b	$34(a0)
	bne.s	CB_loc_8B3CA4
	addq.w	#4,6(a6)
	move.w	#$8002,$24(a6)
	rts
CB_loc_8B3CA4:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B3CB2(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B3CB2:
	dc.w	CB_loc_8B3CBC-*
	dc.w	CB_loc_8B3D06-*
	dc.w	CB_sub_8B3D1C-*
	dc.w	CB_loc_8B3D32-*
	dc.w	CB_loc_8B3D54-*
CB_loc_8B3CBC:
	move.l	#$6A,$10(a6)
	move.w	#0,$20(a6)
	movea.w	CB_PlayerPointer,a0
	move.b	4(a0),4(a6)
	move.b	#$80,5(a6)
	move.w	#$C0C,$22(a6)
	move.w	CB_CameraProxy,d0
	addi.w	#$15E,d0
	move.w	d0,8(a6)
	move.w	#$480,$C(a6)
	move.w	#$EA0,$18(a6)
	move.w	#$480,$1C(a6)
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
CB_loc_8B3D06:
	movea.w	(CB_Work+$0),a0
	movea.w	$A(a0),a0
	cmpi.b	#4,$25(a0)
	bne.s	CB_locret_8B3D1A
	addq.b	#2,$25(a6)
CB_locret_8B3D1A:
	rts
CB_sub_8B3D1C:
	subq.w	#2,8(a6)
	move.w	8(a6),d0
	move.w	$18(a6),d1
	cmp.w	d1,d0
	bgt.s	CB_loc_8B3D30
	addq.b	#2,$25(a6)
CB_loc_8B3D30:
	bra.s	CB_loc_8B3D86
CB_loc_8B3D32:
	addq.w	#1,$C(a6)
	move.w	$C(a6),d0
	move.w	$1C(a6),d1
	cmp.w	d1,d0
	blt.s	CB_loc_8B3D52
	addq.b	#2,$25(a6)
	move.w	#$40,$28(a6)
	subi.w	#$10,$1C(a6)
CB_loc_8B3D52:
	bra.s	CB_loc_8B3D86
CB_loc_8B3D54:
	move.w	$28(a6),d2
	addq.w	#1,$28(a6)
	jsr	CB_Sine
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
	bsr.w	CB_sub_8B3DAC
CB_loc_8B3D86:
	subq.b	#1,$26(a6)
	bpl.s	CB_loc_8B3D92
	clr.b	$20(a6)
	bra.s	CB_loc_8B3DA4
CB_loc_8B3D92:
	bne.s	CB_locret_8B3DAA
	addq.b	#1,$20(a6)
	cmpi.b	#3,$20(a6)
	blt.s	CB_loc_8B3DA4
	clr.b	$20(a6)
CB_loc_8B3DA4:
	move.b	#6,$26(a6)
CB_locret_8B3DAA:
	rts
CB_sub_8B3DAC:
	movea.w	CB_PlayerPointer,a0
	bsr.s	CB_sub_8B3DC0
	movea.w	(CB_Work+$0),a0
	tst.b	$13(a0)
	beq.s	CB_locret_8B3E2A
	movea.w	CB_PartnerPointer,a0
CB_sub_8B3DC0:
	btst	#5,5(a0)
	beq.s	CB_loc_8B3DCC
	sub.b	d0,d0
	rts
CB_loc_8B3DCC:
	move.w	8(a0),d0
	move.w	$C(a0),d1
	sub.w	8(a6),d0
	sub.w	$C(a6),d1
	muls.w	d0,d0
	muls.w	d1,d1
	add.l	d1,d0
	jsr	CB_CalcSqrt
	moveq	#0,d1
	move.b	$22(a0),d1
	add.b	$22(a6),d1
	cmp.w	d1,d0
	bgt.s	CB_locret_8B3E2A
	move.w	8(a6),d1
	move.w	$C(a6),d2
	move.w	8(a0),d3
	move.w	$C(a0),d4
	jsr	CB_CalcAngle
	move.b	d0,d2
	jsr	CB_Sine
	ext.l	d0
	ext.l	d1
	asl.l	#4,d0
	asl.l	#4,d1
	jsr	CB_AddPlayerVelocity
	moveq	#$3A,d0
	jmp	CB_Sound
CB_locret_8B3E2A:
	rts
CB_off_8B3E2C:
	dc.w	CB_loc_8B3E3E-*
	dc.w	CB_loc_8B4082-*
	dc.w	CB_loc_8B4144-*
	dc.w	CB_loc_8B423E-*
	dc.w	CB_loc_8B4402-*
	dc.w	CB_loc_8B469A-*
	dc.w	CB_sub_8B83FE-*
	dc.w	CB_loc_8B46F0-*
	dc.w	CB_sub_8B48EE-*
CB_loc_8B3E3E:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B3E4C(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B3E4C:
	dc.w	CB_loc_8B3E58-*
	dc.w	CB_sub_8B3E9E-*
	dc.w	CB_sub_8B3F1A-*
	dc.w	CB_sub_8B3F2E-*
	dc.w	CB_sub_8B3F4C-*
	dc.w	CB_loc_8B3F5E-*
CB_loc_8B3E58:
	move.w	a6,(CB_Work+$0)
	clr.w	4(a6)
	clr.w	$26(a6)
	move.w	#8,(CB_Work+$6)
	move.w	#$1000,(CB_Work+$14)
	clr.w	(CB_Work+$12)
	move.w	#$B4,(CB_Work+$16)
	jsr CB_ClearEntranceObjects
	bsr.w	CB_sub_8B3FA6
	bsr.w	CB_sub_8B3FF8
	move.w	CB_CameraProxy,(CB_CameraProxy+$A)
	move.w	CB_CameraProxy,(CB_CameraProxy+8)
	move.w	(CB_CameraProxy+$C),(CB_CameraProxy+$E)
	addq.b	#2,$25(a6)
	rts
CB_sub_8B3E9E:
	moveq	#6,d0
	jsr	CB_FreeCount
	cmpi.w	#$15,d0
	blt.s	CB_locret_8B3F18
	bsr.w	CB_sub_8B4038
	bsr.w	CB_sub_8B3F78
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	CB_Allocate
	move.w	6(a6),6(a0)
	move.w	#$400,$24(a0)
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	CB_Allocate
	move.w	6(a6),6(a0)
	move.w	#$600,$24(a0)
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	CB_Allocate
	move.w	6(a6),6(a0)
	move.w	#$E00,$24(a0)
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	CB_Allocate
	move.w	6(a6),6(a0)
	move.w	#$1000,$24(a0)
	addq.b	#2,$25(a6)
CB_locret_8B3F18:
	rts
CB_sub_8B3F1A:
	btst	#3,CB_SceneFlags
	bne.s	CB_locret_8B3F2C
	subq.w	#1,(CB_Work+$16)
	bne.s	CB_locret_8B3F2C
	addq.b	#2,$25(a6)
CB_locret_8B3F2C:
	rts
CB_sub_8B3F2E:
	tst.w	(CB_Work+$6)
	bne.s	CB_loc_8B3F3C
	addq.b	#2,$25(a6)
	clr.w	$28(a6)
CB_loc_8B3F3C:
	addi.w	#$40,(CB_Work+$14)
	move.l	#$20000,d0
	bra.w	CB_sub_8B4A3E
CB_sub_8B3F4C:
	bclr	#7,$29(a6)
	beq.s	CB_locret_8B3F76
	move.w	#$5A,$26(a6)
	addq.b	#2,$25(a6)
CB_loc_8B3F5E:
	subq.w	#1,$26(a6)
	bne.s	CB_locret_8B3F76
	move.w #1000,d0
	jsr AddPoints
	jsr	CB_Finish
	bra.w	CB_sub_8B48E6
CB_locret_8B3F76:
	rts
CB_sub_8B3F78:
	moveq	#3,d7
	move.w	6(a6),d6
	moveq	#0,d5
CB_loc_8B3F80:
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8B3FA4
	move.w	d6,6(a0)
	move.w	#$800,$24(a0)
	move.b	d5,$28(a0)
	addi.b	#$40,d5
	dbf	d7,CB_loc_8B3F80
CB_locret_8B3FA4:
	rts
CB_sub_8B3FA6:
	lea	CB_unk_8B3FB0(pc),a0
	jmp	CB_LoadResources
CB_unk_8B3FB0:
	dc.b	$56
	dc.b	$3C
	dc.b	$57
	dc.b	1
	dc.b	$FF
	dc.b	0
CB_loc_8B3FB6:
	lea	(CB_Work+$8),a0
	move.w	#0,(a0)
	lea	CB_Art_9D2388,a1
	move.l	a1,2(a0)
	move.w	CB_SourceBGArt,d0
	andi.w	#$7FF,d0
	move.w	#$7FFF,d1
	and.w	(a1),d1
	sub.w	d1,d0
	move.w	d0,(CB_Work+$10)
	lsl.w	#5,d0
	move.w	d0,6(a0)
	jmp	CB_RestoreArenaArt
CB_sub_8B3FE8:
	lea	CB_unk_9D2E00,a0
	move.w	#$4C,d0
	moveq	#$2C,d1
	jmp CB_QueuePalette
CB_sub_8B3FF8:
	lea	CB_unk_9D2DE0,a0
	move.w	#$3C,d0
	moveq	#$3E,d1
	jmp CB_QueuePalette
CB_sub_8B4008:
	lea	CB_unk_9D2E5C,a0
	move.w	#$6F,d0
	moveq	#$A,d1
	jmp CB_QueuePalette
CB_sub_8B4018:
	lea	CB_unk_9D2E70,a0
	move.w	#$58,d0
	moveq	#$11,d1
	jsr CB_QueuePalette
	lea	CB_unk_9D2E92,a0
	move.w	#$6F,d0
	moveq	#$A,d1
	jmp CB_QueuePalette
CB_sub_8B4038:
	move.w	6(a6),d6
	move.w	#$200,d5
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8B4080
	move.w	d6,6(a0)
	move.w	d5,$24(a0)
	addq.w	#4,d5
	moveq	#$B,d7
CB_loc_8B405A:
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8B4080
	move.w	d6,6(a0)
	move.w	d5,$24(a0)
	move.w	d7,d0
	add.w	d0,d0
	add.w	d7,d0
	add.w	d0,d0
	move.w	d0,$26(a0)
	dbf	d7,CB_loc_8B405A
CB_locret_8B4080:
	rts
CB_loc_8B4082:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B4090(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B4090:
	dc.w	CB_loc_8B4098-*
	dc.w	CB_locret_8B40C2-*
	dc.w	CB_sub_8B40C4-*
	dc.w	CB_loc_8B4106-*
CB_loc_8B4098:
	move.l	#$56,$10(a6)
	move.w	#$2200,$20(a6)
	move.b	#$80,4(a6)
	move.b	#$80,5(a6)
	move.w	#$100,8(a6)
	move.w	#$110,$C(a6)
	addq.b	#2,$25(a6)
CB_locret_8B40C2:
	rts
CB_sub_8B40C4:
	move.w	$26(a6),d0
	lea	CB_unk_9D303E,a0
	adda.w	d0,a0
	move.w	(a0)+,$22(a6)
	move.w	(a0)+,$18(a6)
	move.w	(a0),$1C(a6)
	move.w	#$100,8(a6)
	move.w	#$110,$C(a6)
	move.l	#$379,$10(a6)
	move.w	#$203,$20(a6)
	move.b	#$80,4(a6)
	move.b	#$80,5(a6)
	addq.b	#2,$25(a6)
	move.l #CB_SSZPanelActor,-8(a6)
CB_loc_8B4106:
	; These twelve actors only cache render vertices. The resident SSZ panel
	; command derives those vertices from the original immutable table.
	rts

CB_SSZPanelVerticesOriginal:
	move.w	8(a6),d0
	move.w	$C(a6),d1
	add.w	$18(a6),d0
	add.w	$1C(a6),d1
	sub.w	v_screenposx,d0
	sub.w	v_screenposy,d1
	move.b	$22(a6),d2
	move.b	$23(a6),d3
	ext.w	d2
	ext.w	d3
	add.w	d0,d2
	add.w	d1,d3
	lea	$30(a6),a0
	move.w	d0,(a0)+
	move.w	d1,(a0)+
	move.w	d2,(a0)+
	move.w	d1,(a0)+
	move.w	d2,(a0)+
	move.w	d3,(a0)+
	move.w	d0,(a0)+
	move.w	d3,(a0)
	rts
CB_loc_8B4144:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B4152(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B4152:
	dc.w	CB_loc_8B415A-*
	dc.w	CB_loc_8B41A2-*
	dc.w	CB_loc_8B41AE-*
	dc.w	CB_locret_8B41CA-*
CB_loc_8B415A:
	move.w	(CB_Work+$10),$20(a6)
	move.l	#CB_unk_9D22DA,$10(a6)
	move.b	#$80,4(a6)
	move.b	#$80,5(a6)
	move.w	#$F8,8(a6)
	move.w	#$110,$C(a6)
	lea	$28(a6),a0
	lea	CB_unk_8B421E(pc),a1
	lea	CB_unk_8B4224(pc),a2
	moveq	#0,d1
	moveq	#2,d0
CB_loc_8B4190:
	move.w	(a1)+,(a0)+
	move.w	(a2)+,(a0)+
	move.w	d1,(a0)+
	clr.w	(a0)+
	addq.w	#2,d1
	dbf	d0,CB_loc_8B4190
	addq.b	#2,$25(a6)
CB_loc_8B41A2:
	btst	#3,CB_SceneFlags
	bne.s	CB_locret_8B41CA
	addq.b	#2,$25(a6)
CB_loc_8B41AE:
	tst.w	(CB_Work+$6)
	bne.s	CB_loc_8B41B8
	addq.b	#2,$25(a6)
CB_loc_8B41B8:
	lea	$28(a6),a0
	bsr.s	CB_sub_8B41CC
	lea	$30(a6),a0
	bsr.s	CB_sub_8B41CC
	lea	$38(a6),a0
	bra.s	CB_sub_8B41CC
CB_locret_8B41CA:
	rts
CB_sub_8B41CC:
	subq.b	#1,2(a0)
	bne.s	CB_locret_8B421C
	move.b	3(a0),2(a0)
	moveq	#0,d0
	move.b	0(a0),d0
	lea	v_pal_dry,a1
	adda.w	d0,a1
	lea	CB_off_8B422A(pc),a2
	adda.w	4(a0),a2
	adda.w	(a2),a2
	move.b	6(a0),d0
	moveq	#0,d1
	move.b	1(a0),d1
	move.w	d1,d2
	lsr.w	#1,d2
	subq.w	#1,d2
CB_loc_8B41FE:
	move.w	(a2,d0.w),(a1)+
	addq.w	#2,d0
	cmp.w	d1,d0
	bcs.s	CB_loc_8B420A
	moveq	#0,d0
CB_loc_8B420A:
	dbf	d2,CB_loc_8B41FE
	addq.b	#2,6(a0)
	cmp.b	6(a0),d1
	bgt.s	CB_locret_8B421C
	clr.b	6(a0)
CB_locret_8B421C:
	rts
CB_unk_8B421E:
	dc.b	$E
	dc.b	4
	dc.b	$12
	dc.b	4
	dc.b	$16
	dc.b	6
CB_unk_8B4224:
	dc.b	1
	dc.b	$C
	dc.b	$A
	dc.b	$C
	dc.b	$14
	dc.b	$C
CB_off_8B422A:
	dc.w	CB_unk_8B4230-*
	dc.w	CB_unk_8B4234-*
	dc.w	CB_unk_8B4238-*
CB_unk_8B4230:
	dc.b	0
	dc.b	$E
	dc.b	0
	dc.b	$CC
CB_unk_8B4234:
	dc.b	0
	dc.b	$E0
	dc.b	0
	dc.b	$E
CB_unk_8B4238:
	dc.b	0
	dc.b	$CC
	dc.b	0
	dc.b	$8E
	dc.b	0
	dc.b	$E8
CB_loc_8B423E:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B424C(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B424C:
	dc.w	CB_loc_8B42B4-*
	dc.w	CB_loc_8B42E8-*
	dc.w	CB_loc_8B42F4-*
	dc.w	CB_loc_8B4258-*
	dc.w	CB_sub_8B42AA-*
	dc.w	CB_sub_8B42AA-*
CB_loc_8B4258:
	subq.w	#1,$26(a6)
	bpl.s	CB_loc_8B42A2
	addi.w	#$400,4(a6)
	moveq	#6,d0
	jsr	CB_Allocate
	move.w	6(a6),6(a0)
	move.w	#$C00,$24(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#$F,$30(a0)
	move.w	#$1F,$32(a0)
	move.w	#$78,$26(a0)
	move.b	4(a6),4(a0)
	move.w	#$1E,$26(a6)
CB_loc_8B42A2:
	bne.s	CB_locret_8B42A8
	addq.b	#2,$25(a6)
CB_locret_8B42A8:
	rts
CB_sub_8B42AA:
	subq.w	#1,$26(a6)
	bra.w	CB_sub_8B48E6
	rts
CB_loc_8B42B4:
	move.w	a6,(CB_Work+$2)
	move.w	#$5600,$20(a6)
	move.w	#0,$26(a6)
	move.w	#$FF00,$28(a6)
	move.w	#$134,$C(a6)
	move.b	#$80,5(a6)
	clr.w	(CB_Work+$12)
	move.w	#$12,$22(a6)
	bsr.w	CB_sub_8B4332
	addq.b	#2,$25(a6)
CB_loc_8B42E8:
	tst.w	(CB_Work+$16)
	bne.s	CB_locret_8B42F2
	addq.b	#2,$25(a6)
CB_locret_8B42F2:
	rts
CB_loc_8B42F4:
	tst.w	(CB_Work+$6)
	bne.s	CB_loc_8B4304
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
	rts
CB_loc_8B4304:
	move.w	$28(a6),d0
	add.w	d0,$26(a6)
	bsr.w	CB_sub_8B4332
	bsr.w	CB_sub_8B437A
	moveq	#$F,d0
	and.w	v_framecount,d0
	beq.s	CB_loc_8B431E
	rts
CB_loc_8B431E:
	moveq	#$10,d0
	and.w	v_framecount,d0
	lsr.w	#3,d0
	lea	CB_off_8B432E(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B432E:
	dc.w	CB_sub_8B3FE8-*
	dc.w	CB_sub_8B4008-*
CB_sub_8B4332:
	moveq	#0,d2
	move.b	$26(a6),d2
	jsr	CB_Sine
	asr.w	#8,d0
	addi.w	#$100,d0
	move.w	d0,8(a6)
	move.w	d2,d0
	addq.w	#8,d0
	lsr.w	#3,d0
	andi.w	#$1E,d0
	lea	CB_off_9D2EC6,a0
	adda.w	d0,a0
	adda.w	(a0),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	lea	CB_unk_9D2EA6,a0
	move.b	(a0,d0.w),4(a6)
	move.b	1(a0,d0.w),$22(a6)
	rts
CB_sub_8B437A:
	tst.b	$22(a6)
	beq.s	CB_loc_8B4394
	movea.w	CB_PlayerPointer,a0
	jsr CB_OverlapBounce
	bcs.s	CB_loc_8B439C
	movea.w	CB_PartnerPointer,a0
	jsr CB_OverlapBounce
	bcs.s	CB_loc_8B439C
CB_loc_8B4394:
	tst.w	(CB_Work+$12)
	bgt.s	CB_loc_8B43E0
	rts
CB_loc_8B439C:
	btst	#4,$25(a0)
	bne.s	CB_loc_8B43B6
	movea.w	(CB_Work+$4),a1
	move.b	#4,$25(a1)
	moveq	#1,d0
	jmp	CB_Hurt
CB_loc_8B43B6:
	tst.w	(CB_Work+$12)
	bgt.s	CB_loc_8B43E0
	movea.w	(CB_Work+$4),a0
	move.b	#8,$25(a0)
	moveq	#$40,d0
	jsr	CB_Sound
	move.w	#$3C,(CB_Work+$12)
	subq.w	#1,(CB_Work+$6)
	bgt.s	CB_loc_8B43E0
	clr.b	$26(a6)
	rts
CB_loc_8B43E0:
	move.w	(CB_Work+$12),d0
	subq.w	#1,(CB_Work+$12)
	move.w	(CB_Work+$12),d1
	eor.w	d1,d0
	btst	#1,d0
	bne.s	CB_loc_8B43F6
	rts
CB_loc_8B43F6:
	btst	#1,d1
	beq.w	CB_sub_8B3FE8
	bra.w	CB_sub_8B4018
CB_loc_8B4402:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B4410(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B4410:
	dc.w	CB_sub_8B445E-*
	dc.w	CB_loc_8B44A8-*
	dc.w	CB_loc_8B44BC-*
	dc.w	CB_loc_8B4418-*
CB_loc_8B4418:
	subq.w	#1,$26(a6)
	bpl.s	CB_loc_8B4456
	moveq	#8,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B4458
	move.w	#$3800,6(a0)
	move.w	#$A,$24(a0)
	moveq	#$FFFFFFF8,d0
	add.b	4(a6),d0
	move.b	d0,4(a0)
	move.b	#$80,5(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#$F,$26(a6)
CB_loc_8B4456:
	bne.s	CB_locret_8B445C
CB_loc_8B4458:
	bra.w	CB_sub_8B48E6
CB_locret_8B445C:
	rts
CB_sub_8B445E:
	move.w	#$5600,$20(a6)
	clr.w	$26(a6)
	clr.w	$2A(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	moveq	#6,d0
	jsr	CB_Allocate
	move.w	6(a6),6(a0)
	move.w	#$A00,$24(a0)
	move.w	a6,$2A(a0)
	bsr.w	CB_sub_8B44DC
	bsr.w	CB_sub_8B457A
	bsr.w	CB_sub_8B466A
	addq.b	#2,$25(a6)
CB_loc_8B44A8:
	bsr.w	CB_sub_8B44DC
	bsr.w	CB_sub_8B457A
	tst.w	(CB_Work+$16)
	bne.s	CB_locret_8B44BA
	addq.b	#2,$25(a6)
CB_locret_8B44BA:
	rts
CB_loc_8B44BC:
	tst.w	(CB_Work+$6)
	bne.s	CB_loc_8B44CC
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
	rts
CB_loc_8B44CC:
	bsr.w	CB_sub_8B44DC
	bsr.w	CB_sub_8B457A
	bsr.w	CB_sub_8B466A
	bra.w	CB_sub_8B45DC
CB_sub_8B44DC:
	tst.b	(CB_Work+$15)
	beq.s	CB_loc_8B44EC
	move.l	$18(a6),d0
	add.l	d0,8(a6)
	rts
CB_loc_8B44EC:
	move.b	#$80,4(a6)
	moveq	#$10,d0
	move.b	(CB_Work+$14),d2
	add.b	$28(a6),d2
	bmi.s	CB_loc_8B4500
	neg.b	d0
CB_loc_8B4500:
	add.b	d0,4(a6)
	jsr	CB_Sine
	swap	d0
	clr.w	d0
	asr.l	#7,d0
	move.l	d0,d3
	asr.l	#1,d3
	add.l	d3,d0
	addi.l	#$1000000,d0
	move.l	d0,8(a6)
	neg.w	d1
	asr.w	#7,d1
	addi.w	#$180,d1
	move.w	d1,$3C(a6)
	move.w	d1,$3E(a6)
	move.l	#$8000,d0
	divu.w	d1,d0
	move.w	d0,d3
	lsr.w	#4,d3
	move.w	d3,$3A(a6)
	move.b	d3,$23(a6)
	move.w	d0,d3
	add.w	d0,d0
	add.w	d0,d0
	lsr.w	#1,d3
	sub.w	d3,d0
	lsr.w	#4,d0
	move.b	d0,$22(a6)
	addq.b	#1,d2
	jsr	CB_Sine
	swap	d0
	clr.w	d0
	asr.l	#7,d0
	move.l	d0,d3
	asr.l	#1,d3
	add.l	d3,d0
	addi.l	#$1000000,d0
	sub.l	8(a6),d0
	asr.l	#2,d0
	move.l	d0,$18(a6)
	rts
CB_sub_8B457A:
	tst.b	(CB_Work+$15)
	beq.s	CB_loc_8B458A
	move.l	$1C(a6),d0
	add.l	d0,$C(a6)
	rts
CB_loc_8B458A:
	move.b	(CB_Work+$14),d2
	add.b	d2,d2
	add.b	d2,d2
	add.b	$28(a6),d2
	jsr	CB_Sine
	moveq	#8,d0
	swap	d1
	clr.w	d1
	asr.l	d0,d1
	move.l	d1,d3
	asr.l	#2,d3
	sub.l	d3,d1
	addi.l	#$1200000,d1
	move.l	d1,$C(a6)
	addq.w	#4,d2
	jsr	CB_Sine
	moveq	#8,d0
	swap	d1
	clr.w	d1
	asr.l	d0,d1
	move.l	d1,d3
	asr.l	#2,d3
	sub.l	d3,d1
	addi.l	#$1200000,d1
	sub.l	$C(a6),d1
	asr.l	#2,d1
	move.l	d1,$1C(a6)
	rts
CB_sub_8B45DC:
	move.b	(CB_Work+$14),d2
	add.b	$28(a6),d2
	bpl.s	CB_loc_8B45EC
	clr.w	$2A(a6)
	rts
CB_loc_8B45EC:
	moveq	#0,d7
	movea.w	CB_PlayerPointer,a0
	bsr.s	CB_sub_8B45FA
	moveq	#1,d7
	movea.w	CB_PartnerPointer,a0
CB_sub_8B45FA:
	bsr.w	CB_sub_8B4620
	beq.s	CB_loc_8B4618
	bset	d7,$2A(a6)
	bne.s	CB_loc_8B4608
	rts
CB_loc_8B4608:
	move.l	$18(a6),d0
	move.l	#$20000,d1
	jmp	CB_ShiftPlayer
CB_loc_8B4618:
	bclr	d7,$2A(a6)
	bra.w	CB_sub_8B4646
CB_sub_8B4620:
	move.w	$3A(a6),d0
	sub.w	d0,$C(a6)
	subq.w	#2,$C(a6)
	moveq	#1,d0
	jsr	CB_SolidPlayer
	move	sr,d1
	addq.w	#2,$C(a6)
	move.w	$3A(a6),d0
	add.w	d0,$C(a6)
	move	d1,ccr
	rts
CB_sub_8B4646:
	tst.w	(CB_Work+$12)
	bne.s	CB_locret_8B4668
	move.w	$3A(a6),d1
	add.w	$C(a6),d1
	move.w	8(a6),d0
	jsr	CB_sub_9D2038
	bcc.s	CB_locret_8B4668
	moveq	#1,d0
	jmp	CB_Hurt
CB_locret_8B4668:
	rts
CB_sub_8B466A:
	lea	CB_unk_9D2F2E,a1
	lea	CB_off_9D2F38,a0
	move.b	(CB_Work+$14),d0
	add.b	$28(a6),d0
	bpl.s	CB_loc_8B4686
	lea	CB_off_9D2F58,a0
CB_loc_8B4686:
	jsr	CB_sub_9D1F6C
	beq.s	CB_locret_8B4698
	move.l	a0,$10(a6)
	move.b	#2,$10(a6)
CB_locret_8B4698:
	rts
CB_loc_8B469A:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B46A8(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B46A8:
	dc.w	CB_loc_8B46AC-*
	dc.w	CB_loc_8B46D0-*
CB_loc_8B46AC:
	move.l	#$156,$10(a6)
	move.w	#$2300,$20(a6)
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	move.w	#$110,$C(a6)
	addq.b	#2,$25(a6)
CB_loc_8B46D0:
	tst.w	(CB_Work+$6)
	beq.w	CB_sub_8B48E6
	movea.w	$2A(a6),a0
	move.w	8(a0),8(a6)
	move.w	4(a0),4(a6)
	addi.w	#$400,4(a6)
	rts
CB_loc_8B46F0:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B46FE(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B46FE:
	dc.w	CB_loc_8B4716-*
	dc.w	CB_loc_8B4740-*
	dc.w	CB_loc_8B474C-*
	dc.w	CB_loc_8B475A-*
	dc.w	CB_loc_8B477A-*
	dc.w	CB_loc_8B4788-*
	dc.w	CB_loc_8B47A8-*
	dc.w	CB_loc_8B47F6-*
	dc.w	CB_sub_8B4802-*
	dc.w	CB_sub_8B4830-*
	dc.w	CB_sub_8B4886-*
	dc.w	CB_sub_8B489E-*
CB_loc_8B4716:
	move.w	a6,(CB_Work+$4)
	move.w	(CB_Work+$10),$20(a6)
	move.w	#$8080,4(a6)
	move.w	#$100,8(a6)
	move.w	#$118,$C(a6)
CB_loc_8B4732:
	move.l	#CB_unk_9D22CE,$10(a6)
	move.b	#2,$25(a6)
CB_loc_8B4740:
	move.w	#$1FF,d0
	and.w	v_framecount,d0
	beq.s	CB_loc_8B474C
	rts
CB_loc_8B474C:
	move.w	#$78,$28(a6)
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
CB_loc_8B475A:
	lea	CB_off_9D22B0,a0
	lea	CB_unk_9D22A6,a1
	jsr	CB_sub_9D1F6C
	beq.s	CB_loc_8B4772
	move.l	a0,$10(a6)
CB_loc_8B4772:
	subq.w	#1,$28(a6)
	beq.s	CB_loc_8B4732
	rts
CB_loc_8B477A:
	tst.w	(CB_Work+$6)
	beq.s	CB_loc_8B47A8
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
CB_loc_8B4788:
	lea	CB_off_9D228E,a0
	lea	CB_unk_9D2284,a1
	jsr	CB_sub_9D1F6C
	beq.s	CB_loc_8B47A0
	move.l	a0,$10(a6)
CB_loc_8B47A0:
	tst.w	(CB_Work+$12)
	beq.s	CB_loc_8B4732
	rts
CB_loc_8B47A8:
	move.b	#$C,$25(a6)
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8B4800
	move.w	6(a6),6(a0)
	move.w	#$C00,$24(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#$1F,$30(a0)
	move.w	#$3F,$32(a0)
	move.w	#$F0,$26(a0)
	move.b	4(a6),4(a0)
	clr.b	5(a6)
	move.w	#$2D,$26(a6)
	addq.b	#2,$25(a6)
CB_loc_8B47F6:
	subq.w	#1,$26(a6)
	bne.s	CB_locret_8B4800
	addq.b	#2,$25(a6)
CB_locret_8B4800:
	rts
CB_sub_8B4802:
	subq.w	#1,$26(a6)
	bpl.s	CB_loc_8B4822
	move.w	#$78,$26(a6)
	move.b	#$84,4(a6)
	move.w	#$5701,$20(a6)
	move.l	#CB_unk_9D2F78+$1000000,$10(a6)
CB_loc_8B4822:
	bne.s	CB_locret_8B482E
	move.b	#$80,5(a6)
	addq.b	#2,$25(a6)
CB_locret_8B482E:
	rts
CB_sub_8B4830:
	moveq	#0,d0
	move.w	8(a6),d0
	subi.w	#$88,d0
	bne.s	CB_loc_8B4846
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
	rts
CB_loc_8B4846:
	swap	d0
	asr.l	#3,d0
	bmi.s	CB_loc_8B485A
	cmpi.l	#$10000,d0
	bgt.s	CB_loc_8B4868
	moveq	#1,d0
	swap	d0
	bra.s	CB_loc_8B4868
CB_loc_8B485A:
	cmpi.l	#$FFFF0000,d0
	bge.s	CB_loc_8B4868
	move.l	#$FFFF0000,d0
CB_loc_8B4868:
	sub.l	d0,8(a6)
	subi.l	#$4800,$C(a6)
CB_loc_8B4874:
	move.b	v_framebyte,d2
	jsr	CB_Sine
	ext.l	d1
	add.l	d1,$C(a6)
	rts
CB_sub_8B4886:
	subq.w	#1,$26(a6)
	bpl.s	CB_loc_8B4892
	move.w	#$5A,$26(a6)
CB_loc_8B4892:
	bne.s	CB_loc_8B4874
	clr.b	$21(a6)
	addq.b	#2,$25(a6)
	rts
CB_sub_8B489E:
	lea	CB_unk_9D2F78,a0
	lea	CB_unk_9D2F7C,a1
	btst	#0,v_framebyte
	bne.s	CB_loc_8B48B4
	exg.l	a0,a1
CB_loc_8B48B4:
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	cmpi.w	#$17C,$14(a6)
	bgt.s	CB_loc_8B48D4
	addq.w	#4,8(a6)
	subi.l	#$4000,$C(a6)
	rts
CB_loc_8B48D4:
	movea.w	(CB_Work+$0),a4
	tst.b	$29(a4)
	bne.s	CB_sub_8B48E6
	move.b	#$80,$29(a4)
	cmp.w	d0,d0
CB_sub_8B48E6:
	jsr	CB_Delete
	rts
CB_sub_8B48EE:
	movea.w	(CB_Work+$2),a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B4900(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B4900:
	dc.w	CB_loc_8B49A2-*
	dc.w	CB_loc_8B49B8-*
	dc.w	CB_loc_8B493C-*
	dc.w	CB_loc_8B493C-*
	dc.w	CB_sub_8B4974-*
	dc.w	CB_sub_8B48E6-*
CB_loc_8B490C:
	lea	CB_unk_9D302E,a0
	move.w	#$58,d0
	moveq	#8,d1
	jsr CB_QueuePalette
	move.l	#$6000,d0
	cmpi.w	#$A0,$14(a6)
	ble.s	CB_loc_8B492C
	neg.l	d0
CB_loc_8B492C:
	move.l	d0,$18(a6)
	move.l	#$FFFD0000,$1C(a6)
	addq.b	#2,$25(a6)
CB_loc_8B493C:
	lea	CB_unk_9D3014,a0
	bsr.w	CB_sub_8B4A10
	jsr	CB_Move
	addi.l	#$1C00,$1C(a6)
	bmi.s	CB_locret_8B4972
	cmpi.w	#$14C,$C(a6)
	bcs.s	CB_locret_8B4972
	move.l	$1C(a6),d0
	move.l	d0,d1
	neg.l	d1
	asr.l	#3,d0
	add.l	d0,d1
	move.l	d1,$1C(a6)
	addq.b	#2,$25(a6)
CB_locret_8B4972:
	rts
CB_sub_8B4974:
	lea	CB_unk_9D3014,a0
	bsr.w	CB_sub_8B4A10
	jsr	CB_Move
	addi.l	#$1C00,$1C(a6)
	bmi.s	CB_locret_8B49A0
	moveq	#$31,d0
	jsr	CB_Sound
	move.b	#5,$12(a6)
	addq.b	#2,$25(a6)
CB_locret_8B49A0:
	rts
CB_loc_8B49A2:
	move.l	#$56,$10(a6)
	move.b	#6,$26(a6)
	clr.b	$27(a6)
	addq.b	#2,$25(a6)
CB_loc_8B49B8:
	tst.w	(CB_Work+$6)
	beq.w	CB_loc_8B490C
	move.w	4(a4),4(a6)
	subi.w	#$400,4(a6)
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	addq.w	#2,$C(a6)
	move.b	$26(a4),d0
	addq.w	#8,d0
	andi.w	#$F0,d0
	lsr.w	#3,d0
	lea	CB_off_9D2FC0,a0
	adda.w	d0,a0
	move.w	(a0),d1
	bne.s	CB_loc_8B49FA
	clr.b	5(a6)
	rts
CB_loc_8B49FA:
	move.b	#$80,5(a6)
	adda.w	d1,a0
	lea	CB_unk_9D2FA0,a1
	move.w	(a1,d0.w),d0
	add.w	d0,8(a6)
CB_sub_8B4A10:
	subq.b	#1,$26(a6)
	bne.s	CB_loc_8B4A30
	move.b	#6,$26(a6)
	addq.b	#2,$27(a6)
	moveq	#0,d0
	move.b	$27(a6),d0
	tst.w	(a0,d0.w)
	bpl.s	CB_loc_8B4A30
	clr.b	$27(a6)
CB_loc_8B4A30:
	moveq	#0,d0
	move.b	$27(a6),d0
	adda.w	d0,a0
	move.w	(a0),$20(a6)
	rts
CB_sub_8B4A3E:
	movea.w	CB_PlayerPointer,a0
	btst	#0,$25(a0)
	beq.s	CB_loc_8B4A52
	moveq	#0,d1
	jsr	CB_ShiftPlayer
CB_loc_8B4A52:
	movea.w	CB_PartnerPointer,a0
	btst	#0,$25(a0)
	beq.s	CB_locret_8B4A66
	moveq	#0,d1
	jmp	CB_ShiftPlayer
CB_locret_8B4A66:
	rts
CB_off_8B4B98:
	dc.w	CB_loc_8B4BAE-*
	dc.w	CB_loc_8B4EE2-*
	dc.w	CB_loc_8B4CAE-*
	dc.w	CB_loc_8B55C2-*
	dc.w	CB_sub_8B5474-*
	dc.w	CB_sub_8B56F0-*
	dc.w	CB_sub_8B580E-*
	dc.w	CB_sub_8B5B86-*
	dc.w	CB_sub_8B5C80-*
	dc.w	CB_sub_8B5EA6-*
	dc.w	CB_sub_8B83FE-*
CB_loc_8B4BAE:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B4BBC(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B4BBC:
	dc.w	CB_loc_8B4BC2-*
	dc.w	CB_sub_8B4C3A-*
	dc.w	CB_sub_8B4C4A-*
CB_loc_8B4BC2:
	bsr.w	CB_sub_8B4C64
	jsr CB_ClearEntranceObjects
	bsr.w	CB_loc_8B4C74
	moveq	#6,d0
	jsr	CB_FreeCount
	cmpi.w	#5,d0
	blt.s	CB_locret_8B4C38
	moveq	#2,d7
	move.w	#$200,d6
CB_loc_8B4BE0:
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	CB_Allocate
	move.w	6(a6),6(a0)
	move.w	d6,$24(a0)
	addi.w	#$200,d6
	dbf	d7,CB_loc_8B4BE0
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	CB_Allocate
	move.w	6(a6),6(a0)
	move.w	#$A00,$24(a0)
	move.w	#$8000,4(a6)
	move.l	#$49,$10(a6)
	move.w	#0,$20(a6)
	move.w	#8,(CB_Work+$14)
	clr.w	(CB_Work+$16)
	addq.b	#2,$25(a6)
CB_locret_8B4C38:
	rts
CB_sub_8B4C3A:
	tst.w	(a6)
	bne.s	CB_locret_8B4C48
	addq.b	#2,$25(a6)
	move.w	#$78,$26(a6)
CB_locret_8B4C48:
	rts
CB_sub_8B4C4A:
	subq.w	#1,$26(a6)
	bne.s	CB_locret_8B4C62
	move.w #1000,d0
	jsr AddPoints
	jsr	CB_Finish
	bra.w	CB_loc_8B56E8
CB_locret_8B4C62:
	rts
CB_sub_8B4C64:
	lea	CB_unk_8B4C6E(pc),a0
	jmp	CB_LoadResources
CB_unk_8B4C6E:
	dc.b	$36
	dc.b	$3C
	dc.b	$49
	dc.b	$60
	dc.b	$FF
	dc.b	0
CB_loc_8B4C74:
	bsr.w	CB_sub_8B4C7C
	bra.w	CB_loc_8B4C8E
CB_sub_8B4C7C:
	lea	CB_unk_892CF6,a0
	move.w	#$3C,d0
	moveq	#$1F,d1
	jmp	CB_LoadPalette
CB_loc_8B4C8E:
	lea	CB_unk_9D3086,a0
	move.w	#$60,d0
	moveq	#$20,d1
	jmp CB_QueuePalette
CB_loc_8B4C9E:
	lea	CB_unk_9D30C6,a0
	move.w	#$60,d0
	moveq	#$20,d1
	jmp CB_QueuePalette
CB_loc_8B4CAE:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B4CBC(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B4CBC:
	dc.w	CB_loc_8B4CD0-*
	dc.w	CB_loc_8B4D28-*
	dc.w	CB_loc_8B4D6C-*
	dc.w	CB_loc_8B4D86-*
	dc.w	CB_loc_8B4D54-*
	dc.w	CB_loc_8B4DAC-*
	dc.w	CB_loc_8B4DBA-*
	dc.w	CB_loc_8B4DDA-*
	dc.w	CB_loc_8B4DEC-*
	dc.w	CB_loc_8B4DF0-*
CB_loc_8B4CD0:
	move.w	a6,(CB_Work+$4)
	move.w	#$E00,8(a6)
	move.w	#$260,$C(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	lea	(CB_Work+$8),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$7080,4(a6)
	move.w	#$4901,$20(a6)
	lea	CB_unk_8B4D1C(pc),a1
	moveq	#$B,d0
CB_loc_8B4D08:
	move.b	(a1)+,(a0)+
	dbf	d0,CB_loc_8B4D08
	clr.w	$28(a6)
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
	rts
CB_unk_8B4D1C:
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
CB_loc_8B4D28:
	btst	#3,CB_SceneFlags
	bne.s	CB_locret_8B4D52
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8B4D52
	move.w	6(a6),6(a0)
	move.w	#$800,$24(a0)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	clr.w	$26(a6)
CB_locret_8B4D52:
	rts
CB_loc_8B4D54:
	movea.w	(CB_Work+$2),a0
	moveq	#0,d0
	move.b	$27(a0),d0
	add.w	d0,d0
	move.w	CB_word_8B4D80(pc,d0.w),d0
	bsr.w	CB_sub_8B4EB4
	bsr.w	CB_sub_8B4ECC
CB_loc_8B4D6C:
	bclr	#7,$28(a6)
	beq.s	CB_locret_8B4D7E
	move.b	$28(a6),$25(a6)
	clr.w	$28(a6)
CB_locret_8B4D7E:
	rts
CB_word_8B4D80:
	dc.w	$18
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	$10
CB_loc_8B4D86:
	lea	(CB_Work+$8),a0
	moveq	#1,d0
	and.w	v_framecount,d0
	bne.s	CB_loc_8B4D9E
	cmpi.b	#3,8(a0)
	beq.s	CB_loc_8B4D9E
	subq.b	#1,8(a0)
CB_loc_8B4D9E:
	bsr.w	CB_sub_8B4E0C
	bne.s	CB_loc_8B4DA8
	addq.b	#2,$25(a6)
CB_loc_8B4DA8:
	bra.w	CB_sub_8B4ECC
CB_loc_8B4DAC:
	bsr.w	CB_sub_8B4E0C
	bne.s	CB_loc_8B4DB6
	subq.b	#2,$25(a6)
CB_loc_8B4DB6:
	bra.w	CB_sub_8B4ECC
CB_loc_8B4DBA:
	bsr.w	CB_sub_8B4E5E
	bne.s	CB_loc_8B4DD6
	movea.w	(CB_Work+$2),a4
	tst.b	$29(a4)
	bne.s	CB_loc_8B4DD2
	move.b	#$80,$29(a4)
	cmp.w	d0,d0
CB_loc_8B4DD2:
	addq.b	#2,$25(a6)
CB_loc_8B4DD6:
	bra.w	CB_sub_8B4ECC
CB_loc_8B4DDA:
	bclr	#7,$28(a6)
	beq.s	CB_loc_8B4DEC
	move.b	$28(a6),$25(a6)
	clr.w	$28(a6)
CB_loc_8B4DEC:
	bra.w	CB_sub_8B4ECC
CB_loc_8B4DF0:
	move.l	$1C(a6),d0
	add.l	d0,$C(a6)
	addi.l	#$2000,$1C(a6)
	cmpi.w	#$28C,$C(a6)
	bcc.w	CB_loc_8B56E8
	rts
CB_sub_8B4E0C:
	lea	(CB_Work+$8),a0
	subq.b	#1,$26(a6)
	bpl.s	CB_loc_8B4E18
	cmp.w	d0,d0
CB_loc_8B4E18:
	bne.s	CB_locret_8B4E48
	move.b	#5,$26(a6)
	moveq	#0,d0
	moveq	#4,d2
	move.b	$27(a6),d0
	moveq	#0,d1
	movea.w	(CB_Work+$2),a1
	move.b	$27(a1),d1
	move.b	CB_byte_8B4E5A(pc,d1.w),d1
	cmp.b	d1,d0
	lea	CB_unk_9D3106,a1
	bne.s	CB_loc_8B4E4A
	move.l	(a1,d0.w),d1
	move.l	d1,(a0)
	cmp.w	d0,d0
CB_locret_8B4E48:
	rts
CB_loc_8B4E4A:
	blt.s	CB_loc_8B4E4E
	neg.b	d2
CB_loc_8B4E4E:
	add.b	d2,$27(a6)
	move.l	(a1,d0.w),d1
	move.l	d1,(a0)
	rts
CB_byte_8B4E5A:
	dc.b	$18
	dc.b	$20
	dc.b	$10
	dc.b	0
CB_sub_8B4E5E:
	lea	(CB_Work+$8),a0
	subq.b	#1,$26(a6)
	bpl.s	CB_loc_8B4E6C
	clr.b	$26(a6)
CB_loc_8B4E6C:
	beq.s	CB_loc_8B4E70
	rts
CB_loc_8B4E70:
	move.b	#5,$26(a6)
	moveq	#0,d0
	move.b	$27(a6),d0
	move.w	$14(a6),d1
	cmpi.w	#$A0,d1
	lea	CB_unk_9D3106,a1
	bgt.s	CB_loc_8B4EA4
	cmpi.w	#8,d0
	beq.s	CB_loc_8B4E9C
	subq.b	#4,$27(a6)
	move.l	(a1,d0.w),(a0)
	rts
CB_loc_8B4E9C:
	move.l	(a1,d0.w),(a0)
	cmp.w	d0,d0
	rts
CB_loc_8B4EA4:
	cmpi.w	#$28,d0
	beq.s	CB_loc_8B4E9C
	addq.b	#4,$27(a6)
	move.l	(a1,d0.w),(a0)
	rts
CB_sub_8B4EB4:
	ext.w	d0
	move.b	d0,$27(a6)
	lea	CB_unk_9D3106,a0
	move.l	(a0,d0.w),d1
	lea	(CB_Work+$8),a0
	move.l	d1,(a0)
	rts
CB_sub_8B4ECC:
	movea.w	(CB_Work+$2),a0
	move.w	8(a0),8(a6)
	moveq	#$28,d0
	add.w	$C(a0),d0
	move.w	d0,$C(a6)
	rts
CB_loc_8B4EE2:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B4EF0(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B4EF0:
	dc.w	CB_loc_8B4F22-*
	dc.w	CB_sub_8B4F6E-*
	dc.w	CB_sub_8B4FA4-*
	dc.w	CB_sub_8B4FC0-*
	dc.w	CB_sub_8B4FA4-*
	dc.w	CB_sub_8B501A-*
	dc.w	CB_sub_8B5074-*
	dc.w	CB_loc_8B50AE-*
	dc.w	CB_loc_8B50EE-*
	dc.w	CB_loc_8B5146-*
	dc.w	CB_loc_8B5190-*
	dc.w	CB_loc_8B523A-*
	dc.w	CB_loc_8B5292-*
	dc.w	CB_loc_8B5146-*
	dc.w	CB_loc_8B5190-*
	dc.w	CB_loc_8B523A-*
	dc.w	CB_loc_8B4F18-*
	dc.w	CB_loc_8B52FA-*
	dc.w	CB_loc_8B5350-*
	dc.w	CB_loc_8B5364-*
CB_loc_8B4F18:
	move.b	#$10,$25(a6)
	bra.w	CB_loc_8B50EE
CB_loc_8B4F22:
	move.w	a6,(CB_Work+$2)
	move.w	#$4900,$20(a6)
	lea	CB_unk_8B52EA(pc),a0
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
CB_sub_8B4F6E:
	bclr	#7,$29(a6)
	beq.s	CB_locret_8B4FA2
	tst.b	$29(a6)
	bne.s	CB_loc_8B4F88
	move.b	#$80,5(a6)
	clr.w	$28(a6)
	rts
CB_loc_8B4F88:
	clr.l	$18(a6)
	clr.l	$1C(a6)
	move.w	#$78,$2E(a6)
	clr.w	$26(a6)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
CB_locret_8B4FA2:
	rts
CB_sub_8B4FA4:
	subq.w	#1,$2E(a6)
	bpl.s	CB_loc_8B4FB0
	move.w	#$3B,$2E(a6)
CB_loc_8B4FB0:
	bne.w	CB_loc_8B4FBA
	addq.b	#2,$25(a6)
	rts
CB_loc_8B4FBA:
	moveq	#4,d0
	bra.w	CB_sub_8B545E
CB_sub_8B4FC0:
	tst.w	$18(a6)
	bne.s	CB_loc_8B4FE8
	move.l	#$FFFF0000,$18(a6)
	lea	CB_unk_8B52F2(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	#1,$27(a6)
	subi.w	#$C00,4(a6)
CB_loc_8B4FE8:
	moveq	#4,d0
	bsr.w	CB_sub_8B545E
	move.l	$18(a6),d0
	add.l	d0,8(a6)
	movea.w	(CB_Work+$4),a0
	move.w	8(a6),d0
	move.w	8(a0),d1
	cmp.w	d0,d1
	bne.s	CB_locret_8B5018
	clr.l	$18(a6)
	clr.l	$1C(a6)
	move.w	#$5A,$2E(a6)
	addq.b	#2,$25(a6)
CB_locret_8B5018:
	rts
CB_sub_8B501A:
	tst.l	$1C(a6)
	bne.s	CB_loc_8B5046
	move.l	#$8000,$1C(a6)
	lea	CB_unk_8B52EA(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	#0,$27(a6)
	movea.w	(CB_Work+$6),a0
	move.b	#4,$25(a0)
CB_loc_8B5046:
	move.l	$1C(a6),d0
	add.l	d0,$C(a6)
	move.w	$C(a6),d0
	movea.w	(CB_Work+$4),a0
	moveq	#$FFFFFFD3,d1
	add.w	$C(a0),d1
	cmp.w	d0,d1
	bgt.s	CB_locret_8B5072
	move.b	#$C,$26(a6)
	move.l	#$10000,$1C(a6)
	addq.b	#2,$25(a6)
CB_locret_8B5072:
	rts
CB_sub_8B5074:
	subq.b	#1,$26(a6)
	bmi.s	CB_loc_8B507C
	rts
CB_loc_8B507C:
	move.l	$1C(a6),d0
	add.l	d0,$C(a6)
	move.w	$C(a6),d0
	movea.w	(CB_Work+$4),a5
	moveq	#$FFFFFFD8,d1
	add.w	$C(a5),d1
	cmp.w	d0,d1
	bgt.s	CB_locret_8B50AC
	tst.b	$28(a5)
	bne.s	CB_loc_8B50A4
	move.b	#$86,$28(a5)
	cmp.w	d0,d0
CB_loc_8B50A4:
	clr.b	$26(a6)
	addq.b	#2,$25(a6)
CB_locret_8B50AC:
	rts
CB_loc_8B50AE:
	moveq	#4,d0
	bsr.w	CB_sub_8B545E
	subi.l	#$C000,$C(a6)
	cmpi.w	#$1E8,$C(a6)
	ble.s	CB_loc_8B50C6
	rts
CB_loc_8B50C6:
	clr.b	$26(a6)
	move.l	#$20000,$18(a6)
	lea	CB_unk_8B52F6(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	#2,$27(a6)
	addq.b	#2,$25(a6)
	bra.w	CB_loc_8B53E0
CB_loc_8B50EE:
	moveq	#$1F,d0
	and.b	$26(a6),d0
	bne.s	CB_loc_8B510C
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B510C
	move.w	6(a6),6(a0)
	move.w	#$E00,$24(a0)
CB_loc_8B510C:
	addq.b	#1,$26(a6)
	moveq	#4,d0
	bsr.w	CB_sub_8B545E
	move.l	$18(a6),d0
	add.l	d0,8(a6)
	cmpi.w	#$EF0,8(a6)
	bcs.s	CB_loc_8B5142
	addq.b	#2,$25(a6)
	clr.w	$2E(a6)
	lea	CB_unk_8B52EA(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	#0,$27(a6)
CB_loc_8B5142:
	bra.w	CB_loc_8B53E0
CB_loc_8B5146:
	moveq	#4,d0
	bsr.w	CB_sub_8B545E
	subi.l	#$C000,$C(a6)
	cmpi.w	#$1D8,$C(a6)
	bgt.s	CB_loc_8B518C
	addq.b	#2,$25(a6)
	clr.l	$1C(a6)
	clr.w	$2E(a6)
	lea	CB_unk_8B52F2(pc),a0
	lea	CB_unk_8B52F6(pc),a1
	moveq	#1,d0
	cmpi.w	#$A0,$14(a6)
	bgt.s	CB_loc_8B517E
	exg.l	a0,a1
	moveq	#2,d0
CB_loc_8B517E:
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	d0,$27(a6)
CB_loc_8B518C:
	bra.w	CB_loc_8B53E0
CB_loc_8B5190:
	subq.w	#1,$2E(a6)
	bpl.s	CB_loc_8B51CC
	clr.w	$28(a6)
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B51B4
	move.w	6(a6),6(a0)
	move.w	#$C00,$24(a0)
CB_loc_8B51B4:
	movea.w	(CB_Work+$4),a5
	tst.b	$28(a5)
	bne.s	CB_loc_8B51C6
	move.b	#$8C,$28(a5)
	cmp.w	d0,d0
CB_loc_8B51C6:
	move.w	#$B4,$2E(a6)
CB_loc_8B51CC:
	bne.s	CB_loc_8B51F0
	clr.w	$2E(a6)
	movea.w	(CB_Work+$4),a5
	tst.b	$28(a5)
	bne.s	CB_loc_8B51E4
	move.b	#$8A,$28(a5)
	cmp.w	d0,d0
CB_loc_8B51E4:
	addq.b	#2,$25(a6)
	clr.w	$28(a6)
	bra.w	CB_loc_8B53E0
CB_loc_8B51F0:
	bclr	#7,$29(a6)
	beq.s	CB_loc_8B5236
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B5236
	move.w	6(a6),6(a0)
	move.w	#$804,$24(a0)
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B5236
	move.w	6(a6),6(a0)
	moveq	#2,d0
	and.w	v_framecount,d0
	move.w	#$1000,$24(a0)
	add.b	d0,$24(a0)
CB_loc_8B5236:
	bra.w	CB_loc_8B53E0
CB_loc_8B523A:
	tst.b	$2E(a6)
	bne.s	CB_loc_8B525A
	cmpi.w	#$1E8,$C(a6)
	bgt.s	CB_loc_8B525A
	addi.l	#$C000,$C(a6)
	moveq	#4,d0
	bsr.w	CB_sub_8B545E
	bra.w	CB_loc_8B53E0
CB_loc_8B525A:
	clr.w	$2E(a6)
	tst.w	$18(a6)
	bmi.w	CB_loc_8B50C6
	bra.w	CB_loc_8B526A
CB_loc_8B526A:
	clr.b	$26(a6)
	move.l	#$FFFE0000,$18(a6)
	lea	CB_unk_8B52F2(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	#1,$27(a6)
	addq.b	#2,$25(a6)
	bra.w	CB_loc_8B53E0
CB_loc_8B5292:
	moveq	#$1F,d0
	and.b	$26(a6),d0
	bne.s	CB_loc_8B52B0
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B52B0
	move.w	6(a6),6(a0)
	move.w	#$E00,$24(a0)
CB_loc_8B52B0:
	addq.b	#1,$26(a6)
	moveq	#4,d0
	bsr.w	CB_sub_8B545E
	move.l	$18(a6),d0
	add.l	d0,8(a6)
	cmpi.w	#$E10,8(a6)
	bcc.s	CB_loc_8B52E6
	addq.b	#2,$25(a6)
	clr.w	$2E(a6)
	lea	CB_unk_8B52EA(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	#0,$27(a6)
CB_loc_8B52E6:
	bra.w	CB_loc_8B53E0
CB_unk_8B52EA:
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$81
CB_unk_8B52F2:
	dc.b	0
	dc.b	0
	dc.b	1
	dc.b	$80
CB_unk_8B52F6:
	dc.b	0
	dc.b	0
	dc.b	1
	dc.b	$81
CB_loc_8B52FA:
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B533A
	move.w	6(a6),6(a0)
	move.w	#$1400,$24(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#$1F,$30(a0)
	move.w	#$3F,$32(a0)
	move.w	#$5A,$26(a0)
	move.b	#$78,$26(a6)
	move.b	4(a6),4(a0)
CB_loc_8B533A:
	movea.w	(CB_Work+$4),a5
	tst.b	$28(a5)
	bne.s	CB_loc_8B534C
	move.b	#$92,$28(a5)
	cmp.w	d0,d0
CB_loc_8B534C:
	addq.b	#2,$25(a6)
CB_loc_8B5350:
	addi.l	#$2000,$C(a6)
	subq.b	#1,$26(a6)
	bne.s	CB_locret_8B5362
	addq.b	#2,$25(a6)
CB_locret_8B5362:
	rts
CB_loc_8B5364:
	subq.b	#1,$26(a6)
	bpl.s	CB_loc_8B538A
	move.b	#5,$26(a6)
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	move.b	#2,$10(a6)
CB_loc_8B538A:
	bne.s	CB_loc_8B53B2
	move.b	#5,$26(a6)
	moveq	#0,d0
	move.b	$27(a6),d0
	move.b	CB_byte_8B53D6(pc,d0.w),d0
	bmi.s	CB_loc_8B53B2
	add.w	d0,d0
	lea	CB_off_8B53DA(pc,d0.w),a0
	adda.w	(a0),a0
	move.b	$10(a6),d0
	move.l	a0,$10(a6)
	move.b	d0,$10(a6)
CB_loc_8B53B2:
	cmpi.w	#$180,$14(a6)
	bgt.s	CB_loc_8B53C8
	addq.w	#3,8(a6)
	subq.w	#1,$3C(a6)
	subq.w	#1,$3E(a6)
	rts
CB_loc_8B53C8:
	movea.w	(CB_Work+$6),a0
	move.b	#$C,$25(a0)
	bra.w	CB_loc_8B56E8
CB_byte_8B53D6:
	dc.b	0 
	dc.b	2
	dc.b	$FF
	dc.b	0
CB_off_8B53DA:
	dc.w	CB_unk_8B52EA-*
	dc.w	CB_unk_8B52F2-*
	dc.w	CB_unk_8B52F6-*
CB_loc_8B53E0:
	movea.w	CB_PlayerPointer,a0
	jsr CB_OverlapBounce
	bcs.s	CB_loc_8B53FC
	movea.w	CB_PartnerPointer,a0
	jsr CB_OverlapBounce
	bcs.s	CB_loc_8B53FC
	tst.w	(CB_Work+$16)
	bgt.s	CB_loc_8B543C
	rts
CB_loc_8B53FC:
	btst	#4,$25(a0)
	bne.s	CB_loc_8B540C
	moveq	#1,d0
	jmp	CB_Hurt
CB_loc_8B540C:
	tst.w	(CB_Work+$16)
	bgt.s	CB_loc_8B543C
	movea.w	(CB_Work+$6),a0
	move.b	#8,$25(a0)
	moveq	#$40,d0
	jsr	CB_Sound
	move.w	#$3C,(CB_Work+$16)
	subq.w	#1,(CB_Work+$14)
	bgt.s	CB_loc_8B543C
	move.b	#$22,$25(a6)
	clr.b	$26(a6)
	rts
CB_loc_8B543C:
	move.w	(CB_Work+$16),d0
	subq.w	#1,(CB_Work+$16)
	move.w	(CB_Work+$16),d1
	eor.w	d1,d0
	btst	#1,d0
	bne.s	CB_loc_8B5452
	rts
CB_loc_8B5452:
	btst	#1,d1
	beq.w	CB_loc_8B4C8E
	bra.w	CB_loc_8B4C9E
CB_sub_8B545E:
	move.b	$26(a6),d2
	add.b	d0,$26(a6)
	jsr	CB_Sine
	ext.l	d1
	add.l	d1,$C(a6)
	rts
CB_sub_8B5474:
	tst.w	(CB_Work+$14)
	beq.w	CB_loc_8B56E8
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B548A(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B548A:
	dc.w	CB_loc_8B5492-*
	dc.w	CB_loc_8B5512-*
	dc.w	CB_loc_8B5536-*
	dc.w	CB_loc_8B55B2-*
CB_loc_8B5492:
	move.w	#$7480,4(a6)
	move.l	#$305,$10(a6)
	move.w	#$203,$20(a6)
	movea.w	(CB_Work+$2),a0
	move.w	8(a0),d0
	move.w	$C(a0),d1
	sub.w	v_screenposx,d0
	sub.w	v_screenposy,d1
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
	movea.w	(CB_Work+$4),a0
	move.w	$14(a0),d0
	move.w	$16(a0),d1
	addi.w	#$1C,d0
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	move.w	#$78,$26(a6)
	movea.w	(CB_Work+$2),a4
	tst.b	$29(a4)
	bne.s	CB_loc_8B550E
	move.b	#$80,$29(a4)
	cmp.w	d0,d0
CB_loc_8B550E:
	addq.b	#2,$25(a6)
CB_loc_8B5512:
	bchg	#7,5(a6)
	subq.w	#1,$26(a6)
	bne.s	CB_locret_8B5534
	movea.w	(CB_Work+$2),a4
	tst.b	$29(a4)
	bne.s	CB_loc_8B5530
	move.b	#$81,$29(a4)
	cmp.w	d0,d0
CB_loc_8B5530:
	bra.w	CB_loc_8B56E8
CB_locret_8B5534:
	rts
CB_loc_8B5536:
	move.w	#$7480,4(a6)
	move.l	#$305,$10(a6)
	move.w	#$204,$20(a6)
	lea	$2C(a6),a1
	movea.w	(CB_Work+$4),a0
	moveq	#$22,d0
	moveq	#8,d1
	cmpi.w	#$73,$14(a0)
	blt.s	CB_loc_8B5560
	neg.w	d0
CB_loc_8B5560:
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
	bgt.s	CB_loc_8B5598
	move.w	d0,(a1)+
	move.w	d1,(a1)+
	move.w	d2,(a1)+
	move.w	d1,(a1)+
	move.w	d2,(a1)+
	move.w	d3,(a1)+
	move.w	d0,(a1)+
	move.w	d3,(a1)+
	bra.s	CB_loc_8B55A8
CB_loc_8B5598:
	move.w	d2,(a1)+
	move.w	d1,(a1)+
	move.w	d0,(a1)+
	move.w	d1,(a1)+
	move.w	d0,(a1)+
	move.w	d3,(a1)+
	move.w	d2,(a1)+
	move.w	d3,(a1)+
CB_loc_8B55A8:
	move.w	#$78,$26(a6)
	addq.b	#2,$25(a6)
CB_loc_8B55B2:
	bchg	#7,5(a6)
	subq.w	#1,$26(a6)
	beq.w	CB_loc_8B56E8
	rts
CB_loc_8B55C2:
	movea.w	(CB_Work+$2),a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B55D4(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B55D4:
	dc.w	CB_loc_8B565A-*
	dc.w	CB_loc_8B5670-*
	dc.w	CB_loc_8B55E0-*
	dc.w	CB_loc_8B560C-*
	dc.w	CB_loc_8B5646-*
	dc.w	CB_loc_8B56E8-*
CB_loc_8B55E0:
	clr.b	$2E(a6)
	clr.l	$1C(a6)
	move.b	#$23,$20(a6)
	move.l	#$4000,$18(a6)
	cmpi.w	#$A0,$14(a6)
	bcs.s	CB_loc_8B5602
	neg.l	$18(a6)
CB_loc_8B5602:
	bset	#7,5(a6)
	addq.b	#2,$25(a6)
CB_loc_8B560C:
	addi.l	#$1C00,$1C(a6)
	jsr	CB_Move
	tst.w	$1C(a6)
	bmi.s	CB_locret_8B5644
	moveq	#$D,d1
	add.w	$C(a6),d1
	cmpi.w	#$27C,d1
	bcs.s	CB_loc_8B563A
	move.l	$1C(a6),d0
	asr.l	#4,d0
	neg.l	$1C(a6)
	add.l	d0,$1C(a6)
CB_loc_8B563A:
	addq.b	#3,$2E(a6)
	bcc.s	CB_locret_8B5644
	addq.b	#2,$25(a6)
CB_locret_8B5644:
	rts
CB_loc_8B5646:
	move.b	#5,$12(a6)
	addq.b	#2,$25(a6)
	moveq	#$31,d0
	jsr	CB_Sound
	rts
CB_loc_8B565A:
	move.l	#$49,$10(a6)
	clr.w	$26(a6)
	move.b	$27(a4),$2E(a6)
	addq.b	#2,$25(a6)
CB_loc_8B5670:
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	move.w	4(a4),4(a6)
	subi.w	#$400,4(a6)
	tst.w	(CB_Work+$14)
	bne.s	CB_loc_8B5692
	addq.b	#2,$25(a6)
CB_loc_8B5692:
	moveq	#0,d0
	move.b	$27(a4),d0
	cmp.b	$2E(a6),d0
	beq.s	CB_loc_8B56C0
	move.b	d0,$2E(a6)
	moveq	#$FFFFFFFE,d1
	add.b	$27(a6),d1
	ext.w	d1
	move.w	d0,d2
	add.w	d2,d2
	lea	CB_off_9D3152,a0
	adda.w	d2,a0
	adda.w	(a0),a0
	adda.w	(a0,d1.w),a0
	move.w	(a0),$20(a6)
CB_loc_8B56C0:
	add.w	d0,d0
	lea	CB_off_9D3152,a0
	adda.w	d0,a0
	adda.w	(a0),a0
	lea	CB_unk_9D313A,a1
	move.w	4(a6),-(sp)
	jsr	CB_sub_9D1F6C
	beq.s	CB_loc_8B56E2
	move.w	(a0),$20(a6)
CB_loc_8B56E2:
	move.w	(sp)+,4(a6)
	rts
CB_loc_8B56E8:
	jsr	CB_Delete
	rts
CB_sub_8B56F0:
	movea.w	(CB_Work+$2),a4
	move.b	4(a4),4(a6)
	subi.w	#$400,4(a6)
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B571A(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B571A:
	dc.w	CB_loc_8B5728-*
	dc.w	CB_loc_8B573A-*
	dc.w	CB_loc_8B5746-*
	dc.w	CB_loc_8B5756-*
	dc.w	CB_loc_8B576A-*
	dc.w	CB_loc_8B5778-*
	dc.w	CB_loc_8B56E8-*
CB_loc_8B5728:
	move.w	a6,(CB_Work+$6)
	move.l	#$49,$10(a6)
	move.b	#2,$25(a6)
CB_loc_8B573A:
	move.b	$27(a4),$2E(a6)
	clr.b	5(a6)
	rts
CB_loc_8B5746:
	move.w	#$B00,$20(a6)
	move.b	#$C,$26(a6)
	addq.b	#2,$25(a6)
CB_loc_8B5756:
	subq.b	#1,$26(a6)
	beq.s	CB_loc_8B5728
	move.b	$27(a4),$2E(a6)
	move.b	5(a4),5(a6)
	rts
CB_loc_8B576A:
	clr.w	$26(a6)
	move.b	#$3C,$2F(a6)
	addq.b	#2,$25(a6)
CB_loc_8B5778:
	subq.b	#1,$2F(a6)
	beq.s	CB_loc_8B5728
	moveq	#0,d0
	move.b	$27(a4),d0
	cmp.b	$2E(a6),d0
	beq.s	CB_loc_8B57DA
	move.b	d0,$2E(a6)
	moveq	#$FFFFFFFE,d1
	add.b	$27(a6),d1
	bmi.s	CB_loc_8B57DA
	ext.w	d1
	move.w	d0,d2
	add.w	d2,d2
	lea	CB_off_9D31E8,a0
	adda.w	d2,a0
	adda.w	(a0),a0
	adda.w	d1,a0
	tst.b	(a0)+
	bpl.s	CB_loc_8B57BA
	move.b	#0,5(a6)
	move.b	#0,$30(a6)
	bra.s	CB_loc_8B57DA
CB_loc_8B57BA:
	move.b	(a0),d1
	ext.w	d1
	add.w	d1,d1
	lea	CB_off_9D320C,a0
	adda.w	(a0,d1.w),a0
	move.w	(a0),$20(a6)
	move.b	#$80,5(a6)
	move.b	#$80,$30(a6)
CB_loc_8B57DA:
	add.w	d0,d0
	lea	CB_off_9D31E8,a1
	adda.w	d0,a1
	adda.w	(a1),a1
	lea	CB_off_9D320C,a0
	jsr	CB_sub_9D1F6C
	beq.s	CB_loc_8B57FE
	move.w	(a0),$20(a6)
	move.b	5(a6),$30(a6)
CB_loc_8B57FE:
	move.b	5(a4),d0
	move.b	$30(a6),d1
	and.b	d0,d1
	move.b	d1,5(a6)
	rts
CB_sub_8B580E:
	tst.w	(CB_Work+$14)
	bne.s	CB_loc_8B5820
	addq.w	#4,6(a6)
	move.w	#0,$24(a6)
	rts
CB_loc_8B5820:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B582E(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B582E:
	dc.w	CB_loc_8B584E-*
	dc.w	CB_loc_8B58A2-*
	dc.w	CB_loc_8B58E2-*
	dc.w	CB_loc_8B58CC-*
	dc.w	CB_loc_8B592E-*
	dc.w	CB_loc_8B59A6-*
	dc.w	CB_loc_8B59D2-*
	dc.w	CB_loc_8B59F4-*
	dc.w	CB_loc_8B5A38-*
	dc.w	CB_loc_8B56E8-*
CB_unk_8B5842:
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
CB_loc_8B584E:
	lea	(CB_Work+$18),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	lea	CB_unk_8B5842(pc),a1
	move.l	(a1)+,(a0)+
	move.l	(a1)+,(a0)+
	moveq	#7,d0
CB_loc_8B5866:
	move.l	(a1),(a0)+
	dbf	d0,CB_loc_8B5866
	move.b	#$80,-(a0)
	move.w	#$4900,$20(a6)
	movea.w	(CB_Work+$2),a0
	move.w	4(a0),4(a6)
	subi.w	#$800,4(a6)
	moveq	#$1C,d0
	cmpi.b	#1,$27(a0)
	beq.s	CB_loc_8B5892
	neg.w	d0
CB_loc_8B5892:
	move.w	d0,$30(a6)
	clr.l	$28(a6)
	clr.l	$2C(a6)
	addq.b	#2,$25(a6)
CB_loc_8B58A2:
	move.w	$2C(a6),d0
	cmpi.w	#$40,d0
	bne.s	CB_loc_8B58B6
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
	rts
CB_loc_8B58B6:
	addq.w	#2,$2C(a6)
	bsr.w	CB_sub_8B5A8E
	bsr.w	CB_sub_8B5ABE
	move.b	(CB_Work+$1C),(CB_Work+$18)
	bra.w	CB_sub_8B5A70
CB_loc_8B58CC:
	subq.w	#1,$26(a6)
	bpl.s	CB_loc_8B58D8
	move.w	#$14,$26(a6)
CB_loc_8B58D8:
	bne.s	CB_loc_8B58DE
	addq.b	#2,$25(a6)
CB_loc_8B58DE:
	bra.w	CB_sub_8B5A70
CB_loc_8B58E2:
	addq.b	#8,$26(a6)
	move.b	$26(a6),d2
	cmpi.b	#$81,d2
	bcs.s	CB_loc_8B58F6
	addq.b	#2,$25(a6)
	rts
CB_loc_8B58F6:
	jsr	CB_Sine
	moveq	#9,d3
	asr.w	d3,d1
	tst.w	$30(a6)
	bmi.s	CB_loc_8B5908
	neg.w	d1
CB_loc_8B5908:
	move.w	d1,$28(a6)
	asr.w	#8,d0
	move.w	d0,$2C(a6)
	bsr.w	CB_sub_8B5A8E
	bsr.w	CB_sub_8B5ABE
	move.b	(CB_Work+$1C),(CB_Work+$18)
	bsr.w	CB_sub_8B5AEC
	move.b	(CB_Work+$1D),(CB_Work+$19)
	bra.w	CB_sub_8B5A70
CB_loc_8B592E:
	movea.w	(CB_Work+$2),a0
	move.w	8(a0),d0
	move.w	$C(a0),d1
	add.w	$30(a6),d0
	subq.w	#6,d1
	add.w	d0,$28(a6)
	add.w	d1,$2C(a6)
	movea.w	CB_PlayerPointer,a0
	btst	#1,CB_LinkFlags
	beq.s	CB_loc_8B5960
	cmpi.b	#$14,7(a0)
	bne.s	CB_loc_8B5960
	movea.w	CB_PartnerPointer,a0
CB_loc_8B5960:
	move.w	8(a0),d0
	move.w	$C(a0),d1
	sub.w	$28(a6),d0
	sub.w	$2C(a6),d1
	move.w	d0,d2
	bpl.s	CB_loc_8B5976
	neg.w	d2
CB_loc_8B5976:
	cmpi.w	#$100,d2
	bcs.s	CB_loc_8B5988
	move.w	#$FF,d2
	tst.w	d0
	bpl.s	CB_loc_8B5986
	neg.w	d2
CB_loc_8B5986:
	move.w	d2,d0
CB_loc_8B5988:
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
CB_loc_8B59A6:
	move.l	$18(a6),d0
	add.l	d0,$28(a6)
	move.l	$1C(a6),d0
	add.l	d0,$2C(a6)
	bsr.w	CB_sub_8B5B08
	move.w	$28(a6),d0
	move.w	$2C(a6),d1
	bsr.w	CB_loc_8B5E16
	subq.w	#1,$26(a6)
	bne.s	CB_locret_8B59D0
	addq.b	#2,$25(a6)
CB_locret_8B59D0:
	rts
CB_loc_8B59D2:
	subq.w	#1,$26(a6)
	bpl.s	CB_loc_8B59DE
	move.w	#$14,$26(a6)
CB_loc_8B59DE:
	bne.s	CB_loc_8B59E4
	addq.b	#2,$25(a6)
CB_loc_8B59E4:
	bsr.w	CB_sub_8B5B08
	move.w	$28(a6),d0
	move.w	$2C(a6),d1
	bra.w	CB_loc_8B5E16
CB_loc_8B59F4:
	movea.w	(CB_Work+$2),a0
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
CB_loc_8B5A38:
	move.l	$18(a6),d0
	add.l	d0,$28(a6)
	move.l	$1C(a6),d0
	add.l	d0,$2C(a6)
	bsr.w	CB_sub_8B5A8E
	bsr.w	CB_sub_8B5ABE
	move.b	(CB_Work+$1C),(CB_Work+$18)
	bsr.w	CB_sub_8B5AEC
	move.b	(CB_Work+$1D),(CB_Work+$19)
	bsr.w	CB_sub_8B5A70
	subq.w	#1,$26(a6)
	bne.s	CB_locret_8B5A6E
	addq.b	#2,$25(a6)
CB_locret_8B5A6E:
	rts
CB_sub_8B5A70:
	movea.w	(CB_Work+$2),a0
	move.w	$30(a6),d0
	moveq	#$FFFFFFFA,d1
	add.w	8(a0),d0
	add.w	$C(a0),d1
	add.w	$28(a6),d0
	add.w	$2C(a6),d1
	bra.w	CB_loc_8B5E16
CB_sub_8B5A8E:
	movea.w	(CB_Work+$2),a0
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
CB_sub_8B5ABE:
	move.w	$2C(a6),d7
	swap	d7
	clr.w	d7
	move.l	d7,d6
	asr.l	#3,d6
	move.w	$2C(a6),d5
	asr.w	#1,d5
	moveq	#4,d4
	moveq	#8,d3
	lea	(CB_Work+$1C),a0
CB_loc_8B5AD8:
	swap	d7
	move.w	d7,d2
	swap	d7
	sub.w	d5,d2
	move.b	d2,(a0)
	sub.l	d6,d7
	adda.w	d4,a0
	dbf	d3,CB_loc_8B5AD8
	rts
CB_sub_8B5AEC:
	move.w	$28(a6),d7
	swap	d7
	clr.w	d7
	move.l	d7,d6
	asr.l	#3,d6
	move.w	$28(a6),d5
	asr.w	#1,d5
	moveq	#4,d4
	moveq	#8,d3
	lea	(CB_Work+$1D),a0
	bra.s	CB_loc_8B5AD8
CB_sub_8B5B08:
	movea.w	(CB_Work+$2),a0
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
	lea	(CB_Work+$1D),a0
	lea	(CB_Work+$1C),a1
	lea	4,a2
CB_loc_8B5B60:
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
	dbf	d3,CB_loc_8B5B60
	move.b	(CB_Work+$1C),(CB_Work+$18)
	move.b	(CB_Work+$1D),(CB_Work+$19)
	rts
CB_sub_8B5B86:
	tst.w	(CB_Work+$14)
	bne.s	CB_loc_8B5B98
	addq.w	#4,6(a6)
	move.w	#$400,$24(a6)
	rts
CB_loc_8B5B98:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B5BA6(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B5BA6:
	dc.w	CB_loc_8B5BCA-*
	dc.w	CB_loc_8B5C06-*
CB_unk_8B5BAA:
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
CB_unk_8B5BC2:
	dc.b	0
	dc.b	0
	dc.b	$22
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$22
	dc.b	$81
CB_loc_8B5BCA:
	move.w	#$4900,$20(a6)
	lea	CB_unk_8B5BC2(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	movea.w	(CB_Work+$2),a0
	moveq	#0,d0
	move.b	$27(a0),d0
	beq.w	CB_loc_8B56E8
	lsl.w	#3,d0
	lea	CB_unk_8B5BAA(pc,d0.w),a1
	move.w	(a1)+,$2E(a6)
	move.w	(a1)+,$30(a6)
	move.w	(a1)+,$32(a6)
	move.w	(a1),$34(a6)
	addq.b	#2,$25(a6)
CB_loc_8B5C06:
	movea.w	(CB_Work+$2),a0
	move.w	4(a0),4(a6)
	move.w	$34(a6),d0
	move.b	$2E(a6),d2
	cmpi.b	#$40,d2
	ble.s	CB_loc_8B5C20
	neg.w	d0
CB_loc_8B5C20:
	add.w	d0,4(a6)
	cmp.b	$32(a6),d2
	beq.w	CB_loc_8B56E8
	move.w	8(a0),8(a6)
	move.w	$C(a0),$C(a6)
	subq.w	#6,$C(a6)
	jsr	CB_Sine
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
	movea.w	CB_PlayerPointer,a0
	jsr	CB_sub_9D1FF2
	bcs.s	CB_loc_8B5C78
	movea.w	CB_PartnerPointer,a0
	jsr	CB_sub_9D1FF2
	bcs.s	CB_loc_8B5C78
	rts
CB_loc_8B5C78:
	moveq	#1,d0
	jmp	CB_Hurt
CB_sub_8B5C80:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B5C98(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	tst.w	(CB_Work+$14)
	beq.w	CB_loc_8B5D78
	rts
CB_off_8B5C98:
	dc.w	CB_loc_8B5CA2-*
	dc.w	CB_loc_8B5CE8-*
	dc.w	CB_loc_8B5CFA-*
	dc.w	CB_loc_8B5D2A-*
	dc.w	CB_loc_8B5D50-*
CB_loc_8B5CA2:
	move.w	#$3600,$20(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	move.w	v_screenposx,d0
	addi.w	#$A0,d0
	move.w	d0,8(a6)
	move.w	d0,$2E(a6)
	movea.w	(CB_Work+$4),a0
	move.w	$C(a0),d0
	addi.w	#$1B,d0
	move.w	d0,$C(a6)
	move.w	#$A0D,$22(a6)
	move.w	#$8080,4(a6)
	clr.w	$26(a6)
	bsr.w	CB_sub_8B5E46
	addq.b	#2,$25(a6)
CB_loc_8B5CE8:
	movea.w	2(a6),a0
	cmpi.b	#8,$24(a0)
	beq.s	CB_locret_8B5CF8
	addq.b	#2,$25(a6)
CB_locret_8B5CF8:
	rts
CB_loc_8B5CFA:
	move.l	$1C(a6),d0
	add.l	d0,$C(a6)
	addi.l	#$2000,$1C(a6)
	move.w	8(a6),d0
	moveq	#$C,d1
	add.w	$C(a6),d1
	jsr	CB_TerrainProbe
	beq.s	CB_locret_8B5D28
	subi.w	#$C,d1
	move.w	d1,$C(a6)
	addq.b	#2,$25(a6)
CB_locret_8B5D28:
	rts
CB_loc_8B5D2A:
	move.w	#$12C,$2C(a6)
	clr.l	$1C(a6)
	move.l	#$C000,$18(a6)
	movea.w	CB_PlayerPointer,a0
	cmpi.w	#$A0,$14(a0)
	bgt.s	CB_loc_8B5D4C
	neg.l	$18(a6)
CB_loc_8B5D4C:
	addq.b	#2,$25(a6)
CB_loc_8B5D50:
	subq.w	#1,$2C(a6)
	beq.s	CB_loc_8B5D78
	cmpi.w	#$1E,$2C(a6)
	bgt.s	CB_loc_8B5D64
	bchg	#7,5(a6)
CB_loc_8B5D64:
	bsr.w	CB_sub_8B5D88
	bsr.w	CB_sub_8B5E46
	bsr.w	CB_sub_8B5DB2
	tst.w	$2C(a6)
	beq.s	CB_loc_8B5D78
	rts
CB_loc_8B5D78:
	movea.w	(CB_Work+$2),a4
	addq.w	#4,6(a6)
	move.w	#$200,$24(a6)
	rts
CB_sub_8B5D88:
	move.w	$2E(a6),d0
	move.w	8(a6),d1
	sub.w	d0,d1
	bpl.s	CB_loc_8B5D96
	neg.w	d1
CB_loc_8B5D96:
	cmpi.w	#$80,d1
	bcs.s	CB_loc_8B5DA0
	neg.l	$18(a6)
CB_loc_8B5DA0:
	move.l	$18(a6),d0
	add.l	d0,8(a6)
	clr.w	d0
	rol.l	#1,d0
	move.b	d0,$21(a6)
	rts
CB_sub_8B5DB2:
	bsr.s	CB_sub_8B5DFA
	bcc.s	CB_loc_8B5DB8
	rts
CB_loc_8B5DB8:
	movea.w	CB_PlayerPointer,a0
	jsr	CB_CheckCollision
	bcs.s	CB_loc_8B5DD2
	movea.w	CB_PartnerPointer,a0
	jsr	CB_CheckCollision
	bcs.s	CB_loc_8B5DD2
	rts
CB_loc_8B5DD2:
	btst	#4,$25(a0)
	beq.s	CB_loc_8B5DE6
	jsr	CB_ContactDirection
	clr.w	$2C(a6)
	rts
CB_loc_8B5DE6:
	moveq	#1,d0
	jmp	CB_Hurt
CB_word_8B5DEE:
	dc.w	$FFFE
	dc.w	$FFD8
	dc.w	$FFE0
	dc.w	$FFE0
	dc.w	$FFD8
	dc.w	0
CB_sub_8B5DFA:
	moveq	#0,d0
	move.b	$2A(a6),d0
	movem.w	CB_word_8B5DEE(pc,d0.w),d0-d1
	tst.w	$18(a6)
	bmi.s	CB_loc_8B5E0E
	neg.w	d0
CB_loc_8B5E0E:
	add.w	8(a6),d0
	add.w	$C(a6),d1
CB_loc_8B5E16:
	movem.w	d0-d1,-(sp)
	movea.w	CB_PlayerPointer,a0
	jsr	CB_sub_9D2038
	movem.w	(sp)+,d0-d1
	bcs.s	CB_loc_8B5E38
	movea.w	CB_PartnerPointer,a0
	jsr	CB_sub_9D2038
	bcs.s	CB_loc_8B5E38
	rts
CB_loc_8B5E38:
	moveq	#1,d0
	jsr	CB_Hurt
	ori	#1,ccr
	rts
CB_sub_8B5E46:
	lea	CB_off_8B5E88(pc),a0
	lea	CB_unk_8B5E76(pc),a1
	jsr	CB_sub_9D1F6C
	bcs.s	CB_loc_8B5E64
	beq.s	CB_locret_8B5E62
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
CB_locret_8B5E62:
	rts
CB_loc_8B5E64:
	beq.s	CB_loc_8B5E70
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
CB_loc_8B5E70:
	move.b	d0,$2A(a6)
	rts
CB_unk_8B5E76:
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
CB_off_8B5E88:
	dc.w	CB_unk_8B5E8E-CB_off_8B5E88
	dc.w	CB_unk_8B5E96-CB_off_8B5E88
	dc.w	CB_unk_8B5E9E-CB_off_8B5E88
CB_unk_8B5E8E:
	dc.b	$EC
	dc.b	$10
	dc.b	3
	dc.b	1
	dc.b	$EC
	dc.b	$10
	dc.b	2
	dc.b	$81
CB_unk_8B5E96:
	dc.b	$EC
	dc.b	$10
	dc.b	4
	dc.b	1
	dc.b	$EC
	dc.b	$10
	dc.b	2
	dc.b	$81
CB_unk_8B5E9E:
	dc.b	$EC
	dc.b	$10
	dc.b	5
	dc.b	1
	dc.b	$EC
	dc.b	$10
	dc.b	2
	dc.b	$81
CB_sub_8B5EA6:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B5EB4(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B5EB4:
	dc.w	CB_loc_8B5EBE-*
	dc.w	CB_loc_8B5F38-*
	dc.w	CB_loc_8B5F4C-*
	dc.w	CB_loc_8B5F94-*
	dc.w	CB_loc_8B5FD8-*
CB_loc_8B5EBE:
	move.w	v_screenposx,d0
	addi.w	#$A0,d0
	move.w	d0,8(a6)
	move.w	d0,$2E(a6)
	movea.w	(CB_Work+$4),a0
	move.w	$C(a0),d0
	addq.w	#8,d0
	move.w	d0,$C(a6)
	move.w	#$C10,$22(a6)
	move.w	#$3600,$20(a6)
	bsr.w	CB_sub_8B610E
	clr.l	$18(a6)
	clr.l	$1C(a6)
	clr.w	$1E(a6)
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B5F24
	move.w	6(a6),6(a0)
	move.b	$24(a6),$24(a0)
	move.b	#8,$25(a0)
	clr.w	$18(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$1E(a6)
CB_loc_8B5F24:
	lea	$34(a6),a0
	move.b	#$10,0(a0)
	move.w	#$8080,4(a6)
	addq.b	#2,$25(a6)
CB_loc_8B5F38:
	movea.w	2(a6),a0
	cmpi.b	#8,$24(a0)
	beq.s	CB_loc_8B5F48
	addq.b	#2,$25(a6)
CB_loc_8B5F48:
	bra.w	CB_loc_8B5FBA
CB_loc_8B5F4C:
	cmpi.b	#$40,$34(a6)
	beq.s	CB_loc_8B5F5E
	moveq	#1,d0
	and.w	v_framecount,d0
	add.b	d0,$34(a6)
CB_loc_8B5F5E:
	cmpi.w	#$228,$C(a6)
	blt.s	CB_loc_8B5F8A
	addq.b	#2,$25(a6)
	move.w	#$12C,$2C(a6)
	move.l	#$10000,$18(a6)
	movea.w	CB_PartnerPointer,a0
	cmpi.w	#$A0,$14(a0)
	bgt.s	CB_locret_8B5F88
	neg.l	$18(a6)
CB_locret_8B5F88:
	rts
CB_loc_8B5F8A:
	addi.l	#$6000,$C(a6)
	bra.s	CB_loc_8B5FBA
CB_loc_8B5F94:
	bsr.w	CB_sub_8B6138
	subq.w	#1,$2C(a6)
	beq.s	CB_loc_8B5FC0
	cmpi.w	#$1E,$2C(a6)
	bgt.s	CB_loc_8B5FAC
	bchg	#7,5(a6)
CB_loc_8B5FAC:
	bsr.w	CB_sub_8B60E6
	bsr.w	CB_sub_8B6062
	bne.s	CB_loc_8B5FC0
	bsr.w	CB_sub_8B609C
CB_loc_8B5FBA:
	tst.w	(CB_Work+$14)
	bne.s	CB_locret_8B5FD6
CB_loc_8B5FC0:
	movea.w	$1E(a6),a0
	clr.w	$2A(a0)
	movea.w	(CB_Work+$2),a4
	addq.w	#4,6(a6)
	move.w	#$200,$24(a6)
CB_locret_8B5FD6:
	rts
CB_loc_8B5FD8:
	move.w	$2A(a6),d0
	beq.s	CB_loc_8B5FEA
	movea.w	d0,a0
	move.w	6(a0),d0
	cmp.w	6(a6),d0
	beq.s	CB_sub_8B5FF6
CB_loc_8B5FEA:
	addq.w	#4,6(a6)
	move.w	#$200,$24(a6)
	rts
CB_sub_8B5FF6:
	bset	#7,$18(a6)
	bne.s	CB_loc_8B600C
	move.l	#$23E,$10(a6)
	move.w	#$203,$20(a6)
CB_loc_8B600C:
	move.w	4(a0),4(a6)
	addi.w	#$400,4(a6)
	move.w	8(a0),8(a6)
	move.w	$C(a0),$C(a6)
	move.w	8(a0),d0
	move.w	$C(a0),d1
	sub.w	v_screenposx,d0
	sub.w	v_screenposy,d1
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
CB_sub_8B6062:
	movea.w	CB_PlayerPointer,a0
	bsr.w	CB_sub_8B6072
	beq.s	CB_loc_8B606E
	rts
CB_loc_8B606E:
	movea.w	CB_PartnerPointer,a0
CB_sub_8B6072:
	jsr	CB_CheckCollision
	bcc.s	CB_loc_8B6098
	btst	#4,$25(a0)
	beq.s	CB_loc_8B6090
	jsr	CB_ContactDirection
	move.w	#1,$2C(a6)
	rts
CB_loc_8B6090:
	moveq	#1,d0
	jsr	CB_Hurt
CB_loc_8B6098:
	cmp.w	d0,d0
	rts
CB_sub_8B609C:
	lea	$34(a6),a1
	move.b	1(a1),d0
	move.b	0(a1),d1
	ext.w	d0
	ext.w	d1
	add.w	8(a6),d0
	add.w	$C(a6),d1
	movem.w	d0-d1,-(sp)
	movea.w	CB_PlayerPointer,a0
	jsr	CB_sub_9D2038
	movem.w	(sp)+,d0-d1
	bcc.s	CB_loc_8B60D0
	moveq	#1,d0
	jmp	CB_Hurt
CB_loc_8B60D0:
	movea.w	CB_PartnerPointer,a0
	jsr	CB_sub_9D2038
	bcs.s	CB_loc_8B60DE
	rts
CB_loc_8B60DE:
	moveq	#1,d0
	jmp	CB_Hurt
CB_sub_8B60E6:
	moveq	#8,d0
	bsr.w	CB_sub_8B545E
	move.w	$2E(a6),d0
	move.w	8(a6),d1
	sub.w	d0,d1
	bpl.s	CB_loc_8B60FA
	neg.w	d1
CB_loc_8B60FA:
	cmpi.w	#$80,d1
	bcs.s	CB_loc_8B6104
	neg.l	$18(a6)
CB_loc_8B6104:
	move.l	$18(a6),d0
	add.l	d0,8(a6)
	rts
CB_sub_8B610E:
	lea	$30(a6),a1
	move.l	a1,$10(a6)
	move.b	#1,$10(a6)
	lea	CB_unk_9D3224,a0
	move.l	(a0),$30(a6)
	move.l	4(a0),$34(a6)
	clr.w	$38(a6)
	move.w	#$200,$2A(a6)
	rts
CB_sub_8B6138:
	moveq	#0,d0
	tst.w	$18(a6)
	bpl.s	CB_loc_8B6142
	moveq	#8,d0
CB_loc_8B6142:
	lea	CB_unk_9D3224,a0
	adda.w	d0,a0
	move.l	(a0),$30(a6)
	move.l	4(a0),$34(a6)
	move.w	$2A(a6),d0
	add.w	d0,$38(a6)
	moveq	#$20,d1
	move.b	$38(a6),d2
	bmi.s	CB_loc_8B6166
	neg.w	d1
CB_loc_8B6166:
	add.w	d1,$2A(a6)
	addi.b	#$40,d2
	jsr	CB_Sine
	asr.w	#8,d0
	asr.w	#8,d1
	lea	$34(a6),a0
	move.b	d1,0(a0)
	move.b	d0,1(a0)
	rts
CB_Obj2_0290:
	moveq	#0,d0
	move.b	$28(a6),d0
	lea	CB_off_8B6194(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B6194:
	dc.w	CB_sub_8B6198-*
	dc.w	CB_sub_8B61E8-*
CB_sub_8B6198:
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
	movea.w	CB_PlayerPointer,a0
	move.w	8(a6),d0
	move.w	8(a0),d1
	cmp.w	d0,d1
	bcc.s	CB_loc_8B61E4
	neg.l	$18(a6)
CB_loc_8B61E4:
	addq.b	#2,$28(a6)
CB_sub_8B61E8:
	bsr.w	CB_sub_8B5D88
	bsr.w	CB_sub_8B5E46
	bsr.w	CB_sub_8B5DB2
	tst.w	$2C(a6)
	bne.s	CB_loc_8B6238
	moveq	#8,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B621A
	move.b	#$48,6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	clr.w	$28(a0)
CB_loc_8B621A:
	moveq #10,d0
	jsr AddPoints
	move.b	#$3F,d0
	jsr	CB_Sound
	jsr	CB_SpawnArenaProjectile
	jmp	CB_Delete
CB_loc_8B6238:
	move.w	$2E(a6),d0
	move.w	$30(a6),d1
	jsr	CB_PointOnScreen
	bcc.s	CB_locret_8B6256
	jsr	CB_OnScreen
	bcc.s	CB_locret_8B6256
	jmp	CB_Despawn
CB_locret_8B6256:
	rts
CB_Obj2_028C:
	moveq	#0,d0
	move.b	$28(a6),d0
	lea	CB_off_8B6266(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B6266:
	dc.w	CB_loc_8B626C-*
	dc.w	CB_loc_8B62D0-*
	dc.w	CB_sub_8B6360-*
CB_loc_8B626C:
	move.w	#$C10,$22(a6)
	move.w	#$8080,4(a6)
	move.w	#1,$2C(a6)
	move.w	8(a6),$2E(a6)
	move.w	$C(a6),$3A(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	tst.b	$29(a6)
	bne.s	CB_loc_8B62A0
	move.l	#$10000,$18(a6)
CB_loc_8B62A0:
	move.w	#$3600,$20(a6)
	bsr.w	CB_sub_8B610E
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B62CC
	move.w	6(a6),6(a0)
	move.b	#4,$28(a0)
	clr.w	$18(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$1E(a6)
CB_loc_8B62CC:
	addq.b	#2,$28(a6)
CB_loc_8B62D0:
	bsr.w	CB_sub_8B6138
	bsr.w	CB_sub_8B60E6
	bsr.w	CB_sub_8B6062
	bne.s	CB_loc_8B6312
	bsr.w	CB_sub_8B609C
	move.w	$2E(a6),d0
	move.w	$3A(a6),d1
	jsr	CB_PointOnScreen
	bcc.s	CB_locret_8B6310
	jsr	CB_OnScreen
	bcc.s	CB_locret_8B6310
	clr.w	6(a6)
	move.w	$1E(a6),d0
	beq.s	CB_loc_8B630A
	movea.w	d0,a0
	clr.w	$2A(a0)
CB_loc_8B630A:
	jmp	CB_Despawn
CB_locret_8B6310:
	rts
CB_loc_8B6312:
	moveq	#8,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B6332
	move.b	#$48,6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	clr.w	$28(a0)
CB_loc_8B6332:
	moveq #10,d0
	jsr AddPoints
	move.b	#$3F,d0
	jsr	CB_Sound
	clr.w	6(a6)
	move.w	$1E(a6),d0
	beq.s	CB_loc_8B6354
	movea.w	d0,a0
	clr.w	$2A(a0)
CB_loc_8B6354:
	jsr	CB_SpawnArenaProjectile
	jmp	CB_Delete
CB_sub_8B6360:
	move.w	$2A(a6),d0
	beq.s	CB_loc_8B6374
	movea.w	d0,a0
	move.w	6(a0),d0
	cmp.w	6(a6),d0
	beq.w	CB_sub_8B5FF6
CB_loc_8B6374:
	moveq	#8,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B6394
CB_loc_8B637E:
	move.b	#$48,6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	clr.w	$28(a0)
CB_loc_8B6394:
	jsr	CB_Delete
CB_nullsub_13:
	rts
CB_off_8B639C:
	dc.w	CB_loc_8B63DA-*
	dc.w	CB_loc_8B6610-*
	dc.w	CB_sub_8B6B1A-*
	dc.w	CB_sub_8B6C10-*
	dc.w	CB_sub_8B6CD4-*
	dc.w	CB_loc_8B6F48-*
	dc.w	CB_sub_8B70E0-*
	dc.w	CB_sub_8B7144-*
	dc.w	CB_sub_8B73EA-*
	dc.w	CB_sub_8B7360-*
	dc.w	CB_sub_8B749E-*
	dc.w	CB_sub_8B74F2-*
	dc.w	CB_sub_8B762A-*
	dc.w	CB_sub_8B759A-*
	dc.w	CB_sub_8B773A-*
	dc.w	CB_sub_8B7908-*
	dc.w	CB_sub_8B7A0E-*
	dc.w	CB_sub_8B7B0A-*
	dc.w	CB_sub_8B7B0A-*
	dc.w	CB_sub_8B7B12-*
	dc.w	CB_sub_8B7FE4-*
	dc.w	CB_sub_8B7D22-*
	dc.w	CB_sub_8B7C4E-*
	dc.w	CB_sub_8B8306-*
	dc.w	CB_sub_8B835E-*
	dc.w	CB_sub_8B8492-*
	dc.w	CB_sub_8B85D0-*
	dc.w	CB_sub_8B8764-*
	dc.w	CB_sub_8B87A8-*
	dc.w	CB_sub_8B83FE-*
	dc.w	CB_sub_8B8828-*
CB_loc_8B63DA:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B63E8(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B63E8:
	dc.w	CB_loc_8B63FA-*
	dc.w	CB_loc_8B6468-*
	dc.w	CB_loc_8B6470-*
	dc.w	CB_loc_8B6478-*
	dc.w	CB_loc_8B64DA-*
	dc.w	CB_loc_8B64EC-*
	dc.w	CB_loc_8B6508-*
	dc.w	CB_loc_8B64C8-*
	dc.w	CB_loc_8B64A0-*
CB_loc_8B63FA:
	move.w	a6,(CB_Work+$0)
	move.w	v_screenposx,d0
	addi.w	#$A0,d0
	move.w	d0,8(a6)
	move.w	v_screenposy,d0
	addi.w	#$30,d0
	move.w	d0,$C(a6)
	clr.w	4(a6)
	clr.w	$26(a6)
	clr.l	(CB_Work+$2)
	clr.l	(CB_Work+$6)
	clr.w	(CB_Work+$14)
	move.w	#$78,(CB_Work+$16)
	move.w	#8,(CB_Work+$12)
	bsr.w	CB_sub_8B70B0
	lea	CB_PoolHead,a0
CB_loc_8B643E:
	move.w	0(a0),d0
	beq.s	CB_loc_8B645C
	movea.w	d0,a0
	cmpi.b	#$58,6(a0)
	bne.s	CB_loc_8B645A
	cmpi.b	#$24,$24(a0)
	bne.s	CB_loc_8B645A
	move.w	a0,(CB_Work+$18)
CB_loc_8B645A:
	bra.s	CB_loc_8B643E
CB_loc_8B645C:
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	jmp CB_ClearEntranceObjects
CB_loc_8B6468:
	addq.b	#2,$25(a6)
	bra.w	CB_loc_8B65D8
CB_loc_8B6470:
	addq.b	#2,$25(a6)
	bra.w	CB_loc_8B887C
CB_loc_8B6478:
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8B649E
	move.w	6(a6),6(a0)
	move.w	#$3400,$24(a0)
	bsr.w	CB_sub_8B657A
	bsr.w	CB_sub_8B6548
	bsr.w	CB_sub_8B6514
	addq.b	#2,$25(a6)
CB_locret_8B649E:
	rts
CB_loc_8B64A0:
	tst.w	(a6)
	bne.s	CB_locret_8B64C6
	subq.w	#1,$26(a6)
	bpl.s	CB_loc_8B64B0
	move.w	#$B4,$26(a6)
CB_loc_8B64B0:
	bne.s	CB_locret_8B64C6
	move.w #1000,d0
	jsr AddPoints
	jsr	CB_Finish
	jsr	CB_Delete
CB_locret_8B64C6:
	rts
CB_loc_8B64C8:
	bclr	#7,$29(a6)
	beq.s	CB_locret_8B64D8
	addq.b	#2,$25(a6)
	clr.w	$26(a6)
CB_locret_8B64D8:
	rts
CB_loc_8B64DA:
	bclr	#7,$29(a6)
	beq.s	CB_locret_8B64EA
	addq.b	#2,$25(a6)
	clr.w	$28(a6)
CB_locret_8B64EA:
	rts
CB_loc_8B64EC:
	cmpi.w	#$10,(CB_CameraProxy+$C)
	bne.s	CB_loc_8B64FA
	addq.b	#2,$25(a6)
	rts
CB_loc_8B64FA:
	spl	d0
	add.b	d0,d0
	addq.b	#1,d0
	ext.w	d0
	add.w	d0,(CB_CameraProxy+$C)
	rts
CB_loc_8B6508:
	subq.w	#1,(CB_Work+$16)
	bne.s	CB_locret_8B6512
	addq.b	#2,$25(a6)
CB_locret_8B6512:
	rts
CB_sub_8B6514:
	move.w	#$E00,d6
	moveq	#$F,d7
	bra.s	CB_loc_8B652A
CB_loc_8B651C:
	move.w	6(a6),6(a0)
	move.w	d6,$24(a0)
	addi.w	#$200,d6
CB_loc_8B652A:
	moveq	#6,d0
	jsr	CB_Allocate
	dbmi	d7,CB_loc_8B651C
	bmi.s	CB_locret_8B6546
	pea	(a6)
	movea.l	a0,a6
	jsr	CB_Delete
	movem.l	(sp)+,a6
CB_locret_8B6546:
	rts
CB_sub_8B6548:
	move.w	#$800,d6
	moveq	#3,d7
	bra.s	CB_loc_8B655C
CB_loc_8B6550:
	move.w	6(a6),6(a0)
	move.w	d6,$24(a0)
	addq.w	#8,d6
CB_loc_8B655C:
	moveq	#6,d0
	jsr	CB_Allocate
	dbmi	d7,CB_loc_8B6550
	bmi.s	CB_locret_8B6578
	pea	(a6)
	movea.l	a0,a6
	jsr	CB_Delete
	movem.l	(sp)+,a6
CB_locret_8B6578:
	rts
CB_sub_8B657A:
	moveq	#4,d7
	moveq	#6,d0
	and.w	v_mm_time,d0
	move.w	d0,d1
	add.w	d0,d0
	add.w	d1,d0
	add.w	d0,d0
	add.w	d0,d0
	lea	CB_unk_9D35EA,a2
	adda.w	d0,a2
	lea	(CB_Work+$2),a1
	bra.s	CB_loc_8B65BA
CB_loc_8B659A:
	move.w	a1,$2E(a0)
	clr.w	$30(a0)
	move.w	a0,(a1)+
	move.w	6(a6),6(a0)
	move.w	a6,$2A(a0)
	move.w	(a2)+,$24(a0)
	move.w	(a2)+,8(a0)
	move.w	(a2)+,$C(a0)
CB_loc_8B65BA:
	moveq	#6,d0
	jsr	CB_Allocate
	dbmi	d7,CB_loc_8B659A
	bmi.s	CB_locret_8B65D6
	pea	(a6)
	movea.l	a0,a6
	jsr	CB_Delete
	movem.l	(sp)+,a6
CB_locret_8B65D6:
	rts
CB_loc_8B65D8:
	lea	CB_loc_8B65E2(pc),a0
	jmp	CB_LoadResources
CB_loc_8B65E2:
	move.w	#$FF00,-(a3)
CB_sub_8B65E6:
	move.w	$2C(a6),d0
	beq.s	CB_loc_8B6608
	movea.w	d0,a5
	move.w	6(a5),d0
	cmp.w	6(a6),d0
	bne.s	CB_loc_8B6608
	move.b	$24(a5),d0
	cmp.b	$24(a6),d0
	bne.s	CB_loc_8B6608
	ori.b	#8,$25(a5)
CB_loc_8B6608:
	move.b	#$FF,$25(a6)
	rts
CB_loc_8B6610:
	tst.w	(CB_Work+$12)
	beq.w	CB_sub_8B7B0A
	movea.w	$2A(a6),a4
	movea.w	$2C(a6),a5
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B6630(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	bra.s	CB_loc_8B6650
CB_off_8B6630:
	dc.w	CB_loc_8B6730-*
	dc.w	CB_loc_8B67CA-*
	dc.w	CB_sub_8B6726-*
	dc.w	CB_loc_8B67CA-*
	dc.w	CB_sub_8B6838-*
	dc.w	CB_loc_8B67CA-*
	dc.w	CB_sub_8B6726-*
	dc.w	CB_loc_8B67B2-*
	dc.w	CB_unk_8B68CC-*
	dc.w	CB_loc_8B68D2-*
	dc.w	CB_unk_8B68CC-*
	dc.w	CB_loc_8B68D2-*
	dc.w	CB_unk_8B68CC-*
	dc.w	CB_loc_8B68D2-*
	dc.w	CB_unk_8B68CC-*
	dc.w	CB_loc_8B68E2-*
CB_loc_8B6650:
	movea.w	$2A(a6),a4
	movea.w	$2C(a6),a5
	tst.b	$25(a6)
	bmi.w	CB_loc_8B66F8
	bsr.w	CB_sub_8B6912
	move.w	$38(a6),d0
	move.w	$3C(a6),d1
	cmp.w	d0,d1
	bgt.s	CB_loc_8B6672
	exg.l	d0,d1
CB_loc_8B6672:
	move.w	$3A(a6),d2
	move.w	$3E(a6),d3
	cmp.w	d2,d3
	bgt.s	CB_loc_8B6680
	exg.l	d2,d3
CB_loc_8B6680:
	cmpi.w	#$140,d0
	bgt.s	CB_loc_8B66F8
	tst.w	d1
	bmi.s	CB_loc_8B66F8
	tst.w	d3
	bmi.s	CB_loc_8B66F8
	cmpi.w	#$E0,d2
	bgt.s	CB_loc_8B66F8
	cmpi.w	#$384,$26(a6)
	beq.s	CB_loc_8B66F8
	addq.w	#1,$26(a6)
	addq.w	#1,$2E(a6)
	cmpi.w	#$C,$26(a6)
	bne.s	CB_loc_8B66BC
	movea.w	$2A(a6),a0
	cmpa.w	a0,a6
	bne.s	CB_loc_8B66BC
	moveq	#$49,d0
	jsr	CB_Sound
CB_loc_8B66BC:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B66CA(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B66CA:
	dc.w	CB_locret_8B66F6-*
	dc.w	CB_loc_8B66EE-*
	dc.w	CB_locret_8B66F6-*
	dc.w	CB_loc_8B66EE-*
	dc.w	CB_locret_8B66F6-*
	dc.w	CB_loc_8B66EE-*
	dc.w	CB_locret_8B66F6-*
	dc.w	CB_loc_8B66EA-*
	dc.w	CB_locret_8B66F6-*
	dc.w	CB_loc_8B66EE-*
	dc.w	CB_locret_8B66F6-*
	dc.w	CB_loc_8B66EE-*
	dc.w	CB_locret_8B66F6-*
	dc.w	CB_loc_8B66EE-*
	dc.w	CB_locret_8B66F6-*
	dc.w	CB_loc_8B66EA-*
CB_loc_8B66EA:
	bsr.w	CB_nullsub_16
CB_loc_8B66EE:
	bsr.w	CB_sub_8B6964
	bra.w	CB_loc_8B693A
CB_locret_8B66F6:
	rts
CB_loc_8B66F8:
	bsr.w	CB_sub_8B65E6
	move.w	$34(a6),d0
	beq.s	CB_loc_8B670C
	movea.w	d0,a0
	subq.b	#1,$29(a0)
	clr.w	$34(a6)
CB_loc_8B670C:
	movea.w	$36(a6),a0
	cmpi.b	#$30,$24(a0)
	bne.s	CB_loc_8B671E
	move.b	#4,$25(a0)
CB_loc_8B671E:
	jsr	CB_Delete
	rts
CB_sub_8B6726:
	bra.w	CB_sub_8B65E6
	jmp	CB_ControllerFault
CB_loc_8B6730:
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.w	CB_locret_8B67B0
	move.w	6(a6),6(a0)
	move.w	#$3000,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$36(a6)
	move.w	#0,4(a6)
	clr.w	$20(a6)
	clr.w	$2C(a6)
	clr.w	$2E(a6)
	move.w	$26(a4),$26(a6)
	subq.w	#1,$26(a6)
	move.b	$22(a6),d2
	jsr	CB_Sine
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	clr.l	8(a6)
	clr.l	$C(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	clr.w	$34(a6)
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	move.w	8(a4),$18(a6)
	move.w	$C(a4),$1C(a6)
	ori.b	#2,$25(a6)
CB_locret_8B67B0:
	rts
CB_loc_8B67B2:
	move.w	$30(a6),d0
	ext.l	d0
	asl.l	#3,d0
	move.w	$32(a6),d1
	ext.l	d1
	asl.l	#3,d1
	add.l	d0,$18(a6)
	add.l	d1,$1C(a6)
CB_loc_8B67CA:
	move.w	$30(a6),d0
	ext.l	d0
	asl.l	#3,d0
	move.w	$32(a6),d1
	ext.l	d1
	asl.l	#3,d1
	add.l	8(a6),d0
	add.l	$C(a6),d1
	movem.l	d0-d1,-(sp)
	swap	d0
	swap	d1
	moveq	#0,d2
	cmpi.w	#$E0,d1
	bcc.s	CB_loc_8B680A
	bsr.w	CB_sub_8B69EE
	bcs.s	CB_loc_8B6802
	move.w	d6,d0
	move.w	d7,d1
	bsr.w	CB_sub_8B6AA8
	bcc.s	CB_loc_8B681A
CB_loc_8B6802:
	addq.b	#1,$29(a0)
	move.w	a0,$34(a6)
CB_loc_8B680A:
	bsr.w	CB_sub_8B69B8
	ori.b	#$10,$25(a6)
	movem.l	(sp)+,d0-d1
	bra.s	CB_loc_8B6826
CB_loc_8B681A:
	movem.l	(sp)+,d0-d1
	move.l	d0,8(a6)
	move.l	d1,$C(a6)
CB_loc_8B6826:
	cmpi.w	#$1E,$2E(a6)
	blt.s	CB_loc_8B6834
	ori.b	#4,$25(a6)
CB_loc_8B6834:
	bra.w	CB_loc_8B68FA
CB_sub_8B6838:
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.w	CB_locret_8B68CA
	move.w	6(a6),6(a0)
	move.w	#$3000,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$36(a6)
	move.w	#0,4(a6)
	clr.w	$20(a6)
	clr.w	$2C(a6)
	clr.w	$2E(a6)
	clr.w	$26(a6)
	subq.w	#1,$26(a6)
	move.b	$22(a6),d2
	jsr	CB_Sine
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	clr.l	8(a6)
	clr.l	$C(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	clr.w	$34(a6)
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	move.w	8(a4),$18(a6)
	move.w	$C(a4),$1C(a6)
	move.w	8(a6),d0
	move.w	$C(a6),d1
	bsr.w	CB_sub_8B6AA8
	bcs.w	CB_sub_8B65E6
	ori.b	#2,$25(a6)
	move.w	a6,$2A(a6)
CB_locret_8B68CA:
	rts
CB_unk_8B68CC:
	dc.b	0
	dc.b	$2E
	dc.b	0
	dc.b	2
	dc.b	0
	dc.b	$25
CB_loc_8B68D2:
	cmpi.w	#$1E,$2E(a6)
	bne.s	CB_locret_8B68E0
	ori.b	#4,$25(a6)
CB_locret_8B68E0:
	rts
CB_loc_8B68E2:
	move.w	$30(a6),d0
	ext.l	d0
	asl.l	#3,d0
	move.w	$32(a6),d1
	ext.l	d1
CB_sub_8B68F0:
	asl.l	#3,d1
	add.l	d0,$18(a6)
	add.l	d1,$1C(a6)
CB_loc_8B68FA:
	move.w	$18(a6),d0
	cmp.w	8(a6),d0
	bne.s	CB_locret_8B6910
	move.w	$1C(a6),d0
	cmp.w	$C(a6),d0
	beq.w	CB_sub_8B65E6
CB_locret_8B6910:
	rts
CB_sub_8B6912:
	move.w	v_screenposx,d0
	move.w	v_screenposy,d1
	move.w	8(a6),d2
	sub.w	d0,d2
	move.w	$C(a6),d3
	sub.w	d1,d3
	move.w	$18(a6),d4
	sub.w	d0,d4
	move.w	$1C(a6),d5
	sub.w	d1,d5
	movem.w	d2-d5,$38(a6)
	rts
CB_loc_8B693A:
	tst.w	(CB_Work+$12)
	bne.s	CB_loc_8B6942
	rts
CB_loc_8B6942:
	movea.w	CB_PlayerPointer,a0
	jsr	CB_sub_9D1FF2
	bcs.s	CB_loc_8B695C
	movea.w	CB_PartnerPointer,a0
	jsr	CB_sub_9D1FF2
	bcs.s	CB_loc_8B695C
	rts
CB_loc_8B695C:
	moveq	#1,d0
	jmp	CB_Hurt
CB_sub_8B6964:
	tst.w	(CB_Work+$12)
	beq.s	CB_locret_8B699A
	move.w	8(a6),d0
	add.w	$18(a6),d0
	asr.w	#1,d0
	move.w	$C(a6),d1
	add.w	$1C(a6),d1
	asr.w	#1,d1
	movem.w	d0-d1,-(sp)
	movea.w	CB_PlayerPointer,a0
	jsr	CB_sub_9D2038
	bcc.s	CB_loc_8B699C
	moveq	#1,d0
	jsr	CB_Hurt
	movem.w	(sp)+,d0-d1
CB_locret_8B699A:
	rts
CB_loc_8B699C:
	movem.w	(sp)+,d0-d1
	movea.w	CB_PartnerPointer,a0
	jsr	CB_sub_9D2038
	bcc.s	CB_locret_8B69B4
	moveq	#1,d0
	jmp	CB_Hurt
CB_locret_8B69B4:
	rts
CB_nullsub_16:
	rts
CB_sub_8B69B8:
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8B69EC
	move.w	6(a6),6(a0)
	move.b	$24(a6),$24(a0)
	clr.b	$25(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	movea.w	a0,a5
	move.b	d2,$23(a6)
	move.b	d2,d0
	add.b	d2,d0
	sub.b	$22(a6),d0
	move.b	d0,$22(a0)
CB_locret_8B69EC:
	rts
CB_sub_8B69EE:
	move.w	d0,d6
	move.w	d1,d7
	moveq	#3,d5
	lea	(CB_Work+$2),a1
CB_loc_8B69F8:
	move.w	(a1)+,d0
	beq.s	CB_loc_8B6A0C
	movea.w	d0,a0
	moveq	#0,d2
	move.b	$24(a0),d2
	move.w	d6,d0
	move.w	d7,d1
	jsr	CB_locret_8B6A14(pc,d2.w)
CB_loc_8B6A0C:
	dbcs	d5,CB_loc_8B69F8
	subq.w	#2,a1
	rts
CB_locret_8B6A14:
	rts
	rts
	bra.s	CB_loc_8B6A1C
	bra.s	CB_loc_8B6A56
CB_loc_8B6A1C:
	jsr	CB_sub_9D2038
	bcs.s	CB_loc_8B6A26
	rts
CB_loc_8B6A26:
	cmp.w	d0,d1
	bgt.s	CB_loc_8B6A36
	moveq	#$40,d3
	btst	#0,d2
	bne.s	CB_loc_8B6A34
	moveq	#$FFFFFFC0,d3
CB_loc_8B6A34:
	bra.s	CB_loc_8B6A40
CB_loc_8B6A36:
	moveq	#0,d3
	btst	#1,d2
	beq.s	CB_loc_8B6A40
	moveq	#$FFFFFF80,d3
CB_loc_8B6A40:
	move.b	d3,d2
	move.b	$22(a6),d3
	sub.b	d2,d3
	tst.b	d3
	bgt.s	CB_loc_8B6A50
	cmp.w	d0,d0
	rts
CB_loc_8B6A50:
	ori	#1,ccr
	rts
CB_loc_8B6A56:
	jsr	CB_sub_9D2038
	bcs.s	CB_loc_8B6A60
	rts
CB_loc_8B6A60:
	neg.w	d0
	neg.w	d1
	move.b	$22(a0),d3
	sub.b	CB_byte_8B6A8E(pc,d1.w),d3
	sub.w	d0,d3
	bcs.s	CB_loc_8B6A72
	rts
CB_loc_8B6A72:
	move.b	CB_byte_8B6A8A(pc,d2.w),d2
	move.b	$22(a6),d3
	sub.b	d2,d3
	tst.b	d3
	bgt.s	CB_loc_8B6A84
	cmp.w	d0,d0
	rts
CB_loc_8B6A84:
	ori	#1,ccr
	rts
CB_byte_8B6A8A:
	dc.b	$D5
	dc.b	$2A
	dc.b	$AA
	dc.b	$55
CB_byte_8B6A8E:
	dc.b	0 
	dc.b	1
	dc.b	1
	dc.b	2
	dc.b	2
	dc.b	3
	dc.b	3
	dc.b	4
	dc.b	4
	dc.b	5
	dc.b	5
	dc.b	6
	dc.b	6
	dc.b	7
	dc.b	7
	dc.b	8
	dc.b	8
	dc.b	9
	dc.b	9
	dc.b	$A
	dc.b	$A
	dc.b	$B
	dc.b	$B
	dc.b	$C
	dc.b	$C
	dc.b	0
CB_sub_8B6AA8:
	movea.w	(CB_Work+$C),a0
	move.w	8(a0),d3
	move.w	d0,d4
	sub.w	d3,d4
	move.w	d4,d3
	bpl.s	CB_loc_8B6ABA
	neg.w	d3
CB_loc_8B6ABA:
	moveq	#0,d2
	move.b	$22(a0),d2
	cmp.w	d2,d3
	bcs.s	CB_loc_8B6AC6
	rts
CB_loc_8B6AC6:
	move.w	$C(a0),d3
	move.w	d1,d5
	sub.w	d3,d5
	move.w	d5,d3
	bpl.s	CB_loc_8B6AD4
	neg.w	d3
CB_loc_8B6AD4:
	moveq	#0,d2
	move.b	$23(a0),d2
	cmp.w	d2,d3
	bcs.s	CB_loc_8B6AE0
	rts
CB_loc_8B6AE0:
	moveq	#0,d3
	lea	CB_unk_9D3512,a1
	move.b	(a1,d5.w),d3
	ext.l	d4
	bpl.s	CB_loc_8B6AF2
	neg.w	d4
CB_loc_8B6AF2:
	cmp.b	d3,d4
	bcs.s	CB_loc_8B6AF8
	rts
CB_loc_8B6AF8:
	lea	CB_unk_9D35A2,a1
	move.b	(a1,d5.w),d2
	tst.l	d4
	bpl.s	CB_loc_8B6B08
	neg.b	d2
CB_loc_8B6B08:
	move.b	$22(a6),d3
	sub.b	d2,d3
	tst.b	d3
	bgt.s	CB_loc_8B6B14
	rts
CB_loc_8B6B14:
	ori	#1,ccr
	rts
CB_sub_8B6B1A:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B6B3A(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	tst.b	$25(a6)
	bpl.s	CB_locret_8B6B38
	movea.w	$2E(a6),a0
	clr.w	(a0)
	bra.w	CB_sub_8B7B0A
CB_locret_8B6B38:
	rts
CB_off_8B6B3A:
	dc.w	CB_sub_8B6B46-*
	dc.w	CB_sub_8B6B6E-*
	dc.w	CB_sub_8B6B46-*
	dc.w	CB_sub_8B6B6E-*
	dc.w	CB_sub_8B6B94-*
	dc.w	CB_sub_8B6BAE-*
CB_sub_8B6B46:
	clr.w	$A(a6)
	clr.w	$E(a6)
	move.l	#$37,$10(a6)
	move.w	CB_unk_9D366E,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#$1010,$22(a6)
	addq.b	#2,$25(a6)
CB_sub_8B6B6E:
	lea	CB_off_9D3658,a0
	lea	CB_unk_9D364A,a1
	jsr	CB_sub_9D1F6C
	beq.s	CB_loc_8B6B86
	move.w	(a0),$20(a6)
CB_loc_8B6B86:
	tst.w	(CB_Work+$12)
	bne.s	CB_locret_8B6B92
	move.b	#8,$25(a6)
CB_locret_8B6B92:
	rts
CB_sub_8B6B94:
	move.w	#$10,$26(a6)
	jsr	RandomNumber
	andi.w	#7,d0
	add.w	d0,$26(a6)
	addq.b	#2,$25(a6)
	rts
CB_sub_8B6BAE:
	subq.w	#1,$26(a6)
	beq.s	CB_loc_8B6BB6
	rts
CB_loc_8B6BB6:
	moveq	#8,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B6C04
	move.w	#$3800,6(a0)
	move.w	#$20A,$24(a0)
	moveq	#$FFFFFFF0,d0
	add.b	4(a6),d0
	move.b	d0,4(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	jsr	RandomNumber
	move.w	d0,d1
	andi.w	#$1F,d0
	subi.w	#$A,d0
	add.w	d0,8(a0)
	rol.w	#3,d1
	andi.w	#$1F,d1
	subi.w	#$A,d1
	add.w	d1,$C(a0)
CB_loc_8B6C04:
	movea.w	$2E(a6),a0
	clr.w	(a0)
	st	$25(a6)
	rts
CB_sub_8B6C10:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B6C30(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	tst.b	$25(a6)
	bpl.s	CB_locret_8B6C2E
	movea.w	$2E(a6),a0
	clr.w	(a0)
	bra.w	CB_sub_8B7B0A
CB_locret_8B6C2E:
	rts
CB_off_8B6C30:
	dc.w	CB_sub_8B6C62-*
	dc.w	CB_sub_8B6CAE-*
	dc.w	CB_sub_8B6C4E-*
	dc.w	CB_sub_8B6C8C-*
	dc.w	CB_sub_8B6C48-*
	dc.w	CB_sub_8B6C8C-*
	dc.w	CB_sub_8B6B94-*
	dc.w	CB_sub_8B6BAE-*
	dc.w	CB_sub_8B6C42-*
CB_sub_8B6C42:
	st	$25(a6)
	rts
CB_sub_8B6C48:
	move.w	#$8000,$30(a6)
CB_sub_8B6C4E:
	move.w	8(a6),$18(a6)
	move.w	$C(a6),$1C(a6)
	clr.w	$1A(a6)
	clr.w	$1E(a6)
CB_sub_8B6C62:
	move.w	#$8080,4(a6)
	move.w	#$C18,$22(a6)
	move.l	#$37,$10(a6)
	move.w	CB_unk_9D3694,$20(a6)
	clr.w	$26(a6)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	rts
CB_sub_8B6C8C:
	tst.b	$29(a6)
	bne.s	CB_sub_8B6CAE
	addi.w	#$80,$30(a6)
	move.b	$30(a6),d2
	jsr	CB_Sine
	ext.l	d1
	asl.l	#8,d1
	add.l	$18(a6),d1
	move.l	d1,8(a6)
CB_sub_8B6CAE:
	lea	CB_off_9D367E,a0
	lea	CB_unk_9D3670,a1
	jsr	CB_sub_9D1F6C
	beq.s	CB_loc_8B6CC6
	move.w	(a0),$20(a6)
CB_loc_8B6CC6:
	tst.w	(CB_Work+$12)
	bne.s	CB_locret_8B6CD2
	move.b	#$C,$25(a6)
CB_locret_8B6CD2:
	rts
CB_sub_8B6CD4:
	tst.w	(CB_Work+$12)
	bne.s	CB_loc_8B6CF6
	cmpi.b	#$18,$25(a6)
	beq.s	CB_loc_8B6CF6
	move.b	#$18,$25(a6)
	clr.w	$26(a6)
	moveq	#6,d0
	and.b	$25(a6),d0
	move.b	d0,$26(a6)
CB_loc_8B6CF6:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B6D04(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B6D04:
	dc.w	CB_sub_8B6DBE-*
	dc.w	CB_sub_8B6E62-*
	dc.w	CB_sub_8B6F00-*
	dc.w	CB_sub_8B6D1E-*
	dc.w	CB_sub_8B6DDC-*
	dc.w	CB_sub_8B6ECC-*
	dc.w	CB_sub_8B6F44-*
	dc.w	CB_sub_8B6D1E-*
	dc.w	CB_sub_8B6DFC-*
	dc.w	CB_sub_8B6E98-*
	dc.w	CB_sub_8B6F40-*
	dc.w	CB_sub_8B6D1E-*
	dc.w	CB_sub_8B6D24-*
CB_sub_8B6D1E:
	subq.b	#4,$25(a6)
	rts
CB_sub_8B6D24:
	subq.b	#1,$26(a6)
	bcc.s	CB_locret_8B6D8E
	move.b	#$C,$26(a6)
	moveq	#8,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B6D7E
	move.w	#$3800,6(a0)
	move.w	#$A,$24(a0)
	moveq	#$FFFFFFE0,d0
	add.b	4(a6),d0
	move.b	d0,4(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	jsr	RandomNumber
	move.w	d0,d1
	andi.w	#$1F,d0
	subi.w	#$A,d0
	add.w	d0,8(a0)
	rol.w	#3,d1
	andi.w	#$1F,d1
	subi.w	#$A,d1
	add.w	d1,$C(a0)
CB_loc_8B6D7E:
	addq.b	#1,$27(a6)
	cmpi.b	#4,$27(a6)
	bne.s	CB_locret_8B6D8E
	bra.w	CB_sub_8B7B0A
CB_locret_8B6D8E:
	rts
CB_sub_8B6D90:
	moveq	#6,d7
	and.w	v_mm_time,d7
	add.w	d7,d7
	move.w	CB_word_8B6DAE(pc,d7.w),$2E(a6)
	jsr	RandomNumber
	and.w	CB_word_8B6DB0(pc,d7.w),d0
	add.w	d0,$2E(a6)
	rts
CB_word_8B6DAE:
	dc.w	$12C
CB_word_8B6DB0:
	dc.w	$7F
	dc.w	$B4
	dc.w	$BF
	dc.w	$78
	dc.w	$BF
	dc.w	$4B0
	dc.w	$BF
CB_sub_8B6DBE:
	moveq	#2,d0
	and.w	v_mm_time,d0
	beq.w	CB_sub_8B7B0A
	move.w	#$1100,$20(a6)
	move.w	#$140,8(a6)
	move.w	#$57,$C(a6)
	bra.s	CB_sub_8B6E1A
CB_sub_8B6DDC:
	moveq	#6,d0
	and.w	v_mm_time,d0
	subq.w	#2,d0
	beq.w	CB_sub_8B7B0A
	move.w	#$1201,$20(a6)
	move.w	#$1A8,8(a6)
	move.w	#$4C,$C(a6)
	bra.s	CB_sub_8B6E1A
CB_sub_8B6DFC:
	moveq	#6,d0
	and.w	v_mm_time,d0
	subq.w	#2,d0
	beq.w	CB_sub_8B7B0A
	move.w	#$1200,$20(a6)
	move.w	#$D8,8(a6)
	move.w	#$4C,$C(a6)
CB_sub_8B6E1A:
	move.w	8(a6),$18(a6)
	move.w	$C(a6),$1A(a6)
	moveq	#6,d0
	and.w	v_mm_time,d0
	move.w	CB_word_8B6E5A(pc,d0.w),$1C(a6)
	move.l	#$37,$10(a6)
	move.b	#$F8,4(a6)
	move.b	#$80,5(a6)
	clr.w	$2E(a6)
	clr.w	$28(a6)
	tst.w	(CB_Work+$16)
	bne.s	CB_locret_8B6E58
	addq.b	#2,$25(a6)
CB_locret_8B6E58:
	rts
CB_word_8B6E5A:
	dc.w	1 
	dc.b	0
	dc.b	2
	dc.b	0
	dc.b	1
	dc.b	0
	dc.b	0
CB_sub_8B6E62:
	subq.w	#1,$2E(a6)
	bpl.s	CB_loc_8B6E6C
	bsr.w	CB_sub_8B6D90
CB_loc_8B6E6C:
	beq.s	CB_sub_8B6E8E
	move.w	$1C(a6),d0
	add.w	d0,8(a6)
	move.w	8(a6),d0
	sub.w	$18(a6),d0
	bpl.s	CB_loc_8B6E82
	neg.w	d0
CB_loc_8B6E82:
	cmpi.w	#$34,d0
	bcs.s	CB_locret_8B6E8C
	neg.w	$1C(a6)
CB_locret_8B6E8C:
	rts
CB_sub_8B6E8E:
	clr.w	$2E(a6)
	addq.b	#2,$25(a6)
	rts
CB_sub_8B6E98:
	subq.w	#1,$2E(a6)
	bpl.s	CB_loc_8B6EA2
	bsr.w	CB_sub_8B6D90
CB_loc_8B6EA2:
	beq.s	CB_sub_8B6E8E
	moveq	#0,d0
	move.w	$1C(a6),d0
	swap	d0
	sub.l	d0,8(a6)
	asr.l	#1,d0
	sub.l	d0,$C(a6)
	move.w	8(a6),d0
	sub.w	$18(a6),d0
	beq.s	CB_loc_8B6EC6
	cmpi.w	#$FFB0,d0
	bne.s	CB_locret_8B6ECA
CB_loc_8B6EC6:
	neg.w	$1C(a6)
CB_locret_8B6ECA:
	rts
CB_sub_8B6ECC:
	subq.w	#1,$2E(a6)
	bpl.s	CB_loc_8B6ED6
	bsr.w	CB_sub_8B6D90
CB_loc_8B6ED6:
	beq.s	CB_sub_8B6E8E
	moveq	#0,d0
	move.w	$1C(a6),d0
	swap	d0
	add.l	d0,8(a6)
	asr.l	#1,d0
	sub.l	d0,$C(a6)
	move.w	8(a6),d0
	sub.w	$18(a6),d0
	beq.s	CB_loc_8B6EFA
	cmpi.w	#$50,d0
	bne.s	CB_locret_8B6EFE
CB_loc_8B6EFA:
	neg.w	$1C(a6)
CB_locret_8B6EFE:
	rts
CB_sub_8B6F00:
	moveq	#0,d1
CB_loc_8B6F02:
	subq.w	#1,$2E(a6)
	bpl.s	CB_loc_8B6F3A
	clr.w	$28(a6)
	tst.w	$1C(a6)
	beq.w	CB_sub_8B6E8E
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.w	CB_sub_8B6E8E
	move.b	#$A,$24(a0)
	move.b	d1,$25(a0)
	move.w	6(a6),6(a0)
	move.w	a6,$2A(a0)
	move.w	#$78,$2E(a6)
CB_loc_8B6F3A:
	beq.w	CB_sub_8B6E8E
	rts
CB_sub_8B6F40:
	moveq	#$C,d1
	bra.s	CB_loc_8B6F02
CB_sub_8B6F44:
	moveq	#$18,d1
	bra.s	CB_loc_8B6F02
CB_loc_8B6F48:
	movea.w	$2A(a6),a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B6F66(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	tst.b	$25(a6)
	bmi.w	CB_sub_8B7B0A
	bra.w	CB_sub_8BA7DE
CB_off_8B6F66:
	dc.w	CB_sub_8B6F8A-*
	dc.w	CB_sub_8B7004-*
	dc.w	CB_sub_8B700A-*
	dc.w	CB_sub_8B7026-*
	dc.w	CB_sub_8B707A-*
	dc.w	CB_sub_8B7094-*
	dc.w	CB_sub_8B6F9C-*
	dc.w	CB_sub_8B7004-*
	dc.w	CB_sub_8B700A-*
	dc.w	CB_sub_8B7026-*
	dc.w	CB_sub_8B707A-*
	dc.w	CB_sub_8B7094-*
	dc.w	CB_sub_8B6FAE-*
	dc.w	CB_sub_8B7004-*
	dc.w	CB_sub_8B700A-*
	dc.w	CB_sub_8B7026-*
	dc.w	CB_sub_8B707A-*
	dc.w	CB_sub_8B7094-*
CB_sub_8B6F8A:
	lea	CB_unk_8B6F96(pc),a0
	move.w	#0,$2E(a6)
	bra.s	CB_sub_8B6FC0
CB_unk_8B6F96:
	dc.b	$E
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$40
	dc.b	0
CB_sub_8B6F9C:
	lea	CB_unk_8B6FA8(pc),a0
	move.w	#4,$2E(a6)
	bra.s	CB_sub_8B6FC0
CB_unk_8B6FA8:
	dc.b	$F
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$14
	dc.b	0
CB_sub_8B6FAE:
	lea	CB_unk_8B6FBA(pc),a0
	move.w	#8,$2E(a6)
	bra.s	CB_sub_8B6FC0
CB_unk_8B6FBA:
	dc.b	$F
	dc.b	0
	dc.b	$80
	dc.b	0
	dc.b	$6C
	dc.b	0
CB_sub_8B6FC0:
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	move.b	(a0)+,$36(a6)
	move.b	(a0)+,$37(a6)
	move.b	(a0)+,$38(a6)
	move.b	(a0)+,$39(a6)
	move.b	(a0),$22(a6)
	move.w	#$100,$3E(a6)
	move.l	#$400,$10(a6)
	move.w	#$502,$20(a6)
	move.w	4(a4),4(a6)
	subi.w	#$400,4(a6)
	clr.w	$26(a6)
CB_sub_8B7004:
	addq.b	#2,$25(a6)
	rts
CB_sub_8B700A:
	subq.w	#1,$26(a6)
	bpl.s	CB_loc_8B701C
	move.b	#$80,5(a6)
	move.w	#$E,$26(a6)
CB_loc_8B701C:
	beq.s	CB_sub_8B7004
	bchg	#7,5(a6)
	rts
CB_sub_8B7026:
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B7070
	move.w	6(a6),6(a0)
	move.w	#$C00,$24(a0)
	move.w	a6,$2A(a0)
	clr.w	$2E(a0)
	move.w	$2E(a6),d0
	move.l	CB_dword_8B7088(pc,d0.w),$30(a0)
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B7070
	move.w	6(a6),6(a0)
	move.w	a6,$2A(a0)
	move.w	#$208,$24(a0)
	move.b	$22(a6),d0
	move.b	d0,$22(a0)
CB_loc_8B7070:
	move.w	#$1E,$26(a6)
	addq.b	#2,$25(a6)
CB_sub_8B707A:
	subq.w	#1,$26(a6)
	beq.s	CB_sub_8B7004
	bchg	#7,5(a6)
	rts
CB_dword_8B7088:
	dc.l	$22
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	$E
	dc.b	$FF
	dc.b	$E8
	dc.b	0
	dc.b	$E
CB_sub_8B7094:
	subq.w	#1,$26(a6)
	bpl.s	CB_loc_8B70A0
	move.w	#$1D,$26(a6)
CB_loc_8B70A0:
	beq.s	CB_loc_8B70AA
	bchg	#7,5(a6)
	rts
CB_loc_8B70AA:
	st	$25(a6)
	rts
CB_sub_8B70B0:
	move.w	#$E00,d7
	lea	CB_unk_9D3696,a1
	bsr.w	CB_sub_8B70C2
	addi.w	#$100,d7
CB_sub_8B70C2:
	move.w	(a1)+,d6
	moveq	#$FFFFFFFF,d5
	add.w	d6,d5
	move.w	d6,d0
	or.w	d7,d0
	jsr	CB_AllocateGeometry
CB_loc_8B70D2:
	move.w	(a1)+,(a0)+
	move.w	(a1)+,(a0)+
	move.w	#0,(a0)+
	dbf	d5,CB_loc_8B70D2
	rts
CB_sub_8B70E0:
	movea.w	$2A(a6),a4
	subq.w	#1,$2E(a6)
	bpl.s	CB_loc_8B712C
	move.b	4(a4),4(a6)
	move.b	#$80,5(a6)
	subi.w	#$400,4(a6)
	clr.w	$26(a6)
	move.l	#$37,$10(a6)
	move.w	#$1300,$20(a6)
	move.w	$30(a6),d0
	move.w	$32(a6),d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	move.w	#$3B,$2E(a6)
CB_loc_8B712C:
	beq.w	CB_sub_8B7B0A
	addq.b	#1,$20(a6)
	cmpi.b	#$17,$20(a6)
	bne.s	CB_locret_8B7142
	move.w	#$1400,$20(a6)
CB_locret_8B7142:
	rts
CB_sub_8B7144:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B7152(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B7152:
	dc.w	CB_sub_8B7160-*
	dc.w	CB_sub_8B71C8-*
	dc.w	CB_sub_8B723C-*
	dc.w	CB_sub_8B7280-*
	dc.w	CB_sub_8B72D4-*
	dc.w	CB_sub_8B7328-*
	dc.w	CB_sub_8B7350-*
CB_sub_8B7160:
	move.w	a6,(CB_Work+$C)
	clr.l	$10(a6)
	move.b	#$37,$20(a6)
	move.b	#$E0,4(a6)
	clr.b	5(a6)
	move.w	#$140,8(a6)
	move.w	#$98,$C(a6)
	move.w	#$3B48,$22(a6)
	moveq	#6,d0
	and.w	v_mm_time,d0
	add.w	d0,d0
	move.l	CB_dword_8B71B8(pc,d0.w),d1
	btst	#1,v_framebyte
	bne.s	CB_loc_8B71A0
	neg.l	d1
CB_loc_8B71A0:
	move.l	d1,$18(a6)
	clr.l	$1C(a6)
	tst.w	(CB_Work+$16)
	bne.s	CB_locret_8B71B6
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
CB_locret_8B71B6:
	rts
CB_dword_8B71B8:
	dc.l	$C000
	dc.l	$10000
	dc.l	$C000
	dc.l	$6B00
CB_sub_8B71C8:
	tst.w	(CB_Work+$12)
	beq.s	CB_loc_8B71F2
	tst.b	$29(a6)
	bne.s	CB_locret_8B71F0
	jsr	CB_Move
	move.w	8(a6),d0
	subi.w	#$140,d0
	bpl.s	CB_loc_8B71E6
	neg.w	d0
CB_loc_8B71E6:
	cmpi.w	#$100,d0
	bcs.s	CB_locret_8B71F0
	neg.l	$18(a6)
CB_locret_8B71F0:
	rts
CB_loc_8B71F2:
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B722C
	move.w	6(a6),6(a0)
	move.w	#$3A00,$24(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#$1F,$30(a0)
	move.w	#$3F,$32(a0)
	move.w	#$5A,$26(a0)
	move.b	4(a6),4(a0)
CB_loc_8B722C:
	move.w	#$1E,$26(a6)
	move.w	#$A,$2E(a6)
	addq.b	#2,$25(a6)
CB_sub_8B723C:
	subq.w	#1,$26(a6)
	bne.s	CB_loc_8B724C
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
	rts
CB_loc_8B724C:
	move.w	$2E(a6),d0
	bmi.s	CB_locret_8B727E
	subq.w	#1,$2E(a6)
	lea	CB_off_9D37E4,a1
	adda.w	d0,a1
	adda.w	d0,a1
	adda.w	(a1),a1
	move.w	(a1)+,d1
	move.w	d1,d2
	lsl.w	#8,d0
	or.w	d1,d0
	jsr	CB_AllocateGeometry
	subq.w	#1,d2
CB_loc_8B7272:
	move.w	(a1)+,(a0)+
	move.w	(a1)+,(a0)+
	move.w	#0,(a0)+
	dbf	d2,CB_loc_8B7272
CB_locret_8B727E:
	rts
CB_sub_8B7280:
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8B72D2
	move.w	6(a6),6(a0)
	move.w	4(a6),4(a0)
	move.w	#$3200,$24(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	$26(a6),d0
	move.w	d0,$2E(a0)
	addq.w	#1,$26(a6)
	cmpi.w	#$15,d0
	bne.s	CB_loc_8B72C2
	addq.b	#2,$25(a6)
	clr.w	$26(a6)
CB_loc_8B72C2:
	moveq	#1,d1
	and.w	d0,d1
	lsr.w	#1,d0
	ror.b	#1,d1
	move.b	d0,$36(a0)
	move.b	d1,$38(a0)
CB_locret_8B72D2:
	rts
CB_sub_8B72D4:
	moveq	#2,d0
	and.w	v_framecount,d0
	ror.b	#2,d0
	move.b	d0,5(a6)
	subq.w	#1,$26(a6)
	bpl.s	CB_loc_8B731C
	move.w	#$5A,$26(a6)
	lea	CB_unk_8B7358(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	#$80,5(a6)
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8B731A
	move.w	6(a6),6(a0)
	move.w	#$2E00,$24(a0)
	move.w	a0,$2C(a6)
CB_locret_8B731A:
	rts
CB_loc_8B731C:
	bne.s	CB_locret_8B7326
	addq.b	#2,$25(a6)
	clr.w	$26(a6)
CB_locret_8B7326:
	rts
CB_sub_8B7328:
	moveq	#2,d0
	and.w	v_framecount,d0
	ror.b	#2,d0
	move.b	d0,5(a6)
	subq.w	#1,$26(a6)
	bpl.s	CB_loc_8B7348
	move.w	#6,$26(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
CB_loc_8B7348:
	bne.s	CB_locret_8B734E
	addq.b	#2,$25(a6)
CB_locret_8B734E:
	rts
CB_sub_8B7350:
	clr.w	(CB_Work+$C)
	bra.w	CB_sub_8B7B0A
CB_unk_8B7358:
	dc.b	0
	dc.b	0
	dc.b	6
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	6
	dc.b	$81
CB_sub_8B7360:
	movea.w	(CB_Work+$C),a4
	tst.w	$10(a4)
	bne.w	CB_sub_8B7B0A
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B737A(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B737A:
	dc.w	CB_loc_8B737E-*
	dc.w	CB_loc_8B73C0-*
CB_loc_8B737E:
	move.l	#$37,$10(a6)
	move.w	#$3300,$20(a6)
	move.b	#$E0,4(a6)
	move.b	#$80,5(a6)
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	move.w	#$80,$34(a6)
	move.w	#$80,$36(a6)
	move.w	#$180,$38(a6)
	move.w	#$40,$3A(a6)
	addq.b	#2,$25(a6)
CB_loc_8B73C0:
	moveq	#$FFFFFFF8,d1
	add.w	$C(a4),d1
	move.w	d1,$C(a6)
	move.w	8(a4),d0
	move.w	d0,d1
	subi.w	#$140,d1
	move.w	d1,d3
	asr.w	#2,d1
	sub.w	d1,d0
	move.w	d0,8(a6)
	movea.w	2(a6),a0
	move.b	5(a0),5(a6)
	rts
CB_sub_8B73EA:
	movea.w	(CB_Work+$C),a4
	tst.w	$10(a4)
	bne.w	CB_sub_8B7B0A
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B7404(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B7404:
	dc.w	CB_sub_8B740A-*
	dc.w	CB_sub_8B7422-*
	dc.w	CB_sub_8B7450-*
CB_sub_8B740A:
	move.l	#$900,$10(a6)
	move.w	4(a4),4(a6)
	addi.w	#$400,4(a6)
	addq.b	#2,$25(a6)
CB_sub_8B7422:
	bsr.s	CB_sub_8B7450
	btst	#3,CB_SceneFlags
	bne.s	CB_loc_8B7430
	addq.b	#2,$25(a6)
CB_loc_8B7430:
	tst.b	5(a6)
	beq.s	CB_locret_8B744E
	movea.w	(CB_Work+$18),a0
	move.w	$30(a0),d0
	cmp.w	$3E(a6),d0
	bgt.s	CB_loc_8B7490
	cmp.w	$3C(a6),d0
	ble.s	CB_loc_8B744A+2		; ???
CB_loc_8B744A:
	move.w	d0,$3C(a6)
CB_locret_8B744E:
	rts
CB_sub_8B7450:
	move.b	#$80,5(a6)
	move.w	8(a4),d0
	move.w	d0,8(a6)
	move.w	$C(a4),d1
	move.w	d1,$C(a6)
	sub.w	v_screenposx,d0
	sub.w	v_screenposy,d1
	movem.w	CB_word_8B7496(pc),d2-d5
	add.w	d0,d2
	cmpi.w	#$13F,d2
	cmpi.w	#$13F,d2
	bgt.s	CB_loc_8B7490
	add.w	d0,d3
	ble.s	CB_loc_8B7490
	add.w	d1,d4
	add.w	d1,d5
	movem.w	d2-d5,$38(a6)
	rts
CB_loc_8B7490:
	clr.b	5(a6)
	rts
CB_word_8B7496:
	dc.w	-$30
	dc.w	$30
	dc.w	-$2C
	dc.w	$2C
CB_sub_8B749E:
	movea.w	(CB_Work+$C),a4
	tst.w	$10(a4)
	bne.w	CB_sub_8B7B0A
	bset	#1,$25(a6)
	bne.s	CB_loc_8B74D8
	move.w	4(a4),4(a6)
	subi.w	#$400,4(a6)
	move.b	#$80,5(a6)
	lea	CB_unk_8B74EA(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$3700,$20(a6)
CB_loc_8B74D8:
	move.w	8(a4),d0
	move.w	d0,8(a6)
	move.w	$C(a4),d1
	move.w	d1,$C(a6)
	rts
CB_unk_8B74EA:
	dc.b	0
	dc.b	0
	dc.b	9
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	9
	dc.b	$81
CB_sub_8B74F2:
	movea.w	(CB_Work+$C),a4
	tst.w	$10(a4)
	bne.w	CB_sub_8B7B0A
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B750C(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B750C:
	dc.w	CB_sub_8B7514-*
	dc.w	CB_sub_8B753A-*
	dc.w	CB_sub_8B7572-*
	dc.w	CB_sub_8B7584-*
CB_sub_8B7514:
	move.l	#$900,$10(a6)
	move.w	4(a4),4(a6)
	subi.w	#$800,4(a6)
	move.l	#$13F,$38(a6)
	addq.b	#2,$25(a6)
	move.b	#$80,5(a6)
CB_sub_8B753A:
	btst	#3,CB_SceneFlags
	bne.s	CB_loc_8B7546
	addq.b	#2,$25(a6)
CB_loc_8B7546:
	move.w	(CB_Work+$18),d0
	beq.s	CB_loc_8B7562
	movea.w	d0,a0
	move.w	$30(a0),d0
	move.w	d0,$3C(a6)
	neg.w	d0
	addi.w	#$E0,d0
	move.w	d0,$3E(a6)
	rts
CB_loc_8B7562:
	lea	CB_dword_8B7592(pc),a0
	lea	$38(a6),a1
	move.l	(a0)+,(a1)+
	move.l	(a0),(a1)
	addq.b	#2,$25(a6)
CB_sub_8B7572:
	movea.w	(CB_Work+$0),a0
	cmpi.b	#$A,$25(a0)
	bcc.s	CB_loc_8B7580
	rts
CB_loc_8B7580:
	addq.b	#2,$25(a6)
CB_sub_8B7584:
	move.w	#$DF,d0
	sub.w	v_screenposy,d0
	move.w	d0,$3E(a6)
	rts
CB_dword_8B7592:
	dc.l	$13F
	dc.l	$DF
CB_sub_8B759A:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B75A8(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B75A8:
	dc.w	CB_sub_8B75B0-*
	dc.w	CB_sub_8B75DA-*
	dc.w	CB_sub_8B75FE-*
	dc.w	CB_sub_8B761A-*
CB_sub_8B75B0:
	movea.w	(CB_Work+$C),a4
	move.w	4(a4),4(a6)
	subi.w	#$C00,4(a6)
	move.b	#$80,5(a6)
	lea	CB_unk_8B7622(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$3700,$20(a6)
CB_sub_8B75DA:
	movea.w	(CB_Work+$C),a4
	tst.w	(CB_Work+$12)
	bne.s	CB_loc_8B75EC
	addq.b	#2,$25(a6)
	clr.w	$26(a6)
CB_loc_8B75EC:
	move.w	8(a4),d0
	move.w	d0,8(a6)
	move.w	$C(a4),d1
	move.w	d1,$C(a6)
	rts
CB_sub_8B75FE:
	subq.w	#1,$26(a6)
	bcc.s	CB_loc_8B760A
	move.w	#$2D,$26(a6)
CB_loc_8B760A:
	bne.s	CB_locret_8B7618
	addq.b	#2,$25(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
CB_locret_8B7618:
	rts
CB_sub_8B761A:
	move.w	#$126,d2
	bra.w	CB_sub_8B79F0
CB_unk_8B7622:
	dc.b	0
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	8
	dc.b	$81
CB_sub_8B762A:
	movea.w	(CB_Work+$C),a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B763C(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B763C:
	dc.w	CB_sub_8B7646-*
	dc.w	CB_sub_8B7670-*
	dc.w	CB_sub_8B768E-*
	dc.w	CB_sub_8B76A2-*
	dc.w	CB_sub_8B7B0A-*
CB_sub_8B7646:
	move.w	4(a4),4(a6)
	subi.w	#$1000,4(a6)
	move.b	#$80,5(a6)
	lea	CB_unk_8B7732(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$3700,$20(a6)
	addq.b	#2,$25(a6)
CB_sub_8B7670:
	move.w	8(a4),d0
	move.w	d0,8(a6)
	move.w	$C(a4),d1
	move.w	d1,$C(a6)
	cmpi.b	#8,$25(a4)
	bne.s	CB_locret_8B768C
	addq.b	#2,$25(a6)
CB_locret_8B768C:
	rts
CB_sub_8B768E:
	moveq	#$38,d0
	add.w	$C(a6),d0
	move.w	d0,$1C(a6)
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
	rts
CB_sub_8B76A2:
	subq.w	#1,$26(a6)
	bpl.s	CB_loc_8B76AE
	move.w	#$B4,$26(a6)
CB_loc_8B76AE:
	bne.s	CB_loc_8B76B4
	addq.b	#2,$25(a6)
CB_loc_8B76B4:
	bsr.w	CB_sub_8B2F92
	moveq	#3,d0
	and.w	v_framecount,d0
	bne.s	CB_loc_8B771E
	moveq	#8,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B771E
	move.w	#$3800,6(a0)
	move.w	#$810A,$24(a0)
	move.b	4(a6),4(a0)
	move.w	8(a6),8(a0)
	move.w	$1C(a6),$C(a0)
	clr.l	$18(a0)
	clr.l	$1C(a0)
	clr.w	$28(a0)
	move.w	#$E000,$2A(a0)
	jsr	RandomNumber
	eori.w	#$A5A5,d0
	asr.b	#3,d0
	ext.w	d0
	move.w	d0,d1
	add.w	d0,d0
	add.w	d1,d0
	add.w	d0,8(a0)
	moveq	#$E,d0
	and.w	v_framecount,d0
	lsr.w	#1,d0
	add.w	d0,$C(a0)
CB_loc_8B771E:
	tst.w	(CB_Work+$C)
	bne.s	CB_locret_8B7730
	moveq	#2,d0
	and.w	v_framecount,d0
	ror.b	#2,d0
	move.b	d0,5(a6)
CB_locret_8B7730:
	rts
CB_unk_8B7732:
	dc.b	0
	dc.b	0
	dc.b	$13
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$13
	dc.b	$81
CB_sub_8B773A:
	movea.w	(CB_Work+$C),a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B7756(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	tst.b	$25(a6)
	bmi.w	CB_sub_8B7B0A
	rts
CB_off_8B7756:
	dc.w	CB_loc_8B7764-*
	dc.w	CB_loc_8B779A-*
	dc.w	CB_loc_8B77D6-*
	dc.w	CB_loc_8B781E-*
	dc.w	CB_loc_8B786C-*
	dc.w	CB_loc_8B78BA-*
	dc.w	CB_loc_8B78E2-*
CB_loc_8B7764:
	move.w	a6,(CB_Work+$E)
	move.w	4(a4),4(a6)
	subi.w	#$1000,4(a6)
	move.b	#$80,5(a6)
	clr.w	$28(a6)
	move.w	#$3700,$20(a6)
CB_loc_8B7784:
	move.b	#2,$25(a6)
	lea	CB_unk_9D3776,a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
CB_loc_8B779A:
	move.w	8(a4),d0
	move.w	d0,8(a6)
	move.w	$C(a4),d1
	move.w	d1,$C(a6)
	tst.w	(CB_Work+$12)
	beq.w	CB_loc_8B7868
	tst.w	(CB_Work+$14)
	bne.s	CB_loc_8B77CC
	movea.w	CB_PlayerPointer,a0
	movea.w	CB_PartnerPointer,a1
	move.w	$30(a0),d0
	or.w	$30(a1),d0
	bne.s	CB_loc_8B7814
	rts
CB_loc_8B77CC:
	clr.w	$26(a6)
	move.b	#4,$25(a6)
CB_loc_8B77D6:
	tst.w	(CB_Work+$12)
	beq.w	CB_loc_8B7868
	tst.w	(CB_Work+$14)
	beq.s	CB_loc_8B7784
	lea	CB_unk_9D36E6,a1
	lea	CB_off_9D3704,a0
	jsr	CB_sub_9D1F6C
	beq.s	CB_loc_8B7802
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
CB_loc_8B7802:
	move.w	8(a4),d0
	move.w	d0,8(a6)
	move.w	$C(a4),d1
	move.w	d1,$C(a6)
	rts
CB_loc_8B7814:
	clr.w	$26(a6)
	move.b	#6,$25(a6)
CB_loc_8B781E:
	tst.w	(CB_Work+$12)
	beq.s	CB_loc_8B7868
	movea.w	CB_PlayerPointer,a0
	movea.w	CB_PartnerPointer,a1
	move.w	$30(a0),d0
	or.w	$30(a1),d0
	beq.w	CB_loc_8B7784
	lea	CB_unk_9D36F0,a1
	lea	CB_off_9D3704,a0
	jsr	CB_sub_9D1F6C
	beq.s	CB_loc_8B7856
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
CB_loc_8B7856:
	move.w	8(a4),d0
	move.w	d0,8(a6)
	move.w	$C(a4),d1
	move.w	d1,$C(a6)
	rts
CB_loc_8B7868:
	addq.b	#2,$25(a6)
CB_loc_8B786C:
	cmpi.b	#8,$25(a4)
	beq.s	CB_loc_8B7894
	lea	CB_unk_9D36FA,a1
	lea	CB_off_9D3704,a0
	jsr	CB_sub_9D1F6C
	beq.s	CB_locret_8B7892
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
CB_locret_8B7892:
	rts
CB_loc_8B7894:
	move.w	#$18,$26(a6)
	move.b	4(a4),4(a6)
	addi.w	#$400,4(a6)
	lea	CB_unk_9D377E,a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	addq.b	#2,$25(a6)
CB_loc_8B78BA:
	tst.w	$10(a4)
	beq.s	CB_locret_8B78CA
	subq.w	#2,$C(a6)
	subq.w	#1,$26(a6)
	beq.s	CB_loc_8B78CC
CB_locret_8B78CA:
	rts
CB_loc_8B78CC:
	move.b	#2,$10(a6)
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	addq.b	#2,$25(a6)
CB_loc_8B78E2:
	subq.w	#5,$3C(a6)
	subq.w	#5,$3E(a6)
	subq.w	#2,$C(a6)
	bpl.s	CB_locret_8B7906
	movea.w	(CB_Work+$0),a4
	tst.b	$29(a4)
	bne.s	CB_loc_8B7902
	move.b	#$80,$29(a4)
	cmp.w	d0,d0
CB_loc_8B7902:
	st	$25(a6)
CB_locret_8B7906:
	rts
CB_sub_8B7908:
	movea.w	(CB_Work+$C),a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B791A(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B791A:
	dc.w	CB_sub_8B7920-*
	dc.w	CB_sub_8B7950-*
	dc.w	CB_sub_8B79E4-*
CB_sub_8B7920:
	move.w	4(a4),4(a6)
	subi.w	#$1400,4(a6)
	move.b	#$80,5(a6)
	lea	CB_unk_8B79E8(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$3700,$20(a6)
	move.w	#$E10,$22(a6)
	addq.b	#2,$25(a6)
CB_sub_8B7950:
	move.w	8(a4),d0
	move.w	d0,8(a6)
	moveq	#$FFFFFFFC,d1
	add.w	$C(a4),d1
	move.w	d1,$C(a6)
	tst.w	(CB_Work+$12)
	bne.s	CB_loc_8B7972
	addq.b	#2,$25(a6)
	clr.w	$26(a6)
	rts
CB_loc_8B7972:
	tst.w	(CB_Work+$16)
	beq.s	CB_loc_8B797A
	rts
CB_loc_8B797A:
	movea.w	CB_PlayerPointer,a0
	jsr CB_OverlapBounce
	bcs.s	CB_loc_8B7996
	movea.w	CB_PartnerPointer,a0
	jsr CB_OverlapBounce
	bcs.s	CB_loc_8B7996
	tst.w	(CB_Work+$14)
	bgt.s	CB_loc_8B79D2
	rts
CB_loc_8B7996:
	btst	#4,$25(a0)
	bne.s	CB_loc_8B79A6
	moveq	#1,d0
	jmp	CB_Hurt
CB_loc_8B79A6:
	tst.w	(CB_Work+$14)
	bgt.s	CB_loc_8B79D2
	moveq	#$40,d0
	jsr	CB_Sound
	move.w	#$3C,(CB_Work+$14)
	subq.w	#1,(CB_Work+$12)
	bgt.s	CB_loc_8B79D2
	clr.w	(CB_Work+$12)
	move.w	CB_CameraProxy,d0
	move.w	d0,(CB_CameraProxy+8)
	move.w	d0,(CB_CameraProxy+$A)
	rts
CB_loc_8B79D2:
	subq.w	#1,(CB_Work+$14)
	btst	#0,(CB_Work+$15)
	beq.w	CB_sub_8B88E6
	bra.w	CB_sub_8B886E
CB_sub_8B79E4:
	bra.w	CB_sub_8B7FD8
CB_unk_8B79E8:
	dc.b	4
	dc.b	0
	dc.b	1
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	1
	dc.b	$81
CB_sub_8B79F0:
	addi.l	#$3000,$1C(a6)
	jsr	CB_Move
	move.w	8(a6),d0
	move.w	$C(a6),d1
	cmp.w	d2,d1
	bcc.w	CB_sub_8B7B0A
	rts
CB_sub_8B7A0E:
	movea.w	(CB_Work+$C),a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B7A20(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B7A20:
	dc.w	CB_sub_8B7A2C-*
	dc.w	CB_sub_8B7A56-*
	dc.w	CB_sub_8B7A76-*
	dc.w	CB_sub_8B7A92-*
	dc.w	CB_sub_8B7A76-*
	dc.w	CB_sub_8B7AEA-*
CB_sub_8B7A2C:
	move.w	4(a4),4(a6)
	subi.w	#$1400,4(a6)
	move.b	#$80,5(a6)
	lea	CB_unk_8B7AF2(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$3700,$20(a6)
	addq.b	#2,$25(a6)
CB_sub_8B7A56:
	move.w	8(a4),d0
	move.w	d0,8(a6)
	move.w	$C(a4),d1
	move.w	d1,$C(a6)
	tst.w	(CB_Work+$12)
	bne.s	CB_locret_8B7A74
	addq.b	#2,$25(a6)
	clr.w	$26(a6)
CB_locret_8B7A74:
	rts
CB_sub_8B7A76:
	subq.w	#1,$26(a6)
	bpl.s	CB_loc_8B7A82
	move.w	#$3C,$26(a6)
CB_loc_8B7A82:
	bne.s	CB_locret_8B7A90
	clr.l	$18(a6)
	clr.l	$1C(a6)
	addq.b	#2,$25(a6)
CB_locret_8B7A90:
	rts
CB_sub_8B7A92:
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8B7AE8
	move.w	4(a6),4(a0)
	move.w	6(a6),6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	lea	CB_unk_8B7B02(pc),a1
	move.l	a1,$10(a0)
	move.b	#1,$10(a0)
	clr.l	$18(a0)
	clr.l	$1C(a0)
	move.w	$20(a6),$20(a0)
	move.w	$24(a6),$24(a0)
	addq.b	#4,$25(a0)
	addq.l	#8,$10(a6)
	move.w	#$1E,$26(a6)
	addq.b	#2,$25(a6)
CB_locret_8B7AE8:
	rts
CB_sub_8B7AEA:
	move.w	#$110,d2
	bra.w	CB_sub_8B79F0
CB_unk_8B7AF2:
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	3
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	3
	dc.b	$80
CB_unk_8B7B02:
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	3
	dc.b	$81
CB_sub_8B7B0A:
	jsr	CB_Delete
	rts
CB_sub_8B7B12:
	movea.w	(CB_Work+$C),a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B7B24(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B7B24:
	dc.w	CB_sub_8B7BBC-*
	dc.w	CB_sub_8B7BEC-*
	dc.w	CB_sub_8B7B30-*
	dc.w	CB_sub_8B7B6C-*
	dc.w	CB_sub_8B7BA8-*
	dc.w	CB_sub_8B7B0A-*
CB_sub_8B7B30:
	clr.b	$2E(a6)
	clr.l	$1C(a6)
	move.l	#$4000,$18(a6)
	cmpi.w	#$A0,$14(a6)
	bcs.s	CB_loc_8B7B4C
	neg.l	$18(a6)
CB_loc_8B7B4C:
	bset	#7,5(a6)
	subi.w	#$800,4(a6)
	lea	CB_unk_9D34B4,a0
	move.w	#$3C,d0
	moveq	#$B,d1
	jsr CB_QueuePalette
	addq.b	#2,$25(a6)
CB_sub_8B7B6C:
	bsr.w	CB_sub_8B7C0C
	addi.l	#$1C00,$1C(a6)
	jsr	CB_Move
	moveq	#$D,d1
	move.w	8(a6),d0
	add.w	$C(a6),d1
	cmpi.w	#$E0,d1
	bcs.s	CB_loc_8B7B9C
	move.l	$1C(a6),d0
	asr.l	#4,d0
	neg.l	$1C(a6)
	add.l	d0,$1C(a6)
CB_loc_8B7B9C:
	addq.b	#3,$2E(a6)
	bcc.s	CB_locret_8B7BA6
	addq.b	#2,$25(a6)
CB_locret_8B7BA6:
	rts
CB_sub_8B7BA8:
	moveq	#$31,d0
	jsr	CB_Sound
	move.b	#5,$12(a6)
	addq.b	#2,$25(a6)
	rts
CB_sub_8B7BBC:
	move.w	a6,(CB_Work+$10)
	move.w	4(a4),4(a6)
	subi.w	#$1800,4(a6)
	move.b	#$80,5(a6)
	move.l	#$37,$10(a6)
	move.w	CB_word_8B7C34(pc),$20(a6)
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
	clr.w	$28(a6)
CB_sub_8B7BEC:
	move.w	8(a4),d0
	move.w	d0,8(a6)
	move.w	$C(a4),d1
	move.w	d1,$C(a6)
	tst.w	(CB_Work+$12)
	bne.s	CB_loc_8B7C06
	addq.b	#2,$25(a6)
CB_loc_8B7C06:
	bchg	#7,5(a6)
CB_sub_8B7C0C:
	subq.b	#1,$26(a6)
	bcc.s	CB_locret_8B7C32
	move.b	#4,$26(a6)
	moveq	#0,d0
CB_loc_8B7C1A:
	move.b	$27(a6),d0
	move.w	CB_word_8B7C34(pc,d0.w),d1
	bpl.s	CB_loc_8B7C2A
	clr.b	$27(a6)
	bra.s	CB_loc_8B7C1A
CB_loc_8B7C2A:
	move.w	d1,$20(a6)
	addq.b	#2,$27(a6)
CB_locret_8B7C32:
	rts
CB_word_8B7C34:
	dc.w	$1C00
	dc.w	$1D00
	dc.w	$1E00
	dc.w	$1F00
	dc.w	$2000
	dc.w	$2100
	dc.w	$2200
	dc.w	$2101
	dc.w	$2001
	dc.w	$1F01
	dc.w	$1E01
	dc.w	$1D01
	dc.w	$FFFF
CB_sub_8B7C4E:
	tst.w	(CB_Work+$12)
	beq.w	CB_sub_8B7B0A
	movea.w	$2A(a6),a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B7C68(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B7C68:
	dc.w	CB_loc_8B7C78-*
	dc.w	CB_loc_8B7CBA-*
	dc.w	CB_loc_8B7CBA-*
	dc.w	CB_loc_8B7CBA-*
	dc.w	CB_loc_8B7C82-*
	dc.w	CB_loc_8B7CAC-*
	dc.w	CB_loc_8B7CAC-*
	dc.w	CB_loc_8B7CAC-*
CB_loc_8B7C78:
	move.l	#(CB_Work+$1A),$10(a6)
	bra.s	CB_loc_8B7C8A
CB_loc_8B7C82:
	move.l	#(CB_Work+$36),$10(a6)
CB_loc_8B7C8A:
	move.w	#$3700,$20(a6)
	move.b	#1,$10(a6)
	move.w	4(a4),4(a6)
	addi.w	#$400,4(a6)
	clr.b	5(a6)
	addq.b	#2,$25(a6)
	rts
CB_loc_8B7CAC:
	cmpi.b	#4,$25(a4)
	bgt.s	CB_loc_8B7CC8
	clr.b	5(a6)
	rts
CB_loc_8B7CBA:
	cmpi.b	#2,$25(a4)
	bgt.s	CB_loc_8B7CC8
	clr.b	5(a6)
	rts
CB_loc_8B7CC8:
	moveq	#0,d0
	moveq	#0,d1
	moveq	#0,d2
	moveq	#0,d3
	move.w	8(a4),d0
	move.w	$C(a4),d1
	move.w	$30(a4),d2
	move.w	$32(a4),d3
	move.w	d2,8(a6)
	move.w	d3,$C(a6)
	sub.w	d2,d0
	sub.w	d3,d1
	swap	d0
	swap	d1
	asr.l	#3,d0
	asr.l	#3,d1
	moveq	#0,d2
	moveq	#0,d3
	movea.w	$12(a6),a0
	moveq	#6,d6
CB_loc_8B7CFE:
	swap	d3
	move.b	d3,(a0)+
	swap	d3
	swap	d2
	move.b	d2,(a0)+
	swap	d2
	move.w	#$1700,(a0)+
	add.l	d0,d2
	add.l	d1,d3
	dbf	d6,CB_loc_8B7CFE
	ori.b	#$80,-(a0)
	move.b	#$80,5(a6)
	rts
CB_sub_8B7D22:
	movea.w	(CB_Work+$C),a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B7D56(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_sub_8B7D34:
	tst.w	(CB_Work+$12)
	bne.s	CB_locret_8B7D54
	cmpi.b	#4,$25(a6)
	bne.s	CB_loc_8B7D46
	addq.l	#4,$10(a6)
CB_loc_8B7D46:
	move.b	#$10,$25(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
CB_locret_8B7D54:
	rts
CB_off_8B7D56:
	dc.w	CB_loc_8B7D80-*
	dc.w	CB_loc_8B7E02-*
	dc.w	CB_loc_8B7E4E-*
	dc.w	CB_loc_8B7EEA-*
	dc.w	CB_loc_8B7F22-*
	dc.w	CB_loc_8B7F64-*
	dc.w	CB_loc_8B7F06-*
	dc.w	CB_loc_8B7D76-*
	dc.w	CB_sub_8B7FD8-*
	dc.w	CB_sub_8B7FA2-*
	dc.w	CB_sub_8B7FA2-*
	dc.w	CB_sub_8B7D6E-*
CB_sub_8B7D6E:
	move.w	#$F0,d2
	bra.w	CB_sub_8B79F0
CB_loc_8B7D76:
	move.b	#4,$25(a6)
	bra.w	CB_loc_8B7E4E
CB_loc_8B7D80:
	move.w	4(a4),4(a6)
	subi.w	#$2000,4(a6)
	move.b	#$80,5(a6)
	lea	CB_unk_9D37A8,a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$3701,$20(a6)
	clr.w	$26(a6)
	move.w	#$808,$22(a6)
	moveq	#$24,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	addq.w	#8,d0
	subq.w	#6,d1
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	tst.w	(CB_Work+$16)
	bne.s	CB_loc_8B7DFE
	moveq	#6,d0
	jsr	CB_Allocate
	bpl.s	CB_loc_8B7DE4
	rts
CB_loc_8B7DE4:
	move.w	6(a6),6(a0)
	move.w	#$2C08,$24(a0)
	move.w	a6,$2A(a0)
	move.w	#$1E,$2E(a6)
	addq.b	#2,$25(a6)
CB_loc_8B7DFE:
	bra.w	CB_sub_8B7D34
CB_loc_8B7E02:
	moveq	#$24,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	addq.w	#8,d0
	subq.w	#6,d1
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	lea	CB_unk_9D3786,a1
	lea	CB_off_9D3790,a0
	jsr	CB_sub_9D1F6C
	beq.s	CB_loc_8B7E40
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
CB_loc_8B7E40:
	subq.w	#1,$2E(a6)
	bne.s	CB_loc_8B7E4A
	addq.b	#2,$25(a6)
CB_loc_8B7E4A:
	bra.w	CB_sub_8B7D34
CB_loc_8B7E4E:
	moveq	#$24,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	addq.w	#8,d0
	subq.w	#6,d1
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	lea	CB_unk_9D3786,a1
	lea	CB_off_9D3790,a0
	jsr	CB_sub_9D1F6C
	beq.s	CB_loc_8B7E8C
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
CB_loc_8B7E8C:
	subq.w	#1,$2E(a6)
	bpl.s	CB_loc_8B7EA4
	move.w	#$3701,$20(a6)
	moveq	#6,d0
	and.w	v_mm_time,d0
	move.w	CB_word_8B7EE2(pc,d0.w),$2E(a6)
CB_loc_8B7EA4:
	bne.s	CB_loc_8B7EDE
	addq.b	#2,$25(a6)
	move.w	#8,$18(a6)
	move.w	#2,$1A(a6)
	move.w	#$40,$38(a6)
	move.w	#$FFFA,$1C(a6)
	move.w	#1,$1E(a6)
	move.w	#0,$3A(a6)
	move.w	#0,$34(a6)
	move.w	#$FFFE,$36(a6)
	addq.l	#4,$10(a6)
CB_loc_8B7EDE:
	bra.w	CB_sub_8B7D34
CB_word_8B7EE2:
	dc.w	$77
	dc.w	$B3
	dc.w	$B3
	dc.w	$3B
CB_loc_8B7EEA:
	moveq	#$24,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	bsr.w	CB_sub_8B826A
	bra.w	CB_sub_8B7D34
CB_loc_8B7F06:
	moveq	#$24,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	bsr.w	CB_sub_8B82B8
	bra.w	CB_sub_8B7D34
CB_loc_8B7F22:
	subq.w	#1,$2E(a6)
	bpl.s	CB_loc_8B7F3A
	move.w	#$3700,$20(a6)
	moveq	#6,d0
	and.w	v_mm_time,d0
	move.w	CB_word_8B7F5C(pc,d0.w),$2E(a6)
CB_loc_8B7F3A:
	bne.s	CB_loc_8B7F40
	addq.b	#2,$25(a6)
CB_loc_8B7F40:
	moveq	#$24,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	bsr.w	CB_sub_8B81FC
	bra.w	CB_sub_8B7D34
CB_word_8B7F5C:
	dc.w	$D1
	dc.w	$D1
	dc.w	$B3
	dc.w	$EF
CB_loc_8B7F64:
	tst.b	$35(a6)
	bne.s	CB_loc_8B7F86
	move.w	#$FFFE,$1A(a6)
	move.w	#8,$38(a6)
	move.w	#$FFFF,$1E(a6)
	move.w	#$FFFA,$3A(a6)
	addq.b	#2,$25(a6)
CB_loc_8B7F86:
	moveq	#$24,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	bsr.w	CB_sub_8B81FC
	bra.w	CB_sub_8B7D34
CB_sub_8B7FA2:
	addi.l	#$2000,$1C(a6)
	jsr	CB_Move
	moveq	#$14,d1
	move.w	8(a6),d0
	add.w	$C(a6),d1
	cmpi.w	#$E0,d1
	bcs.s	CB_locret_8B7FD6
	move.l	$1C(a6),d0
	asr.l	#2,d0
	neg.l	$1C(a6)
	add.l	$1C(a6),d0
	move.l	d0,$1C(a6)
	addq.b	#2,$25(a6)
CB_locret_8B7FD6:
	rts
CB_sub_8B7FD8:
	addq.w	#4,6(a6)
	move.w	#$800A,$24(a6)
	rts
CB_sub_8B7FE4:
	movea.w	(CB_Work+$C),a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B7FF6(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B7FF6:
	dc.w	CB_loc_8B8034-*
	dc.w	CB_sub_8B80B4-*
	dc.w	CB_loc_8B814A-*
	dc.w	CB_loc_8B8182-*
	dc.w	CB_loc_8B81BC-*
	dc.w	CB_loc_8B8166-*
	dc.w	CB_loc_8B8014-*
	dc.w	CB_sub_8B7FD8-*
	dc.w	CB_sub_8B7FA2-*
	dc.w	CB_sub_8B7FA2-*
	dc.w	CB_sub_8B800C-*
CB_sub_8B800C:
	move.w	#$F0,d2
	bra.w	CB_sub_8B79F0
CB_loc_8B8014:
	move.b	#2,$25(a6)
	bra.w	CB_sub_8B80B4
CB_sub_8B801E:
	tst.w	(CB_Work+$12)
	bne.s	CB_locret_8B8032
	move.b	#$E,$25(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
CB_locret_8B8032:
	rts
CB_loc_8B8034:
	move.w	4(a4),4(a6)
	subi.w	#$2000,4(a6)
	move.b	#$80,5(a6)
	lea	CB_unk_9D37A8,a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$3700,$20(a6)
	clr.w	$26(a6)
	move.w	#$808,$22(a6)
	moveq	#$FFFFFFDC,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	subq.w	#8,d0
	subq.w	#6,d1
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	tst.w	(CB_Work+$16)
	bne.s	CB_loc_8B80B0
	moveq	#6,d0
	jsr	CB_Allocate
	bpl.s	CB_loc_8B8098
	rts
CB_loc_8B8098:
	move.w	6(a6),6(a0)
	move.w	#$2C00,$24(a0)
	move.w	a6,$2A(a0)
	clr.w	$2E(a6)
	addq.b	#2,$25(a6)
CB_loc_8B80B0:
	bra.w	CB_sub_8B801E
CB_sub_8B80B4:
	moveq	#$FFFFFFDC,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	subq.w	#8,d0
	subq.w	#6,d1
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	lea	CB_unk_9D3786,a1
	lea	CB_off_9D3790,a0
	jsr	CB_sub_9D1F6C
	beq.s	CB_loc_8B80F2
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
CB_loc_8B80F2:
	subq.w	#1,$2E(a6)
	bpl.s	CB_loc_8B8104
	moveq	#6,d0
	and.w	v_mm_time,d0
	move.w	CB_word_8B8142(pc,d0.w),$2E(a6)
CB_loc_8B8104:
	bne.s	CB_loc_8B813E
	addq.b	#2,$25(a6)
	move.w	#$FFF8,$18(a6)
	move.w	#$FFFE,$1A(a6)
	move.w	#$FFC0,$38(a6)
	move.w	#$FFFA,$1C(a6)
	move.w	#1,$1E(a6)
	move.w	#0,$3A(a6)
	move.w	#$80,$34(a6)
	move.w	#2,$36(a6)
	addq.l	#4,$10(a6)
CB_loc_8B813E:
	bra.w	CB_sub_8B801E
CB_word_8B8142:
	dc.w	$77
	dc.w	$B3
	dc.w	$B3
	dc.w	$3B
CB_loc_8B814A:
	moveq	#$FFFFFFDC,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	bsr.w	CB_sub_8B826A
	bra.w	CB_sub_8B801E
CB_loc_8B8166:
	moveq	#$FFFFFFDC,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	bsr.w	CB_sub_8B82B8
	bra.w	CB_sub_8B801E
CB_loc_8B8182:
	subq.w	#1,$2E(a6)
	bpl.s	CB_loc_8B8194
	moveq	#6,d0
	and.w	v_mm_time,d0
	move.w	CB_word_8B81B4(pc,d0.w),$2E(a6)
CB_loc_8B8194:
	bne.s	CB_loc_8B819A
	addq.b	#2,$25(a6)
CB_loc_8B819A:
	moveq	#$FFFFFFDC,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	bsr.s	CB_sub_8B81FC
	bra.w	CB_sub_8B801E
CB_word_8B81B4:
	dc.w	$D1
	dc.w	$D1
	dc.w	$B3
	dc.w	$EF
CB_loc_8B81BC:
	move.b	#$80,d0
	cmp.b	$35(a6),d0
	bne.s	CB_loc_8B81E2
	addq.b	#2,$25(a6)
	move.w	#2,$1A(a6)
	move.w	#$FFF8,$38(a6)
	move.w	#$FFFF,$1E(a6)
	move.w	#$FFFA,$3A(a6)
CB_loc_8B81E2:
	moveq	#$FFFFFFDC,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	bsr.s	CB_sub_8B81FC
	bra.w	CB_sub_8B801E
CB_sub_8B81FC:
	move.w	d0,d3
	move.w	d1,d4
	move.w	$34(a6),d0
	move.w	$36(a6),d1
	add.w	d1,d0
	move.w	d0,$34(a6)
	moveq	#0,d2
	move.b	$35(a6),d2
	jsr	CB_Sine
	asr.w	#8,d0
	asr.w	#8,d1
	add.w	d3,d0
	add.w	d4,d1
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	addi.b	#$10,d2
	andi.w	#$E0,d2
	lsr.w	#4,d2
	lea	CB_off_9D3798,a0
	adda.w	d2,a0
	adda.w	(a0),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	movea.w	CB_PlayerPointer,a0
	jsr	CB_CheckCollision
	bcs.s	CB_loc_8B8260
	movea.w	CB_PartnerPointer,a0
	jsr	CB_CheckCollision
	bcc.s	CB_locret_8B8268
CB_loc_8B8260:
	moveq	#1,d0
	jmp	CB_Hurt
CB_locret_8B8268:
	rts
CB_sub_8B826A:
	move.w	$1E(a6),d2
	beq.s	CB_loc_8B828C
	add.w	$1C(a6),d2
	move.w	d2,$1C(a6)
	move.w	$3A(a6),d3
	cmp.w	d2,d3
	bne.s	CB_loc_8B8284
	clr.w	$1E(a6)
CB_loc_8B8284:
	add.w	d2,d1
	move.w	d1,$C(a6)
	rts
CB_loc_8B828C:
	move.w	$18(a6),d2
	add.w	$1A(a6),d2
	move.w	d2,$18(a6)
	move.w	$38(a6),d3
	cmp.w	d2,d3
	bne.s	CB_loc_8B82B0
	addq.b	#2,$25(a6)
	clr.w	$26(a6)
	clr.w	$2E(a6)
	neg.w	$1A(a6)
CB_loc_8B82B0:
	add.w	d2,d0
	move.w	d0,8(a6)
	rts
CB_sub_8B82B8:
	move.w	$1A(a6),d2
	beq.s	CB_loc_8B82DA
	add.w	$18(a6),d2
	move.w	d2,$18(a6)
	move.w	$38(a6),d3
	cmp.w	d2,d3
	bne.s	CB_loc_8B82D2
	clr.w	$1A(a6)
CB_loc_8B82D2:
	add.w	d2,d0
	move.w	d0,8(a6)
	rts
CB_loc_8B82DA:
	move.w	$1C(a6),d2
	add.w	$1E(a6),d2
	move.w	d2,$1C(a6)
	move.w	$3A(a6),d3
	cmp.w	d2,d3
	bne.s	CB_loc_8B82FE
	addq.b	#2,$25(a6)
	clr.w	$26(a6)
	clr.w	$2E(a6)
	neg.w	$1E(a6)
CB_loc_8B82FE:
	add.w	d2,d1
	move.w	d1,$C(a6)
	rts
CB_sub_8B8306:
	move.w	(CB_Work+$C),d0
	movea.w	d0,a4
	bset	#1,$25(a6)
	bne.s	CB_loc_8B833A
	move.w	4(a4),4(a6)
	addi.w	#$800,4(a6)
	move.b	#$80,5(a6)
	lea	CB_unk_8B8356(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$3700,$20(a6)
CB_loc_8B833A:
	move.w	8(a4),d0
	move.w	d0,8(a6)
	move.w	$C(a4),d1
	move.w	d1,$C(a6)
	cmpi.b	#$C,$25(a4)
	beq.w	CB_sub_8B7B0A
	rts
CB_unk_8B8356:
	dc.b	0
	dc.b	0
	dc.b	7
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	7
	dc.b	$81
CB_sub_8B835E:
	tst.w	(CB_Work+$12)
	beq.w	CB_sub_8B7B0A
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B8374(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B8374:
	dc.w	CB_loc_8B8382-*
	dc.w	CB_loc_8B83B2-*
	dc.w	CB_sub_8B7B0A-*
	dc.w	CB_sub_8B7B0A-*
	dc.w	CB_sub_8B7B0A-*
	dc.w	CB_sub_8B7B0A-*
	dc.w	CB_sub_8B7B0A-*
CB_loc_8B8382:
	move.l	#$305,$10(a6)
	move.w	#$6080,4(a6)
	move.w	#$203,$20(a6)
	moveq	#$10,d0
	add.b	$22(a1),d0
	andi.w	#$E0,d0
	lsr.w	#3,d0
	movem.w	CB_word_8B83DE(pc,d0.w),d1-d2
	movem.w	d1-d2,$18(a6)
	addq.b	#2,$25(a6)
CB_loc_8B83B2:
	movea.w	$2A(a6),a1
	lea	$38(a1),a0
	move.l	(a0),$38(a6)
	move.l	(a0)+,$34(a6)
	move.l	(a0),$3C(a6)
	move.l	(a0),$30(a6)
	lea	$30(a6),a0
	movem.w	$18(a6),d1-d2
	add.w	d1,(a0)+
	add.w	d2,(a0)+
	add.w	d1,(a0)+
	add.w	d2,(a0)
	rts
CB_word_8B83DE:
	dc.w	0 
	dc.w	2
	dc.w	0
	dc.w	2
	dc.w	2
	dc.w	0
	dc.w	0
	dc.w	2
	dc.w	0
	dc.w	2
	dc.w	0
	dc.w	2
	dc.w	2
	dc.w	0
	dc.w	0
	dc.w	2
CB_sub_8B83FE:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B840C(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B840C:
	dc.w	CB_loc_8B8410-*
	dc.w	CB_loc_8B8436-*
CB_loc_8B8410:
	move.w	$30(a6),d0
	addq.w	#1,d0
	lsr.w	#1,d0
	move.w	d0,$34(a6)
	move.w	$32(a6),d0
	addq.w	#1,d0
	lsr.w	#1,d0
	move.w	d0,$36(a6)
	subi.w	#$1000,4(a6)
	clr.b	5(a6)
	addq.b	#2,$25(a6)
CB_loc_8B8436:
	subq.w	#1,$26(a6)
	ble.w	CB_sub_8B7B0A
	moveq	#7,d0
	and.w	$26(a6),d0
	bne.s	CB_locret_8B8490
	moveq	#8,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8B8490
	move.w	#$3800,6(a0)
	move.w	#$8002,$24(a0)
	move.b	4(a6),4(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	jsr	RandomNumber
	move.w	d0,d1
	rol.w	#3,d1
	and.w	$30(a6),d0
	and.w	$32(a6),d1
	sub.w	$34(a6),d0
	sub.w	$36(a6),d1
	add.w	d0,8(a0)
	add.w	d1,$C(a0)
CB_locret_8B8490:
	rts
CB_sub_8B8492:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B84A0(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B84A0:
	dc.w	CB_loc_8B84CE-*
	dc.w	CB_loc_8B854C-*
	dc.w	CB_loc_8B8530-*
	dc.w	CB_loc_8B8566-*
	dc.w	CB_loc_8B8590-*
	dc.w	CB_sub_8B7B0A-*
CB_byte_8B84AC:
	dc.b	$D4
	dc.b	$E2
	dc.b	$EC
	dc.b	$F0
	dc.b	$FC
	dc.b	$FC
	dc.b	$FC
	dc.b	0
	dc.b	$C
	dc.b	$C
	dc.b	$12
	dc.b	0
CB_unk_8B84B8:
	dc.b	$16
	dc.b	$15
	dc.b	$14
	dc.b	$13
	dc.b	$12
	dc.b	$11
	dc.b	$10
	dc.b	$F
	dc.b	$E
	dc.b	$D
	dc.b	$C
	dc.b	$B
	dc.b	$A
	dc.b	9
	dc.b	8
	dc.b	7
	dc.b	6
	dc.b	5
	dc.b	4
	dc.b	3
	dc.b	2
	dc.b	1
CB_loc_8B84CE:
	subi.w	#$800,4(a6)
	move.b	#$80,5(a6)
	move.l	#$400,$10(a6)
	move.w	#$501,$20(a6)
	move.l	#$2000,$18(a6)
	tst.b	$38(a6)
	beq.s	CB_loc_8B84FA
	neg.l	$18(a6)
CB_loc_8B84FA:
	clr.l	$1C(a6)
	move.b	#0,$37(a6)
	move.b	#0,$39(a6)
	move.w	#$100,$3E(a6)
	moveq	#0,d0
	move.b	$36(a6),d0
	move.b	CB_byte_8B84AC(pc,d0.w),d1
	ext.w	d1
	move.w	d1,$28(a6)
	move.b	#3,$26(a6)
	move.w	$2E(a6),$30(a6)
	addq.b	#2,$25(a6)
CB_loc_8B8530:
	subq.b	#1,$26(a6)
	bne.s	CB_loc_8B8548
	move.w	$2E(a6),d0
	lea	CB_unk_8B84B8(pc),a0
	move.b	(a0,d0.w),$26(a6)
	addq.b	#2,$25(a6)
CB_loc_8B8548:
	bra.w	CB_sub_8BA7DE
CB_loc_8B854C:
	subq.b	#1,$26(a6)
	bne.s	CB_loc_8B8562
	move.b	#2,$21(a6)
	move.b	#6,$26(a6)
	addq.b	#2,$25(a6)
CB_loc_8B8562:
	bra.w	CB_sub_8BA7DE
CB_loc_8B8566:
	subq.b	#1,$26(a6)
	bne.w	CB_sub_8BA7DE
	move.w	$2E(a6),d0
	move.b	CB_byte_8B85BA(pc,d0.w),d2
	jsr	CB_Sine
	ext.l	d0
	ext.l	d1
	lsl.l	#4,d0
	lsl.l	#4,d1
	move.l	d0,$18(a6)
	move.l	d1,$1C(a6)
	addq.b	#2,$25(a6)
CB_loc_8B8590:
	bchg	#7,5(a6)
	addi.l	#$E00,$1C(a6)
	jsr	CB_Move
	move.w	$C(a6),d0
	add.w	$28(a6),d0
	cmpi.w	#$E0,d0
	bcs.s	CB_loc_8B85B6
	addq.b	#2,$25(a6)
CB_loc_8B85B6:
	bra.w	CB_sub_8BA7DE
CB_byte_8B85BA:
	dc.b	$B8
	dc.b	$C8
	dc.b	$BC
	dc.b	$C4
	dc.b	$B0
	dc.b	$D0
	dc.b	$B4
	dc.b	$CC
	dc.b	$AC
	dc.b	$D4
	dc.b	$A8
	dc.b	$D8
	dc.b	$A4
	dc.b	$DC
	dc.b	$A0
	dc.b	$E0
	dc.b	$AC
	dc.b	$D4
	dc.b	$98
	dc.b	$E8
	dc.b	$94
	dc.b	$EC
CB_sub_8B85D0:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B85DE(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B85DE:
	dc.w	CB_loc_8B85EE-*
	dc.w	CB_loc_8B866A-*
	dc.w	CB_loc_8B867C-*
	dc.w	CB_loc_8B86B8-*
	dc.w	CB_loc_8B86FA-*
	dc.w	CB_loc_8B8718-*
	dc.w	CB_loc_8B8744-*
	dc.w	CB_loc_8B875C-*
CB_loc_8B85EE:
	move.w	#$2C80,4(a6)
	move.w	#$3700,$20(a6)
	move.w	#$140,8(a6)
	move.w	#$158,$C(a6)
	clr.l	$18(a6)
	move.l	#$FFFF4000,$1C(a6)
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B8666
	move.w	6(a6),6(a0)
	move.w	4(a6),4(a0)
	move.w	#$3600,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8B8666
	move.w	6(a6),6(a0)
	move.w	4(a6),4(a0)
	move.w	#$3800,$24(a0)
	move.w	a6,$2A(a0)
	lea	CB_unk_9D38E2,a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
CB_loc_8B8666:
	addq.b	#2,$25(a6)
CB_loc_8B866A:
	btst	#3,CB_SceneFlags
	bne.s	CB_loc_8B867A
	addq.b	#2,$25(a6)
	clr.w	$28(a6)
CB_loc_8B867A:
	bra.s	CB_loc_8B869C
CB_loc_8B867C:
	jsr	CB_Move
	cmpi.w	#$B8,$C(a6)
	bcc.s	CB_loc_8B869C
	clr.w	$26(a6)
	movea.w	(CB_Work+$0),a4
	move.b	#$80,$29(a4)
	addq.b	#2,$25(a6)
CB_loc_8B869C:
	move.w	8(a6),d6
	moveq	#$20,d7
	add.w	$C(a6),d7
	movea.w	CB_PlayerPointer,a0
	bsr.s	CB_sub_8B86B0
	movea.w	CB_PartnerPointer,a0
CB_sub_8B86B0:
	move.w	d6,d0
	move.w	d7,d1
	jmp CB_PlacePlayerFeet
CB_loc_8B86B8:
	lea	CB_off_9D38CC,a0
	lea	CB_unk_9D38B4,a1
	jsr	CB_sub_9D1F6C
	bcc.s	CB_loc_8B86EC
	addq.b	#2,$25(a6)
	clr.b	$26(a6)
	movea.w	CB_PlayerPointer,a0
	bsr.s	CB_sub_8B86DE
	movea.w	CB_PartnerPointer,a0
CB_sub_8B86DE:
	moveq	#0,d0
	move.l	#$FFFF0000,d1
	jmp	CB_AddPlayerVelocity
CB_loc_8B86EC:
	beq.s	CB_loc_8B86F8
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
CB_loc_8B86F8:
	bra.s	CB_loc_8B869C
CB_loc_8B86FA:
	subq.b	#1,$26(a6)
	bpl.s	CB_loc_8B870C
	move.w	#$5080,4(a6)
	move.b	#$1D,$26(a6)
CB_loc_8B870C:
	bne.s	CB_locret_8B8716
	addq.b	#2,$25(a6)
	clr.w	$26(a6)
CB_locret_8B8716:
	rts
CB_loc_8B8718:
	lea	CB_off_9D38CC,a0
	lea	CB_unk_9D38C0,a1
	jsr	CB_sub_9D1F6C
	bcc.s	CB_loc_8B8736
	addq.b	#2,$25(a6)
	neg.l	$1C(a6)
	rts
CB_loc_8B8736:
	beq.s	CB_locret_8B8742
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
CB_locret_8B8742:
	rts
CB_loc_8B8744:
	jsr	CB_Move
	cmpi.w	#$108,$16(a6)
	bcs.s	CB_locret_8B875A
	addq.b	#2,$25(a6)
	clr.w	4(a6)
CB_locret_8B875A:
	rts
CB_loc_8B875C:
	move.w	#$3C00,$24(a6)
	rts
CB_sub_8B8764:
	movea.w	$2A(a6),a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B8776(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B8776:
	dc.w	CB_loc_8B877A-*
	dc.w	CB_loc_8B8792-*
CB_loc_8B877A:
	move.w	#$5480,4(a6)
	move.l	#$37,$10(a6)
	move.w	#$3800,$20(a6)
	addq.b	#2,$25(a6)
CB_loc_8B8792:
	tst.w	4(a4)
	beq.w	CB_sub_8B7B0A
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	rts
CB_sub_8B87A8:
	movea.w	$2A(a6),a4
	tst.w	4(a4)
	beq.w	CB_sub_8B7B0A
	btst	#1,$25(a6)
	bne.s	CB_loc_8B87E6
	move.w	#$2880,4(a6)
	move.w	#$140,8(a6)
	move.w	#$104,$C(a6)
	move.l	#$300,$10(a6)
	move.w	#$203,$20(a6)
	move.w	#$1C24,$22(a6)
	addq.b	#2,$25(a6)
CB_loc_8B87E6:
	move.w	8(a6),d4
	move.w	$C(a6),d5
	sub.w	v_screenposx,d4
	sub.w	v_screenposy,d5
	moveq	#0,d0
	moveq	#0,d1
	move.b	$22(a6),d0
	move.b	$23(a6),d1
	move.w	d0,d2
	move.w	d1,d3
	neg.w	d2
	neg.w	d3
	add.w	d4,d0
	add.w	d4,d2
	add.w	d5,d1
	add.w	d5,d3
	lea	$30(a6),a0
	move.w	d2,(a0)+
	move.w	d3,(a0)+
	move.w	d0,(a0)+
	move.w	d3,(a0)+
	move.w	d0,(a0)+
	move.w	d1,(a0)+
	move.w	d2,(a0)+
	move.w	d1,(a0)
	rts
CB_sub_8B8828:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8B8836(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8B8836:
	dc.w	CB_loc_8B883A-*
	dc.w	CB_loc_8B885E-*
CB_loc_8B883A:
	move.l	#$900,$10(a6)
	move.w	#$5C80,4(a6)
	move.l	#$13F,$38(a6)
	move.l	#$EF,$3C(a6)
	addq.b	#2,$25(a6)
	rts
CB_loc_8B885E:
	movea.w	(CB_Work+$0),a0
	cmpi.b	#$10,$25(a0)
	beq.w	CB_sub_8B7B0A
	rts
CB_sub_8B886E:
	movea.l	(CB_Work+$56),a0
	move.w	#$3C,d0
	moveq	#$F,d1
	jmp CB_QueuePalette
CB_loc_8B887C:
	moveq	#6,d0
	and.w	v_mm_time,d0
	lea	CB_off_9D3234,a0
	lea	8(a0),a1
	adda.w	d0,a0
	adda.w	d0,a1
	adda.w	(a0),a0
	adda.w	(a1),a1
	move.l	a0,(CB_Work+$52)
	move.l	a1,(CB_Work+$56)
	moveq	#6,d0
	and.w	v_mm_time,d0
	move.w	CB_word_8B88D8(pc,d0.w),d0
	jsr	CB_ConvertColor
	ori.w	#$8000,d0
	move.w	#$7A,d1
	exg.l	d0,d1
	jsr	CB_QueueColor
	lea	CB_word_8B88E0(pc),a0
	move.w	#$7B,d0
	moveq	#3,d1
	jsr CB_QueuePalette
	movea.l	(CB_Work+$52),a0
	move.w	#$3C,d0
	moveq	#$3D,d1
	jmp CB_QueuePalette
CB_word_8B88D8:
	dc.w	$640
	dc.w	$8E00
	dc.w	$424
	dc.w	$400
CB_word_8B88E0:
	dc.w	$214
	dc.w	$318
	dc.w	$3DD
CB_sub_8B88E6:
	movea.l	(CB_Work+$52),a0
	move.w	#$3C,d0
	moveq	#$10,d1
	jmp CB_QueuePalette
CB_off_8BA896:
	dc.w	CB_loc_8BA8C0-*
	dc.w	CB_loc_8BAD28-*
	dc.w	CB_loc_8BAF3C-*
	dc.w	CB_loc_8BB97A-*
	dc.w	CB_loc_8BB202-*
	dc.w	CB_loc_8BB2A2-*
	dc.w	CB_sub_8BB430-*
	dc.w	CB_loc_8BB53A-*
	dc.w	CB_sub_8BB608-*
	dc.w	CB_loc_8BB888-*
	dc.w	CB_sub_8BBE50-*
	dc.w	CB_sub_8BC16A-*
	dc.w	CB_sub_8BBFCE-*
	dc.w	CB_sub_8BBE50-*
	dc.w	CB_sub_8BC16A-*
	dc.w	CB_sub_8BBFCE-*
	dc.w	CB_sub_8BC434-*
	dc.w	CB_sub_8BC726-*
	dc.w	CB_sub_8BC81E-*
	dc.w	CB_sub_8BC970-*
	dc.w	CB_loc_8BCAF0-*
CB_loc_8BA8C0:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8BA8CE(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8BA8CE:
	dc.w	CB_loc_8BA92C-*
	dc.w	CB_loc_8BA96A-*
	dc.w	CB_loc_8BA8E8-*
	dc.w	CB_loc_8BA97C-*
	dc.w	CB_loc_8BA992-*
	dc.w	CB_loc_8BA9E2-*
	dc.w	CB_loc_8BAA42-*
	dc.w	CB_loc_8BA91C-*
	dc.w	CB_loc_8BA8F2-*
	dc.w	CB_loc_8BAA9C-*
	dc.w	CB_loc_8BAAD0-*
	dc.w	CB_loc_8BAB02-*
	dc.w	CB_locret_8BA91A-*
CB_loc_8BA8E8:
	bra.w	CB_loc_8BACC2
CB_loc_8BA8EC:
	move.b	#$10,$25(a6)
CB_loc_8BA8F2:
	subq.w	#1,$26(a6)
	bpl.s	CB_loc_8BA8FE
	move.w	#$77,$26(a6)
CB_loc_8BA8FE:
	bne.s	CB_loc_8BA90A
	move.b	#8,$25(a6)
	bra.w	CB_loc_8BA992
CB_loc_8BA90A:
	movea.w	(CB_Work+$2),a0
	cmpi.l	#CB_unk_9BE8E8,$10(a0)
	bne.w	CB_loc_8BAB68
CB_locret_8BA91A:
	rts
CB_loc_8BA91C:
	tst.b	(CB_Work+$1F)
	bne.s	CB_locret_8BA92A
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
CB_locret_8BA92A:
	rts
CB_loc_8BA92C:
	move.w	a6,(CB_Work+$0)
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8BA966
	move.w	6(a6),6(a0)
	move.w	#$200,$24(a0)
	clr.w	$26(a6)
	bsr.w	CB_sub_8BB962
	bsr.w	CB_sub_8BB836
	bsr.w	CB_sub_8BAF08
	bsr.w	CB_sub_8BACDA
	clr.l	(CB_Work+$12)
	clr.b	(CB_Work+$21)
	addq.b	#2,$25(a6)
CB_loc_8BA966:
	bra.w	CB_loc_8BACC2
CB_loc_8BA96A:
	move.w	#$2064,$22(a6)
	addq.b	#2,$25(a6)
	bsr.w	CB_sub_8BAEA6
	bra.w	CB_loc_8BACC2
CB_loc_8BA97C:
	subq.w	#1,$26(a6)
	bpl.s	CB_loc_8BA988
	move.w	#$77,$26(a6)
CB_loc_8BA988:
	bne.s	CB_loc_8BA98E
	addq.b	#2,$25(a6)
CB_loc_8BA98E:
	bra.w	CB_loc_8BACC2
CB_loc_8BA992:
	bsr.w	CB_sub_8BB874
	bsr.w	CB_sub_8BAD00
	moveq	#0,d0
	moveq	#$F,d1
	moveq	#1,d2
	btst	#1,v_mm_time+1
	beq.s	CB_loc_8BA9AE
	moveq	#1,d0
	neg.w	d1
	neg.w	d2
CB_loc_8BA9AE:
	move.w	d0,$26(a6)
	move.w	d1,$28(a6)
	move.w	d2,$2A(a6)
	move.w	#$BA0,8(a6)
	move.w	#$8A,$C(a6)
	clr.b	5(a6)
	addq.b	#2,$25(a6)
	moveq	#0,d0
	move.b	v_framebyte,d0
	eori.b	#$5A,d0
	addi.w	#$21C,d0
	move.w	d0,$2E(a6)
	rts
CB_loc_8BA9E2:
	movea.w	(CB_Work+$2),a0
	cmpi.b	#2,$25(a0)
	bne.w	CB_loc_8BAB68
	tst.b	(CB_Work+$1E)
	bne.w	CB_loc_8BAB68
	moveq	#2,d0
	and.w	v_framecount,d0
	add.w	d0,d0
	move.l	CB_word_8BAA3A(pc,d0.w),v_pal_dry+$12
	bsr.w	CB_sub_8BABE8
	bsr.w	CB_loc_8BAB68
	bcs.s	CB_loc_8BAA18
	subq.w	#1,$2E(a6)
	beq.s	CB_loc_8BAA20
	rts
CB_loc_8BAA18:
	moveq	#$3A,d0
	jsr	CB_Sound
CB_loc_8BAA20:
	neg.w	$2A(a6)
	clr.b	5(a6)
	move.l	CB_word_8BAA3A(pc),v_pal_dry+$12
	move.w	$26(a6),$2C(a6)
	addq.b	#2,$25(a6)
	rts
CB_word_8BAA3A:
	dc.w	$E
	dc.w	$EE
	dc.w	6
	dc.w	$66
CB_loc_8BAA42:
	bsr.w	CB_sub_8BABE8
	bsr.w	CB_loc_8BAB68
	move.w	$28(a6),d0
	bpl.s	CB_loc_8BAA52
	neg.w	d0
CB_loc_8BAA52:
	cmpi.w	#$F,d0
	ble.s	CB_loc_8BAA5A
	rts
CB_loc_8BAA5A:
	move.b	$26(a6),d0
	cmp.b	$2C(a6),d0
	beq.s	CB_loc_8BAA66
	rts
CB_loc_8BAA66:
	moveq	#$E,d0
	and.b	$26(a6),d0
	cmpi.b	#6,d0
	beq.s	CB_loc_8BAA82
	clr.w	$26(a6)
	bsr.w	CB_sub_8BB860
	bsr.w	CB_sub_8BAD14
	addq.b	#2,$25(a6)
CB_loc_8BAA82:
	lea	CB_off_8BAA8A(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8BAA8A:
	dc.w	CB_loc_8BC40A-*
	dc.w	CB_loc_8BBE22-*
	dc.w	CB_loc_8BB506-*
	dc.w	CB_loc_8BAA94-*
	dc.w	CB_loc_8BB260-*
CB_loc_8BAA94:
	move.b	#$12,$25(a6)
	rts
CB_loc_8BAA9C:
	jsr	RandomNumber
CB_loc_8BAAA2:
	andi.w	#6,d0
	move.w	d0,d1
	cmpi.w	#6,d1
	bne.s	CB_loc_8BAAB0
	moveq	#8,d1
CB_loc_8BAAB0:
	lea	(CB_Work+$4),a0
	move.w	(a0,d1.w),d1
	bne.s	CB_loc_8BAABE
	addq.w	#2,d0
	bra.s	CB_loc_8BAAA2
CB_loc_8BAABE:
	movea.w	d1,a0
	addq.b	#2,$25(a0)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	bra.w	CB_loc_8BAB68
CB_loc_8BAAD0:
	bclr	#7,$29(a6)
	beq.s	CB_loc_8BAAFE
	clr.w	$26(a6)
	lea	(CB_Work+$4),a0
	move.w	(a0),d0
	or.w	2(a0),d0
	or.w	4(a0),d0
	or.w	8(a0),d0
	bne.w	CB_loc_8BA8EC
	movea.w	(CB_Work+$A),a0
	addq.b	#2,$25(a0)
	addq.b	#2,$25(a6)
CB_loc_8BAAFE:
	bra.w	CB_loc_8BAB68
CB_loc_8BAB02:
	moveq	#3,d0
	and.w	v_framecount,d0
	bne.s	CB_locret_8BAB66
	moveq	#8,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8BAB66
	move.w	#$3800,6(a0)
	move.w	#$8102,$24(a0)
	move.b	4(a6),4(a0)
	jsr	RandomNumber
	move.w	d0,d1
	ext.l	d0
	move.w	#$5AA5,d2
	addx.w	d2,d1
	ext.l	d1
	divs.w	#$A0,d0
	divs.w	#$50,d1
	swap	d0
	swap	d1
	addi.w	#$A0,d0
	add.w	v_screenposx,d0
	add.w	d0,8(a0)
	addi.w	#$90,d1
	add.w	v_screenposy,d1
	add.w	d1,$C(a0)
	clr.l	$18(a0)
	move.w	#$FFFE,$1C(a0)
CB_locret_8BAB66:
	rts
CB_loc_8BAB68:
	movea.w	(CB_Work+$2),a0
	cmpi.l	#CB_unk_9BE8E8,$10(a0)
	bne.s	CB_loc_8BABBE
	movea.w	(CB_Work+$2),a0
	moveq	#$20,d0
	add.w	$C(a0),d0
	move.w	d0,$C(a6)
	move.w	#$2020,$22(a6)
	movea.w	CB_PlayerPointer,a0
	bsr.s	CB_sub_8BAB94
	movea.w	CB_PartnerPointer,a0
CB_sub_8BAB94:
	moveq	#3,d0
	jsr	CB_SolidPlayer
	beq.s	CB_locret_8BABBC
	move.l	#$30000,d0
	move.w	8(a0),d1
	cmp.w	8(a6),d1
	bgt.s	CB_loc_8BABB0
	neg.l	d0
CB_loc_8BABB0:
	move.l	#$FFFA0000,d1
	jmp	CB_AddPlayerVelocity
CB_locret_8BABBC:
	rts
CB_loc_8BABBE:
	movea.w	(CB_Work+$2),a5
	move.w	$C(a5),d0
	move.w	d0,$C(a6)
	move.w	#$1850,$22(a6)
	movea.w	CB_PlayerPointer,a0
	jsr	CB_OverlapBounce
	bcs.s	CB_locret_8BABE6
	movea.w	CB_PartnerPointer,a0
	jmp	CB_OverlapBounce
CB_locret_8BABE6:
	rts
CB_sub_8BABE8:
	move.w	$28(a6),d1
	move.w	$26(a6),d0
	move.w	$2A(a6),d2
	moveq	#0,d3
	move.w	d1,d3
	lsl.l	#1,d3
	move.w	d2,d3
	lsl.l	#1,d3
	swap	d3
	add.w	d3,d3
	lea	CB_off_8BAC0C(pc,d3.w),a0
	adda.w	(a0),a0
	add.w	d2,d1
	jmp	(a0)
CB_off_8BAC0C:
	dc.w	CB_loc_8BAC14-*
	dc.w	CB_loc_8BAC20-*
	dc.w	CB_loc_8BAC2C-*
	dc.w	CB_loc_8BAC38-*
CB_loc_8BAC14:
	cmpi.w	#$40,d1
	ble.s	CB_loc_8BAC42
	move.w	#$40,d1
	bra.s	CB_loc_8BAC42
CB_loc_8BAC20:
	cmpi.w	#$F,d1
	bge.s	CB_loc_8BAC42
	move.w	#$F,d1
	bra.s	CB_loc_8BAC42
CB_loc_8BAC2C:
	cmpi.w	#$FFF1,d1
	ble.s	CB_loc_8BAC42
	move.w	#$FFF1,d1
	bra.s	CB_loc_8BAC42
CB_loc_8BAC38:
	cmpi.w	#$FFC0,d1
	bge.s	CB_loc_8BAC42
	move.w	#$FFC0,d1
CB_loc_8BAC42:
	add.w	d1,d0
	move.b	d0,$27(a6)
	move.w	d1,$28(a6)
	smi	d2
	ext.w	d2
	lsl.w	#2,d2
	addq.w	#2,d2
	lea	(CB_Work+$4),a0
	asr.w	#8,d0
	move.w	d0,d3
	andi.w	#$FFFE,d0
CB_loc_8BAC60:
	bpl.s	CB_loc_8BAC64
	moveq	#8,d0
CB_loc_8BAC64:
	cmpi.w	#$A,d0
	blt.s	CB_loc_8BAC6C
	moveq	#0,d0
CB_loc_8BAC6C:
	move.w	(a0,d0.w),d1
	bne.s	CB_loc_8BAC76
	add.w	d2,d0
	bra.s	CB_loc_8BAC60
CB_loc_8BAC76:
	moveq	#1,d2
	and.b	d3,d2
	or.b	d2,d0
	move.b	$26(a6),d2
	move.b	d0,$26(a6)
	andi.b	#$FE,d0
	andi.b	#$FE,d2
	cmp.b	d0,d2
	beq.s	CB_loc_8BACA0
	movem.w	d1,-(sp)
	moveq	#$39,d0
	jsr	CB_Sound
	movem.w	(sp)+,d1
CB_loc_8BACA0:
	movea.w	d1,a0
	moveq	#4,d1
	move.w	#$2000,d2
	lea	(CB_Work+$4),a1
CB_loc_8BACAC:
	move.w	(a1)+,d0
	beq.s	CB_loc_8BACB6
	movea.w	d0,a2
	or.w	d2,$20(a2)
CB_loc_8BACB6:
	dbf	d1,CB_loc_8BACAC
	andi.w	#$1FFF,$20(a0)
	rts
CB_loc_8BACC2:
	rts ; Native physics owns players after initial feet staging.
CB_SelectorRetailIntroPlacement:
	movea.w	CB_PlayerPointer,a0
	bsr.s	CB_sub_8BACCC
	movea.w	CB_PartnerPointer,a0
CB_sub_8BACCC:
	move.w	8(a0),d0
	move.w	$C(a0),d1
	jmp	CB_PlacePlayer
CB_sub_8BACDA:
	move.w	CB_word_9D3C1E,d1
	ori.w	#$8000,d1
	move.w	#$BC,d0
	jsr	CB_QueueColor
	lea	CB_word_9D3C1E,a0
	move.w	#$3C,d0
	moveq	#$20,d1
	jmp	CB_QueuePalette
CB_sub_8BAD00:
	movea.w	(CB_Work+$2),a5
	tst.b	$28(a5)
	bne.s	CB_locret_8BAD12
	move.b	#$84,$28(a5)
	cmp.w	d0,d0
CB_locret_8BAD12:
	rts
CB_sub_8BAD14:
	movea.w	(CB_Work+$2),a5
	tst.b	$28(a5)
	bne.s	CB_locret_8BAD26
	move.b	#$86,$28(a5)
	cmp.w	d0,d0
CB_locret_8BAD26:
	rts
CB_loc_8BAD28:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8BAD36(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8BAD36:
	dc.w	CB_loc_8BAD4A-*
	dc.w	CB_loc_8BAD80-*
	dc.w	CB_loc_8BADCC-*
	dc.w	CB_loc_8BADD2-*
	dc.w	CB_loc_8BAE48-*
	dc.w	CB_loc_8BAE48-*
	dc.w	CB_loc_8BAE48-*
	dc.w	CB_loc_8BAE80-*
	dc.w	CB_loc_8BADA0-*
	dc.w	CB_loc_8BADB0-*
CB_loc_8BAD4A:
	move.w	a6,(CB_Work+$2)
	movea.w	(CB_Work+$0),a0
	move.w	$24(a6),d1
	lea	4(a6),a1
	lea	4(a0),a2
	moveq	#$E,d0
CB_loc_8BAD60:
	move.l	(a2)+,(a1)+
	dbf	d0,CB_loc_8BAD60
	move.w	d1,$24(a6)
	clr.w	4(a0)
	clr.b	$2E(a6)
	clr.w	$28(a6)
	move.w	#$1010,$22(a6)
	addq.b	#2,$25(a6)
CB_loc_8BAD80:
	bclr	#7,$28(a6)
	beq.s	CB_locret_8BAD9E
	move.b	$28(a6),d0
	clr.w	$28(a6)
	cmp.b	$2E(a6),d0
	beq.s	CB_locret_8BAD9E
	move.b	d0,$25(a6)
	clr.w	$26(a6)
CB_locret_8BAD9E:
	rts
CB_loc_8BADA0:
	move.l	#CB_unk_9BE948,$10(a6)
	clr.l	$1C(a6)
	addq.b	#2,$25(a6)
CB_loc_8BADB0:
	cmpi.w	#$180,$16(a6)
	bge.w	CB_sub_8BCAE8
	move.l	$1C(a6),d0
	add.l	d0,$C(a6)
	addi.l	#$1000,$1C(a6)
	rts
CB_loc_8BADCC:
	lea	CB_unk_8BAE20(pc),a1
	bra.s	CB_loc_8BADD6
CB_loc_8BADD2:
	lea	CB_unk_8BAE2E(pc),a1
CB_loc_8BADD6:
	lea	CB_unk_8BAE3C(pc),a0
	jsr	CB_sub_9D1F6C
	scs	d1
	sne	d2
	andi.w	#2,d1
	andi.w	#4,d2
	add.w	d2,d1
	lea	CB_off_8BADF6(pc,d1.w),a1
	adda.w	(a1),a1
	jmp	(a1)
CB_off_8BADF6:
	dc.w	CB_locret_8BAE10-*
	dc.w	CB_loc_8BAE02-*
	dc.w	CB_loc_8BAE0C-*
	dc.w	CB_loc_8BADFE-*
CB_loc_8BADFE:
	move.l	(a0),$10(a6)
CB_loc_8BAE02:
	ext.w	d0
	beq.s	CB_loc_8BAE12
	add.w	d0,$C(a6)
	rts
CB_loc_8BAE0C:
	move.l	(a0),$10(a6)
CB_locret_8BAE10:
	rts
CB_loc_8BAE12:
	move.b	$25(a6),$2E(a6)
	move.b	#2,$25(a6)
	rts
CB_unk_8BAE20:
	dc.b	1
	dc.b	0
	dc.b	$82
	dc.b	$F4
	dc.b	$A
	dc.b	0
	dc.b	$A
	dc.b	1
	dc.b	$82
	dc.b	0
	dc.b	1
	dc.b	1
	dc.b	$81
	dc.b	$FF
CB_unk_8BAE2E:
	dc.b	$A
	dc.b	1
	dc.b	$A
	dc.b	0
	dc.b	$82
	dc.b	$C
	dc.b	$A
	dc.b	0
	dc.b	$82
	dc.b	0
	dc.b	1
	dc.b	0
	dc.b	$81
	dc.b	$FF
CB_unk_8BAE3C:
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	8
	dc.l	CB_unk_9BE8E8
	dc.l	CB_unk_9BE918
CB_loc_8BAE48:
	movea.w	(CB_Work+$2),a0
	cmpi.l	#CB_unk_9BE95A,$10(a0)
	beq.w	CB_sub_8BCAE8
	cmpi.l	#CB_unk_9BE8E8,$10(a0)
	bne.s	CB_loc_8BAE7A
	move.w	8(a0),8(a6)
	move.w	$C(a0),$C(a6)
	ori.b	#$80,5(a6)
	jmp	CB_sub_8BA7DE
CB_loc_8BAE7A:
	clr.b	5(a6)
	rts
CB_loc_8BAE80:
	movea.w	(CB_Work+$2),a0
	cmpi.l	#CB_unk_9BE95A,$10(a0)
	beq.w	CB_sub_8BCAE8
	cmpi.l	#CB_unk_9BE8E8,$10(a0)
	bne.s	CB_loc_8BAE7A
	ori.b	#$80,5(a6)
	jmp	CB_sub_8BA7DE
CB_sub_8BAEA6:
	moveq	#3,d7
	moveq	#$60,d6
	moveq	#1,d5
	move.w	#$BC02,d4
	move.w	#$208,d3
	movea.w	(CB_Work+$2),a5
CB_loc_8BAEB8:
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8BAF06
	move.l	#$400,$10(a0)
	move.w	6(a5),6(a0)
	move.w	d4,$20(a0)
	move.w	8(a5),8(a0)
	move.w	$C(a5),$C(a0)
	move.b	d6,4(a0)
	clr.b	$37(a0)
	clr.b	$38(a0)
	clr.b	$39(a0)
	move.w	#$100,$3E(a0)
	move.b	d5,$36(a0)
	move.w	d3,$24(a0)
	addq.b	#1,d5
	addq.b	#2,d3
	dbf	d7,CB_loc_8BAEB8
CB_locret_8BAF06:
	rts
CB_sub_8BAF08:
	moveq	#4,d7
	lea	CB_word_9D3C9E,a5
	move.w	#0,d6
CB_loc_8BAF14:
	move.w	(a5),d0
	add.w	d6,d0
	addi.w	#$100,d6
	jsr	CB_AllocateGeometry
	move.w	(a5)+,d1
	subq.w	#1,d1
	lea	(a5),a4
	adda.w	(a4),a4
	addq.w	#2,a5
CB_loc_8BAF2C:
	move.w	(a4)+,(a0)+
	move.w	(a4)+,(a0)+
	clr.w	(a0)+
	dbf	d1,CB_loc_8BAF2C
	dbf	d7,CB_loc_8BAF14
	rts
CB_loc_8BAF3C:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8BAF4A(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8BAF4A:
	dc.w	CB_loc_8BAF78-*
	dc.w	CB_loc_8BAF78-*
	dc.w	CB_loc_8BAF78-*
	dc.w	CB_loc_8BAF78-*
	dc.w	CB_loc_8BAF78-*
	dc.w	CB_locret_8BAFAE-*
	dc.w	CB_loc_8BAFB0-*
	dc.w	CB_loc_8BB026-*
CB_unk_8BAF5A:
	dc.w CB_Work+4,CB_Work+6,CB_Work+8,CB_Work+$A,CB_Work+$C
CB_off_8BAF64:
	dc.l	CB_unk_9BE984
	dc.l	CB_unk_9BE9AE
	dc.l	CB_unk_9BE9D8
	dc.l	CB_unk_9BEA2C
	dc.l	CB_unk_9BEA02
CB_loc_8BAF78:
	movea.w	CB_unk_8BAF5A(pc,d0.w),a0
	move.w	d0,$2A(a6)
	move.w	a0,$28(a6)
	move.w	a6,(a0)
	add.w	d0,d0
	move.l	CB_off_8BAF64(pc,d0.w),d1
	move.l	d1,$10(a6)
	move.b	#$A,$25(a6)
	ori.w	#$2000,$20(a6)
	move.b	#$A,$25(a6)
	move.w	#$78,$26(a6)
	move.w	#$2414,$22(a6)
CB_locret_8BAFAE:
	rts
CB_loc_8BAFB0:
	subq.w	#1,$26(a6)
	bne.s	CB_loc_8BAFC2
	clr.l	$2C(a6)
	bsr.w	CB_sub_8BB180
	addq.b	#2,$25(a6)
CB_loc_8BAFC2:
	eori.w	#$2000,$20(a6)
	moveq	#3,d0
	and.w	$26(a6),d0
	bne.s	CB_locret_8BB024
	moveq	#8,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8BB024
	move.w	#$3800,6(a0)
	move.w	#$8002,$24(a0)
	move.b	4(a6),4(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	jsr	RandomNumber
	move.w	d0,d1
	ext.l	d0
	move.w	#$5AA5,d2
	addx.w	d2,d1
	ext.l	d1
	moveq	#0,d2
	move.b	$22(a6),d2
	divs.w	d2,d0
	move.b	$23(a6),d2
	divs.w	d2,d1
	swap	d0
	swap	d1
	add.w	d0,8(a0)
	add.w	d1,$C(a0)
CB_locret_8BB024:
	rts
CB_loc_8BB026:
	move.w	$2A(a6),d0
	lea	CB_off_8BB05A(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	bne.s	CB_locret_8BB058
	bsr.w	CB_sub_8BB1BC
	clr.l	CB_RasterCallback
	movea.w	$28(a6),a0
	clr.w	(a0)
	movea.w	(CB_Work+$0),a4
	tst.b	$29(a4)
	bne.s	CB_loc_8BB054
	move.b	#$80,$29(a4)
	cmp.w	d0,d0
CB_loc_8BB054:
	bra.w	CB_sub_8BCAE8
CB_locret_8BB058:
	rts
CB_off_8BB05A:
	dc.w	CB_loc_8BB064-*
	dc.w	CB_loc_8BB0AC-*
	dc.w	CB_loc_8BB078-*
	dc.w	CB_loc_8BB07C-*
	dc.w	CB_loc_8BB06E-*
CB_loc_8BB064:
	lea	CB_unk_9D3E58,a5
	bra.w	CB_sub_8BB0C8
CB_loc_8BB06E:
	lea	CB_unk_9D3E46,a5
	bra.w	CB_sub_8BB0C8
CB_loc_8BB078:
	cmp.w	d0,d0
	rts
CB_loc_8BB07C:
	lea	CB_unk_9D3F1C,a5
	bsr.w	CB_sub_8BB0C8
	bne.s	CB_locret_8BB0AA
	move.w	#$2600,d6
	moveq	#$13,d7
CB_loc_8BB08E:
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8BB0A8
	move.w	6(a6),6(a0)
	move.w	d6,$24(a0)
	addq.b	#2,d6
	dbf	d7,CB_loc_8BB08E
CB_loc_8BB0A8:
	cmp.w	d0,d0
CB_locret_8BB0AA:
	rts
CB_loc_8BB0AC:
	tst.w	$2C(a6)
	bne.s	CB_loc_8BB0C2
	movea.w	(CB_Work+$16),a0
	addq.b	#2,$25(a0)
	movea.w	(CB_Work+$18),a0
	addq.b	#2,$25(a0)
CB_loc_8BB0C2:
	lea	CB_unk_9D3ECA,a5
CB_sub_8BB0C8:
	adda.w	$2C(a6),a5
	move.w	(a5)+,d0
	beq.w	CB_locret_8BB17E
	move.w	(a5)+,d1
	movea.l	(CB_CameraProxy+$24),a0
	move.w	(a0,d0.w),d7
	jsr CB_WriteSourceBlock
	move.w	d7,d2
	andi.w	#$3FF,d2
	lsl.w	#3,d2
	movea.l	(CB_CameraProxy+$28),a0
 if Hybrid32X
 jsr (Mars_MapA0).l
 endc
	movem.l	(a0,d2.w),d0-d1
	btst	#$A,d7
	beq.s	CB_loc_8BB108
	swap	d0
	swap	d1
	eori.l	#$4000400,d0
	eori.l	#$4000400,d1
CB_loc_8BB108:
	btst	#$B,d7
	beq.s	CB_loc_8BB11C
	exg.l	d0,d1
	eori.l	#$8000800,d0
	eori.l	#$8000800,d1
CB_loc_8BB11C:
	move.l	d0,(CB_Work+$26)
	move.l	d1,(CB_Work+$2E)
	move.w	(a5)+,d0
	move.w	(a5),d1
	add.w	CB_CameraProxy,d0
	movem.w	d0-d1,-(sp)
	lea	CB_CameraProxy,a1
	jsr	CB_VRAMAddress
	movem.w	(sp)+,d6-d7
	swap	d2
	move.w	$1A(a1),d2
	move.l	d2,(CB_Work+$22)
	addi.l	#$800000,d2
	move.l	d2,(CB_Work+$2A)
	moveq	#8,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8BB17A
	move.w	#$3800,6(a0)
	move.w	#2,$24(a0)
	move.b	4(a6),4(a0)
	addq.w	#8,d6
	addq.w	#8,d7
	move.w	d6,8(a0)
	move.w	d7,$C(a0)
CB_loc_8BB17A:
	addq.w	#8,$2C(a6)
CB_locret_8BB17E:
	rts
CB_sub_8BB180:
	lea	(CB_Work+$22),a0
CB_sub_8BB184:
	clr.l	(a0)+
	clr.l	(a0)+
	clr.l	(a0)+
	clr.l	(a0)
	lea	CB_sub_8BB196(pc),a0
	move.l	a0,CB_RasterCallback
	rts
CB_sub_8BB196:
	lea	(CB_Work+$22),a0
	tst.w	(a0)
	beq.s	CB_locret_8BB1BA
	move.l	(a0)+,vdp_control_port
	move.l	(a0)+,vdp_data_port
	move.l	(a0)+,vdp_control_port
	move.l	(a0),vdp_data_port
	clr.l	(CB_Work+$22)
CB_locret_8BB1BA:
	rts
CB_sub_8BB1BC:
	lea	CB_unk_9D3F96,a0
	moveq	#0,d0
	move.b	(CB_Work+$21),d0
	cmpi.b	#$54,d0
	bgt.s	CB_locret_8BB1EE
	addi.b	#$1C,(CB_Work+$21)
	adda.w	d0,a0
	lea	v_pal_dry+$44,a1
	move.l	(a0)+,(a1)+
	move.l	(a0)+,(a1)+
	move.l	(a0)+,(a1)
	move.l	(a0)+,6(a1)
	lea	v_pal_dry+2,a1
	move.l	(a0)+,(a1)+
	move.l	(a0)+,(a1)+
	move.l	(a0),(a1)
CB_locret_8BB1EE:
	rts
CB_sub_8BB1F0:
	moveq	#0,d0
	lea	(CB_Work+$4),a0
	or.w	(a0)+,d0
	or.w	(a0)+,d0
	or.w	(a0)+,d0
	or.w	(a0)+,d0
	or.w	(a0),d0
	rts
CB_loc_8BB202:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8BB210(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8BB210:
	dc.w	CB_loc_8BB218-*
	dc.w	CB_loc_8BB21E-*
	dc.w	CB_locret_8BB22A-*
	dc.w	CB_loc_8BB22C-*
CB_loc_8BB218:
	lea	(CB_Work+$18),a0
	bra.s	CB_loc_8BB222
CB_loc_8BB21E:
	lea	(CB_Work+$16),a0
CB_loc_8BB222:
	move.w	a6,(a0)
	move.b	#4,$25(a6)
CB_locret_8BB22A:
	rts
CB_loc_8BB22C:
	tst.w	(CB_Work+$6)
	bne.s	CB_locret_8BB25E
	moveq	#8,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8BB25A
	move.w	#$3800,6(a0)
	move.w	#$8002,$24(a0)
	move.b	4(a6),4(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
CB_loc_8BB25A:
	bra.w	CB_sub_8BCAE8
CB_locret_8BB25E:
	rts
CB_loc_8BB260:
	moveq	#3,d7
	lea	CB_unk_8BB268(pc),a5
	bra.s	CB_loc_8BB278
CB_unk_8BB268:
	dc.b	$A
	dc.b	0
	dc.b	$54
	dc.b	$80
	dc.b	$A
	dc.b	2
	dc.b	$54
	dc.b	$80
	dc.b	$C
	dc.b	0
	dc.b	$58
	dc.b	$80
	dc.b	$C
	dc.b	4
	dc.b	$50
	dc.b	$80
CB_loc_8BB278:
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8BB2A0
	move.w	6(a6),6(a0)
	move.w	(a5)+,$24(a0)
	move.w	(a5)+,4(a0)
	move.w	a6,$2A(a6)
	dbf	d7,CB_loc_8BB278
	st	(CB_Work+$1F)
CB_locret_8BB2A0:
	rts
CB_loc_8BB2A2:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8BB2B0(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8BB2B0:
	dc.w	CB_loc_8BB2C4-*
	dc.w	CB_loc_8BB2C4-*
	dc.w	CB_loc_8BB2F8-*
	dc.w	CB_loc_8BB32E-*
	dc.w	CB_loc_8BB380-*
	dc.w	CB_loc_8BB380-*
	dc.w	CB_loc_8BB32E-*
	dc.w	CB_loc_8BB3C2-*
CB_unk_8BB2C0:
	dc.b	$80
	dc.b	0
	dc.b	0
	dc.b	0
CB_loc_8BB2C4:
	move.w	CB_unk_8BB2C0(pc,d0.w),$28(a6)
	bsr.w	CB_sub_8BB406
	move.w	#$5A00,$20(a6)
	move.w	#$1818,$22(a6)
	move.w	#$F0,$C(a6)
	lea	CB_unk_9D3E26,a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	#4,$25(a6)
	rts
CB_loc_8BB2F8:
	tst.b	(CB_Work+$1E)
	bne.s	CB_locret_8BB32C
	bchg	#7,5(a6)
	subq.w	#1,$C(a6)
	cmpi.w	#$BC,$C(a6)
	bne.s	CB_locret_8BB32C
	bset	#7,5(a6)
	clr.w	$2A(a6)
	addq.b	#2,$25(a6)
	tst.b	$28(a6)
	bpl.s	CB_locret_8BB32C
	moveq	#$66,d0
	jsr	CB_Sound
CB_locret_8BB32C:
	rts
CB_loc_8BB32E:
	subq.w	#1,$2A(a6)
	bpl.s	CB_loc_8BB33E
	clr.w	$26(a6)
	move.w	#$78,$2A(a6)
CB_loc_8BB33E:
	bne.s	CB_loc_8BB360
	move.b	#$FF,$29(a6)
	addq.b	#2,$25(a6)
	cmpi.b	#$C,$25(a6)
	blt.s	CB_loc_8BB360
	tst.b	$28(a6)
	bpl.s	CB_loc_8BB360
	moveq	#$6A,d0
	jsr	CB_Sound
CB_loc_8BB360:
	lea	CB_unk_9D3E22,a0
	lea	CB_unk_9D3E1C,a1
	jsr	CB_sub_9D1F6C
	beq.s	CB_loc_8BB37E
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
CB_loc_8BB37E:
	bra.s	CB_sub_8BB3E4
CB_loc_8BB380:
	addi.w	#$C0,$28(a6)
	bsr.w	CB_sub_8BB406
	moveq	#$7F,d0
	and.b	$28(a6),d0
	bne.s	CB_loc_8BB3A2
	move.b	#$FF,$29(a6)
	move.w	#$3C,$2A(a6)
	addq.b	#2,$25(a6)
CB_loc_8BB3A2:
	lea	CB_unk_9D3E22,a0
	lea	CB_unk_9D3E1C,a1
	jsr	CB_sub_9D1F6C
	beq.s	CB_loc_8BB3C0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
CB_loc_8BB3C0:
	bra.s	CB_sub_8BB3E4
CB_loc_8BB3C2:
	ori.b	#$20,5(a6)
	bchg	#7,5(a6)
	addq.w	#1,$C(a6)
	cmpi.w	#$F0,$C(a6)
	bne.s	CB_locret_8BB3E2
	clr.b	(CB_Work+$1F)
	bra.w	CB_sub_8BCAE8
CB_locret_8BB3E2:
	rts
CB_sub_8BB3E4:
	movea.w	CB_PlayerPointer,a0
	jsr	CB_CheckCollision
	bcs.s	CB_loc_8BB3FE
	movea.w	CB_PartnerPointer,a0
	jsr	CB_CheckCollision
	bcs.s	CB_loc_8BB3FE
	rts
CB_loc_8BB3FE:
	moveq	#1,d0
	jmp	CB_Hurt
CB_sub_8BB406:
	move.b	$28(a6),d2
	jsr	CB_Sine
	swap	d0
	clr.w	d0
	asr.l	#7,d0
	move.l	d0,d1
	asr.l	#2,d1
	sub.l	d1,d0
	asr.l	#2,d1
	sub.l	d1,d0
	swap	d0
	addi.w	#$A0,d0
	add.w	v_screenposx,d0
	move.w	d0,8(a6)
	rts
CB_sub_8BB430:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8BB43E(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8BB43E:
	dc.w	CB_loc_8BB456-*
	dc.w	CB_loc_8BB45E-*
	dc.w	CB_sub_8BB476-*
	dc.w	CB_loc_8BB462-*
	dc.w	CB_loc_8BB4B8-*
	dc.w	CB_loc_8BB4C0-*
	dc.w	CB_sub_8BB476-*
	dc.w	CB_loc_8BB4C2-*
	dc.w	CB_loc_8BB4D2-*
	dc.w	CB_loc_8BB4FA-*
	dc.w	CB_sub_8BB476-*
	dc.w	CB_loc_8BB4FA-*
CB_loc_8BB456:
	bsr.s	CB_sub_8BB476
	move.w	#$BC,$C(a6)
CB_loc_8BB45E:
	bsr.w	CB_loc_8BB49E
CB_loc_8BB462:
	movea.w	2(a6),a0
	movea.w	2(a0),a0
	cmpi.b	#$A,$24(a0)
	bne.w	CB_sub_8BCAE8
	rts
CB_sub_8BB476:
	move.l	#$900,$10(a6)
	move.b	#$80,5(a6)
	clr.w	$38(a6)
	move.w	#$13F,$3A(a6)
	clr.w	$3C(a6)
	move.w	#$DF,$3E(a6)
	addq.b	#2,$25(a6)
	rts
CB_loc_8BB49E:
	clr.b	5(a6)
	move.w	$C(a6),d0
	sub.w	v_screenposy,d0
	bmi.s	CB_loc_8BB462
	move.b	#$80,5(a6)
	move.w	d0,$3E(a6)
	rts
CB_loc_8BB4B8:
	bsr.s	CB_sub_8BB476
	move.w	#$B0,$C(a6)
CB_loc_8BB4C0:
	bsr.s	CB_loc_8BB49E
CB_loc_8BB4C2:
	movea.w	(CB_Work+$12),a0
	cmpi.w	#4,$2A(a0)
	beq.w	CB_sub_8BCAE8
	rts
CB_loc_8BB4D2:
	move.l	#$900,$10(a6)
	move.b	#$80,5(a6)
	move.w	#$20,$38(a6)
	move.w	#$11F,$3A(a6)
	clr.w	$3C(a6)
	move.w	#$BB,$3E(a6)
	addq.b	#2,$25(a6)
CB_loc_8BB4FA:
	tst.b	(CB_Work+$1F)
	bne.s	CB_locret_8BB504
	bra.w	CB_sub_8BCAE8
CB_locret_8BB504:
	rts
CB_loc_8BB506:
	moveq	#2,d7
	lea	CB_unk_8BB52E(pc),a5
	bra.w	CB_loc_8BB278
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	CB_Allocate
	move.w	6(a6),6(a0)
	move.w	#$E00,$24(a0)
	st	(CB_Work+$1F)
	rts
CB_unk_8BB52E:
	dc.b	$E
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$C
	dc.b	8
	dc.b	$88
	dc.b	0
	dc.b	$C
	dc.b	$C
	dc.b	$7C
	dc.b	0
CB_loc_8BB53A:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8BB548(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8BB548:
	dc.w	CB_loc_8BB55E-*
	dc.w	CB_loc_8BB584-*
	dc.w	CB_loc_8BB590-*
	dc.w	CB_loc_8BB5A8-*
	dc.w	CB_loc_8BB590-*
	dc.w	CB_loc_8BB5A8-*
	dc.w	CB_loc_8BB590-*
	dc.w	CB_loc_8BB5A8-*
	dc.w	CB_loc_8BB590-*
	dc.w	CB_loc_8BB5A8-*
	dc.w	CB_loc_8BB5F8-*
CB_loc_8BB55E:
	move.w	a6,(CB_Work+$12)
	clr.w	4(a6)
	clr.w	$26(a6)
	clr.w	$28(a6)
	clr.w	$2A(a6)
	move.w	v_screenposx,d0
	addi.w	#$A0,d0
	move.w	d0,8(a6)
	addq.b	#2,$25(a6)
	rts
CB_loc_8BB584:
	tst.b	(CB_Work+$1E)
	beq.s	CB_loc_8BB58C
	rts
CB_loc_8BB58C:
	addq.b	#2,$25(a6)
CB_loc_8BB590:
	subq.w	#1,$26(a6)
	bpl.s	CB_loc_8BB59C
	move.w	#$1E,$26(a6)
CB_loc_8BB59C:
	bne.s	CB_loc_8BB5A2
	addq.b	#2,$25(a6)
CB_loc_8BB5A2:
	jmp	RandomNumber
CB_loc_8BB5A8:
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8BB5F2
	move.w	6(a6),6(a0)
	move.w	#$1000,$24(a0)
	move.w	a6,$2A(a0)
	move.w	$28(a6),$2E(a0)
	addq.w	#1,$28(a6)
	jsr	RandomNumber
	move.b	d0,d2
	jsr	CB_Sine
	ext.l	d0
	move.l	d0,d1
	asl.l	#3,d0
	add.l	d1,d0
	asl.l	#6,d0
	swap	d0
	add.w	8(a6),d0
	move.w	d0,8(a0)
CB_loc_8BB5F2:
	addq.b	#2,$25(a6)
	rts
CB_loc_8BB5F8:
	tst.w	$28(a6)
	bne.s	CB_locret_8BB606
	clr.b	(CB_Work+$1F)
	bra.w	CB_sub_8BCAE8
CB_locret_8BB606:
	rts
CB_sub_8BB608:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8BB616(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8BB616:
	dc.w	CB_loc_8BB626-*
	dc.w	CB_loc_8BB65A-*
	dc.w	CB_loc_8BB674-*
	dc.w	CB_loc_8BB690-*
	dc.w	CB_loc_8BB6C2-*
	dc.w	CB_loc_8BB6F2-*
	dc.w	CB_loc_8BB710-*
	dc.w	CB_loc_8BB72A-*
CB_loc_8BB626:
	clr.w	$26(a6)
	clr.l	$1C(a6)
	move.b	#$80,4(a6)
	move.w	#$5A00,$20(a6)
	move.l	#$E00000,$C(a6)
	move.w	v_screenposy,d0
	add.w	d0,$C(a6)
	bsr.w	CB_sub_8BB814
	addq.b	#2,$25(a6)
	moveq	#$68,d0
	jsr	CB_Sound
CB_loc_8BB65A:
	subi.l	#$30000,$C(a6)
	cmpi.w	#$C8,$C(a6)
	bcc.s	CB_locret_8BB672
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
CB_locret_8BB672:
	rts
CB_loc_8BB674:
	subq.w	#1,$26(a6)
	bpl.s	CB_loc_8BB680
	move.w	#$3C,$26(a6)
CB_loc_8BB680:
	bne.s	CB_locret_8BB68E
	addq.b	#2,$25(a6)
	moveq	#$5B,d0
	jsr	CB_Sound
CB_locret_8BB68E:
	rts
CB_loc_8BB690:
	bsr.w	CB_sub_8BB814
	tst.b	d0
	beq.s	CB_loc_8BB69C
	bsr.w	CB_sub_8BB7C0
CB_loc_8BB69C:
	addi.l	#-$C000,$1C(a6)
	move.l	$1C(a6),d0
	add.l	d0,$C(a6)
	cmpi.w	#$FFC6,$C(a6)
	bgt.s	CB_locret_8BB6C0
	clr.b	5(a6)
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
CB_locret_8BB6C0:
	rts
CB_loc_8BB6C2:
	subq.w	#1,$26(a6)
	bpl.s	CB_loc_8BB6D6
	movea.w	$2A(a6),a0
	addq.w	#1,$2A(a0)
	move.w	#$1E,$26(a6)
CB_loc_8BB6D6:
	bne.s	CB_locret_8BB6F0
	move.b	#$20,4(a6)
	move.b	#2,$21(a6)
	move.l	#$C0000,$1C(a6)
	addq.b	#2,$25(a6)
CB_locret_8BB6F0:
	rts
CB_loc_8BB6F2:
	bsr.w	CB_sub_8BB814
	move.l	$1C(a6),d0
	add.l	d0,$C(a6)
	cmpi.w	#$9C,$C(a6)
	blt.s	CB_locret_8BB70E
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
CB_locret_8BB70E:
	rts
CB_loc_8BB710:
	clr.b	5(a6)
	move.w	#$1430,$22(a6)
	move.w	#$20,$26(a6)
	addi.w	#$1C,$C(a6)
	addq.b	#2,$25(a6)
CB_loc_8BB72A:
	bsr.s	CB_sub_8BB744
	bsr.w	CB_sub_8BB3E4
	subq.w	#1,$26(a6)
	bne.s	CB_locret_8BB742
	movea.w	(CB_Work+$12),a0
	subq.w	#1,$28(a0)
	bra.w	CB_sub_8BCAE8
CB_locret_8BB742:
	rts
CB_sub_8BB744:
	move.w	$26(a6),d0
	subq.w	#1,d0
	move.l	CB_unk_8BB7BC(pc),d1
	btst	d0,d1
	beq.s	CB_locret_8BB7BA
	moveq	#$FFFFFFFF,d0
	move.w	#8,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8BB7BA
	move.w	#$3800,6(a0)
	move.w	#$8702,$24(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.b	4(a6),4(a0)
	clr.l	$18(a0)
	clr.w	$28(a0)
	move.l	#$FFFFA000,$1C(a0)
	move.w	#$F400,$2A(a0)
	cmpi.w	#$20,$26(a6)
	beq.s	CB_locret_8BB7BA
	move.b	v_framebyte,d2
	jsr	CB_Sine
	ext.l	d0
	ext.l	d1
	asl.l	#6,d0
	asl.l	#6,d1
	swap	d0
	swap	d1
	add.w	d0,8(a0)
	add.w	d1,$C(a0)
CB_locret_8BB7BA:
	rts
CB_unk_8BB7BC:
	dc.b	$80
	dc.b	$20
	dc.b	8
	dc.b	0
CB_sub_8BB7C0:
	moveq	#$FFFFFFFF,d0
	move.w	#8,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8BB812
	move.w	#$3800,6(a0)
	move.w	#$30A,$24(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	moveq	#$10,d0
	btst	#1,$21(a6)
	beq.s	CB_loc_8BB7F2
	neg.w	d0
CB_loc_8BB7F2:
	add.w	d0,$C(a0)
	clr.l	$18(a0)
	move.l	$1C(a6),d0
	asr.l	#1,d0
	move.l	d0,$1C(a0)
	clr.l	$28(a0)
	move.w	4(a6),4(a0)
	addq.b	#4,4(a0)
CB_locret_8BB812:
	rts
CB_sub_8BB814:
	lea	CB_unk_9D3DF8,a0
	lea	CB_unk_9D3DDE,a1
	jsr	CB_sub_9D1F6C
	scs	d0
	beq.s	CB_locret_8BB834
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
CB_locret_8BB834:
	rts
CB_sub_8BB836:
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8BB85E
	move.w	6(a6),6(a0)
	move.w	#$1200,$24(a0)
	move.w	#0,$A(a0)
	move.w	#$70,8(a0)
	move.w	#2,$C(a0)
CB_locret_8BB85E:
	rts
CB_sub_8BB860:
	movea.w	(CB_Work+$10),a5
	tst.b	$28(a5)
	bne.s	CB_locret_8BB872
	move.b	#$80,$28(a5)
	cmp.w	d0,d0
CB_locret_8BB872:
	rts
CB_sub_8BB874:
	movea.w	(CB_Work+$10),a5
	tst.b	$28(a5)
	bne.s	CB_locret_8BB886
	move.b	#$81,$28(a5)
	cmp.w	d0,d0
CB_locret_8BB886:
	rts
CB_loc_8BB888:
	lea	CB_CameraProxy,a5
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8BB89A(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8BB89A:
	dc.w	CB_loc_8BB8A8-*
	dc.w	CB_loc_8BB8B8-*
	dc.w	CB_loc_8BB8DC-*
	dc.w	CB_loc_8BB8EC-*
	dc.w	CB_loc_8BB906-*
	dc.w	CB_loc_8BB916-*
	dc.w	CB_loc_8BB94C-*
CB_loc_8BB8A8:
	move.w	a6,(CB_Work+$10)
	clr.w	4(a6)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
CB_loc_8BB8B8:
	tst.b	$28(a6)
	beq.s	CB_locret_8BB8DA
	bset	#2,$3F(a5)
	bne.s	CB_locret_8BB8DA
	st	(CB_Work+$1E)
	moveq	#$7F,d0
	and.b	$28(a6),d0
	add.b	d0,d0
	add.b	d0,d0
	addq.b	#2,d0
	add.b	d0,$25(a6)
CB_locret_8BB8DA:
	rts
CB_loc_8BB8DC:
	move.w	$A(a6),$E(a5)
	move.w	$10(a5),$26(a6)
	addq.b	#2,$25(a6)
CB_loc_8BB8EC:
	move.w	$26(a6),d1
	move.w	d1,$32(a5)
	move.w	$A(a6),d0
	cmp.w	d0,d1
	ble.s	CB_loc_8BB930
	move.w	$C(a6),d0
	sub.w	d0,$26(a6)
	rts
CB_loc_8BB906:
	move.w	8(a6),$C(a5)
	move.w	$10(a5),$26(a6)
	addq.b	#2,$25(a6)
CB_loc_8BB916:
	move.w	$26(a6),d1
	move.w	d1,$32(a5)
	move.w	8(a6),d0
	cmp.w	d0,d1
	bge.s	CB_loc_8BB930
	move.w	$C(a6),d0
	add.w	d0,$26(a6)
	rts
CB_loc_8BB930:
	move.w	d0,$E(a5)
	move.w	d0,$C(a5)
	bclr	#2,$3F(a5)
	move.b	#$C,$25(a6)
	move.w	#4,$26(a6)
	rts
CB_loc_8BB94C:
	subq.w	#1,$26(a6)
	bne.s	CB_locret_8BB960
	clr.b	(CB_Work+$1E)
	clr.b	$28(a6)
	move.b	#2,$25(a6)
CB_locret_8BB960:
	rts
CB_sub_8BB962:
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8BB978
	move.w	6(a6),6(a0)
	move.w	#$600,$24(a0)
CB_locret_8BB978:
	rts
CB_loc_8BB97A:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8BB988(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8BB988:
	dc.w	CB_loc_8BBC42-*
	dc.w	CB_loc_8BBC64-*
	dc.w	CB_loc_8BBD30-*
	dc.w	CB_loc_8BBA8C-*
	dc.w	CB_loc_8BBBAA-*
	dc.w	CB_loc_8BBBBA-*
	dc.w	CB_loc_8BBBCE-*
	dc.w	CB_loc_8BBBE0-*
	dc.w	CB_loc_8BBC1C-*
	dc.w	CB_loc_8BBB68-*
	dc.w	CB_loc_8BBACC-*
	dc.w	CB_loc_8BBAEE-*
	dc.w	CB_loc_8BBB2A-*
	dc.w	CB_loc_8BBAAC-*
	dc.w	CB_loc_8BBA28-*
	dc.w	CB_loc_8BB9AE-*
	dc.w	CB_loc_8BBD58-*
	dc.w	CB_loc_8BBD72-*
	dc.w	CB_loc_8BB9C4-*
CB_loc_8BB9AE:
	clr.b	5(a6)
	move.b	#$24,$25(a6)
	clr.w	$26(a6)
	moveq	#$C,d0
	jmp	CB_MDFade
CB_loc_8BB9C4:
	bset	#3,CB_SceneFlags
	move.b	#$F0,d0
	jsr	CB_Sound
	jsr	CB_MDFade
	moveq	#0,d0
	move.w	$26(a6),d0
	addq.w	#1,$26(a6)
	divu.w	#3,d0
	swap	d0
	tst.w	d0
	bne.s	CB_loc_8BB9FE
	lea	CB_PaletteRAM,a0
	move.w	#$80,d0
	jsr	CB_FadeToBlack
CB_loc_8BB9FE:
	cmpi.w	#$64,$26(a6)
	bcc.s	CB_loc_8BBA08
	rts
CB_loc_8BBA08:
	jmp CB_RequestFinalStage
CB_loc_8BBA28:
	subq.w	#1,$28(a6)
	bgt.s	CB_loc_8BBA86
	bmi.s	CB_loc_8BBA3E
	move.w	#$1F8,$2C(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
CB_loc_8BBA3E:
	move.l	#$4B,$10(a6)
	move.w	#$600,$20(a6)
	cmpi.w	#4,$18(a6)
	bge.s	CB_loc_8BBA6A
	addi.l	#$6000,$18(a6)
	move.l	#$19,$10(a6)
	move.w	#$400,$20(a6)
CB_loc_8BBA6A:
	move.l	$18(a6),d0
	add.l	d0,8(a6)
	move.w	8(a6),d0
	sub.w	CB_CameraProxy,d0
	subi.w	#$172,d0
	bcs.s	CB_locret_8BBA84
	addq.b	#2,$25(a6)
CB_locret_8BBA84:
	rts
CB_loc_8BBA86:
	addq.w	#2,$C(a6)
	rts
CB_loc_8BBA8C:
	subq.w	#1,$28(a6)
	bne.s	CB_loc_8BBA96
	addq.b	#2,$25(a6)
CB_loc_8BBA96:
	move.b	$28(a6),d2
	add.b	d2,d2
	jsr	CB_Sine
	ext.l	d1
	add.l	d1,$C(a6)
	bra.w	CB_sub_8BBDC8
CB_loc_8BBAAC:
	bsr.w	CB_sub_8BB1F0
	bne.s	CB_locret_8BBACA
	move.w	#$10,$28(a6)
	move.l	#$19,$10(a6)
	move.w	#$500,$20(a6)
	addq.b	#2,$25(a6)
CB_locret_8BBACA:
	rts
CB_loc_8BBACC:
	bsr.w	CB_sub_8BAD00
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	clr.w	$2C(a6)
	moveq	#$FFFFFFCD,d0
	add.w	v_screenposy,d0
	move.w	d0,$C(a6)
	addq.b	#2,$25(a6)
CB_loc_8BBAEE:
	movea.w	(CB_Work+$2),a0
	cmpi.b	#2,$25(a0)
	bne.s	CB_locret_8BBB28
	cmpi.w	#$EF,$C(a6)
	bne.s	CB_loc_8BBB0C
	addi.l	#$800,$C(a6)
	rts
CB_loc_8BBB0C:
	addq.w	#2,$C(a6)
	cmpi.w	#$F4,$C(a6)
	blt.s	CB_locret_8BBB28
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
	moveq	#$68,d0
	jmp	CB_Sound
CB_locret_8BBB28:
	rts
CB_loc_8BBB2A:
	bsr.w	CB_loc_8BBDEE
	tst.b	d1
	beq.s	CB_locret_8BBB66
	tst.b	d0
	beq.s	CB_loc_8BBB3E
	moveq	#$33,d0
	jmp	CB_Sound
CB_loc_8BBB3E:
	addq.b	#2,$25(a6)
	move.b	#$64,4(a6)
	movea.w	(CB_Work+$0),a0
	addq.b	#2,$25(a0)
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8BBB66
	move.w	6(a6),6(a0)
	move.w	#$2800,$24(a0)
CB_locret_8BBB66:
	rts
CB_loc_8BBB68:
	moveq	#$FFFFFF80,d0
	and.w	$3C(a6),d0
	beq.s	CB_loc_8BBB78
	subq.w	#4,$3C(a6)
	subq.w	#4,$3E(a6)
CB_loc_8BBB78:
	cmpi.w	#$100,$3C(a6)
	bgt.s	CB_loc_8BBBA0
	move.l	$1C(a6),d0
	add.l	d0,$C(a6)
	subi.l	#$2000,d0
	move.l	d0,$1C(a6)
	cmpi.w	#$FFD8,$16(a6)
	bgt.s	CB_locret_8BBB9E
	addq.b	#2,$25(a6)
CB_locret_8BBB9E:
	rts
CB_loc_8BBBA0:
	move.l	#$10000,$1C(a6)
	rts
CB_loc_8BBBAA:
	move.w	#$3C,$28(a6)
	move.b	#1,$2C(a6)
	addq.b	#2,$25(a6)
CB_loc_8BBBBA:
	subq.w	#1,$28(a6)
	bne.s	CB_loc_8BBBC4
	addq.b	#2,$25(a6)
CB_loc_8BBBC4:
	subi.l	#$1000,$C(a6)
	rts
CB_loc_8BBBCE:
	subq.w	#7,$C(a6)
	cmpi.w	#$FFD8,$16(a6)
	bgt.s	CB_locret_8BBBDE
	addq.b	#2,$25(a6)
CB_locret_8BBBDE:
	rts
CB_loc_8BBBE0:
	move.b	#$4B,$20(a6)
	move.w	#$200,$3C(a6)
	move.w	#$200,$3E(a6)
	move.w	#$100,$2C(a6)
	clr.w	$26(a6)
	move.b	#2,$10(a6)
	bsr.w	CB_loc_8BBDEE
	move.w	#$A0,d0
	add.w	v_screenposx,d0
	move.w	d0,8(a6)
	addi.w	#$10,$C(a6)
	addq.b	#2,$25(a6)
CB_loc_8BBC1C:
	addi.l	#$5000,$C(a6)
	cmpi.w	#$18,$16(a6)
	bne.s	CB_locret_8BBC40
	move.l	#$10000,$1C(a6)
	moveq	#$36,d0
	jsr	CB_Sound
	addq.b	#2,$25(a6)
CB_locret_8BBC40:
	rts
CB_loc_8BBC42:
	move.w	a6,(CB_Work+$E)
	move.w	#$1961,d0
	jsr	CB_SourceCommand7
	bsr.w	CB_sub_8BBE12
	clr.b	5(a6)
	move.w	#$78,$26(a6)
	addq.b	#2,$25(a6)
	rts
CB_loc_8BBC64:
	subq.w	#1,$26(a6)
	beq.s	CB_loc_8BBC6C
	rts
CB_loc_8BBC6C:
	moveq	#$1C,d0
	jsr	CB_PlayMusic
	clr.l	$18(a6)
	clr.l	$1C(a6)
	moveq	#$FFFFFFD8,d0
	add.w	v_screenposx,d0
	move.w	d0,8(a6)
	clr.w	$A(a6)
	move.w	#$A0,d0
	add.w	v_screenposy,d0
	move.w	d0,$C(a6)
	clr.w	$E(a6)
	move.w	#$120,d0
	add.w	v_screenposx,d0
	move.w	d0,$28(a6)
	move.w	#$28,d0
	add.w	v_screenposy,d0
	move.w	d0,$2A(a6)
	moveq	#0,d0
	moveq	#0,d1
	move.w	8(a6),d0
	move.w	$28(a6),d1
	sub.w	d0,d1
	add.w	d1,d1
	swap	d1
	moveq	#$C,d2
	asr.l	d2,d1
	move.w	d1,$28(a6)
	asl.l	#6,d1
	move.l	d1,$18(a6)
	moveq	#0,d1
	move.w	$C(a6),d0
	move.w	$2A(a6),d1
	sub.w	d0,d1
	swap	d1
	asr.l	#6,d1
	move.l	d1,$1C(a6)
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	move.w	#$1900,$20(a6)
	move.b	#$20,4(a6)
	clr.w	$26(a6)
	clr.w	$2C(a6)
	move.b	#$A0,5(a6)
	moveq	#6,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_8BBD28
	move.w	6(a6),6(a0)
	move.b	$24(a6),$24(a0)
	move.b	#$20,$25(a0)
CB_loc_8BBD28:
	addq.b	#2,$25(a6)
	bsr.w	CB_sub_8BBDC8
CB_loc_8BBD30:
	jsr	CB_Move
	move.w	$28(a6),d0
	ext.l	d0
	sub.l	d0,$18(a6)
	bpl.s	CB_loc_8BBD4C
	move.w	#$3C,$28(a6)
	addq.b	#2,$25(a6)
CB_loc_8BBD4C:
	tst.w	$18(a6)
	bgt.s	CB_locret_8BBD56
	bra.w	CB_sub_8BBDC8
CB_locret_8BBD56:
	rts
CB_loc_8BBD58:
	lea	CB_unk_9D3DCE,a0
	move.l	a0,$10(a6)
	move.b	#2,$10(a6)
	move.w	#$1900,$20(a6)
	addq.b	#2,$25(a6)
CB_loc_8BBD72:
	movea.w	(CB_Work+$E),a0
	cmpi.b	#$1E,$25(a0)
	bge.w	CB_sub_8BCAE8
	clr.b	5(a6)
	tst.b	$2C(a0)
	beq.s	CB_locret_8BBDC6
	move.b	4(a0),4(a6)
	addi.w	#$400,4(a6)
	move.w	8(a0),8(a6)
	move.w	$C(a0),$C(a6)
	move.b	$2D(a0),d0
	ext.w	d0
	add.w	d0,8(a6)
	move.w	$3C(a0),d0
	add.w	d0,d0
	move.w	d0,$3C(a6)
	move.w	d0,$3E(a6)
	moveq	#1,d0
	and.w	v_framecount,d0
	ror.b	#1,d0
	move.b	d0,5(a6)
CB_locret_8BBDC6:
	rts
CB_sub_8BBDC8:
	lea	CB_unk_9D3D9A,a0
	lea	CB_unk_9D3D8C,a1
	jsr	CB_sub_9D1F6C
	beq.s	CB_locret_8BBDEC
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	-2(a0),$2C(a6)
CB_locret_8BBDEC:
	rts
CB_loc_8BBDEE:
	lea	CB_unk_9D3D28,a0
	lea	CB_unk_9D3D12,a1
	jsr	CB_sub_9D1F6C
	scs	d1
	beq.s	CB_locret_8BBE10
	move.b	$10(a6),d2
	move.l	a0,$10(a6)
	move.b	d2,$10(a6)
CB_locret_8BBE10:
	rts
CB_sub_8BBE12:
	lea	CB_unk_9D3C5E,a0
	move.w	#$60,d0
	moveq	#$20,d1
	jmp CB_QueuePalette
CB_loc_8BBE22:
	moveq	#8,d7
	lea	CB_unk_8BBE2C(pc),a5
	bra.w	CB_loc_8BB278
CB_unk_8BBE2C:
	dc.b	$14
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	$16
	dc.b	0
	dc.b	$1C
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	$20
	dc.b	0
CB_sub_8BBE50:
	andi.b	#$FE,$25(a6)
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8BBE64(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8BBE64:
	dc.w	CB_loc_8BBEE0-*
	dc.w	CB_loc_8BBF2A-*
	dc.w	CB_loc_8BBF76-*
	dc.w	CB_loc_8BBEB8-*
	dc.w	CB_loc_8BBE70-*
	dc.w	CB_loc_8BBE94-*
CB_loc_8BBE70:
	movea.w	(CB_Work+$16),a0
	movea.w	(CB_Work+$18),a1
	cmpi.b	#$14,$24(a6)
	beq.s	CB_loc_8BBE82
	exg.l	a0,a1
CB_loc_8BBE82:
	ori.b	#$80,5(a0)
	addq.b	#2,$25(a6)
	ori.b	#1,$25(a6)
	rts
CB_loc_8BBE94:
	cmpi.b	#$14,$24(a6)
	bne.s	CB_loc_8BBEAC
	clr.w	(CB_Work+$12)
	addq.b	#6,$24(a6)
	clr.b	$25(a6)
	bra.w	CB_loc_8BBEE0
CB_loc_8BBEAC:
	clr.w	(CB_Work+$14)
	clr.b	(CB_Work+$1F)
	bra.w	CB_sub_8BCAE8
CB_loc_8BBEB8:
	movea.w	(a6),a0
	moveq	#0,d0
	move.w	8(a0),d0
	sub.w	8(a6),d0
	swap	d0
	asr.l	#3,d0
	move.l	d0,$18(a6)
	moveq	#0,d0
	move.w	$C(a0),d0
	sub.w	$C(a6),d0
	swap	d0
	asr.l	#3,d0
	move.l	d0,$1C(a6)
	rts
CB_loc_8BBEE0:
	cmpi.b	#$14,$24(a6)
	beq.s	CB_loc_8BBEF2
	move.w	a6,(CB_Work+$14)
	movea.w	(CB_Work+$18),a0
	bra.s	CB_loc_8BBEFA
CB_loc_8BBEF2:
	move.w	a6,(CB_Work+$12)
	movea.w	(CB_Work+$16),a0
CB_loc_8BBEFA:
	bsr.w	CB_sub_8BC3CE
	clr.l	$18(a6)
	clr.l	$1C(a6)
	move.l	#$C0000000,$18(a6)
	move.b	#1,$10(a6)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	ori.b	#1,$25(a6)
	moveq	#$62,d0
	jmp	CB_Sound
CB_loc_8BBF2A:
	cmpi.b	#$14,$24(a6)
	beq.s	CB_loc_8BBF38
	tst.w	(CB_Work+$12)
	bne.s	CB_locret_8BBF74
CB_loc_8BBF38:
	movea.w	(CB_Work+$16),a0
	movea.w	(CB_Work+$18),a1
	cmpi.b	#$14,$24(a6)
	beq.s	CB_loc_8BBF4A
	exg.l	a0,a1
CB_loc_8BBF4A:
	andi.b	#$7F,5(a0)
	move.b	#$80,5(a6)
	subi.l	#$6000,$1C(a6)
	cmpi.w	#$FFE8,$1C(a6)
	bne.s	CB_locret_8BBF74
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
	ori.b	#1,$25(a6)
CB_locret_8BBF74:
	rts
CB_loc_8BBF76:
	cmpi.b	#$14,$24(a6)
	bne.s	CB_loc_8BBFA6
	addq.w	#2,$26(a6)
	move.w	$26(a6),d2
	jsr	CB_Sine
	asr.w	#4,d1
	move.w	d1,$1A(a6)
	cmpi.w	#$180,$26(a6)
	bne.s	CB_locret_8BBFA4
	addq.b	#2,$25(a6)
	ori.b	#1,$25(a6)
CB_locret_8BBFA4:
	rts
CB_loc_8BBFA6:
	subq.w	#2,$26(a6)
	move.w	$26(a6),d2
	jsr	CB_Sine
	asr.w	#4,d1
	move.w	d1,$1A(a6)
	cmpi.b	#0,$27(a6)
	bne.s	CB_locret_8BBFCC
	addq.b	#2,$25(a6)
	ori.b	#1,$25(a6)
CB_locret_8BBFCC:
	rts
CB_sub_8BBFCE:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8BBFDC(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8BBFDC:
	dc.w	CB_loc_8BC062-*
	dc.w	CB_loc_8BC0BA-*
	dc.w	CB_loc_8BC0FC-*
	dc.w	CB_loc_8BBFFC-*
	dc.w	CB_loc_8BBFE6-*
CB_loc_8BBFE6:
	cmpi.b	#$1E,$24(a6)
	beq.s	CB_loc_8BBFF8
	addq.b	#6,$24(a6)
	clr.b	$25(a6)
	rts
CB_loc_8BBFF8:
	bra.w	CB_sub_8BCAE8
CB_loc_8BBFFC:
	move.b	$24(a6),d0
	subq.b	#2,d0
	movea.w	2(a6),a0
	cmp.b	$24(a0),d0
	bne.s	CB_loc_8BC010
	movea.w	2(a0),a0
CB_loc_8BC010:
	movea.w	$2A(a6),a1
	move.l	8(a1),d0
	move.l	$18(a1),d1
	move.l	$C(a1),d2
	move.l	$1C(a1),d3
	move.w	$26(a6),d4
	asr.w	#4,d4
	subq.w	#1,d4
CB_loc_8BC02C:
	add.l	d1,d0
	add.l	d3,d2
	dbf	d4,CB_loc_8BC02C
	move.l	d0,8(a6)
	move.l	d2,$C(a6)
	move.l	$18(a1),d0
	bmi.s	CB_loc_8BC044
	neg.l	d0
CB_loc_8BC044:
	asl.l	#3,d0
	swap	d0
	move.w	$28(a6),d1
	muls.w	d1,d0
	asr.w	#7,d0
	add.w	d0,$C(a6)
	btst	#0,$25(a1)
	beq.s	CB_locret_8BC060
	addq.b	#2,$25(a6)
CB_locret_8BC060:
	rts
CB_loc_8BC062:
	move.b	$24(a6),d0
	subq.b	#2,d0
	movea.w	2(a6),a0
	cmp.b	$24(a0),d0
	bne.s	CB_loc_8BC076
	movea.w	2(a0),a0
CB_loc_8BC076:
	bsr.w	CB_sub_8BC3CE
	clr.l	$1C(a6)
	movea.w	(CB_Work+$12),a0
	movea.w	(CB_Work+$14),a1
	cmpi.b	#$18,$24(a6)
	beq.s	CB_loc_8BC090
	exg.l	a0,a1
CB_loc_8BC090:
	move.w	a0,$2A(a6)
	movea.w	(a0),a0
	moveq	#$10,d2
CB_loc_8BC098:
	movea.w	(a0),a0
	cmpa.w	a6,a0
	beq.s	CB_loc_8BC0A4
	addi.w	#$10,d2
	bra.s	CB_loc_8BC098
CB_loc_8BC0A4:
	move.w	d2,$26(a6)
	jsr	CB_Sine
	asr.w	#8,d1
	move.w	d1,$28(a6)
	addq.b	#2,$25(a6)
	rts
CB_loc_8BC0BA:
	movea.w	$2A(a6),a1
	move.b	5(a1),5(a6)
	bpl.s	CB_locret_8BC0FA
	move.b	$24(a6),d0
	subq.b	#2,d0
	movea.w	2(a6),a0
	cmp.b	$24(a0),d0
	bne.s	CB_loc_8BC0DA
	movea.w	2(a0),a0
CB_loc_8BC0DA:
	move.l	8(a0),8(a6)
	move.l	$C(a0),$C(a6)
	move.l	$1C(a1),d0
	add.l	d0,$C(a6)
	btst	#0,$25(a1)
	beq.s	CB_locret_8BC0FA
	addq.b	#2,$25(a6)
CB_locret_8BC0FA:
	rts
CB_loc_8BC0FC:
	move.b	$24(a6),d0
	subq.b	#2,d0
	movea.w	2(a6),a0
	cmp.b	$24(a0),d0
	bne.s	CB_loc_8BC110
	movea.w	2(a0),a0
CB_loc_8BC110:
	move.w	$18(a0),d2
	movea.w	$2A(a6),a1
	add.w	$1A(a1),d2
	move.w	d2,$18(a6)
	bsr.s	CB_sub_8BC136
	btst	#0,$25(a1)
	beq.s	CB_locret_8BC134
	addq.b	#2,$25(a6)
	move.b	#1,$10(a6)
CB_locret_8BC134:
	rts
CB_sub_8BC136:
	move.b	$18(a6),d2
	jsr	CB_Sine
	ext.l	d0
	move.l	d0,d2
	add.l	d0,d0
	add.l	d2,d0
	asl.l	#5,d0
	swap	d0
	add.w	8(a0),d0
	move.w	d0,8(a6)
	ext.l	d1
	move.l	d1,d2
	add.l	d1,d1
	add.l	d2,d1
	asl.l	#5,d1
	swap	d1
	add.w	$C(a0),d1
	move.w	d1,$C(a6)
	rts
CB_sub_8BC16A:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8BC178(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8BC178:
	dc.w	CB_loc_8BC31E-*
	dc.w	CB_loc_8BC380-*
	dc.w	CB_loc_8BC3BC-*
	dc.w	CB_sub_8BC1AC-*
	dc.w	CB_sub_8BC1FC-*
	dc.w	CB_sub_8BC228-*
	dc.w	CB_loc_8BC28A-*
	dc.w	CB_sub_8BC2F4-*
	dc.w	CB_loc_8BC18C-*
	dc.w	CB_nullsub_17-*
CB_loc_8BC18C:
	movea.w	$2A(a6),a1
	btst	#0,$25(a1)
	beq.s	CB_nullsub_17
	cmpi.b	#$1C,$24(a6)
	beq.w	CB_sub_8BCAE8
	addq.b	#6,$24(a6)
	clr.b	$25(a6)
CB_nullsub_17:
	rts
CB_sub_8BC1AC:
	move.b	#1,$10(a6)
	movea.w	$2A(a6),a0
	move.w	8(a0),d1
	move.w	#$FF1C,d0
	cmpi.b	#$1C,$24(a6)
	bne.s	CB_loc_8BC1C8
	neg.w	d0
CB_loc_8BC1C8:
	add.w	d1,d0
	sub.w	8(a6),d0
	swap	d0
	clr.w	d0
	asr.l	#5,d0
	move.l	d0,$18(a6)
	moveq	#0,d0
	move.w	#$BC,d0
	add.w	v_screenposy,d0
	sub.w	$C(a6),d0
	add.w	d0,d0
	moveq	#$A,d1
	swap	d0
	asr.l	d1,d0
	move.l	d0,$2E(a6)
	clr.l	$1C(a6)
	addq.b	#2,$25(a6)
	rts
CB_sub_8BC1FC:
	cmpi.w	#$BC,$16(a6)
	blt.s	CB_loc_8BC216
	addq.b	#2,$25(a6)
	bsr.w	CB_sub_8BB3E4
	moveq	#$40,d0
	jsr	CB_Sound
	rts
CB_loc_8BC216:
	jsr	CB_Move
	move.l	$2E(a6),d0
	add.l	d0,$1C(a6)
	bra.w	CB_sub_8BB3E4
CB_sub_8BC228:
	move.w	#$BC,d0
	add.w	v_screenposy,d0
	move.w	d0,$C(a6)
	move.w	d0,$26(a6)
	clr.w	$E(a6)
	movea.w	$2A(a6),a0
	move.w	8(a0),8(a6)
	move.w	#$E4,d0
	cmpi.b	#$16,$24(a6)
	bne.s	CB_loc_8BC254
	neg.w	d0
CB_loc_8BC254:
	add.w	d0,8(a6)
	clr.w	$A(a6)
	move.l	#$260000,d0
	cmpi.b	#$1C,$24(a6)
	bne.s	CB_loc_8BC26C
	neg.l	d0
CB_loc_8BC26C:
	moveq	#4,d1
	asr.l	d1,d0
	move.l	d0,$18(a6)
	move.l	#$FF240000,d0
	asr.l	d1,d0
	move.l	d0,$1C(a6)
	asr.l	d1,d0
	move.l	d0,$2E(a6)
	addq.b	#2,$25(a6)
CB_loc_8BC28A:
	jsr	CB_Move
	bsr.w	CB_sub_8BB3E4
	move.l	$2E(a6),d0
	sub.l	d0,$1C(a6)
	bmi.s	CB_loc_8BC2B4
	move.w	$C(a6),d0
	sub.w	$26(a6),d0
	blt.s	CB_loc_8BC2B4
	neg.l	$1C(a6)
	moveq	#$40,d0
	jsr	CB_Sound
CB_loc_8BC2B4:
	movea.w	$2A(a6),a1
	cmpi.b	#$1C,$24(a6)
	beq.s	CB_loc_8BC2DA
	move.w	8(a6),d0
	sub.w	8(a1),d0
	bmi.s	CB_locret_8BC2D8
	move.w	8(a1),8(a6)
	clr.l	$18(a6)
	addq.b	#2,$25(a6)
CB_locret_8BC2D8:
	rts
CB_loc_8BC2DA:
	move.w	8(a6),d0
	sub.w	8(a1),d0
	bpl.s	CB_locret_8BC2F2
	move.w	8(a1),8(a6)
	clr.l	$18(a6)
	addq.b	#2,$25(a6)
CB_locret_8BC2F2:
	rts
CB_sub_8BC2F4:
	jsr	CB_Move
	bsr.w	CB_sub_8BB3E4
	move.l	$2E(a6),d0
	sub.l	d0,$1C(a6)
	movea.w	$2A(a6),a1
	move.w	$C(a6),d0
	sub.w	$C(a1),d0
	blt.s	CB_locret_8BC31C
	addq.b	#2,$25(a1)
	addq.b	#2,$25(a6)
CB_locret_8BC31C:
	rts
CB_loc_8BC31E:
	movea.w	(a6),a0
	movea.w	(a0),a0
	movea.w	(a0),a0
	movea.w	(a0),a0
	movea.w	(a0),a0
	movea.w	(a0),a0
	movea.w	(a0),a0
	move.w	8(a0),8(a6)
	move.w	$C(a0),$C(a6)
	move.w	#$C0C,$22(a6)
	lea	CB_unk_9D3E36,a1
	move.l	a1,$10(a6)
	move.b	#2,$10(a6)
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	move.w	#$5A00,$20(a6)
	clr.l	$1C(a6)
	addq.b	#2,$25(a6)
	cmpi.b	#$1C,$24(a6)
	beq.s	CB_loc_8BC378
	move.w	(CB_Work+$12),$2A(a6)
	rts
CB_loc_8BC378:
	move.w	(CB_Work+$14),$2A(a6)
	rts
CB_loc_8BC380:
	movea.w	$2A(a6),a1
	move.b	5(a1),5(a6)
	bpl.s	CB_locret_8BC3BA
	movea.w	(a6),a0
	movea.w	(a0),a0
	movea.w	(a0),a0
	movea.w	(a0),a0
	movea.w	(a0),a0
	movea.w	(a0),a0
	movea.w	(a0),a0
	move.l	8(a0),8(a6)
	move.l	$C(a0),$C(a6)
	move.l	$1C(a1),d0
	add.l	d0,$C(a6)
	btst	#0,$25(a1)
	beq.s	CB_locret_8BC3BA
	addq.b	#2,$25(a6)
CB_locret_8BC3BA:
	rts
CB_loc_8BC3BC:
	movea.w	(a6),a0
	movea.w	(a0),a0
	movea.w	(a0),a0
	movea.w	(a0),a0
	movea.w	(a0),a0
	movea.w	(a0),a0
	movea.w	(a0),a0
	bra.w	CB_loc_8BC110
CB_sub_8BC3CE:
	move.w	8(a0),8(a6)
	move.w	$C(a0),$C(a6)
	move.l	$18(a0),$18(a6)
	move.w	#$C0C,$22(a6)
	lea	CB_unk_9D3E3E,a1
	move.l	a1,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	move.w	#$5A00,$20(a6)
	rts
CB_loc_8BC40A:
	moveq	#7,d7
	lea	CB_unk_8BC414(pc),a5
	bra.w	CB_loc_8BB278
CB_unk_8BC414:
	dc.b	$C
	dc.b	$10
	dc.b	$60
	dc.b	$80
	dc.b	$C
	dc.b	$14
	dc.b	$54
	dc.b	$80
	dc.b	$20
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$22
	dc.b	0
	dc.b	$58
	dc.b	$80
	dc.b	$24
	dc.b	0
	dc.b	$5C
	dc.b	$80
	dc.b	$20
	dc.b	2
	dc.b	0
	dc.b	0
	dc.b	$22
	dc.b	0
	dc.b	$58
	dc.b	$80
	dc.b	$24
	dc.b	0
	dc.b	$5C
	dc.b	$80
CB_sub_8BC434:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8BC442(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8BC442:
	dc.w	CB_loc_8BC44E-*
	dc.w	CB_loc_8BC480-*
	dc.w	CB_loc_8BC4D0-*
	dc.w	CB_loc_8BC4F4-*
	dc.w	CB_loc_8BC4F8-*
	dc.w	CB_loc_8BC516-*
CB_loc_8BC44E:
	tst.b	(CB_Work+$1E)
	beq.s	CB_loc_8BC456
	rts
CB_loc_8BC456:
	move.w	a6,(CB_Work+$12)
	bsr.w	CB_sub_8BC6C4
	moveq	#$61,d0
	jsr	CB_Sound
	move.w	#1,$20(a6)
	move.w	#$48,$28(a6)
	move.w	CB_CameraProxy,d0
	addi.w	#$130,d0
	move.w	d0,8(a6)
	bra.s	CB_loc_8BC4A2
CB_loc_8BC480:
	tst.b	(CB_Work+$1E)
	beq.s	CB_loc_8BC488
	rts
CB_loc_8BC488:
	move.w	a6,(CB_Work+$14)
	clr.w	$20(a6)
	move.w	#0,$28(a6)
	move.w	CB_CameraProxy,d0
	addi.w	#$10,d0
	move.w	d0,8(a6)
CB_loc_8BC4A2:
	move.w	(CB_CameraProxy+$10),d0
	addi.w	#$130,d0
	move.w	d0,$C(a6)
	move.w	d0,$18(a6)
	clr.w	$1A(a6)
	clr.w	$26(a6)
	clr.w	$A(a6)
	clr.w	$E(a6)
	move.w	#$1070,$22(a6)
	move.b	#4,$25(a6)
	rts
CB_loc_8BC4D0:
	addq.w	#2,$1A(a6)
	cmpi.w	#$E0,$1A(a6)
	bne.s	CB_loc_8BC4E0
	addq.b	#2,$25(a6)
CB_loc_8BC4E0:
	move.w	$18(a6),d0
	sub.w	$1A(a6),d0
	move.w	d0,$C(a6)
	bsr.w	CB_sub_8BC65C
	bra.w	CB_loc_8BC52E
CB_loc_8BC4F4:
	bra.w	CB_sub_8BC65C
CB_loc_8BC4F8:
	subq.w	#2,$1A(a6)
	bne.s	CB_loc_8BC502
	addq.b	#2,$25(a6)
CB_loc_8BC502:
	move.w	$18(a6),d0
	sub.w	$1A(a6),d0
	move.w	d0,$C(a6)
	bsr.w	CB_sub_8BC65C
	bra.w	CB_loc_8BC52E
CB_loc_8BC516:
	bsr.w	CB_sub_8BC6AE
	moveq	#1,d0
	and.w	$20(a6),d0
	move.b	CB_byte_8BC52C(pc,d0.w),d0
	and.b	d0,(CB_Work+$1F)
	bra.w	CB_sub_8BCAE8
CB_byte_8BC52C:
	dc.b	$55
	dc.b	$AA
CB_loc_8BC52E:
	lea	CB_CameraProxy,a1
	lea	(CB_Work+$22),a5
	tst.w	$28(a6)
	bne.s	CB_loc_8BC540
	adda.w	#$20,a5
CB_loc_8BC540:
	move.w	$10(a1),d0
	add.w	$1A(a6),d0
	lea	CB_VScrollRAM,a0
	adda.w	$28(a6),a0
	move.w	(a0),d1
	move.w	d0,(a0)
	move.w	d0,4(a0)
	move.w	d0,d2
	eor.w	d1,d2
	btst	#4,d2
	bne.s	CB_loc_8BC566
	clr.l	(a5)
	rts
CB_loc_8BC566:
	cmp.w	d1,d0
	ble.s	CB_loc_8BC56E
	addi.w	#$F0,d0
CB_loc_8BC56E:
	move.w	8(a6),d1
	subi.w	#$10,d1
	exg.l	d0,d1
	move.w	d0,d6
	move.w	d1,d7
	jsr	CB_VRAMAddress
	swap	d2
	move.w	$1A(a1),d2
	move.l	d2,(a5)
	addi.l	#$800000,d2
	move.l	d2,8(a5)
	subi.l	#$7C0000,d2
	move.l	d2,$10(a5)
	addi.l	#$800000,d2
	move.l	d2,$18(a5)
	movea.l	$28(a1),a4
	lea	4(a5),a5
	bsr.s	CB_sub_8BC5BE
	move.w	d6,d0
	move.w	d7,d1
	addi.w	#$10,d0
	lea	$10(a5),a5
CB_sub_8BC5BE:
	jsr	CB_SourceChunkQuery
	move.w	(a0),d1
	andi.w	#$3FF,d1
	asl.w	#3,d1
	lea	(a4,d1.w),a3
 if Hybrid32X
 jsr (Mars_MapA3).l
 endc
	moveq	#$C,d0
	and.b	(a0),d0
	jmp	CB_loc_8BC5D8(pc,d0.w)
CB_loc_8BC5D8:
	bra.w	CB_loc_8BC5E8
	bra.w	CB_loc_8BC5F0
	bra.w	CB_loc_8BC614
	bra.w	CB_loc_8BC638
CB_loc_8BC5E8:
	move.l	(a3)+,(a5)
	move.l	(a3),8(a5)
	rts
CB_loc_8BC5F0:
	move.w	#$800,d0
	move.w	(a3)+,d1
	eor.w	d0,d1
	move.w	d1,2(a5)
	move.w	(a3)+,d1
	eor.w	d0,d1
	move.w	d1,(a5)
	move.w	(a3)+,d1
	eor.w	d0,d1
	move.w	d1,$A(a5)
	move.w	(a3),d1
	eor.w	d0,d1
	move.w	d1,8(a5)
	rts
CB_loc_8BC614:
	move.w	#$1000,d0
	move.w	(a3)+,d1
	eor.w	d0,d1
	move.w	d1,8(a5)
	move.w	(a3)+,d1
	eor.w	d0,d1
	move.w	d1,$A(a5)
	move.w	(a3)+,d1
	eor.w	d0,d1
	move.w	d1,(a5)
	move.w	(a3),d1
	eor.w	d0,d1
	move.w	d1,2(a5)
	rts
CB_loc_8BC638:
	move.w	#$1800,d0
	move.w	(a3)+,d1
	eor.w	d0,d1
	move.w	d1,$A(a5)
	move.w	(a3)+,d1
	eor.w	d0,d1
	move.w	d1,8(a5)
	move.w	(a3)+,d1
	eor.w	d0,d1
	move.w	d1,2(a5)
	move.w	(a3),d1
	eor.w	d0,d1
	move.w	d1,(a5)
	rts
CB_sub_8BC65C:
	movea.w	CB_PlayerPointer,a0
	bsr.s	CB_loc_8BC666
	movea.w	CB_PartnerPointer,a0
CB_loc_8BC666:
	moveq	#3,d0
	jsr	CB_SolidPlayer
	beq.s	CB_locret_8BC6AC
	move.w	$C(a6),d0
	moveq	#0,d1
	move.b	$23(a6),d1
	sub.w	d1,d0
	move.b	$23(a0),d1
	add.w	d1,d1
	sub.w	d1,d0
	sub.w	(CB_CameraProxy+$10),d0
	bpl.s	CB_locret_8BC6AC
	moveq	#4,d0
	swap	d0
	cmpi.w	#$A0,$14(a0)
	blt.s	CB_loc_8BC698
	neg.l	d0
CB_loc_8BC698:
	moveq	#0,d1
	pea	(a0)
	jsr	CB_AddPlayerVelocity
	movea.l	(sp)+,a0
	moveq	#1,d0
	jmp	CB_Hurt
CB_locret_8BC6AC:
	rts
CB_sub_8BC6AE:
	lea	CB_CameraProxy,a0
	bclr	#0,$3F(a0)
	move.w	#$104,$1E(a0)
	clr.l	CB_RasterCallback
	rts
CB_sub_8BC6C4:
	lea	CB_VScrollRAM,a0
	move.w	(CB_CameraProxy+$10),d0
	swap	d0
	move.w	(CB_BGCameraProxy+$10),d0
	moveq	#$13,d1
CB_loc_8BC6D4:
	move.l	d0,(a0)+
	dbf	d1,CB_loc_8BC6D4
	lea	CB_CameraProxy,a0
	bset	#0,$3F(a0)
	move.w	#$10C,$1E(a0)
	lea	(CB_Work+$22),a0
	moveq	#7,d0
CB_loc_8BC6F0:
	clr.l	(a0)+
	clr.l	(a0)+
	dbf	d0,CB_loc_8BC6F0
	lea	CB_sub_8BC702(pc),a0
	move.l	a0,CB_RasterCallback
	rts
CB_sub_8BC702:
	lea	(CB_Work+$22),a0
	lea	vdp_data_port,a1
	lea	vdp_control_port,a2
	moveq	#7,d0
CB_loc_8BC714:
	tst.l	(a0)
	beq.s	CB_loc_8BC720
	move.l	(a0)+,(a2)
	move.l	(a0)+,(a1)
	dbf	d0,CB_loc_8BC714
CB_loc_8BC720:
	clr.l	(CB_Work+$22)
	rts
CB_sub_8BC726:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8BC734(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8BC734:
	dc.w	CB_loc_8BC740-*
	dc.w	CB_loc_8BC7A0-*
	dc.w	CB_loc_8BC7CE-*
	dc.w	CB_loc_8BC7D2-*
	dc.w	CB_loc_8BC7DC-*
	dc.w	CB_loc_8BC7FA-*
CB_loc_8BC740:
	clr.b	5(a6)
	movea.w	2(a6),a0
	cmpi.b	#6,$25(a0)
	bne.s	CB_locret_8BC79E
	movea.w	2(a6),a0
	move.w	8(a0),8(a6)
	move.w	(CB_CameraProxy+$10),d0
	addi.w	#$60,d0
	move.w	d0,$C(a6)
	move.w	$20(a0),$20(a6)
	move.b	#$11,$20(a6)
	move.w	#$D60,$22(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	lea	CB_unk_8BC806(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$10,$26(a6)
	ori.b	#$80,5(a6)
	addq.b	#2,$25(a6)
CB_locret_8BC79E:
	rts
CB_loc_8BC7A0:
	subq.w	#1,$26(a6)
	bne.s	CB_loc_8BC7AA
	addq.b	#2,$25(a6)
CB_loc_8BC7AA:
	moveq	#1,d0
	btst	#0,$21(a6)
	beq.s	CB_loc_8BC7B6
	neg.w	d0
CB_loc_8BC7B6:
	add.w	d0,8(a6)
	tst.w	d0
	bpl.s	CB_loc_8BC7CE
	moveq	#$FFFFFFF7,d0
	and.b	$27(a6),d0
	bne.s	CB_loc_8BC7CE
	moveq	#$55,d0
	jsr	CB_Sound
CB_loc_8BC7CE:
	bra.w	CB_sub_8BB3E4
CB_loc_8BC7D2:
	move.w	#$10,$26(a6)
	addq.b	#2,$25(a6)
CB_loc_8BC7DC:
	subq.w	#1,$26(a6)
	bne.s	CB_loc_8BC7E6
	addq.b	#2,$25(a6)
CB_loc_8BC7E6:
	moveq	#$FFFFFFFF,d0
	btst	#0,$21(a6)
	beq.s	CB_loc_8BC7F2
	neg.w	d0
CB_loc_8BC7F2:
	add.w	d0,8(a6)
	bra.w	CB_sub_8BB3E4
CB_loc_8BC7FA:
	movea.w	2(a6),a0
	addq.b	#2,$25(a0)
	bra.w	CB_sub_8BCAE8
CB_unk_8BC806:
	dc.b	$B0
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	$D0
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	$F0
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	$30
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	$50
	dc.b	0
	dc.b	$10
	dc.b	$80
CB_sub_8BC81E:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8BC82C(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8BC82C:
	dc.w	CB_loc_8BC840-*
	dc.w	CB_sub_8BC8B6-*
	dc.w	CB_sub_8BC8D6-*
	dc.w	CB_sub_8BC8F8-*
	dc.w	CB_sub_8BC940-*
	dc.w	CB_sub_8BC8B6-*
	dc.w	CB_sub_8BC8D6-*
	dc.w	CB_sub_8BC8F8-*
	dc.w	CB_sub_8BC940-*
	dc.w	CB_loc_8BC960-*
CB_loc_8BC840:
	clr.b	5(a6)
	movea.w	2(a6),a0
	cmpi.b	#4,$25(a0)
	beq.s	CB_loc_8BC852
	rts
CB_loc_8BC852:
	move.w	#$E0,d0
	add.w	v_screenposy,d0
	move.w	d0,$C(a6)
	lea	CB_unk_8BC96C(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	#$5A,$20(a6)
	movea.w	2(a6),a0
	moveq	#0,d7
	move.b	$21(a0),d7
	move.b	d7,$21(a6)
	move.w	d7,d0
	add.w	d0,d0
	add.w	d0,d0
	movem.w	CB_word_8BC8AE(pc,d0.w),d1-d2
	add.w	v_screenposx,d1
	move.w	d1,8(a6)
	move.w	d2,$18(a6)
	clr.w	$26(a6)
	move.w	#$7FFF,$16(a6)
	move.w	#$C0C,$22(a6)
	addq.b	#2,$25(a6)
	rts
CB_word_8BC8AE:
	dc.w	$B0
	dc.w	4
	dc.w	$90
	dc.w	$FFFC
CB_sub_8BC8B6:
	cmpi.w	#$B0,$16(a6)
	bgt.s	CB_loc_8BC8CA
	move.b	#$80,5(a6)
	addq.b	#2,$25(a6)
	rts
CB_loc_8BC8CA:
	subq.w	#1,$C(a6)
	bchg	#7,5(a6)
	rts
CB_sub_8BC8D6:
	subq.w	#1,$26(a6)
	bpl.s	CB_loc_8BC8E2
	move.w	#$1E,$26(a6)
CB_loc_8BC8E2:
	bne.s	CB_locret_8BC8F6
	addq.b	#2,$25(a6)
	tst.w	$18(a6)
	bpl.s	CB_locret_8BC8F6
	moveq	#$3C,d0
	jsr	CB_Sound
CB_locret_8BC8F6:
	rts
CB_sub_8BC8F8:
	move.w	$18(a6),d0
	bmi.s	CB_loc_8BC910
	cmpi.w	#$104,$14(a6)
	blt.s	CB_loc_8BC922
	neg.w	$18(a6)
	addq.b	#2,$25(a6)
	rts
CB_loc_8BC910:
	cmpi.w	#$3C,$14(a6)
	bgt.s	CB_loc_8BC922
	neg.w	$18(a6)
	addq.b	#2,$25(a6)
	rts
CB_loc_8BC922:
	add.w	d0,8(a6)
	moveq	#3,d0
	movea.w	CB_PlayerPointer,a0
	jsr	CB_SolidPlayer
	moveq	#3,d0
	movea.w	CB_PartnerPointer,a0
	jmp	CB_SolidPlayer
	rts
CB_sub_8BC940:
	cmpi.w	#$D0,$16(a6)
	blt.s	CB_loc_8BC954
	bchg	#0,$21(a6)
	addq.b	#2,$25(a6)
	rts
CB_loc_8BC954:
	addq.w	#1,$C(a6)
	bchg	#7,5(a6)
	rts
CB_loc_8BC960:
	movea.w	2(a6),a0
	addq.b	#2,$25(a0)
	bra.w	CB_sub_8BCAE8
CB_unk_8BC96C:
	dc.b	0
	dc.b	0
	dc.b	8
	dc.b	$81
CB_sub_8BC970:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8BC97E(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8BC97E:
	dc.w	CB_sub_8BC9DC-*
	dc.w	CB_sub_8BC9DC-*
	dc.w	CB_sub_8BC9DC-*
	dc.w	CB_sub_8BC9DC-*
	dc.w	CB_sub_8BC9DC-*
	dc.w	CB_sub_8BC9DC-*
	dc.w	CB_sub_8BC9DC-*
	dc.w	CB_sub_8BC9DC-*
	dc.w	CB_sub_8BC9DC-*
	dc.w	CB_sub_8BC9DC-*
	dc.w	CB_sub_8BC9DC-*
	dc.w	CB_sub_8BC9DC-*
	dc.w	CB_sub_8BC9DC-*
	dc.w	CB_sub_8BC9DC-*
	dc.w	CB_sub_8BC9DC-*
	dc.w	CB_sub_8BC9DC-*
	dc.w	CB_sub_8BC9DC-*
	dc.w	CB_sub_8BC9DC-*
	dc.w	CB_sub_8BC9DC-*
	dc.w	CB_sub_8BC9DC-*
	dc.w	CB_loc_8BCA34-*
	dc.w	CB_loc_8BCA56-*
CB_sub_8BC9AA:
	lea	(CB_Work+$22),a0
	lea	vdp_data_port,a1
	lea	4(a1),a2
	moveq	#$13,d7
	move.w	(CB_CameraProxy+$1A),d6
	move.w	#$80,d5
	moveq	#0,d4
CB_loc_8BC9C4:
	move.w	(a0)+,d0
	beq.s	CB_loc_8BC9D6
	move.w	d0,(a2)
	move.w	d6,(a2)
	move.l	d4,(a1)
	add.w	d5,d0
	move.w	d0,(a2)
	move.w	d6,(a2)
	move.l	d4,(a1)
CB_loc_8BC9D6:
	dbf	d7,CB_loc_8BC9C4
	rts
CB_sub_8BC9DC:
	move.w	d0,$26(a6)
	bne.s	CB_loc_8BC9EE
	bsr.w	CB_sub_8BC6C4
	lea	CB_sub_8BC9AA(pc),a0
	move.l	a0,CB_RasterCallback
CB_loc_8BC9EE:
	clr.w	4(a6)
	move.w	#$1018,$22(a6)
	move.w	$26(a6),d7
	move.w	d7,d1
	lsl.w	#3,d1
	addq.w	#8,d1
	add.w	CB_CameraProxy,d1
	move.w	d1,8(a6)
	move.l	#$D00000,d1
	move.l	d1,$C(a6)
	clr.l	$28(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	jsr	RandomNumber
	andi.w	#$1F,d0
	move.w	d0,$2C(a6)
	move.b	#$28,$25(a6)
CB_loc_8BCA34:
	subq.w	#1,$2C(a6)
	bpl.s	CB_loc_8BCA54
	addq.b	#2,$25(a6)
	clr.l	CB_EndingFlags
	cmpi.w	#$14,$26(a6)
	bne.s	CB_loc_8BCA54
	movea.w	(CB_Work+$2),a0
	move.b	#$10,$25(a0)
CB_loc_8BCA54:
	bra.s	CB_loc_8BCAAE
CB_loc_8BCA56:
	move.l	$1C(a6),d0
	cmpi.w	#5,$1C(a6)
	bge.s	CB_loc_8BCA6A
	addi.l	#$1000,$1C(a6)
CB_loc_8BCA6A:
	cmpi.w	#$110,$28(a6)
	bgt.s	CB_loc_8BCAAE
	add.l	d0,$C(a6)
	move.l	$28(a6),d1
	move.l	d1,d2
	sub.l	d0,d1
	move.l	d1,$28(a6)
	move.w	$26(a6),d0
	lea	(CB_Work+$22),a2
	clr.w	(a2,d0.w)
	add.w	d0,d0
	swap	d1
	move.w	d1,d3
	add.w	(CB_CameraProxy+$10),d3
	lea	CB_VScrollRAM,a0
	move.w	d3,(a0,d0.w)
	swap	d2
	eor.w	d2,d1
	btst	#3,d1
	beq.s	CB_loc_8BCAAE
	bsr.w	CB_sub_8BCAC8
CB_loc_8BCAAE:
	movea.w	CB_PlayerPointer,a0
	moveq	#3,d0
	jsr	CB_SolidPlayer
	movea.w	CB_PartnerPointer,a0
	moveq	#3,d0
	jmp	CB_SolidPlayer
	rts
CB_sub_8BCAC8:
	lea	CB_CameraProxy,a1
	move.w	8(a6),d0
	move.w	$10(a1),d1
	add.w	$28(a6),d1
	jsr	CB_VRAMAddress
	move.w	$26(a6),d3
	move.w	d2,(a2,d3.w)
	rts
CB_sub_8BCAE8:
	jsr	CB_Delete
	rts
CB_loc_8BCAF0:
	bsr.w	CB_sub_8BB1F0
	beq.s	CB_sub_8BCAE8
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	CB_off_8BCB04(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
CB_off_8BCB04:
	dc.w	CB_loc_8BCB0A-*
	dc.w	CB_loc_8BCB22-*
	dc.w	CB_loc_8BCB4E-*
CB_loc_8BCB0A:
	clr.w	4(a6)
	move.l	#$1050000,$30(a6)
	move.l	#CB_unk_9D3F66,$34(a6)
	addq.b	#2,$25(a6)
CB_loc_8BCB22:
	lea	(CB_Work+$4),a0
	moveq	#0,d0
	moveq	#4,d1
CB_loc_8BCB2A:
	tst.w	(a0)+
	bpl.s	CB_loc_8BCB30
	addq.b	#1,d0
CB_loc_8BCB30:
	dbf	d1,CB_loc_8BCB2A
	cmpi.b	#3,d0
	bgt.s	CB_loc_8BCB4E
	move.l	#$1020000,$30(a6)
	move.l	#CB_unk_9D3F8C,$34(a6)
	addq.b	#2,$25(a6)
CB_loc_8BCB4E:
	lea	$30(a6),a0
	subq.b	#1,(a0)
	bne.s	CB_locret_8BCB80
	move.b	1(a0),(a0)
	move.w	2(a0),d0
	movea.l	4(a0),a1
	moveq	#0,d1
CB_loc_8BCB64:
	move.b	(a1,d0.w),d1
	bpl.s	CB_loc_8BCB72
	clr.w	d0
	move.w	d0,2(a0)
	bra.s	CB_loc_8BCB64
CB_loc_8BCB72:
	swap	d1
	move.b	1(a1,d0.w),d1
	move.l	d1,v_pal_dry+$1C
	addq.w	#2,2(a0)
CB_locret_8BCB80:
	rts
CB_CalcAngle:
	movem.l	d1-d5,-(sp)
	sub.w	d1,d3
	beq.s	CB_loc_8F5A36
	smi	d0
	bpl.s	CB_loc_8F59EA
	neg.w	d3
CB_loc_8F59EA:
	sub.w	d2,d4
	beq.s	CB_loc_8F5A48
	smi	d5
	bpl.s	CB_loc_8F59F4
	neg.w	d4
CB_loc_8F59F4:
	ext.l	d4
	asl.l	#8,d4
	divu.w	d3,d4
	moveq	#0,d1
	moveq	#$3F,d2
	swap	d5
CB_loc_8F5A00:
	move.w	d2,d3
	add.w	d1,d3
	lsr.w	#1,d3
	move.w	d3,d5
	add.w	d5,d5
	cmp.w	CB_word_8F5A52(pc,d5.w),d4
	bcs.s	CB_loc_8F5A14
	move.w	d3,d1
	move.w	d2,d3
CB_loc_8F5A14:
	move.w	d3,d2
	sub.w	d1,d3
	subq.w	#1,d3
	bne.s	CB_loc_8F5A00
	swap	d5
	andi.w	#$80,d0
	eor.b	d0,d5
	bpl.s	CB_loc_8F5A2E
	sub.b	d2,d0
	movem.l	(sp)+,d1-d5
	rts
CB_loc_8F5A2E:
	add.b	d2,d0
	movem.l	(sp)+,d1-d5
	rts
CB_loc_8F5A36:
	sub.w	d2,d4
	smi	d0
	andi.w	#$80,d0
	addi.w	#$40,d0
	movem.l	(sp)+,d1-d5
	rts
CB_loc_8F5A48:
	andi.w	#$80,d0
	movem.l	(sp)+,d1-d5
	rts
CB_word_8F5A52:
	dc.w	0, 6, $D, $13, $19, $20, $26, $2C
	dc.w	$33, $39, $40, $47, $4E, $55, $5C, $63
	dc.w	$6A, $71, $79, $81, $89, $91, $99, $A2
	dc.w	$AB, $B4, $BE, $C8, $D2, $DD, $E8, $F4
	dc.w	$100, $10D, $11A, $129, $138, $148, $159, $16B
	dc.w	$17F, $194, $1AB, $1C4, $1DF, $1FD, $21D, $242
	dc.w	$26A, $298, $2CB, $307, $34C, $39D, $3FE, $474
	dc.w	$507, $5C3, $6BE, $81C, $A27, $D8F, $145B, $28BC
CB_CalcSqrtOriginal:
	move.l	d0,d1
	moveq	#0,d2
	moveq	#0,d3
	moveq	#$F,d4
CB_loc_8F5ADA:
	add.w	d0,d0
	add.l	d1,d1
	addx.l	d3,d3
	add.l	d1,d1
	addx.l	d3,d3
	add.l	d2,d2
	addq.l	#1,d2
	cmp.l	d2,d3
	bcs.s	CB_loc_8F5AF8
	addq.w	#1,d0
	sub.l	d2,d3
	addq.l	#1,d2
	dbf	d4,CB_loc_8F5ADA
	rts
CB_loc_8F5AF8:
	subq.l	#1,d2
	dbf	d4,CB_loc_8F5ADA
	rts
CB_sub_9D1F6C:
	subq.b	#1,$26(a6)
	bpl.s	CB_loc_9D1F76
	clr.b	$27(a6)
CB_loc_9D1F76:
	beq.s	CB_loc_9D1F7C
	cmp.w	d0,d0
	rts
CB_loc_9D1F7C:
	moveq	#0,d1
	moveq	#0,d2
CB_loc_9D1F80:
	moveq	#0,d0
	move.b	$27(a6),d0
	move.b	(a1,d0.w),d1
	bmi.s	CB_loc_9D1FA6
	move.b	d1,$26(a6)
	move.b	1(a1,d0.w),d1
	add.w	d1,d1
	adda.w	(a0,d1.w),a0
	addq.b	#2,$27(a6)
	ori.w	#$80,4(a6)
	rts
CB_loc_9D1FA6:
	add.b	d1,d1
	jmp	CB_loc_9D1FAC(pc,d1.w)
CB_loc_9D1FAC:
	bra.s	CB_loc_9D1FB6
	bra.s	CB_loc_9D1FBC
	bra.s	CB_loc_9D1FC8
	bra.s	CB_loc_9D1FDE
	rts
CB_loc_9D1FB6:
	clr.b	$27(a6)
	bra.s	CB_loc_9D1F80
CB_loc_9D1FBC:
	move.b	1(a1,d0.w),d1
	add.b	d1,d1
	add.b	d1,$27(a6)
	bra.s	CB_loc_9D1F80
CB_loc_9D1FC8:
	move.b	1(a1,d0.w),d1
	move.w	d1,-(sp)
	addq.b	#2,$27(a6)
	bsr.s	CB_loc_9D1F80
	movem.w	(sp)+,d0
	ori	#1,ccr
	rts
CB_loc_9D1FDE:
	andi.w	#$FF7F,4(a6)
	addq.b	#2,$27(a6)
	move.b	1(a1,d0.w),d1
	move.b	d1,$26(a6)
	rts
CB_sub_9D1FF2:
	btst	#5,5(a0)
	beq.s	CB_loc_9D1FFE
	sub.b	d0,d0
	rts
CB_loc_9D1FFE:
	moveq	#3,d0
	move.w	8(a6),d1
	move.w	8(a0),d2
	moveq	#0,d3
	move.b	$22(a0),d3
	sub.w	d2,d1
	bpl.s	CB_loc_9D2018
	bclr	#0,d0
	neg.w	d1
CB_loc_9D2018:
	sub.w	d3,d1
	bcc.s	CB_locret_9D2036
	move.w	$C(a6),d1
	move.w	$C(a0),d2
	moveq	#0,d3
	move.b	$23(a0),d3
	sub.w	d2,d1
	bpl.s	CB_loc_9D2034
	bclr	#1,d0
	neg.w	d1
CB_loc_9D2034:
	sub.w	d3,d1
CB_locret_9D2036:
	rts
CB_sub_9D2038:
	btst	#5,5(a0)
	beq.s	CB_loc_9D2044
	sub.b	d0,d0
	rts
CB_loc_9D2044:
	moveq	#3,d4
	move.w	8(a0),d2
	moveq	#0,d3
	move.b	$22(a0),d3
	sub.w	d2,d0
	bpl.s	CB_loc_9D205A
	bclr	#0,d4
	neg.w	d0
CB_loc_9D205A:
	sub.w	d3,d0
	bcc.s	CB_locret_9D2076
	move.w	$C(a0),d2
	moveq	#0,d3
	move.b	$23(a0),d3
	sub.w	d2,d1
	bpl.s	CB_loc_9D2072
	bclr	#1,d4
	neg.w	d1
CB_loc_9D2072:
	move.w	d4,d2
	sub.w	d3,d1
CB_locret_9D2076:
	rts
CB_unk_9D2078:
	dc.b	3
	dc.b	0
	dc.b	$83
	dc.b	5
	dc.b	3
	dc.b	1
	dc.b	$83
	dc.b	5
	dc.b	3
	dc.b	2
	dc.b	$83
	dc.b	5
	dc.b	3
	dc.b	3
	dc.b	$83
	dc.b	5
	dc.b	3
	dc.b	4
	dc.b	$83
	dc.b	5
	dc.b	3
	dc.b	5
	dc.b	$83
	dc.b	5
	dc.b	3
	dc.b	1
	dc.b	$83
	dc.b	5
	dc.b	3
	dc.b	3
	dc.b	$83
	dc.b	4
	dc.b	$82
	dc.b	0
	dc.b	$83
	dc.b	1
	dc.b	$80
	dc.b	$80
CB_off_9D209E:
	dc.w	CB_unk_9D20AA-CB_off_9D209E
	dc.w	CB_unk_9D20AC-CB_off_9D209E
	dc.w	CB_unk_9D20AE-CB_off_9D209E
	dc.w	CB_unk_9D20B0-CB_off_9D209E
	dc.w	CB_unk_9D20B2-CB_off_9D209E
	dc.w	CB_unk_9D20B4-CB_off_9D209E
CB_unk_9D20AA:
	dc.b	$2D
	dc.b	0
CB_unk_9D20AC:
	dc.b	$2E
	dc.b	0
CB_unk_9D20AE:
	dc.b	$2F
	dc.b	0
CB_unk_9D20B0:
	dc.b	$2D
	dc.b	1
CB_unk_9D20B2:
	dc.b	$2E
	dc.b	1
CB_unk_9D20B4:
	dc.b	$2F
	dc.b	1
CB_unk_9D20B6:
	dc.b	$83
	dc.b	2
	dc.b	2
	dc.b	0
	dc.b	$83
	dc.b	2
	dc.b	2
	dc.b	1
	dc.b	$83
	dc.b	2
	dc.b	2
	dc.b	2
	dc.b	$83
	dc.b	2
	dc.b	2
	dc.b	3
	dc.b	$83
	dc.b	2
	dc.b	2
	dc.b	4
	dc.b	$83
	dc.b	2
	dc.b	2
	dc.b	5
	dc.b	$83
	dc.b	2
	dc.b	2
	dc.b	6
	dc.b	$83
	dc.b	2
	dc.b	2
	dc.b	7
	dc.b	$80
	dc.b	$80
CB_off_9D20D8:
	dc.w	CB_unk_9D20E8-CB_off_9D20D8
	dc.w	CB_unk_9D20EA-CB_off_9D20D8
	dc.w	CB_unk_9D20EC-CB_off_9D20D8
	dc.w	CB_unk_9D20EE-CB_off_9D20D8
	dc.w	CB_unk_9D20F0-CB_off_9D20D8
	dc.w	CB_unk_9D20F2-CB_off_9D20D8
	dc.w	CB_unk_9D20F4-CB_off_9D20D8
	dc.w	CB_unk_9D20F6-CB_off_9D20D8
CB_unk_9D20E8:
	dc.b	$2B
	dc.b	0
CB_unk_9D20EA:
	dc.b	$2C
	dc.b	0
CB_unk_9D20EC:
	dc.b	$2B
	dc.b	1
CB_unk_9D20EE:
	dc.b	$2C
	dc.b	1
CB_unk_9D20F0:
	dc.b	$2B
	dc.b	2
CB_unk_9D20F2:
	dc.b	$2C
	dc.b	2
CB_unk_9D20F4:
	dc.b	$2B
	dc.b	3
CB_unk_9D20F6:
	dc.b	$2C
	dc.b	3
CB_unk_9D20F8:
	dc.b	2
	dc.b	0
	dc.b	$83
	dc.b	4
	dc.b	2
	dc.b	3
	dc.b	$83
	dc.b	4
	dc.b	2
	dc.b	1
	dc.b	$83
	dc.b	4
	dc.b	2
	dc.b	4
	dc.b	$83
	dc.b	4
	dc.b	2
	dc.b	2
	dc.b	$83
	dc.b	4
	dc.b	2
	dc.b	5
	dc.b	$83
	dc.b	4
	dc.b	2
	dc.b	6
	dc.b	$83
	dc.b	4
	dc.b	$80
	dc.b	$80
CB_off_9D2116:
	dc.w	CB_unk_9D212A-CB_off_9D2116
	dc.w	CB_unk_9D212C-CB_off_9D2116
	dc.w	CB_unk_9D212E-CB_off_9D2116
	dc.w	CB_unk_9D2130-CB_off_9D2116
	dc.w	CB_unk_9D2132-CB_off_9D2116
	dc.w	CB_unk_9D2134-CB_off_9D2116
	dc.w	CB_unk_9D2136-CB_off_9D2116
	dc.w	CB_unk_9D2138-CB_off_9D2116
	dc.w	CB_unk_9D213A-CB_off_9D2116
	dc.w	CB_unk_9D213C-CB_off_9D2116
CB_unk_9D212A:
	dc.b	$25
	dc.b	0
CB_unk_9D212C:
	dc.b	$25
	dc.b	1
CB_unk_9D212E:
	dc.b	$26
	dc.b	0
CB_unk_9D2130:
	dc.b	$26
	dc.b	1
CB_unk_9D2132:
	dc.b	$29
	dc.b	0
CB_unk_9D2134:
	dc.b	$29
	dc.b	1
CB_unk_9D2136:
	dc.b	$29
	dc.b	2
CB_unk_9D2138:
	dc.b	$2A
	dc.b	0
CB_unk_9D213A:
	dc.b	$2A
	dc.b	1
CB_unk_9D213C:
	dc.b	$2A
	dc.b	2
CB_unk_9D213E:
	dc.b	2
	dc.b	0
	dc.b	$83
	dc.b	$16
	dc.b	2
	dc.b	1
	dc.b	$83
	dc.b	5
	dc.b	2
	dc.b	4
	dc.b	$83
	dc.b	5
	dc.b	2
	dc.b	5
	dc.b	$83
	dc.b	$1E
	dc.b	2
	dc.b	0
	dc.b	2
	dc.b	1
	dc.b	$83
	dc.b	$C
	dc.b	$80
	dc.b	$80
CB_unk_9D2156:
	dc.b	4
	dc.b	1
	dc.b	2
	dc.b	2
	dc.b	$83
	dc.b	5
	dc.b	2
	dc.b	6
	dc.b	$83
	dc.b	5
	dc.b	2
	dc.b	3
	dc.b	$83
	dc.b	2
	dc.b	2
	dc.b	7
	dc.b	$82
	dc.b	0
	dc.b	$83
	dc.b	$3C
	dc.b	$81
	dc.b	$FF
CB_off_9D216C:
	dc.w	CB_unk_9D217C-CB_off_9D216C
	dc.w	CB_unk_9D217E-CB_off_9D216C
	dc.w	CB_unk_9D2180-CB_off_9D216C
	dc.w	CB_unk_9D2182-CB_off_9D216C
	dc.w	CB_unk_9D2184-CB_off_9D216C
	dc.w	CB_unk_9D2186-CB_off_9D216C
	dc.w	CB_unk_9D2188-CB_off_9D216C
	dc.w	CB_unk_9D218A-CB_off_9D216C
CB_unk_9D217C:
	dc.b	$25
	dc.b	0
CB_unk_9D217E:
	dc.b	$26
	dc.b	0
CB_unk_9D2180:
	dc.b	$27
	dc.b	0
CB_unk_9D2182:
	dc.b	$28
	dc.b	0
CB_unk_9D2184:
	dc.b	$25
	dc.b	1
CB_unk_9D2186:
	dc.b	$26
	dc.b	1
CB_unk_9D2188:
	dc.b	$27
	dc.b	1
CB_unk_9D218A:
	dc.b	$28
	dc.b	1
CB_unk_9D218C:
	dc.b	0
	dc.b	0
	dc.b	$17
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$17
	dc.b	1
	dc.b	4
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	$18
	dc.b	1
	dc.b	$CC
	dc.b	0
	dc.b	$18
	dc.b	2
	dc.b	$CC
	dc.b	0
	dc.b	$18
	dc.b	3
	dc.b	$20
	dc.b	$F8
	dc.b	$1A
	dc.b	0
	dc.b	$20
	dc.b	8
	dc.b	$1A
	dc.b	1
	dc.b	$24
	dc.b	0
	dc.b	$19
	dc.b	0
	dc.b	$24
	dc.b	0
	dc.b	$19
	dc.b	$81
CB_unk_9D21B4:
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	6
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	6
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	8
	dc.b	1
CB_unk_9D21D4:
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$81
CB_unk_9D21DC:
	dc.b	$7F
	dc.b	$FF
	dc.b	$7B
	dc.b	$DE
	dc.b	$73
	dc.b	$9C
	dc.b	$4E
	dc.b	$73
	dc.b	$52
	dc.b	$94
	dc.b	$39
	dc.b	$CE
	dc.b	$21
	dc.b	8
	dc.b	$33
	dc.b	$1F
	dc.b	$22
	dc.b	$9F
	dc.b	$11
	dc.b	$5E
	dc.b	8
	dc.b	$BC
	dc.b	0
	dc.b	$1C
	dc.b	$C
	dc.b	$70
	dc.b	$10
	dc.b	$8C
	dc.b	0
	dc.b	$16
	dc.b	$43
	dc.b	$FF
	dc.b	$3B
	dc.b	$9C
	dc.b	$3A
	dc.b	$F7
	dc.b	$22
	dc.b	$73
	dc.b	$19
	dc.b	$EF
	dc.b	$11
	dc.b	$4A
	dc.b	$70
	dc.b	$84
	dc.b	$7D
	dc.b	$44
	dc.b	$7D
	dc.b	$C8
	dc.b	$7E
	dc.b	$8C
	dc.b	$21
	dc.b	8
	dc.b	$13
	dc.b	$9F
	dc.b	$12
	dc.b	$D8
	dc.b	$12
	dc.b	$14
	dc.b	$13
	dc.b	$5F
	dc.b	$33
	dc.b	$9F
	dc.b	1
	dc.b	$90
	dc.b	$12
	dc.b	$DA
	dc.b	$33
	dc.b	$9F
	dc.b	6
	dc.b	$80
	dc.b	6
	dc.b	$E1
	dc.b	$B
	dc.b	$62
	dc.b	$27
	dc.b	$89
	dc.b	$43
	dc.b	$B0
	dc.b	$5F
	dc.b	$D7
	dc.b	$7F
	dc.b	$FF
	dc.b	$41
	dc.b	6
CB_unk_9D2230:
	dc.b	$73
	dc.b	$9C
	dc.b	$73
	dc.b	$9C
	dc.b	$73
	dc.b	$9C
	dc.b	$73
	dc.b	$9C
	dc.b	$73
	dc.b	$9C
	dc.b	$10
	dc.b	$84
	dc.b	0
	dc.b	0
	dc.b	$73
	dc.b	$9C
	dc.b	$73
	dc.b	$9C
	dc.b	$73
	dc.b	$9C
	dc.b	$73
	dc.b	$9C
	dc.b	$73
	dc.b	$9C
	dc.b	$10
	dc.b	$84
	dc.b	0
	dc.b	0
	dc.b	$73
	dc.b	$9C
	dc.b	$73
	dc.b	$9C
	dc.b	$73
	dc.b	$9C
	dc.b	$73
	dc.b	$9C
	dc.b	$73
	dc.b	$9C
	dc.b	$10
	dc.b	$84
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$73
	dc.b	$9C
	dc.b	$73
	dc.b	$9C
	dc.b	0
	dc.b	0
	dc.b	$73
	dc.b	$9C
	dc.b	$73
	dc.b	$9C
	dc.b	$73
	dc.b	$9C
	dc.b	$73
	dc.b	$9C
	dc.b	$73
	dc.b	$9C
	dc.b	1
	dc.b	$90
	dc.b	$12
	dc.b	$DA
	dc.b	$33
	dc.b	$9F
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$10
	dc.b	$84
	dc.b	$73
	dc.b	$9C
	dc.b	$73
	dc.b	$9C
	dc.b	$73
	dc.b	$9C
	dc.b	$10
	dc.b	$84
CB_unk_9D2284:
	dc.b	6
	dc.b	0
	dc.b	6
	dc.b	1
	dc.b	6
	dc.b	2
	dc.b	6
	dc.b	1
	dc.b	$80
	dc.b	$80
CB_off_9D228E:
	dc.w	CB_unk_9D2294-CB_off_9D228E
	dc.w	CB_unk_9D22A0-CB_off_9D228E
	dc.w	CB_unk_9D229A-CB_off_9D228E
CB_unk_9D2294:
	dc.b	$FF
	dc.b	$F0
	dc.b	$20
	dc.b	$20
	dc.b	$FF
	dc.b	$F0
CB_unk_9D229A:
	dc.b	$FF
	dc.b	$F0
	dc.b	$20
	dc.b	$10
	dc.b	$FF
	dc.b	$F0
CB_unk_9D22A0:
	dc.b	$FF
	dc.b	$F0
	dc.b	$20
	dc.b	0
	dc.b	$FF
	dc.b	$F0
CB_unk_9D22A6:
	dc.b	5
	dc.b	0
	dc.b	5
	dc.b	1
	dc.b	5
	dc.b	2
	dc.b	5
	dc.b	1
	dc.b	$80
	dc.b	$80
CB_off_9D22B0:
	dc.w	CB_unk_9D22B6-CB_off_9D22B0
	dc.w	CB_unk_9D22CE-CB_off_9D22B0
	dc.w	CB_unk_9D22C2-CB_off_9D22B0
CB_unk_9D22B6:
	dc.b	$EF
	dc.b	$F0
	dc.b	$20
	dc.b	$38
	dc.b	$7F
	dc.b	$F0
	dc.b	$D0
	dc.b	0
	dc.b	$60
	dc.b	$30
	dc.b	$FF
	dc.b	$F0
CB_unk_9D22C2:
	dc.b	$DF
	dc.b	$F0
	dc.b	$20
	dc.b	$4C
	dc.b	$7F
	dc.b	$F0
	dc.b	$D0
	dc.b	0
	dc.b	$60
	dc.b	$30
	dc.b	$FF
	dc.b	$F0
CB_unk_9D22CE:
	dc.b	$DF
	dc.b	$F0
	dc.b	$20
	dc.b	$44
	dc.b	$7F
	dc.b	$F0
	dc.b	$D0
	dc.b	0
	dc.b	$60
	dc.b	$30
	dc.b	$FF
	dc.b	$F0
CB_unk_9D22DA:
	dc.b	$1F
	dc.b	$B0
	dc.b	0
	dc.b	$54
	dc.b	$7F
	dc.b	$B0
	dc.b	$8F
	dc.b	$B0
	dc.b	0
	dc.b	$56
	dc.b	$7F
	dc.b	$C0
	dc.b	$5F
	dc.b	$B0
	dc.b	0
	dc.b	$59
	dc.b	0
	dc.b	$18
	dc.b	$9F
	dc.b	$B0
	dc.b	0
	dc.b	$5D
	dc.b	0
	dc.b	$58
	dc.b	$5F
	dc.b	$B8
	dc.b	0
	dc.b	$63
	dc.b	$7F
	dc.b	$B8
	dc.b	$F
	dc.b	$B8
	dc.b	0
	dc.b	$67
	dc.b	0
	dc.b	$10
	dc.b	$1F
	dc.b	$B8
	dc.b	0
	dc.b	$68
	dc.b	0
	dc.b	$38
	dc.b	$CF
	dc.b	$C0
	dc.b	0
	dc.b	$6A
	dc.b	0
	dc.b	$40
	dc.b	$5F
	dc.b	$C8
	dc.b	0
	dc.b	$6E
	dc.b	$7F
	dc.b	$C0
	dc.b	$3F
	dc.b	$C8
	dc.b	0
	dc.b	$72
	dc.b	0
	dc.b	8
	dc.b	$1F
	dc.b	$C8
	dc.b	0
	dc.b	$76
	dc.b	0
	dc.b	$58
	dc.b	$1F
	dc.b	$C8
	dc.b	0
	dc.b	$78
	dc.b	0
	dc.b	$68
	dc.b	$4F
	dc.b	$D0
	dc.b	0
	dc.b	$7A
	dc.b	$7F
	dc.b	$B0
	dc.b	$BF
	dc.b	$D0
	dc.b	0
	dc.b	$7C
	dc.b	$7F
	dc.b	$F0
	dc.b	$7F
	dc.b	$D0
	dc.b	0
	dc.b	$88
	dc.b	0
	dc.b	$10
	dc.b	$F
	dc.b	$D0
	dc.b	0
	dc.b	$90
	dc.b	0
	dc.b	$60
	dc.b	$2F
	dc.b	$D8
	dc.b	0
	dc.b	$91
	dc.b	$7F
	dc.b	$C8
	dc.b	$8F
	dc.b	$D8
	dc.b	0
	dc.b	$94
	dc.b	$7F
	dc.b	$D8
	dc.b	$2F
	dc.b	$D8
	dc.b	0
	dc.b	$97
	dc.b	0
	dc.b	$40
	dc.b	$1F
	dc.b	$E0
	dc.b	0
	dc.b	$9A
	dc.b	$7F
	dc.b	$E8
	dc.b	$1F
	dc.b	$E0
	dc.b	0
	dc.b	$9C
	dc.b	0
	dc.b	$20
	dc.b	$1F
	dc.b	$E0
	dc.b	0
	dc.b	$9E
	dc.b	0
	dc.b	$48
	dc.b	$4F
	dc.b	$E8
	dc.b	0
	dc.b	$A0
	dc.b	$7F
	dc.b	$D8
	dc.b	$1F
	dc.b	$E8
	dc.b	0
	dc.b	$A2
	dc.b	0
	dc.b	8
	dc.b	$F
	dc.b	$E8
	dc.b	0
	dc.b	$A4
	dc.b	0
	dc.b	$28
	dc.b	$4F
	dc.b	$F0
	dc.b	0
	dc.b	$A5
	dc.b	$7F
	dc.b	$F8
	dc.b	$F
	dc.b	$F0
	dc.b	0
	dc.b	$A7
	dc.b	0
	dc.b	$10
	dc.b	$C0
	dc.b	$30
	dc.b	0
	dc.b	$A8
	dc.b	$7F
	dc.b	$E0
	dc.b	$C0
	dc.b	$30
	dc.b	0
	dc.b	$AC
	dc.b	$80
	dc.b	$10
CB_Art_9D2388:
	dc.b	$80, $B0, $80, 4, 2, $14, 3, $25, $E, $35, $13, $45, $F, $55, $15, $66
	dc.b	$32, $73, 0, $81, 4, 4, $16, $37, $82, 4, 6, $16, $33, $28, $F7, $83
	dc.b	5, $14, $17, $74, $84, 7, $73, $85, 6, $2F, $18, $F2, $86, 4, 8, $17
	dc.b	$75, $27, $78, $87, 5, $12, $16, $35, $28, $EF, $88, 4, 5, $16, $36, $28
	dc.b	$F6, $89, 5, $18, $18, $F3, $8A, 5, $16, $17, $76, $8C, 7, $72, $8D, 6
	dc.b	$38, $8E, 6, $34, $17, $7A, $8F, 6, $2E, $18, $EE, $FF, $F5, $FC, $69, $3D
	dc.b	$25, $13, $94, 8, $7C, $14, $3D, $E, $1F, 5, $F, $47, $E6, $9D, $5D, $9F
	dc.b	$49, $FB, $A3, $1B, $3B, $A4, $DA, $D3, $63, $B3, $D8, $39, $80, $13, $6B, $4A
	dc.b	$F3, $46, $2E, $A, $CE, $43, $B3, $BD, $D6, $6D, $4A, $D1, $85, $58, $3F, $D7
	dc.b	$8C, $7E, $6C, 1, $FA, $1D, $77, $91, $F8, $77, $83, $82, $F0, $50, $51, $3E
	dc.b	$A7, $1C, $CE, $A, $38, $D3, 7, $D4, $F8, $C7, $5C, $E8, $AC, $59, $9A, $13
	dc.b	$50, $F7, $A6, $76, $E8, $CB, $FA, $A5, $3B, $17, $EA, $98, $FB, $65, $FC, $A6
	dc.b	$3F, $D5, $1D, $3F, $64, $5D, $BF, $46, $3A, $3A, $FF, $DB, $77, $DB, $97, $EB
	dc.b	$FB, $7E, $2E, $74, $24, $38, $A1, $A3, $90, $A9, $59, $14, $9C, $87, $20, $B
	dc.b	$FE, $3D, $FF, $CB, $FD, $60, 3, $5E, $71, $F9, $CE, $BE, $B9, $22, $BB, $92
	dc.b	$A5, $D4, $57, $61, $38, $67, $71, $CF, $91, $D0, $F9, $DE, $AE, $42, $C7, 6
	dc.b	$C5, $D0, $99, $53, $3D, $E8, $C4, $8E, $4B, $67, $44, $34, $5F, $D5, $2F, $44
	dc.b	$6F, $E5, $15, $27, $D8, $FF, $95, $3F, $D5, $1E, $76, $3F, $72, $A3, $FA, $4F
	dc.b	$A1, $D3, $BF, $F6, $D7, $FE, $2F, $B7, $EB, $F9, $58, $90, $A9, $54, $74, $3F
	dc.b	$A2, $4E, $45, $22, $49, $C8, $3B, $F4, $2F, $EF, $FE, $F, $EB, $3F, $96, 0
	dc.b	$FE, $37, $2F, $40, $3E, $C0, $D2, $88, $FC, $D1, $E9, $4A, $FE, $C5, $9D, $BF
	dc.b	$46, $72, $66, $4C, $EA, $1B, $13, $3E, $D3, $63, $B2, $B3, $B3, $2B, $3A, $99
	dc.b	$50, $98, 7, $F9, $17, $B9, $D8, $A4, $B4, $9D, $8D, $A9, $35, $24, $67, $D8
	dc.b	$9A, $AD, $4C, $98, 3, $FC, $DE, $3C, $7A, 0, $7A, $FE, $34, $9E, $92, $89
	dc.b	$CA, 4, $3E, $A, $1E, $87, $F, $82, $87, $A0, $D7, $26, $C9, $B2, $67, $E7
	dc.b	$3C, $EA, $C0, $67, $3C, $CD, $9D, $D1, $8D, $9C, $C7, $A9, $B1, $2C, $8A, $C6
	dc.b	$C8, $76, $75, $18, $94, $90, $D8, $AC, $68, 0, $AE, $BE, $BC, $63, $F3, $80
	dc.b	$F, $D0, $EB, $BC, $1F, $83, $4F, 7, 5, $E0, $A0, $A2, $7D, $4F, $A9, $C1
	dc.b	$75, $9C, $5F, $4F, $78, $92, $66, $86, $87, $9D, $F, $34, $E8, $C5, $C6, $7B
	dc.b	$96, $77, $39, $BF, $46, $86, $C5, $EF, $63, $CD, $D6, $1F, $D2, $77, $E8, $C5
	dc.b	9, $8A, $FF, $DB, $79, $4A, $DF, $AE, $BB, $95, $BF, $16, $4D, $54, $96, $F4
	dc.b	$84, $77, $3A, $12, $3F, $50, $1D, $B9, $6F, $FD, $6D, $5D, $F9, $DF, $EE, 0
	dc.b	$3F, $6D, $F9, $CE, $B9, $EE, $AE, $4E, $51, $72, $7E, $2D, $A7, $8E, $2E, $E4
	dc.b	$9C, $15, $FC, $1F, $37, $70, $5E, $AF, $FC, $5D, $DC, $5E, $B4, $D2, $F5, $B9
	dc.b	$15, $8B, $82, $6E, $12, $8D, $E6, $B4, $26, $A3, $76, $64, $64, $5B, $66, $4B
	dc.b	$F8, $BF, $D5, $1B, $7E, $A9, $92, $84, $CE, $6D, $D8, 0, $4D, $56, $2F, $EB
	dc.b	$F9, $7E, $6E, $DF, $8B, $ED, $DC, $68, $48, $54, 2, $8F, $4D, $72, $41, $E3
	dc.b	$7A, $EB, $D6, $5F, $FC, 0, $7F, $1B, $97, $A0, $1F, $63, $4C, $98, $DA, $79
	dc.b	$A3, $3F, $77, $FB, $BD, $1A, $8C, $F4, $E9, $35, $26, $49, $D9, $80, $AB, $C
	dc.b	$C3, $4F, $A5, $7A, $D1, $F7, $14, $34, $E9, $6A, $C1, $29, $20, $4A, $D0, $64
	dc.b	$C8, $7D, $6B, $F9, $DC, $78, $F4, 0, $F5, $FC, $69, $3D, $25, $13, $94, 8
	dc.b	$7C, $14, $3D, $E, $1F, 5, $13, $64, $AE, $7D, $66, $D4, $6A, $4F, $A2, $3D
	dc.b	$18, $96, $AD, $60, $1E, $C8, $D9, $50, $A, $F5, $7D, $E5, $CA, $B6, $87, $21
	dc.b	$2C, $D0, $50, $55, $18, $1C, $A3, $D7, $8C, $72, $E0, 1, $FA, $1D, $77, $83
	dc.b	$F0, $69, $E0, $E0, $BC, $14, $14, $4F, $A9, $F5, $38, $28, $E7, $DC, $7D, $69
	dc.b	$8E, $2E, $8E, $3D, $D5, $2E, $65, $F3, $6A, $27, 8, $DD, $9A, $8C, $4A, $59
	dc.b	$D9, $51, $AC, $C7, $FA, $AF, $C5, $93, $15, $11, $BB, $1B, $6E, $C0, $D8, 6
	dc.b	$AF, $97, $F5, $FD, $5D, $DB, $F5, $7B, $9A, $3B, $A7, $34, $9C, $84, $80, $AA
	dc.b	$1E, $FF, $D6, $D5, $DC, $7F, $B0, 1, $FB, $6F, $CE, $75, $47, $59, $CD, $44
	dc.b	$3B, $1F, $E7, $59, 9, $27, $9A, $50, $FB, $B3, $A3, $1E, $65, $4A, $A6, $6F
	dc.b	$A6, $6E, $E0, $9B, $A2, $67, $76, $65, $BE, $69, $FA, $36, $75, $BD, $C9, $8E
	dc.b	$CE, $CC, $9A, $7E, $EE, $CC, $7E, $8C, $D8, $A9, $39, $79, $7E, $DA, $FF, $C5
	dc.b	$DB, $95, $DE, $B9, $59, $E8, $E4, $8A, $21, $43, $E9, $CD, $1C, $9A, $82, $40
	dc.b	$5E, $37, $AE, $B1, $28, $FF, $67, 0, $F, $E3, $72, $F4, 0, $7D, $80, 0
	dc.b	3, $61, $98, $CF, $26, $7B, $3F, $32, $61, $9B, $DB, $A1, $EA, $6C, $EB, $14
	dc.b	$94, $99, $D6, $34, $69, $A9, $35, $1F, $62, $60, 1, $C4, $AB, $C7, $2C, $78
	dc.b	$F4, 0, $F5, $FD, $60, $2B, $AB, $E4, $5C, $57, $84, $7E, 0, $5C, $65, $7C
	dc.b	$E8, $52, $BD, $D4, $AD, $BC, $F9, $DC, $BF, $A1, $FE, $11, $D3, $F8, $3E, $93
	dc.b	$F9, $DA, $E3, $F8, $E3, $FE, $FF, $BF, $E2, $DF, $94, $9B, $4B, $95, $C5, $FA
	dc.b	$19, $D2, $77, $D1, $F4, $77, $2D, 9, $39, $BD, $1B, $29, $1F, $4F, $23, $FD
	dc.b	$96, $CD, $FC, $7F, $F9, $7F, $C7, $FF, $DF, $F7, $1F, $F7, $FC, $A5, $B8, $FE
	dc.b	$7F, $29, $30, $FD, 9, $D2, $F9, $D1, $D4, $CB, $9A, $16, $9C, $A6, $C8, $7D
	dc.b	$E, $4E, $FD, $91, $F9, $7F, $1D, $B6, $FF, $97, $FC, $7F, $FD, $FD, $7E, $E0
	dc.b	$35, $AF, 5, $27, $A7, 3, 1, $F8, $5A, $DF, $95, $F2, $2A, $A, $39, $6E
	dc.b	$E7, $E7, $63, $FE, $17, $FC, $68, $7F, $CE, $4F, $5D, $DD, $F8, $94, $3D, $25
	dc.b	$13, $94, 8, $7C, $14, $3D, $E, $1F, 5, $F, $41, $AE, $4C, $FC, $E9, $36
	dc.b	$E9, $36, $D, $42, $A1, $B3, $99, $1C, $C7, $B9, $F3, $8B, $7B, $FA, $3E, $5E
	dc.b	0, 0, $F, $D0, $EB, $BC, $1F, $83, $4F, 7, 5, $E0, $A0, $A2, $7D, $4E
	dc.b	$24, $70, $51, $7C, $E2, $48, $69, $12, $A3, $6F, $76, $88, $74, $6E, $10, $B7
	dc.b	$26, $34, $75, $F, $97, $34, $7A, $DF, $CF, $A1, $31, $F1, $8A, $27, $BA, $B1
	dc.b	$33, $98, $9A, $9F, $B1, $A6, $76, $F7, $5F, $D5, $2F, $8F, $DE, $73, 0, 0
	dc.b	$3F, $6D, $F9, $CE, $B3, $B0, $B0, 0, $F7, $67, $FA, $E4, $8C, $ED, $92, $EA
	dc.b	$31, $AE, $13, $86, $2F, $D0, $F3, $E4, $74, $3E, $77, $AB, $F1, $C1, $B1, $74
	dc.b	$26, $5F, $74, $E8, $C4, $CE, $6B, $67, $4F, $D8, $AF, $EA, $97, $DF, $9F, $EF
	dc.b	$3C, 0, 0, $1F, $C6, $E5, $E8, 7, $D8, 0, 1, $B6, $54, $CE, $BD, $1A
	dc.b	$74, $73, $3E, $8D, $34, $67, $31, $EE, $6C, $EC, $D6, $D1, $CC, $FA, $DB, $91
	dc.b	$FA, $38, 0, 0, $FF, $5F, $C6, $93, $D2, $51, $39, $40, $87, $C1, $43, $D0
	dc.b	$E1, $F0, $50, $F4, $1A, $8A, $B2, $3D, $A8, $F6, $A1, $51, $D9, $D1, $90, $D9
	dc.b	$DB, $B9, $8B, $66, $EE, $BF, $7F, $CE, $BB, $C1, $A7, $83, $82, $F0, $50, $51
	dc.b	$3E, $A7, $12, $38, $28, $BC, $90, $E2, $F2, $A1, $34, $4B, $A1, $36, $9C, $90
	dc.b	$F3, $E1, 9, $92, $87, $CB, $9A, $52, $6B, $7F, $3E, $84, $C7, $C6, 9, $33
	dc.b	$45, $62, $47, $21, $35, $3F, $63, $4C, $ED, $EE, $BF, $AA, $57, $58, $EC, $D3
	dc.b	$B0, $B0, 7, $BB, $3F, $D7, $24, $67, $6C, $97, $51, $8D, $70, $9C, $33, $93
	dc.b	$9F, $23, $A2, $37, $3B, $D6, $74, $C7, 6, $C5, $D0, $99, $53, $34, $2A, $31
	dc.b	$23, $92, $D9, $D3, $F6, $2B, $FA, $A5, $FD, $97, $F2, $B6, 1, $F6, 0, 0
	dc.b	$D, $1B, $2A, $33, $E8, $54, $69, $A3, $53, $37, $6E, $E6, $36, $D8, $99, $CA
	dc.b	$D6, $36, $5C, $3D, $25, $13, $94, 8, $7C, $14, $3D, $E, $1F, 5, $F, $41
	dc.b	$A8, $AE, $6F, $6A, $B1, $D1, $D9, $95, $1C, $C6, $BD, $1C, $C7, $9F, $75, $FB
	dc.b	$F1, $27, $78, $34, $F0, $70, $5E, $A, $A, $27, $D4, $FA, $9C, $14, $5E, $4C
	dc.b	$71, $79, $23, $71, $12, $A2, $37, $E7, $77, $2A, $1F, $2E, $69, $9B, $96, $FE
	dc.b	$6E, $63, $E3, 5, $4C, $D1, $58, $91, $8D, 9, $A9, $9E, $F4, $CE, $DD, 9
	dc.b	$7F, $54, $BE, $E2, $C7, $66, $9D, $85, $81, $EE, $CF, $BB, $4E, $48, $CE, $45
	dc.b	$4B, $A8, $CE, $C2, $70, $CE, $4E, $7C, $8E, $87, $CE, $F5, $76, $78, $E0, $DA
	dc.b	$6C, $A9, $9D, $A, $8C, $48, $6C, $96, $CE, $9B, $E6, $BF, $AA, $52, $E8, $FF
	dc.b	$D9, $7F, $2B, $60, $1F, $60, 0, 0, $F3, $C, $FA, $1B, $3E, $85, $9B, $BA
	dc.b	$29, $B1, $E6, $6C, $EE, $BC, $BA, $F3, $F4, $2E, $CA, $4A, $2E, $7A, $CA, $B2
	dc.b	$54, $BA, $B8, $12, $57, $6B, $74, $15, $CF, $8B, $97, $47, $6C, $78, $17, $4F
	dc.b	$5B, $A4, 5, $76, 0, $3F, $6D, $32, $87, $F7, $46, $58, $7E, $AB, $59, $29
	dc.b	$ED, $A5, $D5, $8B, $8F, $58, $76, $A7, $8D, $83, $BB, $C3, $F4, $CB, 3, $29
	dc.b	0, 0, 0, 0, $7B, $69, $AB, $A4, $50, $7A, $6A, $93, $83, $C6, $DA, $85
	dc.b	$EF, 0, 0, 1, $2E, $8F, $BA, $50, $5B, $69, $25, $43, $91, $41, $E1, $49
	dc.b	$32, $C6, $DD, $E0, $E4, 0, 0, 7, $AE, $99, $45, $76, 0, 0, 0, 0
	dc.b	2, $BA, $BD, $C2, $AB, $A6, $58, $AC, $96, $EA, $C9, $32, $8B, $A5, $A3, $B6
	dc.b	$3C, $3E, $ED, $AB, $24, $B9, $5F, $B, $13, $D8, $B1, $5D, $40, 0, 0, $27
	dc.b	$70, $12, $D1, $F7, $16, $B, $43, $5D, $16, $45, $E, $87, $6B, $A6, $AB, $A1
	dc.b	$5C, $58, $4B, $8B, 7, $2B, $A0, $B5, $76, $C0, 0, 4, $D4, $5D, $B4, $EE
	dc.b	$58, $CB, $12, $52, $B9, $5D, $DD, $24, $2E, $F7, $60, $2C, $FB, $C0, $15, $EF
	dc.b	$7A, $EA, $ED, $93, $28, $7C, $AB, $25, $85, $AE, $1D, $DD, $54, $92, $EA, $EC
	dc.b	$5C, $99, $60, $3F, $BC, 0, $1D, $B4, $F5, $8C, $B0, $16, $7D, $E0, 7, $5D
	dc.b	$97, $70, $19, $2C, $B4, $CB, 2, $E9, $EB, $74, $B4, $CA, $32, $B9, $FB, 1
	dc.b	$20, 7, $75, $55, $2E, $5D, $27, $89, $14, $6B, $A6, $58, $D7, $D8, $6B, $70
	dc.b	$C9, $40, $17, $16, $BA, $3A, $5A, $1E, $2E, $5D, $A, $1D, $22, $83, $EF, $76
	dc.b	$CE, $F6, $C9, $4F, $6D, $A, $E9, $4E, $24, $A8, $52, $BA, $24, $78, $B8, $F1
	dc.b	$73, $AE, $9F, $79, $77, $89, $AE, $99, $46, $52, $AA, $95, $CF, $92, $A6, $58
	dc.b	$B, $A3, $B5, $52, $87, $DD, $B1, $C8, $A, $AD, $C2, $7A, $C6, $58, $51, $AE
	dc.b	$9D, $D8, $93, $B0, $70, $F9, $4D, $6E, $C7, $B1, $C8, $A0, $3F, $D8, $3F, $49
	dc.b	$57, 3, $2C, $4A, $B0, $32, $50, 0, 0, 9, $DD, $94, $97, $47, $ED, $A0
	dc.b	0, $12, $85, $7A, $8B, $EB, $79, $AD, $6F, 4, $B3, $42, $BE, $68, 9, $A
	dc.b	$F5, $19, $5F, $B3, $90, $FC, $8A, $55, $93, $BF, $62, $72, 3, $F8, $E5, $15
	dc.b	$82, $EB, $94, $3E, $A, $27, 5, $D6, $B2, $9C, $8A, $45, $29, $C9, $D2, $12
	dc.b	$3F, $CE, $74, $E7, $CB, $F1, $7C, $B5, $42, $57, $E0, $97, $4C, $A0, $FF, $8E
	dc.b	$F9, $5C, $92, $AE, 9, $74, $CA, $F, $FA, $F5, $4C, $A2, $41, $FE, $C0, 0
	dc.b	0, 1, $74, $CA, $2B, $25, $AA, $E9, $96, $2B, $A8, 0, 3, $BB, $DA, $77
	dc.b	$17, $5A, $F5, $7F, $B5, $75, 2, $BA, $8C, $96, $ED, $74, $9C, $8F, $E, $94
	dc.b	$3B, $5D, $B, $12, $EE, $3C, $5C, $24, $EB, $B5, $77, $B0, 4, $A1, $40, 0
	dc.b	3, $EC, $2B, $DA, $BF, $B8, $3D, $A7, $FF, $53, $BD, $FB, $95, $F5, $52, $F2
	dc.b	$34, 4, $A7, $79, $A3, $AF, $76, $E7, $FC, $52, $FD, $C1, $DF, $35, $2B, $E6
	dc.b	$A5, $7C, $D4, $AF, $9A, $95, $E7, $FA, $53, $FD, $28, $F6, $2F, $DC, $76, $25
	dc.b	$13, $EC, 0, $25, $A, $F5, $BC, $96, $B7, $92, $D6, $F2, $5D, $16, $77, $94
	dc.b	$15, $E6, $85, $79, $5F, $34, $2B, $C9, $26, $84, $86, $8E, $40, $69, $3E, $F7
	dc.b	$EA, $24, 0, $DD, $F2, $24, $7C, $93, $2F, $D8, $87, $27, $94, $D2, $A8, $57
	dc.b	$CD, $A, $F2, $59, $DE, $52, $9D, $E5, $29, $DE, $52, $72, $F1, $B7, $EB, $F2
	dc.b	$51, $55, $BC, $3D, $6F, $25, $35, $7A, $96, $D7, $92, $5E, $4B, $A3, $EF, $28
	dc.b	$BC, $90, $90, $AF, $AA, $15, $F5, $43, $47, $EE, $72, $AC, $8B, $FA, $E0, $A2
	dc.b	$55, $82, $93, $E0, $A4, $F8, $90, $2E, $F7, $6B, $92, $3E, $48, $48, $E9, $56
	dc.b	$47, $78, $9A, $55, 9, $26, $85, $79, $24, $EF, $2B, $E7, $79, $48, $AF, $5F
	dc.b	$CE, $ED, $76, $C0, $A, $ED, $3D, $BC, $8F, $6F, $23, $DB, $C8, $D0, $BC, $8F
	dc.b	$79, $EE, $68, $5B, $80, $E4, $2B, $FB, $F2, $94, $EF, $29, $3B, $72, $95, $53
	dc.b	$51, $AB, $FB, $E7, $2A, $A0, $C9, 0, $3F, $E8, $89, $FE, $D5, $FE, $D9, $5B
	dc.b	$72, $BC, $2B, $BF, $5A, $AE, $B0, $3F, $67, $6C, $6A, $EF, $20, $4A, $FB, $C2
	dc.b	$87, $DE, $A0, $BC, $CE, $C1, $72, $53, $F3, $3B, $5F, $B5, $7C, $BD, $8D, $F
	dc.b	$C8, $B6, $2D, $CF, $F4, $A6, $8E, $F2, $DC, $FC, $89, $4F, $CB, $D8, $EF, $25
	dc.b	$7D, $F5, $42, $BD, $5E, $85, $7A, $BB, $73, $BD, $72, $BD, $4B, $F4, $AE, $BF
	dc.b	$F7, $1F, $B5, $2B, $1F, $F2, $B, $BB, $CF, $BA, $C5, $DC, $7D, $C5, $63, $F3
	dc.b	$3B, $4B, $43, $5D, $1D, $8B, $8E, $A, $E9, $5C, $85, $AA, $A1, $C6, $C8, $50
	dc.b	$E5, $2C, $6C, $5B, $16, $A3, $2F, $6A, $C9, $F2, $B9, $16, $B8, $F, $97, $76
	dc.b	$99, $45, $64, $F9, $5C, $8B, $5C, 7, $F7, $61, $F2, $28, $76, $A9, $96, $36
	dc.b	$E, $FD, $7B, $97, $49, $57, $B, $B, $5C, $4D, $47, $78, 0, 3, $F3, 2
	dc.b	$BE, $60, 0, $5D, $8F, 0, $3B, $B1, $E0, 0, 0, 1, $DF, $E8, $25, $1F
	dc.b	$D8, 2, $AB, $A3, $EE, $28, $76, $A9, $96, $36, 6, $B7, $62, $55, $8A, $F7
	dc.b	$69, $35, $3C, $3B, $61, $72, $C9, $F7, $2E, $8E, $D8, $F1, $76, $52, $D1, $DA
	dc.b	$DC, $51, $95, $CF, $D8, 9, 1, $3F, $DC, $4F, $D8, $28, $15, $D9, $DE, $CF
	dc.b	$FE, $40, 0, $64, $B5, $5A, $AE, $5F, $B8, $1E, $CF, $F6, $9A, $80, 0, 0
	dc.b	$64, $B9, $2E, $56, $19, $58, 0, 6, $5A, $E9, $96, 3, $F6, $BB, $49, $AA
	dc.b	$14, $3F, 3, $69, $EA, 0, 0, 1, $3F, $30, $2B, $E6, 0, 5, $DB, $BB
	dc.b	$CE, $E7, $5C, $EB, $87, $28, $97, $2A, $79, $72, $72, 4, $9A, $15, $E4, $95
	dc.b	$BC, $92, $B7, $96, $EE, $91, $5F, $59, $17, $93, $BB, $94, $EF, $7E, $C5, $7D
	dc.b	$54, $28, $50, 0, 0, $65, $E6, $5D, $8E, $EA, $DD, $96, $A9, $82, $EC, $E5
	dc.b	$AA, $D5, $40, 2, $AB, $C6, $CE, $52, $BC, $95, $CA, $6B, $55, $AA, $80, $32
	dc.b	$5F, $CE, $AB, $EF, $AA, $95, $EA, $F5, $A, 0, $19, $5B, $4E, $C0, $3F, $98
	dc.b	$AD, $8E, $CF, $EC, $1D, $8D, $3C, $CE, $DA, 0, $52, $7F, $3A, $D8, $B0, $78
	dc.b	$7F, $9C, $EC, $3B, $1E, $34, $F3, 1, $F2, $E, $B1, $E0, $F1, $69, $F9, $87
	dc.b	$5B, $4E, $C0, $3F, $98, $AD, $8E, $CF, $EC, $1F, $DB, $4B, 1, $5E, $61, $F6
	dc.b	$3B, $3F, $B0, $77, $9E, $98, $3E, $C0, $1C, $83, $F0, $78, $3B, $1F, $9C, $EC
	dc.b	$34, $B1, $F9, $E9, $80, $39, $BE, $40, $EC, $78, $3C, $5A, $7E, $61, $DD, $B4
	dc.b	$B0, $15, $E6, $1F, $63, $B3, $FB, $38
CB_unk_9D2DE0:
	dc.b	$4C
	dc.b	$AD
	dc.b	$5C
	dc.b	$F1
	dc.b	$46
	dc.b	$AF
	dc.b	$57
	dc.b	$33
	dc.b	$67
	dc.b	$B7
	dc.b	$7F
	dc.b	$FF
	dc.b	$3C
	dc.b	$A1
	dc.b	$4C
	dc.b	$E1
	dc.b	$65
	dc.b	$21
	dc.b	$75
	dc.b	$61
	dc.b	$65
	dc.b	$A1
	dc.b	$75
	dc.b	$E3
	dc.b	$7E
	dc.b	$23
	dc.b	$7F
	dc.b	$23
	dc.b	$7F
	dc.b	$A5
	dc.b	5
	dc.b	$2B
CB_unk_9D2E00:
	dc.b	5
	dc.b	$AF
	dc.b	5
	dc.b	$F3
	dc.b	6
	dc.b	$35
	dc.b	6
	dc.b	$75
	dc.b	6
	dc.b	$77
	dc.b	6
	dc.b	$B9
	dc.b	6
	dc.b	$B7
	dc.b	$F
	dc.b	$3B
	dc.b	$F
	dc.b	$7F
	dc.b	$17
	dc.b	$FF
	dc.b	$27
	dc.b	$FF
	dc.b	$47
	dc.b	$FF
	dc.b	$14
	dc.b	$21
	dc.b	$34
	dc.b	$23
	dc.b	$54
	dc.b	$61
	dc.b	$5C
	dc.b	$A5
	dc.b	$3C
	dc.b	$E7
	dc.b	$7D
	dc.b	$6B
	dc.b	$7D
	dc.b	$EF
	dc.b	$7E
	dc.b	$73
	dc.b	$7F
	dc.b	$39
	dc.b	$14
	dc.b	$E7
	dc.b	0
	dc.b	$A
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	$14
	dc.b	4
	dc.b	$37
	dc.b	0
	dc.b	$1C
	dc.b	$14
	dc.b	$BD
	dc.b	$2D
	dc.b	$7F
	dc.b	$3D
	dc.b	$FF
	dc.b	$4E
	dc.b	$7F
	dc.b	1
	dc.b	$C0
	dc.b	2
	dc.b	$80
	dc.b	3
	dc.b	0
	dc.b	$37
	dc.b	$ED
	dc.b	1
	dc.b	$40
	dc.b	2
	dc.b	$40
	dc.b	7
	dc.b	$21
	dc.b	3
	dc.b	$80
	dc.b	$37
	dc.b	$ED
	dc.b	0
	dc.b	$A
	dc.b	0
	dc.b	$10
	dc.b	4
	dc.b	$37
	dc.b	0
	dc.b	$1C
	dc.b	$2D
	dc.b	$7F
	dc.b	$9C
	dc.b	$A3
CB_unk_9D2E5C:
	dc.b	0
	dc.b	$A
	dc.b	0
	dc.b	$10
	dc.b	4
	dc.b	$37
	dc.b	0
	dc.b	$1C
	dc.b	$2D
	dc.b	$7F
	dc.b	1
	dc.b	$40
	dc.b	2
	dc.b	$40
	dc.b	7
	dc.b	$21
	dc.b	3
	dc.b	$80
	dc.b	$37
	dc.b	$ED
CB_unk_9D2E70:
	dc.b	$2D
	dc.b	$6B
	dc.b	$45
	dc.b	$6B
	dc.b	$65
	dc.b	$AD
	dc.b	$6E
	dc.b	$31
	dc.b	$76
	dc.b	$31
	dc.b	$7E
	dc.b	$B5
	dc.b	$7E
	dc.b	$F7
	dc.b	$7F
	dc.b	$7B
	dc.b	$7F
	dc.b	$FF
	dc.b	0
	dc.b	$14
	dc.b	4
	dc.b	$37
	dc.b	0
	dc.b	$1C
	dc.b	$14
	dc.b	$BD
	dc.b	$2D
	dc.b	$7F
	dc.b	$3D
	dc.b	$FF
	dc.b	$4E
	dc.b	$7F
	dc.b	1
	dc.b	$C0
CB_unk_9D2E92:
	dc.b	$F
	dc.b	$3B
	dc.b	$F
	dc.b	$7F
	dc.b	$17
	dc.b	$FF
	dc.b	$47
	dc.b	$FF
	dc.b	$77
	dc.b	$BD
	dc.b	$F
	dc.b	$3B
	dc.b	$F
	dc.b	$7F
	dc.b	$17
	dc.b	$FF
	dc.b	$47
	dc.b	$FF
	dc.b	$77
	dc.b	$BD
CB_unk_9D2EA6:
	dc.b	$78
	dc.b	8
	dc.b	$78
	dc.b	$A
	dc.b	$78
	dc.b	$C
	dc.b	$78
	dc.b	$E
	dc.b	$78
	dc.b	$10
	dc.b	$78
	dc.b	$E
	dc.b	$78
	dc.b	$C
	dc.b	$78
	dc.b	$A
	dc.b	$78
	dc.b	8
	dc.b	$88
	dc.b	0
	dc.b	$88
	dc.b	0
	dc.b	$88
	dc.b	0
	dc.b	$88
	dc.b	0
	dc.b	$88
	dc.b	0
	dc.b	$88
	dc.b	0
	dc.b	$88
	dc.b	0
CB_off_9D2EC6:
	dc.w	CB_unk_9D2EE6-*
	dc.w	CB_unk_9D2EEA-*
	dc.w	CB_unk_9D2EEE-*
	dc.w	CB_unk_9D2EF2-*
	dc.w	CB_unk_9D2EF6-*
	dc.w	CB_unk_9D2EFE-*
	dc.w	CB_unk_9D2F02-*
	dc.w	CB_unk_9D2F06-*
	dc.w	CB_unk_9D2F0A-*
	dc.w	CB_unk_9D2F0E-*
	dc.w	CB_unk_9D2F12-*
	dc.w	CB_unk_9D2F16-*
	dc.w	CB_unk_9D2F1A-*
	dc.w	CB_unk_9D2F22-*
	dc.w	CB_unk_9D2F26-*
	dc.w	CB_unk_9D2F2A-*
CB_unk_9D2EE6:
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	$81
CB_unk_9D2EEA:
	dc.b	0
	dc.b	0
	dc.b	3
	dc.b	$81
CB_unk_9D2EEE:
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	$81
CB_unk_9D2EF2:
	dc.b	0
	dc.b	0
	dc.b	1
	dc.b	$81
CB_unk_9D2EF6:
	dc.b	0
	dc.b	$F2
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$E
	dc.b	0
	dc.b	$81
CB_unk_9D2EFE:
	dc.b	0
	dc.b	0
	dc.b	1
	dc.b	$80
CB_unk_9D2F02:
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	$80
CB_unk_9D2F06:
	dc.b	0
	dc.b	0
	dc.b	3
	dc.b	$80
CB_unk_9D2F0A:
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	$80
CB_unk_9D2F0E:
	dc.b	0
	dc.b	0
	dc.b	5
	dc.b	$80
CB_unk_9D2F12:
	dc.b	0
	dc.b	0
	dc.b	6
	dc.b	$80
CB_unk_9D2F16:
	dc.b	0
	dc.b	0
	dc.b	7
	dc.b	$80
CB_unk_9D2F1A:
	dc.b	0
	dc.b	$F2
	dc.b	8
	dc.b	0
	dc.b	0
	dc.b	$E
	dc.b	8
	dc.b	$81
CB_unk_9D2F22:
	dc.b	0
	dc.b	0
	dc.b	7
	dc.b	$81
CB_unk_9D2F26:
	dc.b	0
	dc.b	0
	dc.b	6
	dc.b	$81
CB_unk_9D2F2A:
	dc.b	0
	dc.b	0
	dc.b	5
	dc.b	$81
CB_unk_9D2F2E:
	dc.b	6
	dc.b	0
	dc.b	6
	dc.b	1
	dc.b	6
	dc.b	2
	dc.b	6
	dc.b	3
	dc.b	$80
	dc.b	$80
CB_off_9D2F38:
	dc.w	CB_unk_9D2F40-CB_off_9D2F38
	dc.w	CB_unk_9D2F48-CB_off_9D2F38
	dc.w	CB_unk_9D2F4C-CB_off_9D2F38
	dc.w	CB_unk_9D2F54-CB_off_9D2F38
CB_unk_9D2F40:
	dc.b	0
	dc.b	0
	dc.b	$1C
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$1C
	dc.b	$81
CB_unk_9D2F48:
	dc.b	0
	dc.b	0
	dc.b	$1E
	dc.b	$80
CB_unk_9D2F4C:
	dc.b	0
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$20
	dc.b	$81
CB_unk_9D2F54:
	dc.b	0
	dc.b	0
	dc.b	$1E
	dc.b	$81
CB_off_9D2F58:
	dc.w	CB_unk_9D2F60-CB_off_9D2F58
	dc.w	CB_unk_9D2F68-CB_off_9D2F58
	dc.w	CB_unk_9D2F6C-CB_off_9D2F58
	dc.w	CB_unk_9D2F74-CB_off_9D2F58
CB_unk_9D2F60:
	dc.b	0
	dc.b	0
	dc.b	$1D
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$1D
	dc.b	$81
CB_unk_9D2F68:
	dc.b	0
	dc.b	0
	dc.b	$1F
	dc.b	$80
CB_unk_9D2F6C:
	dc.b	0
	dc.b	0
	dc.b	$21
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$21
	dc.b	$81
CB_unk_9D2F74:
	dc.b	0
	dc.b	0
	dc.b	$1F
	dc.b	$81
CB_unk_9D2F78:
	dc.b	$24
	dc.b	$D0
	dc.b	0
	dc.b	$81
CB_unk_9D2F7C:
	dc.b	$24
	dc.b	$D0
	dc.b	0
	dc.b	1
	dc.b	$10
	dc.b	4
	dc.b	1
	dc.b	0
	dc.b	$10
	dc.b	4
	dc.b	1
	dc.b	1
	dc.b	$10
	dc.b	4
	dc.b	1
	dc.b	2
	dc.b	$10
	dc.b	4
	dc.b	1
	dc.b	3
	dc.b	$10
	dc.b	$D8
	dc.b	1
	dc.b	0
	dc.b	$10
	dc.b	$D8
	dc.b	1
	dc.b	1
	dc.b	$10
	dc.b	$D8
	dc.b	1
	dc.b	2
	dc.b	$10
	dc.b	$D8
	dc.b	1
	dc.b	$83
CB_unk_9D2FA0:
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	3
	dc.b	0
	dc.b	2
	dc.b	0
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FE
	dc.b	$FF
	dc.b	$FD
	dc.b	$FF
	dc.b	$FC
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
CB_off_9D2FC0:
	dc.w	CB_unk_9D2FFA-*
	dc.w	CB_unk_9D2FFA-*
	dc.w	CB_unk_9D2FFA-*
	dc.w	CB_unk_9D3014-*
	dc.w	CB_unk_9D3014-*
	dc.w	CB_unk_9D3014-*
	dc.w	CB_unk_9D2FE0-*
	dc.w	CB_unk_9D2FE0-*
	dc.w	CB_unk_9D2FE0-*
	dc.w	0 
	dc.w	0 
	dc.w	0
	dc.w	0
	dc.w	0
	dc.w	0
	dc.w	0
CB_unk_9D2FE0:
	dc.b	$10
	dc.b	0
	dc.b	$11
	dc.b	0
	dc.b	$12
	dc.b	0
	dc.b	$13
	dc.b	0
	dc.b	$14
	dc.b	0
	dc.b	$15
	dc.b	0
	dc.b	$16
	dc.b	0
	dc.b	$17
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	$19
	dc.b	0
	dc.b	$1A
	dc.b	0
	dc.b	$1B
	dc.b	0
	dc.b	$FF
	dc.b	$FF
CB_unk_9D2FFA:
	dc.b	$1B
	dc.b	1
	dc.b	$1A
	dc.b	1
	dc.b	$19
	dc.b	1
	dc.b	$18
	dc.b	1
	dc.b	$17
	dc.b	1
	dc.b	$16
	dc.b	1
	dc.b	$15
	dc.b	1
	dc.b	$14
	dc.b	1
	dc.b	$13
	dc.b	1
	dc.b	$12
	dc.b	1
	dc.b	$11
	dc.b	1
	dc.b	$10
	dc.b	1
	dc.b	$FF
	dc.b	$FF
CB_unk_9D3014:
	dc.b	9
	dc.b	0
	dc.b	$A
	dc.b	0
	dc.b	$B
	dc.b	0
	dc.b	$C
	dc.b	0
	dc.b	$D
	dc.b	0
	dc.b	$E
	dc.b	0
	dc.b	$F
	dc.b	0
	dc.b	$E
	dc.b	1
	dc.b	$D
	dc.b	1
	dc.b	$C
	dc.b	1
	dc.b	$B
	dc.b	1
	dc.b	$A
	dc.b	1
	dc.b	$FF
	dc.b	$FF
CB_unk_9D302E:
	dc.b	8
	dc.b	$84
	dc.b	8
	dc.b	$C4
	dc.b	$11
	dc.b	8
	dc.b	$21
	dc.b	$8E
	dc.b	$29
	dc.b	$B1
	dc.b	$31
	dc.b	$D4
	dc.b	$4A
	dc.b	$5A
	dc.b	$73
	dc.b	$5E
CB_unk_9D303E:
	dc.b	$E
	dc.b	$26
	dc.b	$FF
	dc.b	$B0
	dc.b	$FF
	dc.b	$B0
	dc.b	$12
	dc.b	7
	dc.b	$FF
	dc.b	$B4
	dc.b	$FF
	dc.b	$D6
	dc.b	$2B
	dc.b	$A
	dc.b	$FF
	dc.b	$B5
	dc.b	$FF
	dc.b	$DD
	dc.b	$2B
	dc.b	$19
	dc.b	$FF
	dc.b	$E0
	dc.b	$FF
	dc.b	$B0
	dc.b	$F
	dc.b	$19
	dc.b	0
	dc.b	$20
	dc.b	$FF
	dc.b	$B0
	dc.b	$4F
	dc.b	$23
	dc.b	$FF
	dc.b	$E0
	dc.b	$FF
	dc.b	$C9
	dc.b	6
	dc.b	$2D
	dc.b	$FF
	dc.b	$DA
	dc.b	$FF
	dc.b	$E8
	dc.b	$46
	dc.b	$29
	dc.b	$FF
	dc.b	$E0
	dc.b	$FF
	dc.b	$EC
	dc.b	$6A
	dc.b	$3B
	dc.b	$FF
	dc.b	$CB
	dc.b	0
	dc.b	$15
	dc.b	$19
	dc.b	$C
	dc.b	0
	dc.b	$2F
	dc.b	$FF
	dc.b	$DC
	dc.b	$A
	dc.b	$14
	dc.b	0
	dc.b	$48
	dc.b	$FF
	dc.b	$D5
	dc.b	$D
	dc.b	$25
	dc.b	0
	dc.b	$52
	dc.b	$FF
	dc.b	$B0
CB_unk_9D3086:
	dc.b	$7F
	dc.b	$FF
	dc.b	$4E
	dc.b	$7B
	dc.b	$35
	dc.b	$F5
	dc.b	$25
	dc.b	$AF
	dc.b	$15
	dc.b	$29
	dc.b	$C
	dc.b	$E5
	dc.b	$C
	dc.b	$A5
	dc.b	7
	dc.b	$F9
	dc.b	3
	dc.b	$D0
	dc.b	7
	dc.b	$2D
	dc.b	2
	dc.b	$48
	dc.b	1
	dc.b	$C4
	dc.b	1
	dc.b	$42
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	$C0
	dc.b	0
	dc.b	$80
	dc.b	$46
	dc.b	$FF
	dc.b	$26
	dc.b	$3D
	dc.b	$15
	dc.b	$B5
	dc.b	1
	dc.b	$10
	dc.b	0
	dc.b	$8C
	dc.b	3
	dc.b	$1C
	dc.b	2
	dc.b	$1C
	dc.b	1
	dc.b	$5C
	dc.b	0
	dc.b	$1C
	dc.b	0
	dc.b	$14
	dc.b	0
	dc.b	$C
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	$21
	dc.b	$76
	dc.b	$A7
	dc.b	$75
	dc.b	$65
	dc.b	$74
	dc.b	$A3
CB_unk_9D30C6:
	dc.b	$7F
	dc.b	$FF
	dc.b	$56
	dc.b	$BD
	dc.b	$3E
	dc.b	$37
	dc.b	$2D
	dc.b	$F1
	dc.b	$1D
	dc.b	$6B
	dc.b	$15
	dc.b	$27
	dc.b	$14
	dc.b	$E7
	dc.b	7
	dc.b	$F9
	dc.b	3
	dc.b	$D0
	dc.b	7
	dc.b	$2D
	dc.b	2
	dc.b	$48
	dc.b	1
	dc.b	$C4
	dc.b	1
	dc.b	$42
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	$C0
	dc.b	0
	dc.b	$80
	dc.b	$4F
	dc.b	$3F
	dc.b	$2E
	dc.b	$7F
	dc.b	$1D
	dc.b	$F7
	dc.b	$D
	dc.b	$73
	dc.b	$C
	dc.b	$EF
	dc.b	$17
	dc.b	$FF
	dc.b	$16
	dc.b	$FF
	dc.b	$16
	dc.b	$3F
	dc.b	$14
	dc.b	$FF
	dc.b	$14
	dc.b	$F9
	dc.b	$14
	dc.b	$F1
	dc.b	$C
	dc.b	$63
	dc.b	$14
	dc.b	$A9
	dc.b	$7E
	dc.b	$BF
	dc.b	$7D
	dc.b	$FF
	dc.b	$75
	dc.b	$7D
CB_unk_9D3106:
	dc.b	0
	dc.b	0
	dc.b	7
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	6
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	3
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	5
	dc.b	1
	dc.b	0
	dc.b	6
	dc.b	5
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	5
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	3
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	6
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	7
	dc.b	0
CB_unk_9D313A:
	dc.b	5
	dc.b	0
	dc.b	5
	dc.b	1
	dc.b	5
	dc.b	2
	dc.b	5
	dc.b	3
	dc.b	5
	dc.b	4
	dc.b	5
	dc.b	6
	dc.b	5
	dc.b	7
	dc.b	5
	dc.b	8
	dc.b	5
	dc.b	9
	dc.b	5
	dc.b	$A
	dc.b	5
	dc.b	$B
	dc.b	$80
	dc.b	$80
CB_off_9D3152:
	dc.w	CB_off_9D3158-*
	dc.w	CB_off_9D3188-*
	dc.w	CB_off_9D31B8-*
CB_off_9D3158:
	dc.w	CB_unk_9D3170-CB_off_9D3158
	dc.w	CB_unk_9D3172-CB_off_9D3158
	dc.w	CB_unk_9D3174-CB_off_9D3158
	dc.w	CB_unk_9D3176-CB_off_9D3158
	dc.w	CB_unk_9D3178-CB_off_9D3158
	dc.w	CB_unk_9D317A-CB_off_9D3158
	dc.w	CB_unk_9D317C-CB_off_9D3158
	dc.w	CB_unk_9D317E-CB_off_9D3158
	dc.w	CB_unk_9D3180-CB_off_9D3158
	dc.w	CB_unk_9D3182-CB_off_9D3158
	dc.w	CB_unk_9D3184-CB_off_9D3158
	dc.w	CB_unk_9D3186-CB_off_9D3158
CB_unk_9D3170:
	dc.b	$E
	dc.b	0
CB_unk_9D3172:
	dc.b	$F
	dc.b	0
CB_unk_9D3174:
	dc.b	$10
	dc.b	0
CB_unk_9D3176:
	dc.b	$11
	dc.b	0
CB_unk_9D3178:
	dc.b	$12
	dc.b	0
CB_unk_9D317A:
	dc.b	$13
	dc.b	0
CB_unk_9D317C:
	dc.b	$14
	dc.b	0
CB_unk_9D317E:
	dc.b	$13
	dc.b	1
CB_unk_9D3180:
	dc.b	$12
	dc.b	1
CB_unk_9D3182:
	dc.b	$11
	dc.b	1
CB_unk_9D3184:
	dc.b	$10
	dc.b	1
CB_unk_9D3186:
	dc.b	$F
	dc.b	1
CB_off_9D3188:
	dc.w	CB_unk_9D31A0-CB_off_9D3188
	dc.w	CB_unk_9D31A2-CB_off_9D3188
	dc.w	CB_unk_9D31A4-CB_off_9D3188
	dc.w	CB_unk_9D31A6-CB_off_9D3188
	dc.w	CB_unk_9D31A8-CB_off_9D3188
	dc.w	CB_unk_9D31AA-CB_off_9D3188
	dc.w	CB_unk_9D31AC-CB_off_9D3188
	dc.w	CB_unk_9D31AE-CB_off_9D3188
	dc.w	CB_unk_9D31B0-CB_off_9D3188
	dc.w	CB_unk_9D31B2-CB_off_9D3188
	dc.w	CB_unk_9D31B4-CB_off_9D3188
	dc.w	CB_unk_9D31B6-CB_off_9D3188
CB_unk_9D31A0:
	dc.b	$15
	dc.b	0
CB_unk_9D31A2:
	dc.b	$16
	dc.b	0
CB_unk_9D31A4:
	dc.b	$17
	dc.b	0
CB_unk_9D31A6:
	dc.b	$18
	dc.b	0
CB_unk_9D31A8:
	dc.b	$19
	dc.b	0
CB_unk_9D31AA:
	dc.b	$1A
	dc.b	0
CB_unk_9D31AC:
	dc.b	$1B
	dc.b	0
CB_unk_9D31AE:
	dc.b	$1C
	dc.b	0
CB_unk_9D31B0:
	dc.b	$1D
	dc.b	0
CB_unk_9D31B2:
	dc.b	$1E
	dc.b	0
CB_unk_9D31B4:
	dc.b	$1F
	dc.b	0
CB_unk_9D31B6:
	dc.b	$20
	dc.b	0
CB_off_9D31B8:
	dc.w	CB_unk_9D31E6-CB_off_9D31B8
	dc.w	CB_unk_9D31E4-CB_off_9D31B8
	dc.w	CB_unk_9D31E2-CB_off_9D31B8
	dc.w	CB_unk_9D31E0-CB_off_9D31B8
	dc.w	CB_unk_9D31DE-CB_off_9D31B8
	dc.w	CB_unk_9D31DC-CB_off_9D31B8
	dc.w	CB_unk_9D31DA-CB_off_9D31B8
	dc.w	CB_unk_9D31D8-CB_off_9D31B8
	dc.w	CB_unk_9D31D6-CB_off_9D31B8
	dc.w	CB_unk_9D31D4-CB_off_9D31B8
	dc.w	CB_unk_9D31D2-CB_off_9D31B8
	dc.w	CB_unk_9D31D0-CB_off_9D31B8
CB_unk_9D31D0:
	dc.b	$15
	dc.b	1
CB_unk_9D31D2:
	dc.b	$16
	dc.b	1
CB_unk_9D31D4:
	dc.b	$17
	dc.b	1
CB_unk_9D31D6:
	dc.b	$18
	dc.b	1
CB_unk_9D31D8:
	dc.b	$19
	dc.b	1
CB_unk_9D31DA:
	dc.b	$1A
	dc.b	1
CB_unk_9D31DC:
	dc.b	$1B
	dc.b	1
CB_unk_9D31DE:
	dc.b	$1C
	dc.b	1
CB_unk_9D31E0:
	dc.b	$1D
	dc.b	1
CB_unk_9D31E2:
	dc.b	$1E
	dc.b	1
CB_unk_9D31E4:
	dc.b	$1F
	dc.b	1
CB_unk_9D31E6:
	dc.b	$20
	dc.b	1
CB_off_9D31E8:
	dc.w	CB_unk_9D31EE-*
	dc.w	CB_unk_9D31F8-*
	dc.w	CB_unk_9D3202-*
CB_unk_9D31EE:
	dc.b	5
	dc.b	0
	dc.b	$83
	dc.b	5
	dc.b	5
	dc.b	0
	dc.b	$83
	dc.b	5
	dc.b	$80
	dc.b	$80
CB_unk_9D31F8:
	dc.b	5
	dc.b	2
	dc.b	5
	dc.b	3
	dc.b	5
	dc.b	2
	dc.b	$83
	dc.b	5
	dc.b	$80
	dc.b	$80
CB_unk_9D3202:
	dc.b	5
	dc.b	4
	dc.b	5
	dc.b	5
	dc.b	5
	dc.b	4
	dc.b	$83
	dc.b	5
	dc.b	$80
	dc.b	$80
CB_off_9D320C:
	dc.w	CB_unk_9D3218-CB_off_9D320C
	dc.w	CB_unk_9D321A-CB_off_9D320C
	dc.w	CB_unk_9D321C-CB_off_9D320C
	dc.w	CB_unk_9D321E-CB_off_9D320C
	dc.w	CB_unk_9D3220-CB_off_9D320C
	dc.w	CB_unk_9D3222-CB_off_9D320C
CB_unk_9D3218:
	dc.b	$A
	dc.b	0
CB_unk_9D321A:
	dc.b	$A
	dc.b	1
CB_unk_9D321C:
	dc.b	$C
	dc.b	0
CB_unk_9D321E:
	dc.b	$D
	dc.b	0
CB_unk_9D3220:
	dc.b	$C
	dc.b	1
CB_unk_9D3222:
	dc.b	$D
	dc.b	1
CB_unk_9D3224:
	dc.b	$FC
	dc.b	4
	dc.b	0
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	1
	dc.b	$80
	dc.b	$FC
	dc.b	$FC
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	1
	dc.b	$80
CB_off_9D3234:
	dc.w	CB_unk_9D32E0-*
	dc.w	CB_unk_9D3244-*
	dc.w	CB_unk_9D3418-*
	dc.w	CB_unk_9D337C-*
	dc.w	CB_unk_9D335C-*
	dc.w	CB_unk_9D32C0-*
	dc.w	CB_unk_9D3494-*
	dc.w	CB_unk_9D33F8-*
CB_unk_9D3244:
	dc.b	0
	dc.b	6
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	$A
	dc.b	0
	dc.b	$E
	dc.b	0
	dc.b	$12
	dc.b	0
	dc.b	$56
	dc.b	0
	dc.b	$77
	dc.b	0
	dc.b	$7B
	dc.b	0
	dc.b	$F2
	dc.b	$C
	dc.b	$BF
	dc.b	1
	dc.b	$7F
	dc.b	1
	dc.b	$40
	dc.b	$11
	dc.b	$E0
	dc.b	$1A
	dc.b	$80
	dc.b	$23
	dc.b	$40
	dc.b	$3B
	dc.b	$C8
	dc.b	0
	dc.b	0
	dc.b	$18
	dc.b	$40
	dc.b	$20
	dc.b	$60
	dc.b	$10
	dc.b	$84
	dc.b	$2C
	dc.b	$C0
	dc.b	$31
	dc.b	$20
	dc.b	$45
	dc.b	$A0
	dc.b	$52
	dc.b	4
	dc.b	$66
	dc.b	$C8
	dc.b	$7A
	dc.b	$CC
	dc.b	$7B
	dc.b	$2C
	dc.b	$6B
	dc.b	$10
	dc.b	$7F
	dc.b	$55
	dc.b	9
	dc.b	8
	dc.b	$11
	dc.b	$8C
	dc.b	$1E
	dc.b	$13
	dc.b	$36
	dc.b	$B6
	dc.b	$46
	dc.b	$D9
	dc.b	$4B
	dc.b	$3B
	dc.b	$57
	dc.b	$7D
	dc.b	$6B
	dc.b	$FF
	dc.b	$60
	dc.b	$80
	dc.b	$6D
	dc.b	4
	dc.b	$39
	dc.b	$AB
	dc.b	$45
	dc.b	$B1
	dc.b	$4E
	dc.b	$32
	dc.b	$5E
	dc.b	$77
	dc.b	$5A
	dc.b	$B4
	dc.b	$66
	dc.b	$BA
	dc.b	$7A
	dc.b	$DF
	dc.b	$7F
	dc.b	$3F
	dc.b	$25
	dc.b	$27
	dc.b	$19
	dc.b	$CF
	dc.b	$5E
	dc.b	$F6
	dc.b	$73
	dc.b	$98
	dc.b	$73
	dc.b	$9C
	dc.b	$2A
	dc.b	$54
	dc.b	$3C
	dc.b	$A5
	dc.b	$49
	dc.b	1
	dc.b	$4D
	dc.b	$45
	dc.b	$55
	dc.b	$C6
	dc.b	$48
	dc.b	$C9
	dc.b	$5C
	dc.b	$AD
	dc.b	$60
	dc.b	$80
	dc.b	0
	dc.b	$56
	dc.b	$C
	dc.b	$BF
CB_unk_9D32C0:
	dc.b	$29
	dc.b	$50
	dc.b	$29
	dc.b	$52
	dc.b	$29
	dc.b	$54
	dc.b	$29
	dc.b	$58
	dc.b	$29
	dc.b	$5C
	dc.b	$29
	dc.b	$9F
	dc.b	$29
	dc.b	$BF
	dc.b	$29
	dc.b	$BF
	dc.b	$2A
	dc.b	$3C
	dc.b	$35
	dc.b	$FF
	dc.b	$2A
	dc.b	$BF
	dc.b	1
	dc.b	$40
	dc.b	$11
	dc.b	$E0
	dc.b	$1A
	dc.b	$80
	dc.b	$23
	dc.b	$40
	dc.b	$3B
	dc.b	$C8
CB_unk_9D32E0:
	dc.b	8
	dc.b	$48
	dc.b	8
	dc.b	$4A
	dc.b	8
	dc.b	$4C
	dc.b	8
	dc.b	$50
	dc.b	8
	dc.b	$54
	dc.b	8
	dc.b	$98
	dc.b	8
	dc.b	$B9
	dc.b	8
	dc.b	$BD
	dc.b	9
	dc.b	$94
	dc.b	$14
	dc.b	$FF
	dc.b	9
	dc.b	$BF
	dc.b	$11
	dc.b	$6B
	dc.b	$22
	dc.b	$B
	dc.b	$2A
	dc.b	$AB
	dc.b	$33
	dc.b	$6B
	dc.b	$4B
	dc.b	$F3
	dc.b	8
	dc.b	$84
	dc.b	$18
	dc.b	$C4
	dc.b	$20
	dc.b	$E4
	dc.b	$11
	dc.b	8
	dc.b	$2D
	dc.b	$44
	dc.b	$31
	dc.b	$A4
	dc.b	$46
	dc.b	$24
	dc.b	$52
	dc.b	$88
	dc.b	$67
	dc.b	$4C
	dc.b	$7B
	dc.b	$50
	dc.b	$7B
	dc.b	$B0
	dc.b	$6B
	dc.b	$94
	dc.b	$7F
	dc.b	$D9
	dc.b	$11
	dc.b	$4A
	dc.b	$19
	dc.b	$CE
	dc.b	$26
	dc.b	$55
	dc.b	$3E
	dc.b	$F8
	dc.b	$4F
	dc.b	$1B
	dc.b	$53
	dc.b	$7D
	dc.b	$5F
	dc.b	$BF
	dc.b	$73
	dc.b	$FF
	dc.b	$49
	dc.b	$46
	dc.b	$49
	dc.b	$C4
	dc.b	$41
	dc.b	$ED
	dc.b	$4D
	dc.b	$F3
	dc.b	$56
	dc.b	$74
	dc.b	$66
	dc.b	$B9
	dc.b	$62
	dc.b	$F6
	dc.b	$6E
	dc.b	$FC
	dc.b	$7F
	dc.b	$1F
	dc.b	$7F
	dc.b	$7F
	dc.b	$2D
	dc.b	$69
	dc.b	$22
	dc.b	$11
	dc.b	$67
	dc.b	$38
	dc.b	$7B
	dc.b	$DA
	dc.b	$7B
	dc.b	$DE
	dc.b	$32
	dc.b	$96
	dc.b	$44
	dc.b	$E7
	dc.b	$51
	dc.b	$43
	dc.b	$55
	dc.b	$87
	dc.b	$5E
	dc.b	8
	dc.b	$51
	dc.b	$B
	dc.b	$64
	dc.b	$EF
	dc.b	$39
	dc.b	$42
	dc.b	8
	dc.b	$98
	dc.b	$14
	dc.b	$FF
CB_unk_9D335C:
	dc.b	$1D
	dc.b	$6C
	dc.b	$21
	dc.b	$8F
	dc.b	$21
	dc.b	$B1
	dc.b	$21
	dc.b	$95
	dc.b	$21
	dc.b	$79
	dc.b	$21
	dc.b	$BD
	dc.b	$21
	dc.b	$DE
	dc.b	$21
	dc.b	$DF
	dc.b	$22
	dc.b	$B9
	dc.b	$2E
	dc.b	$1F
	dc.b	$22
	dc.b	$DF
	dc.b	$11
	dc.b	$6B
	dc.b	$22
	dc.b	$B
	dc.b	$2A
	dc.b	$AB
	dc.b	$33
	dc.b	$6B
	dc.b	$4B
	dc.b	$F3
CB_unk_9D337C:
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	6
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	$C
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	$33
	dc.b	0
	dc.b	$75
	dc.b	0
	dc.b	$79
	dc.b	1
	dc.b	$30
	dc.b	$C
	dc.b	$BD
	dc.b	1
	dc.b	$7D
	dc.b	8
	dc.b	$80
	dc.b	$19
	dc.b	$20
	dc.b	$21
	dc.b	$C0
	dc.b	$2A
	dc.b	$80
	dc.b	$43
	dc.b	8
	dc.b	0
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	$10
	dc.b	2
	dc.b	$2C
	dc.b	0
	dc.b	$30
	dc.b	$60
	dc.b	$44
	dc.b	$E0
	dc.b	$51
	dc.b	$42
	dc.b	$5D
	dc.b	$C4
	dc.b	$62
	dc.b	8
	dc.b	$66
	dc.b	$4A
	dc.b	$6E
	dc.b	$6E
	dc.b	$6E
	dc.b	$90
	dc.b	9
	dc.b	8
	dc.b	$11
	dc.b	$8C
	dc.b	$1E
	dc.b	$13
	dc.b	$32
	dc.b	$96
	dc.b	$42
	dc.b	$B8
	dc.b	$47
	dc.b	$1A
	dc.b	$53
	dc.b	$5C
	dc.b	$67
	dc.b	$DF
	dc.b	$38
	dc.b	$80
	dc.b	$20
	dc.b	$82
	dc.b	$2D
	dc.b	$49
	dc.b	$39
	dc.b	$4F
	dc.b	$41
	dc.b	$D0
	dc.b	$52
	dc.b	$15
	dc.b	$4E
	dc.b	$52
	dc.b	$5A
	dc.b	$58
	dc.b	$6E
	dc.b	$7D
	dc.b	$72
	dc.b	$DD
	dc.b	$25
	dc.b	$27
	dc.b	$19
	dc.b	$CF
	dc.b	$5E
	dc.b	$F6
	dc.b	$6B
	dc.b	$36
	dc.b	$6B
	dc.b	$5A
	dc.b	$2A
	dc.b	$54
	dc.b	$28
	dc.b	$22
	dc.b	$48
	dc.b	$C0
	dc.b	$4D
	dc.b	3
	dc.b	$55
	dc.b	$84
	dc.b	$40
	dc.b	$44
	dc.b	$50
	dc.b	$66
	dc.b	$20
	dc.b	$40
	dc.b	0
	dc.b	$56
	dc.b	$C
	dc.b	$BF
CB_unk_9D33F8:
	dc.b	$25
	dc.b	$8A
	dc.b	$25
	dc.b	$8C
	dc.b	$25
	dc.b	$6E
	dc.b	$25
	dc.b	$32
	dc.b	$25
	dc.b	$36
	dc.b	$25
	dc.b	$7A
	dc.b	$25
	dc.b	$9B
	dc.b	$25
	dc.b	$9F
	dc.b	$26
	dc.b	$76
	dc.b	$31
	dc.b	$DF
	dc.b	$26
	dc.b	$9F
	dc.b	8
	dc.b	$80
	dc.b	$19
	dc.b	$20
	dc.b	$21
	dc.b	$C0
	dc.b	$2A
	dc.b	$80
	dc.b	$43
	dc.b	8
CB_unk_9D3418:
	dc.b	0
	dc.b	$46
	dc.b	0
	dc.b	$48
	dc.b	0
	dc.b	$4A
	dc.b	0
	dc.b	$4E
	dc.b	0
	dc.b	$52
	dc.b	0
	dc.b	$96
	dc.b	0
	dc.b	$B7
	dc.b	0
	dc.b	$BB
	dc.b	1
	dc.b	$32
	dc.b	$C
	dc.b	$FF
	dc.b	1
	dc.b	$BF
	dc.b	1
	dc.b	$29
	dc.b	5
	dc.b	$C9
	dc.b	$E
	dc.b	$69
	dc.b	$17
	dc.b	$29
	dc.b	$2F
	dc.b	$B1
	dc.b	0
	dc.b	$84
	dc.b	$20
	dc.b	$88
	dc.b	$20
	dc.b	$8C
	dc.b	$10
	dc.b	$84
	dc.b	$18
	dc.b	$6E
	dc.b	$20
	dc.b	$94
	dc.b	$11
	dc.b	$18
	dc.b	$11
	dc.b	$9C
	dc.b	2
	dc.b	$9C
	dc.b	$13
	dc.b	$1C
	dc.b	$23
	dc.b	$9C
	dc.b	$33
	dc.b	$9C
	dc.b	$43
	dc.b	$9C
	dc.b	9
	dc.b	8
	dc.b	$11
	dc.b	$90
	dc.b	$1E
	dc.b	$14
	dc.b	$32
	dc.b	$98
	dc.b	$42
	dc.b	$BB
	dc.b	$47
	dc.b	$1D
	dc.b	$53
	dc.b	$5F
	dc.b	$67
	dc.b	$DF
	dc.b	$30
	dc.b	$8C
	dc.b	$31
	dc.b	$50
	dc.b	$39
	dc.b	$AB
	dc.b	$45
	dc.b	$B1
	dc.b	$4E
	dc.b	$32
	dc.b	$5E
	dc.b	$77
	dc.b	$5A
	dc.b	$B4
	dc.b	$66
	dc.b	$BA
	dc.b	$7A
	dc.b	$DF
	dc.b	$7F
	dc.b	$3F
	dc.b	$25
	dc.b	$2C
	dc.b	$19
	dc.b	$CF
	dc.b	$5E
	dc.b	$F6
	dc.b	$5B
	dc.b	$9C
	dc.b	$73
	dc.b	$9C
	dc.b	$2A
	dc.b	$54
	dc.b	$3C
	dc.b	$AA
	dc.b	$49
	dc.b	$12
	dc.b	$4D
	dc.b	$4A
	dc.b	$55
	dc.b	$CE
	dc.b	$48
	dc.b	$C9
	dc.b	$5C
	dc.b	$AD
	dc.b	$29
	dc.b	$E
	dc.b	0
	dc.b	$56
	dc.b	$C
	dc.b	$BF
CB_unk_9D3494:
	dc.b	$1D
	dc.b	$6C
	dc.b	$25
	dc.b	$6E
	dc.b	$25
	dc.b	$8F
	dc.b	$29
	dc.b	$95
	dc.b	$29
	dc.b	$D8
	dc.b	$29
	dc.b	$DC
	dc.b	$29
	dc.b	$FD
	dc.b	$29
	dc.b	$FF
	dc.b	$2A
	dc.b	$38
	dc.b	$35
	dc.b	$FF
	dc.b	$2A
	dc.b	$BF
	dc.b	1
	dc.b	$29
	dc.b	5
	dc.b	$C9
	dc.b	$E
	dc.b	$69
	dc.b	$17
	dc.b	$29
	dc.b	$2F
	dc.b	$B1
CB_unk_9D34B4:
	dc.b	8
	dc.b	$84
	dc.b	8
	dc.b	$A4
	dc.b	8
	dc.b	$C4
	dc.b	$C
	dc.b	$E6
	dc.b	$11
	dc.b	8
	dc.b	$21
	dc.b	$8E
	dc.b	$29
	dc.b	$B1
	dc.b	$31
	dc.b	$D4
	dc.b	$39
	dc.b	$F6
	dc.b	$42
	dc.b	$18
	dc.b	$4A
	dc.b	$5A
	dc.b	5
	dc.b	7
	dc.b	9
	dc.b	$B
	dc.b	$C
	dc.b	$D
	dc.b	$E
	dc.b	$F
	dc.b	$10
	dc.b	$11
	dc.b	$12
	dc.b	$13
	dc.b	$13
	dc.b	$14
	dc.b	$14
	dc.b	$15
	dc.b	$16
	dc.b	$16
	dc.b	$16
	dc.b	$16
	dc.b	$17
	dc.b	$17
	dc.b	$17
	dc.b	$18
	dc.b	$19
	dc.b	$1B
	dc.b	$1C
	dc.b	$1E
	dc.b	$1F
	dc.b	$20
	dc.b	$21
	dc.b	$22
	dc.b	$23
	dc.b	$24
	dc.b	$25
	dc.b	$26
	dc.b	$27
	dc.b	$27
	dc.b	$28
	dc.b	$29
	dc.b	$29
	dc.b	$2A
	dc.b	$2B
	dc.b	$2B
	dc.b	$2C
	dc.b	$2C
	dc.b	$2D
	dc.b	$2D
	dc.b	$2E
	dc.b	$2E
	dc.b	$2F
	dc.b	$2F
	dc.b	$2F
	dc.b	$30
	dc.b	$30
	dc.b	$30
	dc.b	$30
	dc.b	$30
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
CB_unk_9D3512:
	dc.b	$31
	dc.b	$31
	dc.b	$30
	dc.b	$30
	dc.b	$30
	dc.b	$30
	dc.b	$30
	dc.b	$2F
	dc.b	$2F
	dc.b	$2F
	dc.b	$2E
	dc.b	$2E
	dc.b	$2E
	dc.b	$2D
	dc.b	$2D
	dc.b	$2D
	dc.b	$2C
	dc.b	$2C
	dc.b	$2B
	dc.b	$2B
	dc.b	$2A
	dc.b	$2A
	dc.b	$2B
	dc.b	$2C
	dc.b	$2C
	dc.b	$2D
	dc.b	$2D
	dc.b	$2E
	dc.b	$2E
	dc.b	$2E
	dc.b	$2F
	dc.b	$2F
	dc.b	$2F
	dc.b	$2F
	dc.b	$2F
	dc.b	$2F
	dc.b	$2F
	dc.b	$30
	dc.b	$30
	dc.b	$31
	dc.b	$32
	dc.b	$32
	dc.b	$33
	dc.b	$33
	dc.b	$34
	dc.b	$35
	dc.b	$35
	dc.b	$36
	dc.b	$37
	dc.b	$38
	dc.b	$38
	dc.b	$39
	dc.b	$39
	dc.b	$3A
	dc.b	$3A
	dc.b	$3A
	dc.b	$3B
	dc.b	$3B
	dc.b	$3B
	dc.b	$3B
	dc.b	$3B
	dc.b	$3B
	dc.b	$3B
	dc.b	$3B
	dc.b	$3B
	dc.b	$3B
	dc.b	$3A
	dc.b	$3A
	dc.b	$3A
	dc.b	$39
	dc.b	$32
	dc.b	$31
	dc.b	0
	dc.b	$B
	dc.b	$16
	dc.b	$16
	dc.b	$16
	dc.b	$16
	dc.b	$16
	dc.b	$16
	dc.b	$29
	dc.b	$29
	dc.b	$29
	dc.b	$29
	dc.b	$29
	dc.b	$29
	dc.b	$29
	dc.b	$29
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$1B
	dc.b	$1B
	dc.b	$1B
	dc.b	$1B
	dc.b	$1B
	dc.b	$1B
	dc.b	$1B
	dc.b	$1B
	dc.b	$22
	dc.b	$22
	dc.b	$22
	dc.b	$22
	dc.b	$22
	dc.b	$22
	dc.b	$22
	dc.b	$22
	dc.b	$29
	dc.b	$29
	dc.b	$29
	dc.b	$29
	dc.b	$29
	dc.b	$29
	dc.b	$29
	dc.b	$29
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$31
	dc.b	$3B
	dc.b	$3B
	dc.b	$3B
	dc.b	$3B
	dc.b	$3B
	dc.b	$3B
	dc.b	$3B
	dc.b	$3B
	dc.b	$40
	dc.b	$40
	dc.b	$40
	dc.b	$40
	dc.b	$40
	dc.b	$40
	dc.b	$40
	dc.b	$40
CB_unk_9D35A2:
	dc.b	$4A
	dc.b	$4A
	dc.b	$4A
	dc.b	$4A
	dc.b	$4A
	dc.b	$4A
	dc.b	$4A
	dc.b	$4A
	dc.b	$4A
	dc.b	$4A
	dc.b	$4A
	dc.b	$4A
	dc.b	$4A
	dc.b	$4A
	dc.b	$4A
	dc.b	$4A
	dc.b	$4A
	dc.b	$4A
	dc.b	$4A
	dc.b	$4A
	dc.b	$4A
	dc.b	$2D
	dc.b	$2D
	dc.b	$2D
	dc.b	$2D
	dc.b	$2D
	dc.b	$2D
	dc.b	$2D
	dc.b	$2D
	dc.b	$2D
	dc.b	$2D
	dc.b	$2D
	dc.b	$3B
	dc.b	$3B
	dc.b	$3B
	dc.b	$3B
	dc.b	$3B
	dc.b	$3B
	dc.b	$3B
	dc.b	$3B
	dc.b	$24
	dc.b	$24
	dc.b	$24
	dc.b	$24
	dc.b	$24
	dc.b	$24
	dc.b	$24
	dc.b	$24
	dc.b	$24
	dc.b	$24
	dc.b	$24
	dc.b	$24
	dc.b	$24
	dc.b	$24
	dc.b	$24
	dc.b	$24
	dc.b	$40
	dc.b	$40
	dc.b	$40
	dc.b	$40
	dc.b	$40
	dc.b	$40
	dc.b	$40
	dc.b	$40
	dc.b	$4C
	dc.b	$4C
	dc.b	$4C
	dc.b	$4C
	dc.b	$4C
	dc.b	$4C
	dc.b	$4C
	dc.b	$4C
CB_unk_9D35EA:
	dc.b	6
	dc.b	$10
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	6
	dc.b	$10
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	6
	dc.b	$10
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	6
	dc.b	$10
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	$A8
	dc.b	4
	dc.b	0
	dc.b	1
	dc.b	$80
	dc.b	0
	dc.b	$A8
	dc.b	6
	dc.b	4
	dc.b	0
	dc.b	$80
	dc.b	0
	dc.b	$6E
	dc.b	6
	dc.b	8
	dc.b	2
	dc.b	0
	dc.b	0
	dc.b	$6E
	dc.b	6
	dc.b	4
	dc.b	0
	dc.b	$C0
	dc.b	0
	dc.b	$5A
	dc.b	6
	dc.b	8
	dc.b	1
	dc.b	$C0
	dc.b	0
	dc.b	$5A
	dc.b	6
	dc.b	8
	dc.b	0
	dc.b	$C0
	dc.b	0
	dc.b	$A4
	dc.b	6
	dc.b	4
	dc.b	1
	dc.b	$C0
	dc.b	0
	dc.b	$A4
	dc.b	4
	dc.b	0
	dc.b	0
	dc.b	$C0
	dc.b	0
	dc.b	$78
	dc.b	4
	dc.b	0
	dc.b	1
	dc.b	$C0
	dc.b	0
	dc.b	$78
	dc.b	6
	dc.b	$10
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	6
	dc.b	$10
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
CB_unk_9D364A:
	dc.b	6
	dc.b	0
	dc.b	6
	dc.b	1
	dc.b	6
	dc.b	2
	dc.b	6
	dc.b	3
	dc.b	6
	dc.b	4
	dc.b	6
	dc.b	5
	dc.b	$80
	dc.b	$80
CB_off_9D3658:
	dc.w	CB_unk_9D366E-CB_off_9D3658
	dc.w	CB_unk_9D3664-CB_off_9D3658
	dc.w	CB_unk_9D3666-CB_off_9D3658
	dc.w	CB_unk_9D3668-CB_off_9D3658
	dc.w	CB_unk_9D366A-CB_off_9D3658
	dc.w	CB_unk_9D366C-CB_off_9D3658
CB_unk_9D3664:
	dc.b	$2A
	dc.b	0
CB_unk_9D3666:
	dc.b	$2B
	dc.b	0
CB_unk_9D3668:
	dc.b	$2C
	dc.b	0
CB_unk_9D366A:
	dc.b	$2D
	dc.b	0
CB_unk_9D366C:
	dc.b	$2E
	dc.b	0
CB_unk_9D366E:
	dc.b	$29
	dc.b	0
CB_unk_9D3670:
	dc.b	6
	dc.b	0
	dc.b	6
	dc.b	1
	dc.b	6
	dc.b	2
	dc.b	6
	dc.b	3
	dc.b	6
	dc.b	4
	dc.b	6
	dc.b	5
	dc.b	$80
	dc.b	$80
CB_off_9D367E:
	dc.w	CB_unk_9D3694-CB_off_9D367E
	dc.w	CB_unk_9D368A-CB_off_9D367E
	dc.w	CB_unk_9D368C-CB_off_9D367E
	dc.w	CB_unk_9D368E-CB_off_9D367E
	dc.w	CB_unk_9D3690-CB_off_9D367E
	dc.w	CB_unk_9D3692-CB_off_9D367E
CB_unk_9D368A:
	dc.b	$24
	dc.b	0
CB_unk_9D368C:
	dc.b	$25
	dc.b	0
CB_unk_9D368E:
	dc.b	$26
	dc.b	0
CB_unk_9D3690:
	dc.b	$27
	dc.b	0
CB_unk_9D3692:
	dc.b	$28
	dc.b	0
CB_unk_9D3694:
	dc.b	$23
	dc.b	0
CB_unk_9D3696:
	dc.b	0
	dc.b	9
	dc.b	$FF
	dc.b	$EF
	dc.b	0
	dc.b	6
	dc.b	$FF
	dc.b	$EF
	dc.b	$FF
	dc.b	$FF
	dc.b	$FF
	dc.b	$F3
	dc.b	$FF
	dc.b	$F8
	dc.b	$FF
	dc.b	$F9
	dc.b	$FF
	dc.b	$F5
	dc.b	0
	dc.b	6
	dc.b	$FF
	dc.b	$F5
	dc.b	0
	dc.b	$C
	dc.b	$FF
	dc.b	$F8
	dc.b	0
	dc.b	$10
	dc.b	$FF
	dc.b	$FF
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	6
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$22
	dc.b	0
	dc.b	$A
	dc.b	$FF
	dc.b	$F7
	dc.b	0
	dc.b	$10
	dc.b	$FF
	dc.b	$F2
	dc.b	0
	dc.b	$C
	dc.b	$FF
	dc.b	$F6
	dc.b	0
	dc.b	6
	dc.b	$FF
	dc.b	$F3
	dc.b	0
	dc.b	1
	dc.b	$FF
	dc.b	$F6
	dc.b	$FF
	dc.b	$FE
	dc.b	$FF
	dc.b	$F6
	dc.b	$FF
	dc.b	$FA
	dc.b	$FF
	dc.b	$FD
	dc.b	$FF
	dc.b	$F5
	dc.b	0
	dc.b	7
	dc.b	$FF
	dc.b	$F5
	dc.b	0
	dc.b	$E
	dc.b	$FF
	dc.b	$FA
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	$E
CB_unk_9D36E6:
	dc.b	5
	dc.b	0
	dc.b	5
	dc.b	1
	dc.b	5
	dc.b	2
	dc.b	5
	dc.b	3
	dc.b	$80
	dc.b	$80
CB_unk_9D36F0:
	dc.b	5
	dc.b	4
	dc.b	5
	dc.b	5
	dc.b	5
	dc.b	6
	dc.b	5
	dc.b	5
	dc.b	$80
	dc.b	$80
CB_unk_9D36FA:
	dc.b	5
	dc.b	7
	dc.b	5
	dc.b	8
	dc.b	5
	dc.b	9
	dc.b	5
	dc.b	$A
	dc.b	$80
	dc.b	$80
CB_off_9D3704:
	dc.w	CB_unk_9D3776-CB_off_9D3704
	dc.w	CB_unk_9D374E-CB_off_9D3704
	dc.w	CB_unk_9D3776-CB_off_9D3704
	dc.w	CB_unk_9D375A-CB_off_9D3704
	dc.w	CB_unk_9D3776-CB_off_9D3704
	dc.w	CB_unk_9D3766-CB_off_9D3704
	dc.w	CB_unk_9D3772-CB_off_9D3704
	dc.w	CB_unk_9D371E-CB_off_9D3704
	dc.w	CB_unk_9D372A-CB_off_9D3704
	dc.w	CB_unk_9D3736-CB_off_9D3704
	dc.w	CB_unk_9D3742-CB_off_9D3704
	dc.w	CB_unk_9D3776-CB_off_9D3704
	dc.w	CB_unk_9D377E-CB_off_9D3704
CB_unk_9D371E:
	dc.b	0
	dc.b	0
	dc.b	$31
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	$81
CB_unk_9D372A:
	dc.b	0
	dc.b	0
	dc.b	$32
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	$81
CB_unk_9D3736:
	dc.b	0
	dc.b	0
	dc.b	$31
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	$81
CB_unk_9D3742:
	dc.b	0
	dc.b	0
	dc.b	$32
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	$81
CB_unk_9D374E:
	dc.b	0
	dc.b	0
	dc.b	$31
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	$81
CB_unk_9D375A:
	dc.b	0
	dc.b	0
	dc.b	$31
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	$81
CB_unk_9D3766:
	dc.b	0
	dc.b	0
	dc.b	$2F
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	$81
CB_unk_9D3772:
	dc.b	0
	dc.b	0
	dc.b	$30
	dc.b	0
CB_unk_9D3776:
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	$81
CB_unk_9D377E:
	dc.b	0
	dc.b	0
	dc.b	5
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	5
	dc.b	$81
CB_unk_9D3786:
	dc.b	5
	dc.b	0
	dc.b	5
	dc.b	1
	dc.b	5
	dc.b	2
	dc.b	5
	dc.b	3
	dc.b	$80
	dc.b	$80
CB_off_9D3790:
	dc.w	CB_unk_9D37A8-CB_off_9D3790
	dc.w	CB_unk_9D37B0-CB_off_9D3790
	dc.w	CB_unk_9D37B8-CB_off_9D3790
	dc.w	CB_unk_9D37C0-CB_off_9D3790
CB_off_9D3798:
	dc.w	CB_unk_9D37C8-*
	dc.w	CB_unk_9D37CC-*
	dc.w	CB_unk_9D37D0-*
	dc.w	CB_unk_9D37D4-*
	dc.w	CB_unk_9D37AC-*
	dc.w	CB_unk_9D37D8-*
	dc.w	CB_unk_9D37DC-*
	dc.w	CB_unk_9D37E0-*
CB_unk_9D37A8:
	dc.b	6
	dc.b	$2C
	dc.b	$18
	dc.b	0
CB_unk_9D37AC:
	dc.b	0
	dc.b	0
	dc.b	$A
	dc.b	$80
CB_unk_9D37B0:
	dc.b	6
	dc.b	$2C
	dc.b	$19
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$B
	dc.b	$80
CB_unk_9D37B8:
	dc.b	6
	dc.b	$2C
	dc.b	$1A
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$C
	dc.b	$80
CB_unk_9D37C0:
	dc.b	6
	dc.b	$2C
	dc.b	$1B
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$D
	dc.b	$80
CB_unk_9D37C8:
	dc.b	0
	dc.b	0
	dc.b	$A
	dc.b	$81
CB_unk_9D37CC:
	dc.b	0
	dc.b	0
	dc.b	$E
	dc.b	$83
CB_unk_9D37D0:
	dc.b	0
	dc.b	0
	dc.b	$F
	dc.b	$83
CB_unk_9D37D4:
	dc.b	0
	dc.b	0
	dc.b	$10
	dc.b	$83
CB_unk_9D37D8:
	dc.b	0
	dc.b	0
	dc.b	$E
	dc.b	$80
CB_unk_9D37DC:
	dc.b	0
	dc.b	0
	dc.b	$F
	dc.b	$80
CB_unk_9D37E0:
	dc.b	0
	dc.b	0
	dc.b	$10
	dc.b	$80
CB_off_9D37E4:
	dc.w	CB_unk_9D37FA-*
	dc.w	CB_unk_9D3808-*
	dc.w	CB_unk_9D381A-*
	dc.w	CB_unk_9D3828-*
	dc.w	CB_unk_9D383A-*
	dc.w	CB_unk_9D3848-*
	dc.w	CB_unk_9D385A-*
	dc.w	CB_unk_9D386C-*
	dc.w	CB_unk_9D387E-*
	dc.w	CB_unk_9D3890-*
	dc.w	CB_unk_9D38A2-*
CB_unk_9D37FA:
	dc.b	0
	dc.b	3
	dc.b	0
	dc.b	$18
	dc.b	$FF
	dc.b	$D0
	dc.b	0
	dc.b	$11
	dc.b	$FF
	dc.b	$D8
	dc.b	0
	dc.b	$20
	dc.b	$FF
	dc.b	$D8
CB_unk_9D3808:
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	$10
	dc.b	$FF
	dc.b	$DA
	dc.b	0
	dc.b	0
	dc.b	$FF
	dc.b	$E5
	dc.b	0
	dc.b	0
	dc.b	$FF
	dc.b	$E8
	dc.b	0
	dc.b	$10
	dc.b	$FF
	dc.b	$E8
CB_unk_9D381A:
	dc.b	0
	dc.b	3
	dc.b	0
	dc.b	$28
	dc.b	$FF
	dc.b	$E2
	dc.b	0
	dc.b	$28
	dc.b	$FF
	dc.b	$F0
	dc.b	0
	dc.b	$2F
	dc.b	$FF
	dc.b	$F0
CB_unk_9D3828:
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	$E
	dc.b	$FF
	dc.b	$E8
	dc.b	0
	dc.b	6
	dc.b	$FF
	dc.b	$E8
	dc.b	0
	dc.b	$12
	dc.b	$FF
	dc.b	$F8
	dc.b	0
	dc.b	$20
	dc.b	$FF
	dc.b	$F8
CB_unk_9D383A:
	dc.b	0
	dc.b	3
	dc.b	0
	dc.b	$2F
	dc.b	$FF
	dc.b	$F0
	dc.b	0
	dc.b	$28
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	$2F
	dc.b	0
	dc.b	8
CB_unk_9D3848:
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	$2F
	dc.b	$FF
	dc.b	$F0
	dc.b	0
	dc.b	$28
	dc.b	$FF
	dc.b	$F0
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	$28
	dc.b	0
	dc.b	8
CB_unk_9D385A:
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	$28
	dc.b	$FF
	dc.b	$F1
	dc.b	0
	dc.b	$20
	dc.b	$FF
	dc.b	$F8
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	8
CB_unk_9D386C:
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	$20
	dc.b	$FF
	dc.b	$F8
	dc.b	0
	dc.b	$12
	dc.b	$FF
	dc.b	$F8
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	8
CB_unk_9D387E:
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	$2E
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	$28
	dc.b	0
	dc.b	$13
CB_unk_9D3890:
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	$13
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	$10
CB_unk_9D38A2:
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	$13
	dc.b	0
	dc.b	$18
CB_unk_9D38B4:
	dc.b	6
	dc.b	0
	dc.b	6
	dc.b	1
	dc.b	6
	dc.b	2
	dc.b	$82
	dc.b	0
	dc.b	1
	dc.b	2
	dc.b	$81
	dc.b	$FF
CB_unk_9D38C0:
	dc.b	6
	dc.b	2
	dc.b	6
	dc.b	1
	dc.b	5
	dc.b	0
	dc.b	$82
	dc.b	0
	dc.b	1
	dc.b	0
	dc.b	$81
	dc.b	$FF
CB_off_9D38CC:
	dc.w	CB_unk_9D38E2-CB_off_9D38CC
	dc.w	CB_unk_9D38D2-CB_off_9D38CC
	dc.w	CB_unk_9D38DA-CB_off_9D38CC
CB_unk_9D38D2:
	dc.b	0
	dc.b	0
	dc.b	$35
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$37
	dc.b	$80
CB_unk_9D38DA:
	dc.b	0
	dc.b	0
	dc.b	$34
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$37
	dc.b	$80
CB_unk_9D38E2:
	dc.b	0
	dc.b	0
	dc.b	$36
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$37
	dc.b	$80
CB_off_9D38EA:
	dc.w	CB_unk_9D38F2-*
	dc.w	CB_unk_9D3972-*
	dc.w	CB_unk_9D39F2-*
	dc.w	CB_unk_9D3A72-*
CB_unk_9D38F2:
	dc.b	$62
	dc.b	$9E
	dc.b	$62
	dc.b	$1E
	dc.b	$51
	dc.b	$9E
	dc.b	$45
	dc.b	$5E
	dc.b	$39
	dc.b	$1E
	dc.b	$30
	dc.b	$9E
	dc.b	$20
	dc.b	$9D
	dc.b	$18
	dc.b	$5A
	dc.b	$66
	dc.b	$DC
	dc.b	$66
	dc.b	$5B
	dc.b	$59
	dc.b	$DA
	dc.b	$4D
	dc.b	$9A
	dc.b	$45
	dc.b	$5A
	dc.b	$3C
	dc.b	$D9
	dc.b	$30
	dc.b	$D8
	dc.b	$24
	dc.b	$76
	dc.b	$6A
	dc.b	$FA
	dc.b	$6A
	dc.b	$98
	dc.b	$5E
	dc.b	$17
	dc.b	$55
	dc.b	$D7
	dc.b	$4D
	dc.b	$76
	dc.b	$49
	dc.b	$15
	dc.b	$3C
	dc.b	$F4
	dc.b	$30
	dc.b	$92
	dc.b	$6F
	dc.b	$18
	dc.b	$6E
	dc.b	$B6
	dc.b	$66
	dc.b	$54
	dc.b	$5D
	dc.b	$F3
	dc.b	$55
	dc.b	$B2
	dc.b	$51
	dc.b	$51
	dc.b	$49
	dc.b	$10
	dc.b	$3C
	dc.b	$AE
	dc.b	$73
	dc.b	$56
	dc.b	$72
	dc.b	$F3
	dc.b	$6A
	dc.b	$71
	dc.b	$66
	dc.b	$30
	dc.b	$61
	dc.b	$CF
	dc.b	$5D
	dc.b	$6C
	dc.b	$55
	dc.b	$2C
	dc.b	$48
	dc.b	$CB
	dc.b	$77
	dc.b	$74
	dc.b	$77
	dc.b	$11
	dc.b	$72
	dc.b	$AE
	dc.b	$6E
	dc.b	$4C
	dc.b	$6A
	dc.b	$B
	dc.b	$65
	dc.b	$A8
	dc.b	$61
	dc.b	$48
	dc.b	$54
	dc.b	$E7
	dc.b	$7B
	dc.b	$92
	dc.b	$7B
	dc.b	$4E
	dc.b	$76
	dc.b	$EB
	dc.b	$76
	dc.b	$89
	dc.b	$72
	dc.b	$27
	dc.b	$71
	dc.b	$E4
	dc.b	$6D
	dc.b	$64
	dc.b	$61
	dc.b	3
	dc.b	$7B
	dc.b	$B0
	dc.b	$7B
	dc.b	$6C
	dc.b	$7B
	dc.b	8
	dc.b	$7A
	dc.b	$A6
	dc.b	$7A
	dc.b	$44
	dc.b	$7A
	dc.b	0
	dc.b	$79
	dc.b	$80
	dc.b	$69
	dc.b	0
CB_unk_9D3972:
	dc.b	$73
	dc.b	$1E
	dc.b	$62
	dc.b	$1E
	dc.b	$51
	dc.b	$9E
	dc.b	$45
	dc.b	$5E
	dc.b	$39
	dc.b	$1E
	dc.b	$30
	dc.b	$9E
	dc.b	$20
	dc.b	$9D
	dc.b	$18
	dc.b	$5A
	dc.b	$77
	dc.b	$3C
	dc.b	$66
	dc.b	$5B
	dc.b	$59
	dc.b	$DA
	dc.b	$4D
	dc.b	$9A
	dc.b	$45
	dc.b	$5A
	dc.b	$3C
	dc.b	$D9
	dc.b	$30
	dc.b	$D8
	dc.b	$24
	dc.b	$76
	dc.b	$77
	dc.b	$5B
	dc.b	$6A
	dc.b	$98
	dc.b	$5E
	dc.b	$17
	dc.b	$55
	dc.b	$D7
	dc.b	$4D
	dc.b	$76
	dc.b	$49
	dc.b	$15
	dc.b	$3C
	dc.b	$F4
	dc.b	$30
	dc.b	$92
	dc.b	$77
	dc.b	$79
	dc.b	$6E
	dc.b	$B6
	dc.b	$66
	dc.b	$54
	dc.b	$5D
	dc.b	$F3
	dc.b	$55
	dc.b	$B2
	dc.b	$51
	dc.b	$51
	dc.b	$49
	dc.b	$10
	dc.b	$3C
	dc.b	$AE
	dc.b	$7B
	dc.b	$98
	dc.b	$72
	dc.b	$F3
	dc.b	$6A
	dc.b	$71
	dc.b	$66
	dc.b	$30
	dc.b	$61
	dc.b	$CF
	dc.b	$5D
	dc.b	$6C
	dc.b	$55
	dc.b	$2C
	dc.b	$48
	dc.b	$CB
	dc.b	$7B
	dc.b	$B6
	dc.b	$77
	dc.b	$11
	dc.b	$72
	dc.b	$AE
	dc.b	$6E
	dc.b	$4C
	dc.b	$6A
	dc.b	$B
	dc.b	$65
	dc.b	$A8
	dc.b	$61
	dc.b	$48
	dc.b	$54
	dc.b	$E7
	dc.b	$7B
	dc.b	$D5
	dc.b	$7B
	dc.b	$4E
	dc.b	$76
	dc.b	$EB
	dc.b	$76
	dc.b	$89
	dc.b	$72
	dc.b	$27
	dc.b	$71
	dc.b	$E4
	dc.b	$6D
	dc.b	$64
	dc.b	$61
	dc.b	3
	dc.b	$7B
	dc.b	$D4
	dc.b	$7B
	dc.b	$6C
	dc.b	$7B
	dc.b	8
	dc.b	$7A
	dc.b	$A6
	dc.b	$7A
	dc.b	$44
	dc.b	$7A
	dc.b	0
	dc.b	$79
	dc.b	$80
	dc.b	$69
	dc.b	0
CB_unk_9D39F2:
	dc.b	$6E
	dc.b	$FD
	dc.b	$62
	dc.b	$1E
	dc.b	$51
	dc.b	$9E
	dc.b	$45
	dc.b	$5E
	dc.b	$39
	dc.b	$1E
	dc.b	$30
	dc.b	$9E
	dc.b	$20
	dc.b	$9D
	dc.b	$18
	dc.b	$5A
	dc.b	$67
	dc.b	$1B
	dc.b	$5A
	dc.b	$5B
	dc.b	$4D
	dc.b	$DA
	dc.b	$41
	dc.b	$9A
	dc.b	$35
	dc.b	$59
	dc.b	$30
	dc.b	$D9
	dc.b	$24
	dc.b	$B8
	dc.b	$1C
	dc.b	$76
	dc.b	$63
	dc.b	$39
	dc.b	$56
	dc.b	$98
	dc.b	$4A
	dc.b	$17
	dc.b	$41
	dc.b	$B6
	dc.b	$35
	dc.b	$75
	dc.b	$30
	dc.b	$F5
	dc.b	$28
	dc.b	$D4
	dc.b	$20
	dc.b	$92
	dc.b	$5F
	dc.b	$58
	dc.b	$4E
	dc.b	$D5
	dc.b	$46
	dc.b	$53
	dc.b	$3D
	dc.b	$F2
	dc.b	$35
	dc.b	$91
	dc.b	$31
	dc.b	$31
	dc.b	$28
	dc.b	$F0
	dc.b	$24
	dc.b	$AE
	dc.b	$57
	dc.b	$76
	dc.b	$4A
	dc.b	$F2
	dc.b	$46
	dc.b	$70
	dc.b	$3E
	dc.b	$E
	dc.b	$31
	dc.b	$AC
	dc.b	$31
	dc.b	$4C
	dc.b	$2D
	dc.b	$C
	dc.b	$28
	dc.b	$CB
	dc.b	$53
	dc.b	$95
	dc.b	$43
	dc.b	$2F
	dc.b	$42
	dc.b	$AC
	dc.b	$3A
	dc.b	$4A
	dc.b	$31
	dc.b	$C8
	dc.b	$31
	dc.b	$88
	dc.b	$2D
	dc.b	$28
	dc.b	$2C
	dc.b	$E7
	dc.b	$4F
	dc.b	$B3
	dc.b	$3F
	dc.b	$6C
	dc.b	$3E
	dc.b	$E9
	dc.b	$3A
	dc.b	$66
	dc.b	$31
	dc.b	$E4
	dc.b	$31
	dc.b	$A4
	dc.b	$31
	dc.b	$44
	dc.b	$31
	dc.b	3
	dc.b	$4B
	dc.b	$D2
	dc.b	$3B
	dc.b	$8A
	dc.b	$3F
	dc.b	6
	dc.b	$3A
	dc.b	$83
	dc.b	$32
	dc.b	0
	dc.b	$31
	dc.b	$C0
	dc.b	$31
	dc.b	$60
	dc.b	$31
	dc.b	0
CB_unk_9D3A72:
	dc.b	$6D
	dc.b	$DD
	dc.b	$61
	dc.b	$5E
	dc.b	$50
	dc.b	$FE
	dc.b	$44
	dc.b	$9E
	dc.b	$38
	dc.b	$5E
	dc.b	$34
	dc.b	$1E
	dc.b	$1C
	dc.b	$1B
	dc.b	$18
	dc.b	$17
	dc.b	$69
	dc.b	$FA
	dc.b	$65
	dc.b	$7A
	dc.b	$55
	dc.b	$3A
	dc.b	$48
	dc.b	$DA
	dc.b	$40
	dc.b	$9A
	dc.b	$3C
	dc.b	$59
	dc.b	$28
	dc.b	$37
	dc.b	$24
	dc.b	$33
	dc.b	$6A
	dc.b	$17
	dc.b	$65
	dc.b	$97
	dc.b	$59
	dc.b	$57
	dc.b	$4C
	dc.b	$F6
	dc.b	$44
	dc.b	$B6
	dc.b	$40
	dc.b	$75
	dc.b	$30
	dc.b	$53
	dc.b	$2C
	dc.b	$50
	dc.b	$6A
	dc.b	$34
	dc.b	$65
	dc.b	$B4
	dc.b	$5D
	dc.b	$73
	dc.b	$51
	dc.b	$12
	dc.b	$4C
	dc.b	$D2
	dc.b	$48
	dc.b	$91
	dc.b	$38
	dc.b	$6F
	dc.b	$34
	dc.b	$4D
	dc.b	$6A
	dc.b	$52
	dc.b	$69
	dc.b	$D1
	dc.b	$5D
	dc.b	$90
	dc.b	$55
	dc.b	$4F
	dc.b	$51
	dc.b	$E
	dc.b	$4C
	dc.b	$CC
	dc.b	$40
	dc.b	$8B
	dc.b	$3C
	dc.b	$69
	dc.b	$6A
	dc.b	$6F
	dc.b	$69
	dc.b	$EE
	dc.b	$61
	dc.b	$AC
	dc.b	$59
	dc.b	$6B
	dc.b	$59
	dc.b	$2A
	dc.b	$54
	dc.b	$E8
	dc.b	$48
	dc.b	$A7
	dc.b	$44
	dc.b	$66
	dc.b	$6A
	dc.b	$8C
	dc.b	$6A
	dc.b	$B
	dc.b	$65
	dc.b	$C9
	dc.b	$5D
	dc.b	$87
	dc.b	$5D
	dc.b	$46
	dc.b	$59
	dc.b	4
	dc.b	$50
	dc.b	$C3
	dc.b	$4C
	dc.b	$83
	dc.b	$6A
	dc.b	$8A
	dc.b	$6A
	dc.b	$28
	dc.b	$65
	dc.b	$E6
	dc.b	$61
	dc.b	$A4
	dc.b	$61
	dc.b	$62
	dc.b	$5D
	dc.b	$20
	dc.b	$58
	dc.b	$E0
	dc.b	$54
	dc.b	$80
CB_unk_9D3AF2:
	dc.b	$7B
	dc.b	$FF
	dc.b	$67
	dc.b	$3F
	dc.b	$56
	dc.b	$BD
	dc.b	$46
	dc.b	$39
	dc.b	$3D
	dc.b	$F7
	dc.b	$35
	dc.b	$B5
	dc.b	$2D
	dc.b	$73
	dc.b	$25
	dc.b	$31
	dc.b	$18
	dc.b	$EE
	dc.b	$14
	dc.b	$AD
	dc.b	1
	dc.b	$E8
	dc.b	$33
	dc.b	$FF
	dc.b	$B
	dc.b	$9F
	dc.b	3
	dc.b	$5F
	dc.b	3
	dc.b	$1F
	dc.b	2
	dc.b	$9D
	dc.b	2
	dc.b	$7A
	dc.b	2
	dc.b	$1A
	dc.b	$11
	dc.b	$F6
	dc.b	1
	dc.b	$94
	dc.b	1
	dc.b	$31
	dc.b	1
	dc.b	$F
	dc.b	0
	dc.b	$ED
	dc.b	0
	dc.b	$AC
	dc.b	0
	dc.b	$8A
	dc.b	0
	dc.b	$68
	dc.b	0
	dc.b	$46
	dc.b	0
	dc.b	$46
	dc.b	0
	dc.b	$DC
	dc.b	0
	dc.b	$5D
	dc.b	0
	dc.b	$1A
	dc.b	0
	dc.b	$15
	dc.b	0
	dc.b	$11
	dc.b	0
	dc.b	$D
	dc.b	0
	dc.b	7
	dc.b	0
	dc.b	$C1
	dc.b	$7B
	dc.b	$F0
	dc.b	$7B
	dc.b	$E0
	dc.b	$63
	dc.b	$E0
	dc.b	$52
	dc.b	$40
	dc.b	$43
	dc.b	0
	dc.b	$26
	dc.b	$80
	dc.b	$11
	dc.b	$94
	dc.b	$22
	dc.b	$1C
	dc.b	$42
	dc.b	$DE
	dc.b	$10
	dc.b	$C9
	dc.b	$19
	dc.b	$D
CB_unk_9D3B50:
	dc.b	3
	dc.b	0
	dc.b	3
	dc.b	1
	dc.b	3
	dc.b	2
	dc.b	3
	dc.b	3
	dc.b	3
	dc.b	4
	dc.b	3
	dc.b	5
	dc.b	3
	dc.b	6
	dc.b	3
	dc.b	7
	dc.b	3
	dc.b	8
	dc.b	3
	dc.b	9
	dc.b	3
	dc.b	$A
	dc.b	3
	dc.b	$B
	dc.b	$80
	dc.b	$80
CB_off_9D3B6A:
	dc.w	CB_unk_9D3B82-CB_off_9D3B6A
	dc.w	CB_unk_9D3B84-CB_off_9D3B6A
	dc.w	CB_unk_9D3B86-CB_off_9D3B6A
	dc.w	CB_unk_9D3B88-CB_off_9D3B6A
	dc.w	CB_unk_9D3B8A-CB_off_9D3B6A
	dc.w	CB_unk_9D3B8C-CB_off_9D3B6A
	dc.w	CB_unk_9D3B8E-CB_off_9D3B6A
	dc.w	CB_unk_9D3B90-CB_off_9D3B6A
	dc.w	CB_unk_9D3B92-CB_off_9D3B6A
	dc.w	CB_unk_9D3B94-CB_off_9D3B6A
	dc.w	CB_unk_9D3B96-CB_off_9D3B6A
	dc.w	CB_unk_9D3B98-CB_off_9D3B6A
CB_unk_9D3B82:
	dc.b	3
	dc.b	0
CB_unk_9D3B84:
	dc.b	4
	dc.b	0
CB_unk_9D3B86:
	dc.b	5
	dc.b	0
CB_unk_9D3B88:
	dc.b	6
	dc.b	0
CB_unk_9D3B8A:
	dc.b	7
	dc.b	0
CB_unk_9D3B8C:
	dc.b	8
	dc.b	0
CB_unk_9D3B8E:
	dc.b	9
	dc.b	0
CB_unk_9D3B90:
	dc.b	8
	dc.b	1
CB_unk_9D3B92:
	dc.b	7
	dc.b	1
CB_unk_9D3B94:
	dc.b	6
	dc.b	1
CB_unk_9D3B96:
	dc.b	5
	dc.b	1
CB_unk_9D3B98:
	dc.b	4
	dc.b	1
CB_off_9D3B9A:
	dc.w	CB_unk_9D3BAC-*
	dc.w	CB_unk_9D3BA0-*
	dc.w	CB_unk_9D3BB8-*
CB_unk_9D3BA0:
	dc.b	$83
	dc.b	5
	dc.b	5
	dc.b	0
	dc.b	5
	dc.b	1
	dc.b	5
	dc.b	0
	dc.b	$82
	dc.b	0
	dc.b	$80
	dc.b	$80
CB_unk_9D3BAC:
	dc.b	$83
	dc.b	5
	dc.b	5
	dc.b	2
	dc.b	5
	dc.b	3
	dc.b	5
	dc.b	2
	dc.b	$82
	dc.b	0
	dc.b	$80
	dc.b	$80
CB_unk_9D3BB8:
	dc.b	$83
	dc.b	5
	dc.b	5
	dc.b	4
	dc.b	5
	dc.b	5
	dc.b	5
	dc.b	4
	dc.b	$82
	dc.b	0
	dc.b	$80
	dc.b	$80
CB_off_9D3BC4:
	dc.w	CB_unk_9D3BCA-*
	dc.w	CB_unk_9D3BD4-*
	dc.w	CB_unk_9D3BDE-*
CB_unk_9D3BCA:
	dc.b	5
	dc.b	7
	dc.b	$83
	dc.b	4
	dc.b	$82
	dc.b	0
	dc.b	$83
	dc.b	1
	dc.b	$80
	dc.b	$80
CB_unk_9D3BD4:
	dc.b	5
	dc.b	6
	dc.b	$83
	dc.b	4
	dc.b	$82
	dc.b	0
	dc.b	$83
	dc.b	1
	dc.b	$80
	dc.b	$80
CB_unk_9D3BDE:
	dc.b	5
	dc.b	8
	dc.b	$83
	dc.b	4
	dc.b	$82
	dc.b	0
	dc.b	$83
	dc.b	1
	dc.b	$80
	dc.b	$80
CB_off_9D3BE8:
	dc.w	CB_unk_9D3BFA-CB_off_9D3BE8
	dc.w	CB_unk_9D3BFE-CB_off_9D3BE8
	dc.w	CB_unk_9D3C02-CB_off_9D3BE8
	dc.w	CB_unk_9D3C06-CB_off_9D3BE8
	dc.w	CB_unk_9D3C0A-CB_off_9D3BE8
	dc.w	CB_unk_9D3C0E-CB_off_9D3BE8
	dc.w	CB_unk_9D3C12-CB_off_9D3BE8
	dc.w	CB_unk_9D3C16-CB_off_9D3BE8
	dc.w	CB_unk_9D3C1A-CB_off_9D3BE8
CB_unk_9D3BFA:
	dc.b	0
	dc.b	0
	dc.b	$C
	dc.b	$80
CB_unk_9D3BFE:
	dc.b	0
	dc.b	0
	dc.b	$D
	dc.b	$80
CB_unk_9D3C02:
	dc.b	0
	dc.b	0
	dc.b	$F
	dc.b	$80
CB_unk_9D3C06:
	dc.b	0
	dc.b	0
	dc.b	$10
	dc.b	$80
CB_unk_9D3C0A:
	dc.b	0
	dc.b	0
	dc.b	$F
	dc.b	$81
CB_unk_9D3C0E:
	dc.b	0
	dc.b	0
	dc.b	$10
	dc.b	$81
CB_unk_9D3C12:
	dc.b	0
	dc.b	0
	dc.b	$E
	dc.b	$80
CB_unk_9D3C16:
	dc.b	$FE
	dc.b	0
	dc.b	$B
	dc.b	$80
CB_unk_9D3C1A:
	dc.b	$FE
	dc.b	0
	dc.b	$B
	dc.b	$81
CB_word_9D3C1E:
	dc.w	0 
	dc.b	$10
	dc.b	$80
	dc.b	$31
	dc.b	0
	dc.b	$51
	dc.b	$84
	dc.b	$62
	dc.b	8
	dc.b	$72
	dc.b	$8C
	dc.b	$73
	dc.b	$14
	dc.b	$73
	dc.b	$9C
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$1C
	dc.b	0
	dc.b	0
	dc.b	$70
	dc.b	4
	dc.b	$40
	dc.b	0
	dc.b	3
	dc.b	$80
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$FF
	dc.b	$FF
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$C
	dc.b	0
	dc.b	$14
	dc.b	0
	dc.b	$9C
	dc.b	1
	dc.b	$9C
	dc.b	3
	dc.b	$1C
	dc.b	$73
	dc.b	$9C
	dc.b	$11
	dc.b	0
	dc.b	$41
	dc.b	0
	dc.b	$33
	dc.b	0
	dc.b	3
	dc.b	$80
	dc.b	$62
	dc.b	0
	dc.b	$73
	dc.b	0
	dc.b	$73
	dc.b	$88
	dc.b	$73
	dc.b	$90
CB_unk_9D3C5E:
	dc.b	$FF
	dc.b	$FF
	dc.b	0
	dc.b	0
	dc.b	$10
	dc.b	$21
	dc.b	$7B
	dc.b	$DE
	dc.b	$7B
	dc.b	$18
	dc.b	$7A
	dc.b	$73
	dc.b	$72
	dc.b	$10
	dc.b	$71
	dc.b	$CE
	dc.b	$71
	dc.b	$8C
	dc.b	$71
	dc.b	$4A
	dc.b	$71
	dc.b	8
	dc.b	$6C
	dc.b	$E7
	dc.b	$68
	dc.b	$C6
	dc.b	$60
	dc.b	$84
	dc.b	$60
	dc.b	$42
	dc.b	$60
	dc.b	0
	dc.b	$60
	dc.b	$21
	dc.b	$20
	dc.b	$84
	dc.b	$28
	dc.b	$C6
	dc.b	$31
	dc.b	8
	dc.b	$41
	dc.b	$8C
	dc.b	$52
	dc.b	$10
	dc.b	$6A
	dc.b	$D6
	dc.b	1
	dc.b	$5E
	dc.b	0
	dc.b	$14
	dc.b	3
	dc.b	$1C
	dc.b	2
	dc.b	$1C
	dc.b	1
	dc.b	$1C
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	$12
	dc.b	0
	dc.b	$1C
	dc.b	0
	dc.b	$9C
CB_word_9D3C9E:
	dc.w	3 
	dc.w	CB_unk_9D3CB2-*
	dc.w	9
	dc.w	CB_unk_9D3CBE-*
	dc.w	4
	dc.w	CB_unk_9D3CE2-*
	dc.w	4
	dc.w	CB_unk_9D3CF2-*
	dc.w	4
	dc.w	CB_unk_9D3D02-*
CB_unk_9D3CB2:
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$40
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$40
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$40
CB_unk_9D3CBE:
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	$30
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	$40
	dc.b	0
	dc.b	$F
	dc.b	0
	dc.b	$48
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	$4E
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$4F
	dc.b	$FF
	dc.b	$F8
	dc.b	0
	dc.b	$4E
	dc.b	$FF
	dc.b	$F1
	dc.b	0
	dc.b	$48
	dc.b	$FF
	dc.b	$F0
	dc.b	0
	dc.b	$40
	dc.b	$FF
	dc.b	$F0
	dc.b	0
	dc.b	$30
CB_unk_9D3CE2:
	dc.b	$FF
	dc.b	$E0
	dc.b	$FF
	dc.b	$FC
	dc.b	$FF
	dc.b	$E8
	dc.b	$FF
	dc.b	$FC
	dc.b	$FF
	dc.b	$E8
	dc.b	0
	dc.b	5
	dc.b	$FF
	dc.b	$E0
	dc.b	0
	dc.b	5
CB_unk_9D3CF2:
	dc.b	0
	dc.b	$18
	dc.b	$FF
	dc.b	$FC
	dc.b	0
	dc.b	$20
	dc.b	$FF
	dc.b	$FC
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	5
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	5
CB_unk_9D3D02:
	dc.b	$FF
	dc.b	$F0
	dc.b	$FF
	dc.b	$FC
	dc.b	0
	dc.b	$10
	dc.b	$FF
	dc.b	$FC
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	5
	dc.b	$FF
	dc.b	$F0
	dc.b	0
	dc.b	5
CB_unk_9D3D12:
	dc.b	$A
	dc.b	0
	dc.b	4
	dc.b	1
	dc.b	4
	dc.b	2
	dc.b	$C
	dc.b	5
	dc.b	2
	dc.b	3
	dc.b	$82
	dc.b	1
	dc.b	$19
	dc.b	4
	dc.b	2
	dc.b	3
	dc.b	$14
	dc.b	5
	dc.b	$82
	dc.b	0
	dc.b	4
	dc.b	5
CB_unk_9D3D28:
	dc.b	0
	dc.b	$C
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	$24
	dc.b	0
	dc.b	$34
	dc.b	0
	dc.b	$44
	dc.b	0
	dc.b	$54
	dc.b	0
	dc.b	0
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$81
	dc.b	$FF
	dc.b	0
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$81
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$81
	dc.b	0
	dc.b	0
	dc.b	3
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	3
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$81
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$81
	dc.b	0
	dc.b	0
	dc.b	5
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	5
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$81
CB_unk_9D3D8C:
	dc.b	2
	dc.b	0
	dc.b	2
	dc.b	1
	dc.b	2
	dc.b	2
	dc.b	2
	dc.b	3
	dc.b	2
	dc.b	4
	dc.b	2
	dc.b	5
	dc.b	$81
	dc.b	$FF
CB_unk_9D3D9A:
	dc.b	0
	dc.b	$E
	dc.b	0
	dc.b	$14
	dc.b	0
	dc.b	$1A
	dc.b	0
	dc.b	$2C
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	$26
	dc.b	1
	dc.b	$F8
	dc.b	0
	dc.b	0
	dc.b	3
	dc.b	$80
	dc.b	1
	dc.b	$F8
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	$80
	dc.b	0
	dc.b	$FC
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	$80
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	$81
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	$81
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	5
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	5
	dc.b	$81
CB_unk_9D3DCE:
	dc.b	0
	dc.b	0
	dc.b	7
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	7
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	7
	dc.b	2
	dc.b	0
	dc.b	0
	dc.b	7
	dc.b	$83
CB_unk_9D3DDE:
	dc.b	$82
	dc.b	0
	dc.b	2
	dc.b	1
	dc.b	1
	dc.b	0
	dc.b	$82
	dc.b	0
	dc.b	1
	dc.b	0
	dc.b	2
	dc.b	1
	dc.b	$82
	dc.b	0
	dc.b	2
	dc.b	0
	dc.b	1
	dc.b	1
	dc.b	$82
	dc.b	0
	dc.b	1
	dc.b	1
	dc.b	2
	dc.b	0
	dc.b	$80
	dc.b	$80
CB_unk_9D3DF8:
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	$14
	dc.b	0
	dc.b	$F8
	dc.b	3
	dc.b	0
	dc.b	0
	dc.b	$F8
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	8
	dc.b	3
	dc.b	1
	dc.b	0
	dc.b	8
	dc.b	1
	dc.b	$81
	dc.b	0
	dc.b	$F8
	dc.b	3
	dc.b	0
	dc.b	0
	dc.b	$F8
	dc.b	2
	dc.b	0
	dc.b	0
	dc.b	8
	dc.b	3
	dc.b	1
	dc.b	0
	dc.b	8
	dc.b	2
	dc.b	$81
CB_unk_9D3E1C:
	dc.b	2
	dc.b	0
	dc.b	2
	dc.b	1
	dc.b	$80
	dc.b	$80
CB_unk_9D3E22:
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	$C
CB_unk_9D3E26:
	dc.b	$F0
	dc.b	$F0
	dc.b	4
	dc.b	0
	dc.b	$F0
	dc.b	$10
	dc.b	4
	dc.b	$81
	dc.b	$F0
	dc.b	$F0
	dc.b	5
	dc.b	0
	dc.b	$F0
	dc.b	$10
	dc.b	5
	dc.b	$81
CB_unk_9D3E36:
	dc.b	0
	dc.b	$F4
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$C
	dc.b	0
	dc.b	$81
CB_unk_9D3E3E:
	dc.b	0
	dc.b	$FA
	dc.b	7
	dc.b	0
	dc.b	0
	dc.b	6
	dc.b	7
	dc.b	$81
CB_unk_9D3E46:
	dc.b	$18
	dc.b	$4E
	dc.b	8
	dc.b	$4E
	dc.b	0
	dc.b	$70
	dc.b	0
	dc.b	$C0
	dc.b	$18
	dc.b	$CE
	dc.b	8
	dc.b	$CE
	dc.b	0
	dc.b	$F0
	dc.b	0
	dc.b	$C0
	dc.b	0
	dc.b	0
CB_unk_9D3E58:
	dc.b	$18
	dc.b	$50
	dc.b	8
	dc.b	$50
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$D0
	dc.b	$18
	dc.b	$52
	dc.b	8
	dc.b	$52
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	$D0
	dc.b	$18
	dc.b	$60
	dc.b	8
	dc.b	$60
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$E0
	dc.b	$18
	dc.b	$62
	dc.b	8
	dc.b	$62
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	$E0
	dc.b	$18
	dc.b	$72
	dc.b	8
	dc.b	$72
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	$F0
	dc.b	$1A
	dc.b	2
	dc.b	$C
	dc.b	2
	dc.b	0
	dc.b	$10
	dc.b	1
	dc.b	0
	dc.b	$1A
	dc.b	$12
	dc.b	$C
	dc.b	$12
	dc.b	0
	dc.b	$10
	dc.b	1
	dc.b	$10
	dc.b	$19
	dc.b	$56
	dc.b	9
	dc.b	$56
	dc.b	1
	dc.b	$30
	dc.b	0
	dc.b	$D0
	dc.b	$19
	dc.b	$54
	dc.b	9
	dc.b	$54
	dc.b	1
	dc.b	$20
	dc.b	0
	dc.b	$D0
	dc.b	$19
	dc.b	$66
	dc.b	9
	dc.b	$66
	dc.b	1
	dc.b	$30
	dc.b	0
	dc.b	$E0
	dc.b	$19
	dc.b	$64
	dc.b	9
	dc.b	$64
	dc.b	1
	dc.b	$20
	dc.b	0
	dc.b	$E0
	dc.b	$19
	dc.b	$74
	dc.b	9
	dc.b	$74
	dc.b	1
	dc.b	$20
	dc.b	0
	dc.b	$F0
	dc.b	$1A
	dc.b	$84
	dc.b	$D
	dc.b	4
	dc.b	1
	dc.b	$20
	dc.b	1
	dc.b	0
	dc.b	$1A
	dc.b	$94
	dc.b	$D
	dc.b	$14
	dc.b	1
	dc.b	$20
	dc.b	1
	dc.b	$10
	dc.b	0
	dc.b	0
CB_unk_9D3ECA:
	dc.b	$18
	dc.b	$56
	dc.b	8
	dc.b	$56
	dc.b	0
	dc.b	$30
	dc.b	0
	dc.b	$D0
	dc.b	$18
	dc.b	$54
	dc.b	8
	dc.b	$54
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	$D0
	dc.b	$18
	dc.b	$66
	dc.b	8
	dc.b	$66
	dc.b	0
	dc.b	$30
	dc.b	0
	dc.b	$E0
	dc.b	$18
	dc.b	$64
	dc.b	8
	dc.b	$64
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	$E0
	dc.b	$18
	dc.b	$74
	dc.b	8
	dc.b	$74
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	$F0
	dc.b	$19
	dc.b	$50
	dc.b	9
	dc.b	$50
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	$D0
	dc.b	$19
	dc.b	$52
	dc.b	9
	dc.b	$52
	dc.b	1
	dc.b	$10
	dc.b	0
	dc.b	$D0
	dc.b	$19
	dc.b	$60
	dc.b	9
	dc.b	$60
	dc.b	1
	dc.b	0
	dc.b	0
	dc.b	$E0
	dc.b	$19
	dc.b	$62
	dc.b	9
	dc.b	$62
	dc.b	1
	dc.b	$10
	dc.b	0
	dc.b	$E0
	dc.b	$19
	dc.b	$72
	dc.b	9
	dc.b	$72
	dc.b	1
	dc.b	$10
	dc.b	0
	dc.b	$F0
	dc.b	0
	dc.b	0
CB_unk_9D3F1C:
	dc.b	$18
	dc.b	$3E
	dc.b	8
	dc.b	$3E
	dc.b	0
	dc.b	$70
	dc.b	0
	dc.b	$B0
	dc.b	$18
	dc.b	$3C
	dc.b	8
	dc.b	$3C
	dc.b	0
	dc.b	$60
	dc.b	0
	dc.b	$B0
	dc.b	$18
	dc.b	$BC
	dc.b	8
	dc.b	$BC
	dc.b	0
	dc.b	$E0
	dc.b	0
	dc.b	$B0
	dc.b	$18
	dc.b	$BE
	dc.b	8
	dc.b	$BE
	dc.b	0
	dc.b	$F0
	dc.b	0
	dc.b	$B0
	dc.b	$18
	dc.b	$36
	dc.b	8
	dc.b	$36
	dc.b	0
	dc.b	$30
	dc.b	0
	dc.b	$B0
	dc.b	$18
	dc.b	$38
	dc.b	8
	dc.b	$38
	dc.b	0
	dc.b	$40
	dc.b	0
	dc.b	$B0
	dc.b	$18
	dc.b	$30
	dc.b	8
	dc.b	$30
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$B0
	dc.b	$18
	dc.b	$32
	dc.b	8
	dc.b	$32
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	$B0
	dc.b	$18
	dc.b	$42
	dc.b	8
	dc.b	$42
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	$C0
	dc.b	0
	dc.b	0
CB_unk_9D3F66:
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	0
	dc.b	4
	dc.b	2
	dc.b	$26
	dc.b	4
	dc.b	$48
	dc.b	6
	dc.b	$6A
	dc.b	8
	dc.b	$8C
	dc.b	$A
	dc.b	$8E
	dc.b	$C
	dc.b	$AE
	dc.b	$E
	dc.b	$CE
	dc.b	$C
	dc.b	$AE
	dc.b	$A
	dc.b	$8E
	dc.b	8
	dc.b	$8C
	dc.b	6
	dc.b	$6A
	dc.b	4
	dc.b	$48
	dc.b	2
	dc.b	$26
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	2
	dc.b	$FF
	dc.b	$FF
CB_unk_9D3F8C:
	dc.b	4
	dc.b	$48
	dc.b	8
	dc.b	$8C
	dc.b	$E
	dc.b	$EE
	dc.b	8
	dc.b	$8C
	dc.b	$FF
	dc.b	$FF
CB_unk_9D3F96:
	dc.b	4
	dc.b	0
	dc.b	8
	dc.b	4
	dc.b	$A
	dc.b	8
	dc.b	8
	dc.b	$2C
	dc.b	$A
	dc.b	$4E
	dc.b	8
	dc.b	$8E
	dc.b	4
	dc.b	$44
	dc.b	6
	dc.b	$A2
	dc.b	0
	dc.b	$22
	dc.b	4
	dc.b	$42
	dc.b	8
	dc.b	$62
	dc.b	$A
	dc.b	$64
	dc.b	$C
	dc.b	$86
	dc.b	$C
	dc.b	$AA
	dc.b	2
	dc.b	2
	dc.b	6
	dc.b	6
	dc.b	8
	dc.b	$A
	dc.b	6
	dc.b	$2C
	dc.b	8
	dc.b	$4E
	dc.b	6
	dc.b	$8E
	dc.b	2
	dc.b	$26
	dc.b	4
	dc.b	$84
	dc.b	2
	dc.b	2
	dc.b	2
	dc.b	$22
	dc.b	6
	dc.b	$42
	dc.b	8
	dc.b	$64
	dc.b	8
	dc.b	$86
	dc.b	$A
	dc.b	$AA
	dc.b	0
	dc.b	2
	dc.b	4
	dc.b	6
	dc.b	4
	dc.b	$C
	dc.b	4
	dc.b	$2C
	dc.b	6
	dc.b	$4E
	dc.b	4
	dc.b	$8E
	dc.b	2
	dc.b	$28
	dc.b	2
	dc.b	$66
	dc.b	0
	dc.b	2
	dc.b	0
	dc.b	$22
	dc.b	4
	dc.b	$44
	dc.b	6
	dc.b	$44
	dc.b	6
	dc.b	$66
	dc.b	8
	dc.b	$8A
	dc.b	0
	dc.b	2
	dc.b	2
	dc.b	8
	dc.b	2
	dc.b	$C
	dc.b	2
	dc.b	$2C
	dc.b	4
	dc.b	$4E
	dc.b	4
	dc.b	$8E
	dc.b	0
	dc.b	$A
	dc.b	0
	dc.b	$6C
	dc.b	0
	dc.b	2
	dc.b	0
	dc.b	$22
	dc.b	0
	dc.b	$44
	dc.b	4
	dc.b	$44
	dc.b	4
	dc.b	$66
	dc.b	8
	dc.b	$8A
CB_unk_9D4006:
	dc.b	3
	dc.b	0
	dc.b	3
	dc.b	1
	dc.b	$83
	dc.b	2
	dc.b	3
	dc.b	0
	dc.b	3
	dc.b	1
	dc.b	3
	dc.b	2
	dc.b	3
	dc.b	3
	dc.b	3
	dc.b	4
	dc.b	3
	dc.b	5
	dc.b	3
	dc.b	6
	dc.b	3
	dc.b	7
	dc.b	$82
	dc.b	0
	dc.b	3
	dc.b	7
	dc.b	$81
	dc.b	$FF
CB_unk_9D4022:
	dc.b	3
	dc.b	0
	dc.b	3
	dc.b	1
	dc.b	3
	dc.b	2
	dc.b	3
	dc.b	3
	dc.b	3
	dc.b	4
	dc.b	3
	dc.b	5
	dc.b	3
	dc.b	6
	dc.b	3
	dc.b	7
	dc.b	$82
	dc.b	0
	dc.b	$64
	dc.b	7
	dc.b	$81
	dc.b	$FF
CB_sub_8BA7DE:
	move.w	#$FF60,d0
	add.w	8(a6),d0
	sub.w	v_screenposx,d0
	move.w	d0,$3A(a6)
	move.w	#$FF90,d0
	add.w	$C(a6),d0
	sub.w	v_screenposy,d0
	move.w	d0,$3C(a6)
	rts
CB_ResolveOverlap:
	move.b	$5(a0),d0
	or.b	$5(a6),d0
	btst	#5,d0
	beq.s	CB_loc_89B6B8
	sub.b	d0,d0
	rts
CB_loc_89B6B8:
	move.w	$8(a0),d0
	move.w	$C(a0),d1
	move.w	$8(a6),d2
	move.w	$C(a6),d3
	moveq	#0,d4
	moveq	#0,d5
	move.b	$22(a0),d4
	move.b	$22(a6),d5
	add.w	d5,d4
	move.w	d0,d5
	sub.w	d2,d5
	bpl.s	CB_loc_89B6DE
	neg.w	d5
CB_loc_89B6DE:
	sub.w	d5,d4
	bpl.s	CB_loc_89B6E6
	cmp.w	d0,d0
	rts
CB_loc_89B6E6:
	moveq	#0,d6
	moveq	#0,d7
	move.b	$23(a0),d6
	move.b	$23(a6),d7
	add.w	d7,d6
	move.w	d1,d7
	sub.w	d3,d7
	bpl.s	CB_loc_89B6FC
	neg.w	d7
CB_loc_89B6FC:
	sub.w	d7,d6
	bpl.s	CB_loc_89B704
	cmp.w	d0,d0
	rts
CB_loc_89B704:
	cmp.w	d4,d6
	bcc.s	CB_loc_89B718
	bsr.w	CB_CheckObjCollisionY
	move.w	d0,d1
	move.w	$8(a0),d0
	ori	#1,ccr
	rts
CB_loc_89B718:
	bsr.w	CB_CheckObjCollisionX
	move.w	$C(a0),d1
	ori	#1,ccr
	rts
CB_CheckCollision:
	move.b	$5(a0),d0
	or.b	$5(a6),d0
	btst	#5,d0
	beq.s	CB_loc_89B738
	sub.b	d0,d0
	rts
CB_loc_89B738:
	moveq	#0,d1
	move.b	$22(a0),d1
	moveq	#0,d2
	move.b	$22(a6),d2
	add.w	d2,d1
	move.w	$8(a0),d0
	sub.w	$8(a6),d0
	bpl.s	CB_loc_89B752
	neg.w	d0
CB_loc_89B752:
	cmp.w	d1,d0
	bcs.s	CB_loc_89B758
	rts
CB_loc_89B758:
	moveq	#0,d1
	move.b	$23(a0),d1
	moveq	#0,d2
	move.b	$23(a6),d2
	add.w	d2,d1
	move.w	$C(a0),d0
	sub.w	$C(a6),d0
	bpl.s	CB_loc_89B772
	neg.w	d0
CB_loc_89B772:
	cmp.w	d1,d0
	rts
CB_CheckObjCollisionX:
	moveq	#0,d1
	move.b	$22(a0),d1
	moveq	#0,d2
	move.b	$22(a6),d2
	add.w	d1,d2
	move.w	$8(a0),d0
	move.w	$8(a6),d1
	cmp.w	d0,d1
	bpl.s	CB_loc_89B792
	neg.w	d2
CB_loc_89B792:
	move.w	d1,d0
	sub.w	d2,d0
	rts
CB_CheckObjCollisionY:
	moveq	#0,d1
	move.b	$23(a0),d1
	moveq	#0,d2
	move.b	$23(a6),d2
	add.w	d1,d2
	move.w	$C(a0),d0
	move.w	$C(a6),d1
	cmp.w	d0,d1
	bpl.s	CB_loc_89B7B4
	neg.w	d2
CB_loc_89B7B4:
	move.w	d1,d0
	sub.w	d2,d0
	rts
CB_OverlapBounce:
	jsr	CB_ResolveOverlap
	bcc.s	CB_locret_8B4AD0
	move.w	8(a0),d2
	move.w	$C(a0),d3
	sub.w	d2,d0
	bne.s	CB_loc_8B4AD2
	sub.w	d3,d1
	bne.s	CB_loc_8B4B04
CB_locret_8B4AD0:
	rts
CB_loc_8B4AD2:
	move.w	d0,-(sp)
	swap	d0
	moveq	#0,d1
	move.w	d1,d0
	lea	(a0),a1
	jsr	CB_ShiftPlayer
	lea	(a1),a0
	moveq	#5,d0
	tst.w	(sp)+
	bpl.s	CB_loc_8B4AEC
	neg.w	d0
CB_loc_8B4AEC:
	swap	d0
	tst.w	$1C(a0)
	smi	d1
	ext.w	d1
	ext.l	d1
	jsr	CB_AddPlayerVelocity
	ori	#1,ccr
	rts
CB_loc_8B4B04:
	move.w	d1,-(sp)
	swap	d1
	moveq	#0,d0
	move.w	d0,d1
	lea	(a0),a1
	jsr	CB_ShiftPlayer
	lea	(a1),a0
	moveq	#3,d1
	tst.w	(sp)+
	bpl.s	CB_loc_8B4B1E
	neg.w	d1
CB_loc_8B4B1E:
	swap	d1
	tst.w	$18(a0)
	smi	d0
	ext.w	d0
	ext.l	d0
	jsr	CB_AddPlayerVelocity
	ori	#1,ccr
	rts
CB_ConvertColor:
	move.w	d0,d1
	move.w	d0,d2
	andi.w	#$E00,d0
	andi.w	#$E0,d1
	andi.w	#$E,d2
	lsr.w	#8,d0
	lsr.w	#4,d1
	move.w	CB_word_883182(pc,d0.w),d0
	move.w	CB_word_883182(pc,d1.w),d1
	move.w	CB_word_883182(pc,d2.w),d2
	ror.w	#6,d0
	lsl.w	#5,d1
	or.w	d1,d0
	or.w	d2,d0
	rts
CB_word_883182:
	dc.w	0 
	dc.w	4
	dc.w	9
	dc.w	$D
	dc.w	$12
	dc.w	$16
	dc.w	$1B
	dc.w	$1F
CB_unk_9BE8E8:
	dc.b	$70
	dc.b	4
	dc.b	0
	dc.b	$46
	dc.b	$7F
	dc.b	$E0
	dc.b	$60
	dc.b	$C
	dc.b	0
	dc.b	$4E
	dc.b	$7F
	dc.b	$F0
	dc.b	$B0
	dc.b	$24
	dc.b	0
	dc.b	$54
	dc.b	$7F
	dc.b	$E8
	dc.b	$80
	dc.b	$44
	dc.b	0
	dc.b	$60
	dc.b	$7F
	dc.b	$E8
	dc.b	$70
	dc.b	4
	dc.b	8
	dc.b	$46
	dc.b	0
	dc.b	$10
	dc.b	$60
	dc.b	$C
	dc.b	8
	dc.b	$4E
	dc.b	0
	dc.b	0
	dc.b	$B0
	dc.b	$24
	dc.b	8
	dc.b	$54
	dc.b	0
	dc.b	0
	dc.b	$80
	dc.b	$44
	dc.b	8
	dc.b	$60
	dc.b	$80
	dc.b	0
CB_unk_9BE918:
	dc.b	$BF
	dc.b	$D4
	dc.b	0
	dc.b	$63
	dc.b	$7F
	dc.b	$E8
	dc.b	$FF
	dc.b	$F4
	dc.b	0
	dc.b	$6F
	dc.b	$7F
	dc.b	$E0
	dc.b	0
	dc.b	$14
	dc.b	0
	dc.b	$7F
	dc.b	$7F
	dc.b	$E0
	dc.b	$A0
	dc.b	$14
	dc.b	0
	dc.b	$80
	dc.b	$7F
	dc.b	$E8
	dc.b	$BF
	dc.b	$D4
	dc.b	8
	dc.b	$63
	dc.b	0
	dc.b	0
	dc.b	$FF
	dc.b	$F4
	dc.b	8
	dc.b	$6F
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$14
	dc.b	8
	dc.b	$7F
	dc.b	0
	dc.b	$18
	dc.b	$A0
	dc.b	$14
	dc.b	8
	dc.b	$80
	dc.b	$80
	dc.b	0
CB_unk_9BE948:
	dc.b	$FF
	dc.b	$E4
	dc.b	0
	dc.b	$89
	dc.b	$7F
	dc.b	$E4
	dc.b	$BF
	dc.b	$E4
	dc.b	0
	dc.b	$99
	dc.b	0
	dc.b	4
	dc.b	$E0
	dc.b	4
	dc.b	0
	dc.b	$A5
	dc.b	$FF
	dc.b	$E4
CB_unk_9BE95A:
	dc.b	$BF
	dc.b	$F0
	dc.b	0
	dc.b	$B1
	dc.b	$7F
	dc.b	$E8
	dc.b	$BF
	dc.b	$F0
	dc.b	8
	dc.b	$B1
	dc.b	$80
	dc.b	0
CB_unk_9BE966:
	dc.b	$BF
	dc.b	$F0
	dc.b	0
	dc.b	0
	dc.b	$7F
	dc.b	$E8
	dc.b	$BF
	dc.b	$F0
	dc.b	8
	dc.b	0
	dc.b	$80
	dc.b	0
CB_unk_9BE972:
	dc.b	$7F
	dc.b	$E8
	dc.b	0
	dc.b	$BD
	dc.b	$7F
	dc.b	$DC
	dc.b	$EF
	dc.b	$F0
	dc.b	0
	dc.b	$C5
	dc.b	$7F
	dc.b	$EC
	dc.b	$6F
	dc.b	$F0
	dc.b	0
	dc.b	$D1
	dc.b	$80
	dc.b	$C
CB_unk_9BE984:
	dc.b	$6F
	dc.b	$F4
	dc.b	0
	dc.b	$22
	dc.b	$7F
	dc.b	$F8
	dc.b	$FF
	dc.b	$EC
	dc.b	0
	dc.b	9
	dc.b	$7F
	dc.b	$DC
	dc.b	$3F
	dc.b	$EC
	dc.b	0
	dc.b	$19
	dc.b	$7F
	dc.b	$FC
	dc.b	$C0
	dc.b	$C
	dc.b	0
	dc.b	$1D
	dc.b	$7F
	dc.b	$DC
	dc.b	0
	dc.b	$C
	dc.b	0
	dc.b	$21
	dc.b	$7F
	dc.b	$FC
	dc.b	$FF
	dc.b	$EC
	dc.b	8
	dc.b	9
	dc.b	0
	dc.b	4
	dc.b	$C0
	dc.b	$C
	dc.b	8
	dc.b	$1D
	dc.b	$80
	dc.b	4
CB_unk_9BE9AE:
	dc.b	$6F
	dc.b	$F4
	dc.b	0
	dc.b	$28
	dc.b	$7F
	dc.b	$F8
	dc.b	$FF
	dc.b	$EC
	dc.b	0
	dc.b	9
	dc.b	$7F
	dc.b	$DC
	dc.b	$3F
	dc.b	$EC
	dc.b	0
	dc.b	$19
	dc.b	$7F
	dc.b	$FC
	dc.b	$C0
	dc.b	$C
	dc.b	0
	dc.b	$1D
	dc.b	$7F
	dc.b	$DC
	dc.b	0
	dc.b	$C
	dc.b	0
	dc.b	$21
	dc.b	$7F
	dc.b	$FC
	dc.b	$FF
	dc.b	$EC
	dc.b	8
	dc.b	9
	dc.b	0
	dc.b	4
	dc.b	$C0
	dc.b	$C
	dc.b	8
	dc.b	$1D
	dc.b	$80
	dc.b	4
CB_unk_9BE9D8:
	dc.b	$6F
	dc.b	$F4
	dc.b	0
	dc.b	$2E
	dc.b	$7F
	dc.b	$F8
	dc.b	$FF
	dc.b	$EC
	dc.b	0
	dc.b	9
	dc.b	$7F
	dc.b	$DC
	dc.b	$3F
	dc.b	$EC
	dc.b	0
	dc.b	$19
	dc.b	$7F
	dc.b	$FC
	dc.b	$C0
	dc.b	$C
	dc.b	0
	dc.b	$1D
	dc.b	$7F
	dc.b	$DC
	dc.b	0
	dc.b	$C
	dc.b	0
	dc.b	$21
	dc.b	$7F
	dc.b	$FC
	dc.b	$FF
	dc.b	$EC
	dc.b	8
	dc.b	9
	dc.b	0
	dc.b	4
	dc.b	$C0
	dc.b	$C
	dc.b	8
	dc.b	$1D
	dc.b	$80
	dc.b	4
CB_unk_9BEA02:
	dc.b	$6F
	dc.b	$F4
	dc.b	0
	dc.b	$34
	dc.b	$7F
	dc.b	$F8
	dc.b	$FF
	dc.b	$EC
	dc.b	0
	dc.b	9
	dc.b	$7F
	dc.b	$DC
	dc.b	$3F
	dc.b	$EC
	dc.b	0
	dc.b	$19
	dc.b	$7F
	dc.b	$FC
	dc.b	$C0
	dc.b	$C
	dc.b	0
	dc.b	$1D
	dc.b	$7F
	dc.b	$DC
	dc.b	0
	dc.b	$C
	dc.b	0
	dc.b	$21
	dc.b	$7F
	dc.b	$FC
	dc.b	$FF
	dc.b	$EC
	dc.b	8
	dc.b	9
	dc.b	0
	dc.b	4
	dc.b	$C0
	dc.b	$C
	dc.b	8
	dc.b	$1D
	dc.b	$80
	dc.b	4
CB_unk_9BEA2C:
	dc.b	$AF
	dc.b	$F4
	dc.b	0
	dc.b	$3D
	dc.b	$7F
	dc.b	$F4
	dc.b	$FF
	dc.b	$EC
	dc.b	0
	dc.b	9
	dc.b	$7F
	dc.b	$DC
	dc.b	$3F
	dc.b	$EC
	dc.b	0
	dc.b	$19
	dc.b	$7F
	dc.b	$FC
	dc.b	$C0
	dc.b	$C
	dc.b	0
	dc.b	$1D
	dc.b	$7F
	dc.b	$DC
	dc.b	0
	dc.b	$C
	dc.b	0
	dc.b	$21
	dc.b	$7F
	dc.b	$FC
	dc.b	$FF
	dc.b	$EC
	dc.b	8
	dc.b	9
	dc.b	0
	dc.b	4
	dc.b	$C0
	dc.b	$C
	dc.b	8
	dc.b	$1D
	dc.b	$80
	dc.b	4
	dc.b	$1F
	dc.b	$F8
	dc.b	0
	dc.b	$E5
	dc.b	$FF
	dc.b	$F8
	dc.b	$1F
	dc.b	$F8
	dc.b	0
	dc.b	$E7
	dc.b	$FF
	dc.b	$F8
	dc.b	$1F
	dc.b	$F8
	dc.b	0
	dc.b	$E9
	dc.b	$FF
	dc.b	$F8
CB_MDFade:
	move.b	CB_MDFadeState,d1
	bne.s	CB_loc_8F42DE
	move.b	d0,CB_MDFadeState
	move.b	d0,(CB_MDFadeState+2)
	move.b	#8,(CB_MDFadeState+1)
CB_loc_8F42DE:
	subq.b	#1,(CB_MDFadeState+2)
	beq.s	CB_loc_8F42E6
	rts
CB_loc_8F42E6:
	move.b	CB_MDFadeState,(CB_MDFadeState+2)
	bsr.s	CB_sub_8F42FC
	subq.b	#1,(CB_MDFadeState+1)
	bne.s	CB_locret_8F42FA
	move.b	#0,CB_MDFadeState
CB_locret_8F42FA:
	rts
CB_sub_8F42FC:
	lea	v_pal_dry,a0
	move.w	#$40,d3
	subq.w	#1,d3
CB_loc_8F4306:
	move.w	(a0),d2
	move.w	d2,d0
	bsr.s	CB_sub_8F432A
	move.w	d0,d1
	move.w	d2,d0
	lsr.w	#4,d0
	bsr.s	CB_sub_8F432A
	lsl.w	#4,d0
	or.w	d0,d1
	move.w	d2,d0
	lsr.w	#8,d0
	bsr.s	CB_sub_8F432A
	lsl.w	#8,d0
	or.w	d0,d1
	move.w	d1,(a0)+
	dbf	d3,CB_loc_8F4306
	rts
CB_sub_8F432A:
	andi.w	#$F,d0
	beq.s	CB_locret_8F4332
	subq.w	#2,d0
CB_locret_8F4332:
	rts
CB_VRAMAddress:
	move.w	d0,d2
	move.w	d1,d3
	lsl.w	#4,d3
	andi.w	#$F00,d3
	lsr.w	#2,d2
	andi.w	#$7C,d2
	add.w	d3,d2
	or.w	$18(a1),d2
	rts
CB_SourceChunkQuery:
	move.w	4(a1),d2
	move.w	$14(a1),d3
	and.w	d2,d0
	and.w	d3,d1
	moveq	#$70,d2
	moveq	#$70,d3
	and.w	d0,d2
	and.w	d1,d3
	lsr.w	#3,d2
	add.w	d2,d3
	lsr.w	#7,d0
	lsr.w	#7,d1
	move.b	6(a1),d2
	lsl.w	d2,d1
	add.w	d0,d1
	movea.l	$20(a1),a0
 if Hybrid32X
 jsr (Mars_MapA0).l
 endc
	move.b	(a0,d1.w),d2
	lsl.w	#7,d2
	add.w	d3,d2
	movea.l	$24(a1),a0
	lea	(a0,d2.w),a0
	rts
CB_unk_892CF6:
	dc.b	$73
	dc.b	$9C
	dc.b	$77
	dc.b	$18
	dc.b	$5E
	dc.b	$73
	dc.b	$4D
	dc.b	$EF
	dc.b	$39
	dc.b	$4A
	dc.b	$20
	dc.b	$A5
	dc.b	0
	dc.b	0
	dc.b	$7D
	dc.b	$BF
	dc.b	$50
	dc.b	$9E
	dc.b	0
	dc.b	$3C
	dc.b	0
	dc.b	$31
	dc.b	0
	dc.b	$28
	dc.b	3
	dc.b	$E0
	dc.b	2
	dc.b	$60
	dc.b	1
	dc.b	$20
	dc.b	0
	dc.b	$80
	dc.b	3
	dc.b	$DB
	dc.b	2
	dc.b	$1C
	dc.b	1
	dc.b	$34
	dc.b	$7F
	dc.b	$20
	dc.b	$7E
	dc.b	$20
	dc.b	$7D
	dc.b	0
	dc.b	$48
	dc.b	0
	dc.b	$7D
	dc.b	$9A
	dc.b	$65
	dc.b	$13
	dc.b	$4C
	dc.b	$8C
	dc.b	$30
	dc.b	5
	dc.b	8
	dc.b	$65
	dc.b	$15
	dc.b	$A
	dc.b	$36
	dc.b	$13
	dc.b	$7C
	dc.b	$20
	dc.b	$FF
	dc.b	$FF
CB_unk_892ED4:
	dc.b	$77
	dc.b	$BD
	dc.b	$67
	dc.b	$39
	dc.b	$56
	dc.b	$B5
	dc.b	$3D
	dc.b	$EF
	dc.b	$2D
	dc.b	$6B
	dc.b	$1C
	dc.b	$E7
	dc.b	$C
	dc.b	$63
	dc.b	$26
	dc.b	$BF
	dc.b	$16
	dc.b	$3F
	dc.b	$D
	dc.b	$3F
	dc.b	4
	dc.b	$BD
	dc.b	0
	dc.b	$1C
	dc.b	0
	dc.b	$12
	dc.b	0
	dc.b	$C
	dc.b	0
	dc.b	$18
	dc.b	$5F
	dc.b	$BD
	dc.b	$2F
	dc.b	$39
	dc.b	$2E
	dc.b	$73
	dc.b	$15
	dc.b	$EF
	dc.b	$D
	dc.b	$6B
	dc.b	0
	dc.b	$C6
	dc.b	$64
	dc.b	$21
	dc.b	$74
	dc.b	$E1
	dc.b	$7D
	dc.b	$65
	dc.b	$7E
	dc.b	$29
	dc.b	0
	dc.b	0
	dc.b	3
	dc.b	$1C
	dc.b	2
	dc.b	$54
	dc.b	1
	dc.b	$90
	dc.b	2
	dc.b	$DC
	dc.b	$27
	dc.b	$3D
	dc.b	$1E
	dc.b	$B7
	dc.b	$17
	dc.b	$39
	dc.b	$47
	dc.b	$FB
	dc.b	$C
	dc.b	$A5
	dc.b	$C
	dc.b	$E5
	dc.b	$15
	dc.b	$29
	dc.b	$25
	dc.b	$AF
	dc.b	$35
	dc.b	$F5
	dc.b	$4E
	dc.b	$7B
	dc.b	$77
	dc.b	$7F
	dc.b	$C
	dc.b	$63
	dc.b	0
	dc.b	$C0
	dc.b	1
	dc.b	0
	dc.b	5
	dc.b	$63
	dc.b	5
	dc.b	$E9
	dc.b	6
	dc.b	$6D
	dc.b	$E
	dc.b	$F3
	dc.b	$17
	dc.b	$B7
	dc.b	$C
	dc.b	$BD
	dc.b	0
	dc.b	$1C
	dc.b	0
	dc.b	$10
	dc.b	4
	dc.b	$2B
	dc.b	0
	dc.b	$16
	dc.b	$15
	dc.b	$7F
	dc.b	$15
	dc.b	$6B
	dc.b	$25
	dc.b	$EF
	dc.b	$36
	dc.b	$73
	dc.b	$4F
	dc.b	$39
	dc.b	$C
	dc.b	$63
	dc.b	$1C
	dc.b	$E7
	dc.b	$2D
	dc.b	$6B
	dc.b	$56
	dc.b	$B5
