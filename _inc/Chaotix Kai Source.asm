CB_loc_8937F4:
	moveq	#0,d0
	move.b	$27(a6),d0
	jmp	CB_loc_8937FE(pc,d0.w)
CB_loc_8937FE:
	bra.w	CB_loc_89382E
	bra.w	CB_loc_893A10
	bra.w	CB_loc_893B68
	bra.w	CB_loc_893D18
	bra.w	CB_loc_8940C0
	bra.w	CB_loc_89425A
	bra.w	CB_loc_894442
	bra.w	CB_loc_894442
	bra.w	CB_loc_894442
	bra.w	CB_loc_894442
	bra.w	CB_loc_894448
	bra.w	CB_loc_89446C
CB_loc_89382E:
	move.w	#$FE00,$2C(a6)
	move.w	#$E0,$2E(a6)
	move.w	#7,$30(a6)
	moveq	#8,d0
	jsr	CB_Allocate
	move.l	#$90801C24,4(a0)
	move.l	#CB_unk_8939A2,$10(a0)
	move.w	#$FFB0,$A(a0)
	move.w	#$FFA0,$E(a0)
	move.w	a6,$3A(a0)
	move.w	a0,$34(a6)
	moveq	#8,d0
	jsr	CB_Allocate
	move.l	#$1C24,4(a0)
	lea	$10(a0),a1
	movem.l	CB_dword_8939E4(pc),d0-d7
	movem.l	d0-d7,(a1)
	lea	$30(a0),a2
	movem.l	CB_dword_893A00(pc),d0-d3
	movem.l	d0-d3,(a2)
	move.w	a0,CB_KaiShapePointer
	moveq	#8,d0
	jsr	CB_Allocate
	move.l	#$20801C24,4(a0)
	move.l	a1,$10(a0)
	move.b	#2,$10(a0)
	move.w	#$7100,$20(a0)
	move.w	#$480,$A(a0)
	move.w	#$1D0,$E(a0)
	move.w	a6,$3A(a0)
	move.l	#$1000100,$3C(a0)
	move.w	a0,$36(a6)
	moveq	#8,d0
	jsr	CB_Allocate
	move.l	#$90801C24,4(a0)
	move.l	a2,$10(a0)
	move.b	#1,$10(a0)
	move.w	#$7100,$20(a0)
	move.w	#$4A0,$A(a0)
	move.w	#$220,$E(a0)
	move.w	a6,$3A(a0)
	move.w	a0,$38(a6)
	moveq	#8,d0
	jsr	CB_Allocate
	move.l	#$70801C24,4(a0)
	addq.w	#8,a2
	move.l	a2,$10(a0)
	move.b	#1,$10(a0)
	move.w	#$7100,$20(a0)
	move.w	#$480,$A(a0)
	move.w	#$230,$E(a0)
	move.w	a6,$3A(a0)
	move.w	a0,$3A(a6)
	moveq	#8,d0
	jsr	CB_Allocate
	move.l	#$801C2C,4(a0)
	move.w	#$2040,$22(a0)
	move.w	a6,$24(a0)
	move.l	#$45001A0,$26(a0)
	clr.w	$2A(a0)
	move.w	a6,$2C(a0)
	moveq	#8,d0
	jsr	CB_Allocate
	move.l	#$801C2C,4(a0)
	move.w	#$3010,$22(a0)
	movea.w	$36(a6),a1
	move.w	a1,$24(a0)
	move.l	#$FFC00018,$26(a0)
	move.w	#$FF,$2A(a0)
	move.w	a6,$2C(a0)
	addq.b	#4,$27(a6)
	rts
CB_unk_8939A2:
	dc.b	$F0
	dc.b	0
	dc.b	5
	dc.b	$31
	dc.b	0
	dc.b	$70
	dc.b	0
	dc.b	8
	dc.b	5
	dc.b	$41
	dc.b	0
	dc.b	$68
	dc.b	$F0
	dc.b	$10
	dc.b	5
	dc.b	$42
	dc.b	0
	dc.b	$50
	dc.b	$F0
	dc.b	8
	dc.b	5
	dc.b	$52
	dc.b	0
	dc.b	$30
	dc.b	$90
	dc.b	$28
	dc.b	5
	dc.b	$62
	dc.b	0
	dc.b	$38
	dc.b	0
	dc.b	8
	dc.b	5
	dc.b	$68
	dc.b	0
	dc.b	$28
	dc.b	$90
	dc.b	$18
	dc.b	5
	dc.b	$69
	dc.b	0
	dc.b	$18
	dc.b	$E0
	dc.b	$28
	dc.b	5
	dc.b	$6F
	dc.b	0
	dc.b	$18
	dc.b	$80
	dc.b	$18
	dc.b	5
	dc.b	$7B
	dc.b	0
	dc.b	0
	dc.b	$A0
	dc.b	$28
	dc.b	5
	dc.b	$7E
	dc.b	0
	dc.b	0
	dc.b	$90
	dc.b	$40
	dc.b	5
	dc.b	$87
	dc.b	$80
	dc.b	$10
CB_dword_8939E4:
	dc.l	$500
	dc.b	$18
	dc.b	$9E
	dc.b	$1A
	dc.b	0
	dc.b	$E
	dc.b	$BA
	dc.b	4
	dc.b	0
	dc.b	$E
	dc.b	$93
	dc.b	$14
	dc.b	0
	dc.b	$15
	dc.b	$94
	dc.b	$14
	dc.b	0
	dc.b	$1C
	dc.b	$95
	dc.b	$14
	dc.b	0
	dc.b	$23
	dc.b	$96
	dc.b	$14
	dc.b	$80
CB_dword_893A00:
	dc.l	$1E00
	dc.b	$40
	dc.b	$14
	dc.b	$20
	dc.b	$80
	dc.b	0
	dc.b	0
	dc.b	$1D
	dc.b	0
	dc.b	$40
	dc.b	$14
	dc.b	$1F
	dc.b	$80
CB_loc_893A10:
	jsr	RandomNumber
	andi.w	#$101,d0
	addi.w	#$101,d0
	add.w	d0,$2A(a6)
	move.b	$2A(a6),d2
	jsr	CB_Sine
	move.w	d0,d2
	move.b	$2B(a6),d2
	jsr	CB_Sine
	move.w	d2,d0
	moveq	#$B,d2
	asr.w	d2,d0
	asr.w	d2,d1
	add.w	$2C(a6),d0
	add.w	$2E(a6),d1
	sub.w	v_screenposx,d0
	sub.w	v_screenposy,d1
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	move.w	#$280,d0
	move.w	#$3A0,d1
	moveq	#0,d2
	move.w	#$230,d3
	bsr.w	CB_sub_8946FC
	bsr.w	CB_sub_8945AA
	bsr.w	CB_sub_8945DC
	movea.w	$3A(a6),a5
	bsr.w	CB_sub_894668
	movea.w	$38(a6),a5
	bsr.w	CB_sub_894668
	tst.w	$30(a6)
	bpl.s	CB_loc_893AA2
	movea.w	$36(a6),a0
	move.w	#$FFFF,$18(a0)
	move.w	#$FFFB,$1C(a0)
	clr.w	$28(a6)
	addq.b	#4,$27(a6)
	rts
CB_loc_893AA2:
	addq.w	#1,$28(a6)
	andi.w	#$1FF,$28(a6)
	moveq	#0,d0
	move.b	$28(a6),d0
	add.w	d0,d0
	add.w	d0,d0
	jmp	CB_loc_893ABA(pc,d0.w)
CB_loc_893ABA:
	bra.w	CB_loc_893AC2
	bra.w	CB_loc_893AF8
CB_loc_893AC2:
	move.w	v_screenposx,d0
	subi.w	#$340,d0
	sub.w	$2C(a6),d0
	beq.s	CB_loc_893ADC
	ext.l	d0
	swap	d0
	ori.w	#1,d0
	add.w	d0,$2C(a6)
CB_loc_893ADC:
	move.w	v_screenposy,d0
	subi.w	#$140,d0
	sub.w	$2E(a6),d0
	beq.s	CB_locret_893AF6
	ext.l	d0
	swap	d0
	ori.w	#1,d0
	add.w	d0,$2E(a6)
CB_locret_893AF6:
	rts
CB_loc_893AF8:
	movea.w	$36(a6),a5
	move.b	$29(a6),d7
	cmpi.b	#$40,d7
	bcc.s	CB_loc_893B14
	moveq	#0,d2
	move.w	#$4C0,d0
	move.w	#$1B0,d1
	bra.w	CB_loc_893B36
CB_loc_893B14:
	cmpi.b	#$80,d7
	bcc.s	CB_loc_893B28
	moveq	#5,d2
	move.w	#$400,d0
	move.w	#$1B0,d1
	bra.w	CB_loc_893B36
CB_loc_893B28:
	moveq	#1,d2
	move.w	#$480,d0
	move.w	#$1D0,d1
	bra.w	CB_loc_893B36
CB_loc_893B36:
	movem.l	d0-d1,-(sp)
	sub.w	$A(a5),d0
	beq.s	CB_loc_893B4C
	ext.l	d0
	swap	d0
	ori.w	#1,d0
	add.w	d0,$A(a5)
CB_loc_893B4C:
	sub.w	$E(a5),d1
	beq.s	CB_loc_893B5E
	ext.l	d1
	swap	d1
	ori.w	#1,d1
	add.w	d1,$E(a5)
CB_loc_893B5E:
	movem.l	(sp)+,d0-d1
	dbf	d2,CB_loc_893B36
	rts
CB_loc_893B68:
	move.w	$2C(a6),d0
	move.w	$2E(a6),d1
	sub.w	v_screenposx,d0
	sub.w	v_screenposy,d1
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	move.w	v_screenposx,d0
	subi.w	#$260,d0
	sub.w	$2C(a6),d0
	beq.s	CB_loc_893B9C
	ext.l	d0
	swap	d0
	ori.w	#1,d0
	add.w	d0,d0
	add.w	d0,$2C(a6)
CB_loc_893B9C:
	move.w	#$280,d0
	move.w	#$3A0,d1
	moveq	#0,d2
	move.w	#$230,d3
	bsr.w	CB_sub_8946FC
	bsr.w	CB_sub_8945AA
	movea.w	$3A(a6),a5
	bsr.w	CB_sub_894668
	movea.w	$38(a6),a5
	bsr.w	CB_sub_894668
	tst.b	$28(a6)
	beq.w	CB_loc_893CAC
	move.l	#$171,d0
	move.l	#$1000100,d1
	move.w	#$8080,4(a6)
	move.l	#CB_unk_893CA4+$2000000,$10(a6)
	move.w	#$7100,$20(a6)
	move.w	v_screenposx,d2
	addi.w	#$200,d2
	move.w	d2,$2C(a6)
	moveq	#$70,d2
	add.w	v_screenposy,d2
	move.w	d2,$2E(a6)
	move.l	d1,$3C(a6)
	movea.w	$34(a6),a5
	move.w	#$7880,4(a5)
	move.l	d0,$10(a5)
	move.w	#$2800,$20(a5)
	move.w	#$FFD8,$A(a5)
	move.w	#$48,$E(a5)
	move.l	d1,$3C(a5)
	movea.w	$36(a6),a5
	move.w	#$7C80,4(a5)
	move.l	d0,$10(a5)
	move.w	#$2C00,$20(a5)
	move.w	#$FFD0,$A(a5)
	move.w	#$30,$E(a5)
	move.l	d1,$3C(a5)
	movea.w	$38(a6),a5
	move.w	#$8480,4(a5)
	move.l	d0,$10(a5)
	move.w	#$2200,$20(a5)
	move.w	#$FFF0,$A(a5)
	move.w	#$18,$E(a5)
	move.l	d1,$3C(a5)
	movea.w	$3A(a6),a5
	move.w	#$8480,4(a5)
	move.l	d0,$10(a5)
	move.w	#$2201,$20(a5)
	move.w	#$10,$A(a5)
	move.w	#$28,$E(a5)
	move.l	d1,$3C(a5)
	clr.w	$28(a6)
	move.w	#7,$30(a6)
	addq.b	#4,$27(a6)
	rts
CB_unk_893CA4:
	dc.b	0
	dc.b	0
	dc.b	$21
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$21
	dc.b	$81
CB_loc_893CAC:
	addq.w	#1,$28(a6)
	movea.w	$36(a6),a5
	move.l	$18(a5),d0
	add.l	d0,8(a5)
	move.l	#$1800,d0
	add.l	$1C(a5),d0
	move.l	d0,$1C(a5)
	add.l	d0,$C(a5)
	moveq	#3,d0
	and.w	$28(a6),d0
	bne.s	CB_locret_893D16
	moveq	#$41,d0
	jsr	CB_Sound
	moveq	#0,d1
	moveq	#0,d2
	moveq	#0,d3
	moveq	#0,d4
	jsr	CB_loc_8ABE28
	bmi.s	CB_locret_893D16
	move.w	#$80,4(a0)
	jsr	RandomNumber
	move.w	d0,d1
	ext.w	d0
	asr.w	#1,d0
	ext.l	d1
	lsl.l	#4,d1
	swap	d1
	add.w	8(a5),d0
	add.w	$C(a5),d1
	move.w	d0,8(a0)
	move.w	d1,$C(a0)
CB_locret_893D16:
	rts
CB_loc_893D18:
	move.w	#$280,d4
	move.w	#$280,d5
	bsr.w	CB_sub_894738
	jsr	RandomNumber
	andi.w	#$303,d0
	addi.w	#$101,d0
	add.w	d0,$2A(a6)
	move.b	$2A(a6),d2
	jsr	CB_Sine
	move.w	d0,d2
	move.b	$2B(a6),d2
	jsr	CB_Sine
	move.w	d2,d0
	moveq	#$B,d2
	asr.w	d2,d0
	asr.w	d2,d1
	add.w	$2C(a6),d0
	add.w	$2E(a6),d1
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	movea.w	$34(a6),a5
	bsr.w	CB_sub_89468A
	movea.w	$36(a6),a5
	bsr.w	CB_sub_89468A
	movea.w	$38(a6),a5
	bsr.w	CB_sub_89468A
	movea.w	$3A(a6),a5
	bsr.w	CB_sub_89468A
	bsr.w	CB_sub_8946B0
	move.w	#$C0,d6
	add.w	v_screenposx,d6
	sub.w	$2C(a6),d6
	beq.s	CB_loc_893DAA
	cmpi.w	#1,d6
	beq.s	CB_loc_893DA6
	ext.l	d6
	swap	d6
	ori.w	#1,d6
	add.w	d6,d6
CB_loc_893DA6:
	add.w	d6,$2C(a6)
CB_loc_893DAA:
	move.w	#$40,d7
	add.w	v_screenposy,d7
	sub.w	$2E(a6),d7
	beq.s	CB_loc_893DC4
	ext.l	d7
	swap	d7
	ori.w	#1,d7
	add.w	d7,$2E(a6)
CB_loc_893DC4:
	tst.w	$30(a6)
	bpl.s	CB_loc_893DFC
	clr.w	$28(a6)
	moveq	#0,d0
	moveq	#$FFFFFFFD,d1
	movea.w	$36(a6),a0
	move.w	d0,$18(a0)
	move.w	d1,$1C(a0)
	movea.w	$38(a6),a0
	move.w	d0,$18(a0)
	move.w	d1,$1C(a0)
	movea.w	$3A(a6),a0
	move.w	d0,$18(a0)
	move.w	d1,$1C(a0)
	addq.b	#4,$27(a6)
	rts
CB_loc_893DFC:
	movea.w	$34(a6),a1
	movea.w	$36(a6),a2
	moveq	#0,d2
	move.b	$28(a6),d2
	add.w	d2,d2
	add.w	d2,d2
	jmp	CB_loc_893E12(pc,d2.w)
CB_loc_893E12:
	bra.w	CB_loc_893E1E
	bra.w	CB_loc_893E2E
	bra.w	CB_loc_893F78
CB_loc_893E1E:
	tst.w	d7
	bne.s	CB_loc_893E28
	addq.w	#4,$28(a6)
	rts
CB_loc_893E28:
	clr.w	$28(a6)
	rts
CB_loc_893E2E:
	neg.w	d6
	add.w	d6,$2C(a6)
	neg.w	d7
	add.w	d7,$2E(a6)
	cmpi.w	#$100,$28(a6)
	bne.s	CB_loc_893E52
	cmpi.w	#$2900,$20(a2)
	bne.s	CB_loc_893E52
	move.w	#$204,$28(a6)
	rts
CB_loc_893E52:
	addq.w	#4,$28(a6)
	move.w	#$80,d0
	sub.w	$3C(a1),d0
	beq.s	CB_loc_893E6C
	ext.l	d0
	swap	d0
	ori.w	#8,d0
	andi.w	#$FFF8,d0
CB_loc_893E6C:
	add.w	$3C(a1),d0
	move.w	d0,$3C(a1)
	move.w	d0,$3E(a1)
	move.w	#$D0,d0
	sub.w	$3C(a2),d0
	beq.s	CB_loc_893E8E
	ext.l	d0
	swap	d0
	ori.w	#4,d0
	andi.w	#$FFFC,d0
CB_loc_893E8E:
	add.w	$3C(a2),d0
	move.w	d0,$3C(a2)
	move.w	d0,$3E(a2)
	lea	CB_unk_893EF8(pc),a0
	move.w	#$E0,d0
	and.b	$29(a6),d0
	lsr.w	#1,d0
CB_loc_893EA8:
	move.w	8(a6),d1
	move.w	d1,d2
	swap	d2
	move.w	$C(a6),d2
	adda.w	d0,a0
	move.w	(a0)+,$20(a1)
	move.w	(a0)+,d0
	move.w	d0,$A(a1)
	add.w	d1,d0
	move.w	d0,8(a1)
	move.w	(a0)+,d0
	move.w	d0,$E(a1)
	add.w	d2,d0
	move.w	d0,$C(a1)
	move.l	d2,$38(a1)
	move.w	(a0)+,$20(a2)
	move.w	(a0)+,d0
	move.w	d0,$A(a2)
	add.w	d1,d0
	move.w	d0,8(a2)
	move.w	(a0)+,d0
	move.w	d0,$E(a2)
	add.w	d2,d0
	move.w	d0,$C(a2)
	move.l	d2,$38(a2)
	rts
CB_unk_893EF8:
	dc.b	$28
	dc.b	0
	dc.b	$FF
	dc.b	$D8
	dc.b	0
	dc.b	$48
	dc.b	$2C
	dc.b	0
	dc.b	$FF
	dc.b	$D0
	dc.b	0
	dc.b	$30
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$28
	dc.b	0
	dc.b	$FF
	dc.b	$B0
	dc.b	0
	dc.b	$3C
	dc.b	$2B
	dc.b	0
	dc.b	$FF
	dc.b	$C0
	dc.b	0
	dc.b	$28
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$27
	dc.b	0
	dc.b	$FF
	dc.b	$92
	dc.b	0
	dc.b	$1C
	dc.b	$2A
	dc.b	0
	dc.b	$FF
	dc.b	$B2
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$26
	dc.b	0
	dc.b	$FF
	dc.b	$88
	dc.b	$FF
	dc.b	$DE
	dc.b	$29
	dc.b	0
	dc.b	$FF
	dc.b	$B0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$26
	dc.b	0
	dc.b	$FF
	dc.b	$88
	dc.b	$FF
	dc.b	$DE
	dc.b	$29
	dc.b	0
	dc.b	$FF
	dc.b	$B0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$26
	dc.b	0
	dc.b	$FF
	dc.b	$88
	dc.b	$FF
	dc.b	$DE
	dc.b	$29
	dc.b	0
	dc.b	$FF
	dc.b	$B0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$26
	dc.b	0
	dc.b	$FF
	dc.b	$88
	dc.b	$FF
	dc.b	$DE
	dc.b	$29
	dc.b	0
	dc.b	$FF
	dc.b	$B0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$26
	dc.b	0
	dc.b	$FF
	dc.b	$88
	dc.b	$FF
	dc.b	$DE
	dc.b	$29
	dc.b	0
	dc.b	$FF
	dc.b	$B0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
CB_loc_893F78:
	neg.w	d6
	add.w	d6,$2C(a6)
	neg.w	d7
	add.w	d7,$2E(a6)
	cmpi.w	#$200,$28(a6)
	bne.s	CB_loc_893F92
	move.b	#$20,4(a1)
CB_loc_893F92:
	cmpi.w	#$230,$28(a6)
	bne.s	CB_loc_893FF2
	moveq	#8,d0
	jsr	CB_Allocate
	move.l	#$801C2C,4(a0)
	move.w	#$2010,$22(a0)
	move.w	a1,$24(a0)
	clr.l	$26(a0)
	move.w	#$B0FF,$2A(a0)
	move.w	a6,$2C(a0)
	moveq	#8,d0
	jsr	CB_Allocate
	move.l	#$801C30,4(a0)
	move.w	#$1808,$22(a0)
	move.w	a1,$24(a0)
	move.l	#8,$26(a0)
	move.w	#$B0FF,$2A(a0)
	move.w	a6,$2C(a0)
	st	$2E(a0)
CB_loc_893FF2:
	move.w	$28(a6),d0
	addq.w	#2,d0
	andi.w	#$FF,d0
	ori.w	#$200,d0
	move.w	d0,$28(a6)
	cmpi.w	#$2F8,d0
	bcs.s	CB_loc_894010
	clr.w	$28(a6)
	rts
CB_loc_894010:
	cmpi.w	#$230,d0
	bne.s	CB_loc_89401E
	moveq	#$40,d0
	jsr	CB_Sound
CB_loc_89401E:
	lea	CB_word_894040(pc),a0
	move.w	#$F0,d0
	and.b	$29(a6),d0
	cmpi.w	#$40,d0
	bcs.s	CB_loc_89403C
	cmpi.w	#$C0,d0
	bcc.s	CB_loc_894038
	rts
CB_loc_894038:
	subi.w	#$80,d0
CB_loc_89403C:
	bra.w	CB_loc_893EA8
CB_word_894040:
	dc.w	$2600
	dc.w	$FF88
	dc.w	$FFDE
	dc.w	$2900
	dc.w	$FFB0
	dc.w	0
	dc.w	0
	dc.w	0
	dc.w	$2600
	dc.w	$FF88
	dc.w	$FFDE
	dc.w	$2900
	dc.w	$FFB0
	dc.w	0
	dc.w	0
	dc.w	0
	dc.w	$2600
	dc.w	$FF90
	dc.w	$3C
	dc.w	$2B00
	dc.w	$FFC0
	dc.w	$28
	dc.w	0
	dc.w	0
	dc.w	$2700
	dc.w	$FFD8
	dc.w	$58
	dc.w	$2C00
	dc.w	$FFD0
	dc.w	$30
	dc.w	0
	dc.w	0
	dc.w	$2700
	dc.w	$FFD8
	dc.w	$58
	dc.w	$2C00
	dc.w	$FFD0
	dc.w	$30
	dc.w	0
	dc.w	0
	dc.w	$2800
	dc.w	$FFB0
	dc.w	$3C
	dc.w	$2B00
	dc.w	$FFC0
	dc.w	$28
	dc.w	0
	dc.w	0
	dc.w	$2700
	dc.w	$FF92
	dc.w	$1C
	dc.w	$2A00
	dc.w	$FFB2
	dc.w	$18
	dc.w	0
	dc.w	0
	dc.w	$2600
	dc.w	$FF88
	dc.w	$FFDE
	dc.w	$2900
	dc.w	$FFB0
	dc.w	0
	dc.w	0
	dc.w	0
CB_loc_8940C0:
	move.w	#$280,d4
	move.w	#$280,d5
	bsr.w	CB_sub_894738
	jsr	RandomNumber
	andi.w	#$303,d0
	addi.w	#$101,d0
	add.w	d0,$2A(a6)
	move.b	$2A(a6),d2
	jsr	CB_Sine
	move.w	d0,d2
	move.b	$2B(a6),d2
	jsr	CB_Sine
	move.w	d2,d0
	moveq	#$B,d2
	asr.w	d2,d0
	asr.w	d2,d1
	add.w	$2C(a6),d0
	add.w	$2E(a6),d1
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	bsr.w	CB_sub_8946B0
	move.w	#$FF40,d0
	add.w	v_screenposx,d0
	cmp.w	$2C(a6),d0
	bge.s	CB_loc_894122
	subq.w	#2,$2C(a6)
CB_loc_894122:
	tst.b	$28(a6)
	beq.w	CB_loc_8941C6
	move.w	#0,$2C(a6)
	move.w	#$E0,$2E(a6)
	clr.w	4(a6)
	movea.w	a6,a5
	movea.w	$34(a5),a6
	jsr	CB_Delete
	movea.w	$36(a5),a6
	jsr	CB_Delete
	movea.w	a5,a6
	movea.w	$38(a6),a0
	move.w	#$7880,4(a0)
	move.w	#$1301,$20(a0)
	move.w	#$25D,$A(a0)
	move.w	#$19D,$E(a0)
	movea.w	$3A(a6),a0
	move.w	#$7C00,4(a0)
	move.l	#$305,$10(a0)
	move.w	#$203,$20(a0)
	move.w	#$14,$E(a0)
	moveq	#8,d0
	jsr	CB_Allocate
	move.l	#$801C2C,4(a0)
	move.w	#$2040,$22(a0)
	move.w	a6,$24(a0)
	move.l	#$22001A0,$26(a0)
	clr.w	$2A(a0)
	move.w	a6,$2C(a0)
	clr.w	$28(a6)
	move.w	#7,$30(a6)
	addq.b	#4,$27(a6)
	rts
CB_loc_8941C6:
	addq.w	#1,$28(a6)
	moveq	#3,d0
	and.w	$28(a6),d0
	bne.s	CB_loc_8941E2
	moveq	#$41,d0
	jsr	CB_Sound
	movea.w	$34(a6),a5
	bsr.w	CB_sub_894220
CB_loc_8941E2:
	move.l	#$1800,d1
	movea.w	$36(a6),a5
	move.l	d1,d0
	add.l	$1C(a5),d0
	move.l	d0,$1C(a5)
	add.l	d0,$C(a5)
	movea.w	$38(a6),a5
	move.l	d1,d0
	add.l	$1C(a5),d0
	move.l	d0,$1C(a5)
	add.l	d0,$C(a5)
	movea.w	$3A(a6),a5
	move.l	d1,d0
	add.l	$1C(a5),d0
	move.l	d0,$1C(a5)
	add.l	d0,$C(a5)
	rts
CB_sub_894220:
	moveq	#0,d1
	moveq	#0,d2
	moveq	#0,d3
	moveq	#0,d4
	jsr	CB_loc_8ABE28
	bmi.s	CB_locret_894258
	move.w	#$80,4(a0)
	jsr	RandomNumber
	move.w	d0,d1
	ext.w	d0
	asr.w	#3,d0
	ext.l	d1
	lsl.l	#5,d1
	swap	d1
	add.w	8(a5),d0
	add.w	$C(a5),d1
	move.w	d0,8(a0)
	move.w	d1,$C(a0)
CB_locret_894258:
	rts
CB_loc_89425A:
	jsr	RandomNumber
	andi.w	#$101,d0
	addi.w	#$101,d0
	add.w	d0,$2A(a6)
	move.b	$2A(a6),d2
	jsr	CB_Sine
	move.w	d0,d2
	move.b	$2B(a6),d2
	jsr	CB_Sine
	move.w	d2,d0
	moveq	#$B,d2
	asr.w	d2,d0
	asr.w	d2,d1
	add.w	$2C(a6),d0
	add.w	$2E(a6),d1
	sub.w	v_screenposx,d0
	sub.w	v_screenposy,d1
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	move.w	#$1A0,d0
	move.w	#$280,d1
	moveq	#0,d2
	move.w	#$230,d3
	bsr.w	CB_sub_8946FC
	movea.w	$38(a6),a5
	bsr.w	CB_sub_894668
	movea.w	$3A(a6),a5
	ori.w	#$80,4(a5)
	move.w	8(a6),d0
	addi.w	#$248,d0
	move.w	d0,$30(a5)
	move.w	d0,$3C(a5)
	addi.w	#$800,d0
	move.w	d0,$34(a5)
	move.w	d0,$38(a5)
	move.w	$C(a6),d0
	addi.w	#$1BA,d0
	move.w	#$14,d1
	sub.w	d1,d0
	move.w	d0,$32(a5)
	move.w	d0,$36(a5)
	add.w	d1,d0
	add.w	d1,d0
	move.w	d0,$3A(a5)
	move.w	d0,$3E(a5)
	tst.w	$30(a6)
	bpl.s	CB_loc_894314
	clr.w	$28(a6)
	addq.b	#4,$27(a6)
	rts
CB_loc_894314:
	move.w	v_screenposx,d0
	subi.w	#$220,d0
	sub.w	$2C(a6),d0
	beq.s	CB_loc_89432E
	ext.l	d0
	swap	d0
	ori.w	#1,d0
	add.w	d0,$2C(a6)
CB_loc_89432E:
	move.w	v_screenposy,d0
	subi.w	#$160,d0
	sub.w	$2E(a6),d0
	beq.s	CB_loc_894348
	ext.l	d0
	swap	d0
	ori.w	#1,d0
	add.w	d0,$2E(a6)
CB_loc_894348:
	move.w	$28(a6),d0
	addq.w	#1,d0
	andi.w	#$1FF,d0
	move.w	d0,$28(a6)
	cmpi.w	#$100,d0
	bne.s	CB_loc_894398
	moveq	#$A,d1
	moveq	#2,d2
	jsr	CB_sub_8ABEB6
	moveq	#8,d0
	jsr	CB_Allocate
	bmi.s	CB_loc_894398
	move.l	#$801C30,4(a0)
	move.w	#$FF14,$22(a0)
	move.w	a6,$24(a0)
	move.l	#$34001B8,$26(a0)
	move.w	#0,$2A(a0)
	move.w	a6,$2C(a0)
	clr.w	$2E(a0)
CB_loc_894398:
	moveq	#0,d2
	move.b	$28(a6),d2
	add.w	d2,d2
	add.w	d2,d2
	jmp	CB_loc_8943A6(pc,d2.w)
CB_loc_8943A6:
	bra.w	CB_loc_8943AE
	bra.w	CB_loc_894416
CB_loc_8943AE:
	movea.w	$3A(a6),a5
	andi.w	#$FF7F,4(a5)
	move.w	#$14,$E(a5)
	movea.w	$38(a6),a5
	move.b	$29(a6),d0
	andi.w	#$C0,d0
	lsr.w	#5,d0
	jmp	CB_loc_8943D0(pc,d0.w)
CB_loc_8943D0:
	bra.s	CB_loc_8943D8
	bra.s	CB_loc_8943E0
	bra.s	CB_loc_8943F6
	bra.s	CB_loc_89440C
CB_loc_8943D8:
	andi.w	#$FF7F,4(a5)
	rts
CB_loc_8943E0:
	btst	#0,$29(a6)
	beq.s	CB_loc_8943D8
CB_loc_8943E8:
	ori.w	#$80,4(a5)
	move.b	#$12,$20(a5)
	rts
CB_loc_8943F6:
	btst	#0,$29(a6)
	beq.s	CB_loc_8943E8
CB_loc_8943FE:
	ori.w	#$80,4(a5)
	move.b	#$13,$20(a5)
	rts
CB_loc_89440C:
	btst	#0,$29(a6)
	beq.s	CB_loc_8943D8
	bra.s	CB_loc_8943FE
CB_loc_894416:
	movea.w	$3A(a6),a5
	moveq	#7,d0
	and.w	$28(a6),d0
	lsr.w	#1,d0
	bcc.s	CB_loc_894434
	addi.b	#$A,d0
	move.b	d0,$13(a5)
	ori.w	#$80,4(a5)
	rts
CB_loc_894434:
	bne.s	CB_loc_89443A
	addq.w	#1,$2E(a6)
CB_loc_89443A:
	andi.w	#$FF7F,4(a5)
	rts
CB_loc_894442:
	addq.b	#4,$27(a6)
	rts
CB_loc_894448:
	movea.w	a6,a5
	movea.w	$38(a5),a6
	jsr	CB_Delete
	movea.w	$3A(a5),a6
	jsr	CB_Delete
	movea.w	a5,a6
	move.w	#$100,$28(a6)
	addq.b	#4,$27(a6)
	rts
CB_loc_89446C:
	subq.w #1,$28(a6)
	bne.s CB_loc_894488
	jmp CB_Finish
CB_loc_894488:
	moveq	#$1F,d0
	and.w	$28(a6),d0
	bne.s	CB_loc_894498
	moveq	#$41,d0
	jsr	CB_Sound
CB_loc_894498:
	movea.w	CB_PlayerPointer,a0
	move.w	8(a0),d0
	move.w	$C(a0),d1
	subq.w	#1,d1
	jsr	CB_HoldPlayer
	movea.w	CB_PartnerPointer,a0
	move.w	8(a0),d0
	move.w	$C(a0),d1
	subq.w	#1,d1
	jsr	CB_HoldPlayer
	movea.w	CB_KaiFieldPointer,a0
	jsr	RandomNumber
	ext.w	d0
	asr.w	#4,d0
	move.w	d0,d1
	asr.w	#2,d0
	cmpi.w	#$40,$28(a6)
	bcs.s	CB_loc_8944DE
	move.w	d0,$36(a0)
CB_loc_8944DE:
	add.w	$2C(a6),d1
	sub.w	v_screenposx,d1
	move.w	d1,8(a6)
	move.w	$2E(a6),d0
	sub.w	v_screenposy,d0
	move.w	d0,$C(a6)
	move.w	#$1A0,d0
	move.w	#$280,d1
	moveq	#0,d2
	move.w	#$230,d3
	bsr.w	CB_sub_8946FC
	move.w	v_screenposy,d0
	sub.w	$2E(a6),d0
	ext.l	d0
	swap	d0
	ori.w	#1,d0
	add.w	d0,$2E(a6)
	cmpi.w	#$40,$28(a6)
	bcc.s	CB_loc_89454E
	moveq	#$FFFFFFF0,d0
	jsr	CB_Sound
	bset	#3,CB_SceneFlags
	movea.w	CB_KaiFieldPointer,a0
	addq.w	#2,$36(a0)
	addq.w	#8,$3E(a0)
	moveq	#0,d7
	move	#$2700,sr
	jsr	CB_KaiFlash
	move	#$2300,sr
CB_loc_89454E:
	jsr	RandomNumber
	move.w	d0,d2
	move.w	d0,d6
	ext.w	d0
	asr.w	#8,d6
	add.w	v_screenposx,d0
	addi.w	#$240,d0
	move.w	d0,d5
	add.w	v_screenposy,d6
	addi.w	#$1A0,d6
	move.w	d2,d1
	ext.w	d1
	asr.w	#8,d2
	asr.w	#6,d1
	asr.w	#6,d2
	swap	d1
	swap	d2
	sub.w	d1,d1
	sub.w	d2,d2
	moveq	#0,d3
	moveq	#0,d4
	jsr	CB_loc_8ABE28
	bmi.s	CB_locret_8945A8
	move.w	#$80,4(a0)
	add.w	d5,8(a0)
	add.w	d6,$C(a0)
	move.b	#1,$12(a0)
	move.l	#$800080,$3C(a0)
CB_locret_8945A8:
	rts
CB_sub_8945AA:
	movea.w	$34(a6),a5
	move.w	$34(a5),d0
	add.w	CB_CameraProxy,d0
	add.w	$A(a5),d0
	move.w	d0,8(a5)
	move.w	$36(a5),d0
	add.w	(CB_CameraProxy+$10),d0
	add.w	$E(a5),d0
	move.w	d0,$C(a5)
	move.w	8(a6),$34(a5)
	move.w	$C(a6),$36(a5)
	rts
CB_sub_8945DC:
	movea.w	$36(a6),a5
	move.w	8(a6),d0
	add.w	v_screenposx,d0
	add.w	$A(a5),d0
	move.w	d0,8(a5)
	move.w	$C(a6),d0
	add.w	v_screenposy,d0
	add.w	$E(a5),d0
	move.w	d0,$C(a5)
	movea.l	$10(a5),a0
	lea	$E(a0),a0
	jsr	RandomNumber
	moveq	#7,d1
	and.b	d0,d1
	add.b	d1,$34(a5)
	moveq	#7,d1
	rol.w	#4,d0
	and.b	d1,d0
	add.b	d0,$35(a5)
	rol.w	#4,d0
	and.b	d1,d0
	add.b	d0,$36(a5)
	rol.w	#4,d0
	and.b	d1,d0
	add.b	d0,$37(a5)
	move.b	$34(a5),d0
	lsr.w	#5,d0
	move.b	CB_byte_894660(pc,d0.w),(a0)
	move.b	$35(a5),d0
	lsr.w	#5,d0
	move.b	CB_byte_894660(pc,d0.w),4(a0)
	move.b	$36(a5),d0
	lsr.w	#5,d0
	move.b	CB_byte_894660(pc,d0.w),8(a0)
	move.b	$37(a5),d0
	lsr.w	#5,d0
	move.b	CB_byte_894660(pc,d0.w),$C(a0)
	rts
CB_byte_894660:
	dc.b	$14
	dc.b	$17
	dc.b	$18
	dc.b	$19
	dc.b	$18
	dc.b	$17
	dc.b	$16
	dc.b	$15
CB_sub_894668:
	move.w	8(a6),d0
	add.w	v_screenposx,d0
	add.w	$A(a5),d0
	move.w	d0,8(a5)
	move.w	$C(a6),d0
	add.w	v_screenposy,d0
	add.w	$E(a5),d0
	move.w	d0,$C(a5)
	rts
CB_sub_89468A:
	move.w	$38(a5),d0
	add.w	$A(a5),d0
	move.w	d0,8(a5)
	move.w	$3A(a5),d0
	add.w	$E(a5),d0
	move.w	d0,$C(a5)
	move.w	8(a6),$38(a5)
	move.w	$C(a6),$3A(a5)
	rts
CB_sub_8946B0:
	moveq	#7,d0
	and.w	v_framecount,d0
	bne.s	CB_locret_8946FA
	jsr	RandomNumber
	move.w	d0,d1
	move.b	d0,d4
	ext.l	d1
	lsl.w	#6,d4
	ori.w	#$C000,d4
	ext.l	d4
	moveq	#2,d2
	swap	d2
	moveq	#0,d3
	jsr	CB_loc_8ABE28
	bmi.s	CB_locret_8946FA
	move.w	#$7C80,4(a0)
	addi.w	#$30,8(a0)
	addi.w	#$10,$C(a0)
	move.b	#1,$12(a0)
	move.l	#$1800180,$3C(a0)
CB_locret_8946FA:
	rts
CB_sub_8946FC:
	move.w	8(a6),d4
	neg.w	d4
	cmp.w	d0,d4
	bcc.s	CB_loc_894708
	move.w	d0,d4
CB_loc_894708:
	cmp.w	d1,d4
	bls.s	CB_loc_89470E
	move.w	d1,d4
CB_loc_89470E:
	move.w	$C(a6),d5
	neg.w	d5
	cmp.w	d2,d5
	bcc.s	CB_loc_89471A
	move.w	d2,d5
CB_loc_89471A:
	cmp.w	d3,d5
	bls.s	CB_loc_894720
	move.w	d3,d5
CB_loc_894720:
	bsr.s	CB_sub_894738
	move.w	CB_CameraProxy,d4
	neg.w	d4
	move.w	d4,8(a6)
	move.w	(CB_CameraProxy+$10),d5
	neg.w	d5
	move.w	d5,$C(a6)
	rts
CB_sub_894738:
	move.w	CB_CameraProxy,(CB_CameraProxy+2)
	move.w	(CB_CameraProxy+$10),(CB_CameraProxy+$12)
	sub.w	CB_CameraProxy,d4
	cmpi.w	#$FFF0,d4
	blt.s	CB_loc_894754
	cmpi.w	#$10,d4
	ble.s	CB_loc_894760
CB_loc_894754:
	ext.l	d4
	swap	d4
	ori.w	#$10,d4
	andi.w	#$FFF0,d4
CB_loc_894760:
	add.w	d4,CB_CameraProxy
	sub.w	(CB_CameraProxy+$10),d5
	cmpi.w	#$FFF0,d5
	blt.s	CB_loc_894774
	cmpi.w	#$10,d5
	ble.s	CB_loc_894780
CB_loc_894774:
	ext.l	d5
	swap	d5
	ori.w	#$10,d5
	andi.w	#$FFF0,d5
CB_loc_894780:
	add.w	d5,(CB_CameraProxy+$10)
	rts
CB_Obj2_0080:
	moveq	#$40,d2
	add.w	$36(a6),d2
	jsr	CB_Sine
	asr.w	#6,d0
	asr.w	#6,d1
	move.w	d0,d2
	move.w	d1,d3
	add.w	8(a6),d0
	add.w	$C(a6),d1
	sub.w	d3,d0
	add.w	d2,d1
	movem.w	d0-d1,CB_KaiCorners
	add.w	d2,d2
	add.w	d3,d3
	add.w	d3,d0
	sub.w	d2,d1
	movem.w	d0-d1,(CB_KaiCorners+4)
	sub.w	d2,d0
	sub.w	d3,d1
	movem.w	d0-d1,(CB_KaiCorners+8)
	move.w	$36(a6),d0
	move.b	d0,CB_KaiAngle
	subi.b	#$40,d0
	move.b	d0,(CB_KaiAngle+1)
	move.l	#$7FFF7FFF,CB_KaiPlanes
	movem.w	CB_KaiCorners,d0-d3
	sub.w	d0,d2
	sub.w	d1,d3
	move.w	d2,d0
	move.w	d3,d1
	tst.w	d0
	beq.s	CB_loc_892BB0
	swap	d1
	asr.l	#7,d1
	divs.w	d0,d1
	move.w	d1,CB_KaiPlanes
CB_loc_892BB0:
	tst.w	d3
	beq.s	CB_loc_892BBE
	swap	d2
	asr.l	#7,d2
	divs.w	d3,d2
	move.w	d2,(CB_KaiPlanes+2)
CB_loc_892BBE:
	move.l	#$7FFF7FFF,(CB_KaiPlanes+4)
	movem.w	(CB_KaiCorners+4),d0-d3
	sub.w	d0,d2
	sub.w	d1,d3
	move.w	d2,d0
	move.w	d3,d1
	tst.w	d0
	beq.s	CB_loc_892BE2
	swap	d1
	asr.l	#7,d1
	divs.w	d0,d1
	move.w	d1,(CB_KaiPlanes+4)
CB_loc_892BE2:
	tst.w	d3
	beq.s	CB_loc_892BF0
	swap	d2
	asr.l	#7,d2
	divs.w	d3,d2
	move.w	d2,(CB_KaiPlanes+6)
CB_loc_892BF0:
	move.w	#$5080,4(a6)
	move.l	#$B00,d0
	move.b	CB_KaiAngle,d0
	move.l	d0,$10(a6)
	move.w	#$C8,(CB_CameraProxy+$A)
	move.w	#$1F8,(CB_CameraProxy+8)
	move.w	#$B0,(CB_CameraProxy+$E)
	move.w	#$258,(CB_CameraProxy+$C)
	move.w	v_screenposx,d0
	cmpi.w	#$C8,d0
	bgt.s	CB_loc_892C2A
	move.w	#$C8,d0
CB_loc_892C2A:
	cmpi.w	#$1F8,d0
	blt.s	CB_loc_892C34
	move.w	#$1F8,d0
CB_loc_892C34:
	sub.w	8(a6),d0
	addi.w	#$A0,d0
	move.w	d0,$3A(a6)
	move.w	v_screenposy,d0
	cmpi.w	#$B0,d0
	bgt.s	CB_loc_892C4E
	move.w	#$B0,d0
CB_loc_892C4E:
	cmpi.w	#$258,d0
	blt.s	CB_loc_892C58
	move.w	#$258,d0
CB_loc_892C58:
	sub.w	$C(a6),d0
	addi.w	#$70,d0
	move.w	d0,$3C(a6)
	rts
CB_loc_8AB852:
	move.l	$28(a6),d0
	add.l	$18(a6),d0
	move.l	d0,$18(a6)
	add.l	8(a6),d0
	move.l	d0,8(a6)
	move.l	$2C(a6),d0
	add.l	$1C(a6),d0
	move.l	d0,$1C(a6)
	add.l	$C(a6),d0
	move.l	d0,$C(a6)
	move.w	$30(a6),d0
	add.w	d0,$24(a6)
	addq.w	#1,$24(a6)
	tst.b	$24(a6)
	beq.s	CB_locret_8AB8A0
	clr.b	$24(a6)
	addq.b	#1,$20(a6)
	subq.w	#1,$26(a6)
	bne.s	CB_locret_8AB8A0
	jsr	CB_Delete
CB_locret_8AB8A0:
	rts
CB_loc_8AB8A2:
	movea.w	$24(a6),a5
	move.w	8(a5),d0
	add.w	$26(a6),d0
	move.w	$C(a5),d1
	add.w	$28(a6),d1
	tst.b	$2B(a6)
	bne.s	CB_loc_8AB8C4
	add.w	v_screenposx,d0
	add.w	v_screenposy,d1
CB_loc_8AB8C4:
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	movea.w	$2C(a6),a0
	tst.w	$30(a0)
	bmi.s	CB_loc_8AB8E4
	tst.b	$2A(a6)
	beq.s	CB_loc_8AB8F2
	bpl.s	CB_loc_8AB8EC
	addq.b	#1,$2A(a6)
	bne.s	CB_loc_8AB8F2
CB_loc_8AB8E4:
	jsr	CB_Delete
	rts
CB_loc_8AB8EC:
	subq.b	#1,$2A(a6)
	rts
CB_loc_8AB8F2:
	movea.w	CB_PlayerPointer,a0
	jsr	CB_CheckCollision
	bcs.s	CB_loc_8AB90C
	movea.w	CB_PartnerPointer,a0
	jsr	CB_CheckCollision
	bcs.s	CB_loc_8AB90C
	rts
CB_loc_8AB90C:
	btst	#4,$25(a0)
	bne.s	CB_loc_8AB91A
	jmp	CB_Hurt
CB_loc_8AB91A:
	move.w	8(a0),d0
	sub.w	8(a6),d0
	ext.l	d0
	swap	d0
	ori.w	#4,d0
	andi.w	#$FFFC,d0
	swap	d0
	sub.w	d0,d0
	move.w	$C(a0),d1
	sub.w	$C(a6),d1
	ext.l	d1
	swap	d1
	ori.w	#4,d1
	andi.w	#$FFFC,d1
	swap	d1
	sub.w	d1,d1
	jsr	CB_AddPlayerVelocity
	moveq	#5,d1
	moveq	#2,d2
	jsr	CB_sub_8ABEB6
	movea.w	$2C(a6),a0
	subq.w	#1,$30(a0)
	bmi.s	CB_loc_8AB96A
	tst.b	$2A(a6)
	beq.s	CB_loc_8AB976
CB_loc_8AB96A:
	bsr.w	CB_sub_8AB97C
	jsr	CB_Delete
	rts
CB_loc_8AB976:
	move.b	#$7F,$2A(a6)
CB_sub_8AB97C:
	moveq	#$41,d0
	jsr	CB_Sound
CB_sub_8AB984:
	lea	CB_unk_8AB9B0(pc),a1
	moveq	#7,d7
CB_loc_8AB98A:
	movem.l	(a1)+,d1-d2
	move.l	d1,d3
	move.l	d2,d4
	neg.l	d3
	neg.l	d4
	asr.l	#4,d3
	asr.l	#4,d4
	bsr.w	CB_loc_8ABE28
	bmi.s	CB_locret_8AB9AE
	moveq	#4,d0
	and.w	$20(a6),d0
	move.w	d0,$20(a0)
	dbf	d7,CB_loc_8AB98A
CB_locret_8AB9AE:
	rts
CB_unk_8AB9B0:
	dc.b	0
	dc.b	6
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	6
	dc.b	0
	dc.b	0
	dc.b	$FF
	dc.b	$FC
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	0
	dc.b	$FF
	dc.b	$FA
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$FF
	dc.b	$FC
	dc.b	0
	dc.b	0
	dc.b	$FF
	dc.b	$FC
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$FF
	dc.b	$FA
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	0
	dc.b	$FF
	dc.b	$FC
	dc.b	0
	dc.b	0
CB_loc_8AB9F0:
	movea.w	$24(a6),a5
	move.w	8(a5),d0
	add.w	$26(a6),d0
	move.w	$C(a5),d1
	add.w	$28(a6),d1
	tst.b	$2B(a6)
	bne.s	CB_loc_8ABA12
	add.w	v_screenposx,d0
	add.w	v_screenposy,d1
CB_loc_8ABA12:
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	movea.w	$2C(a6),a0
	tst.w	$30(a0)
	bmi.s	CB_loc_8ABA2A
	addq.b	#1,$2A(a6)
	bne.s	CB_loc_8ABA32
CB_loc_8ABA2A:
	jsr	CB_Delete
	rts
CB_loc_8ABA32:
	tst.w	$2E(a6)
	beq.s	CB_loc_8ABA40
	bmi.s	CB_loc_8ABA40
	subq.w	#1,$2E(a6)
	rts
CB_loc_8ABA40:
	movea.w	CB_PlayerPointer,a0
	jsr	CB_CheckCollision
	bcs.s	CB_loc_8ABA5A
	movea.w	CB_PartnerPointer,a0
	jsr	CB_CheckCollision
	bcs.s	CB_loc_8ABA5A
	rts
CB_loc_8ABA5A:
	jsr	CB_Hurt
	tst.w	$2E(a6)
	bne.s	CB_loc_8ABA6E
	move.w	#$40,$2E(a6)
	rts
CB_loc_8ABA6E:
	jsr	CB_Delete
	rts
CB_loc_8ABB6C:
	subq.w	#1,$24(a6)
	beq.s	CB_loc_8ABB92
	movea.w	CB_PlayerPointer,a0
	jsr	CB_CheckCollision
	bcs.s	CB_loc_8ABB8C
	movea.w	CB_PartnerPointer,a0
	jsr	CB_CheckCollision
	bcs.s	CB_loc_8ABB8C
	rts
CB_loc_8ABB8C:
	jsr	CB_Hurt
CB_loc_8ABB92:
	jsr	CB_Delete
	rts
CB_loc_8ABE28:
	moveq	#8,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8ABE6A
	move.w	#$1C28,6(a0)
	move.w	4(a6),4(a0)
	move.l	#$1C,$10(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	movem.l	d1-d2,$18(a0)
	movem.l	d3-d4,$28(a0)
	move.w	#8,$26(a0)
	move.w	#$40,$30(a0)
CB_locret_8ABE6A:
	rts
CB_sub_8ABE6C:
	moveq	#8,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8ABEB4
	move.w	#$1C28,6(a0)
	move.w	4(a6),4(a0)
	move.l	#$1C,$10(a0)
	move.w	#$800,$20(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	movem.l	d1-d2,$18(a0)
	movem.l	d3-d4,$28(a0)
	move.w	#6,$26(a0)
	move.w	#$40,$30(a0)
CB_locret_8ABEB4:
	rts
CB_sub_8ABEB6:
	moveq	#8,d0
	jsr	CB_Allocate
	bmi.s	CB_locret_8ABF04
	move.w	#$2000,6(a0)
	move.w	#$80,4(a0)
	move.l	#$300,$10(a0)
	move.b	d1,$13(a0)
	move.w	#$203,$20(a0)
	moveq	#0,d0
	move.l	d0,$30(a0)
	move.l	#$1400000,$34(a0)
	move.l	#$14000F0,$38(a0)
	move.l	#$F0,$3C(a0)
	clr.w	$24(a0)
	move.w	d2,$26(a0)
CB_locret_8ABF04:
	rts
CB_Obj3_0020:
	move.l	$18(a6),d0
	add.l	d0,8(a6)
	move.l	$1C(a6),d0
	add.l	d0,$C(a6)
	move.w	$24(a6),d0
	add.w	d0,d0
	jmp	CB_loc_8ABD04(pc,d0.w)
CB_loc_8ABD04:
	bra.s	CB_loc_8ABD1E
	bra.s	CB_loc_8ABD2C
	bra.s	CB_loc_8ABD5A
	bra.s	CB_loc_8ABD0E
	nop
CB_loc_8ABD0E:
	movea.w	$2C(a6),a0
	move.w	8(a0),8(a6)
	move.w	$C(a0),$C(a6)
CB_loc_8ABD1E:
	subq.w	#1,$26(a6)
	bpl.s	CB_locret_8ABD2A
	jsr	CB_Delete
CB_locret_8ABD2A:
	rts
CB_loc_8ABD2C:
	subq.w	#2,$26(a6)
	bpl.s	CB_loc_8ABD3A
	jsr	CB_Delete
	rts
CB_loc_8ABD3A:
	move.w	$26(a6),d0
	movea.l	$28(a6),a0
	move.w	(a0,d0.w),d0
	adda.w	d0,a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	ori.w	#$80,4(a6)
	rts
CB_loc_8ABD5A:
	subq.w	#1,$26(a6)
	bpl.s	CB_loc_8ABD68
	jsr	CB_Delete
	rts
CB_loc_8ABD68:
	move.w	$26(a6),d0
	movea.l	$28(a6),a0
	move.b	(a0,d0.w),$20(a6)
	ori.w	#$80,4(a6)
	rts
CB_unk_892F52:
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
	dc.b	$76
	dc.b	$61
CB_unk_892F92:
	dc.b	$7F
	dc.b	$FF
	dc.b	$5E
	dc.b	$F7
	dc.b	$4E
	dc.b	$73
	dc.b	$3D
	dc.b	$EF
	dc.b	$35
	dc.b	$AD
	dc.b	$2D
	dc.b	$6B
	dc.b	$25
	dc.b	$29
	dc.b	$1C
	dc.b	$E7
	dc.b	$14
	dc.b	$A5
	dc.b	$C
	dc.b	$63
	dc.b	0
	dc.b	0
	dc.b	$37
	dc.b	$FF
	dc.b	$F
	dc.b	$BF
	dc.b	7
	dc.b	$7F
	dc.b	7
	dc.b	$3F
	dc.b	6
	dc.b	$FF
	dc.b	6
	dc.b	$BD
	dc.b	2
	dc.b	$5C
	dc.b	$1E
	dc.b	$39
	dc.b	1
	dc.b	$D6
	dc.b	5
	dc.b	$73
	dc.b	5
	dc.b	$71
	dc.b	5
	dc.b	$2F
	dc.b	4
	dc.b	$EF
	dc.b	0
	dc.b	$CC
	dc.b	4
	dc.b	$AB
	dc.b	0
	dc.b	$88
	dc.b	4
	dc.b	$29
	dc.b	1
	dc.b	$1E
	dc.b	4
	dc.b	$BF
	dc.b	0
	dc.b	$1C
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	$14
	dc.b	0
	dc.b	$10
	dc.b	0
	dc.b	$A
	dc.b	0
	dc.b	4
	dc.b	$7F
	dc.b	$F1
	dc.b	$7F
	dc.b	$A1
	dc.b	$66
	dc.b	$E1
	dc.b	$56
	dc.b	$61
	dc.b	$45
	dc.b	$E1
	dc.b	$24
	dc.b	$E1
	dc.b	$15
	dc.b	$B5
	dc.b	$26
	dc.b	$3D
	dc.b	$46
	dc.b	$FF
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
	dc.b	$7F
	dc.b	$FF
	dc.b	$7F
	dc.b	$FF
	dc.b	$7F
	dc.b	$FF
	dc.b	$7F
	dc.b	$FF
	dc.b	$7F
	dc.b	$FF
	dc.b	$7F
	dc.b	$FF
	dc.b	$7F
	dc.b	$FF
	dc.b	$7F
	dc.b	$FF
	dc.b	$7F
	dc.b	$FF
	dc.b	$7F
	dc.b	$FF
	dc.b	$7F
	dc.b	$FF
	dc.b	$7F
	dc.b	$FF
