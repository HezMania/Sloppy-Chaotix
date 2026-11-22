; Read-only source excerpt for porting; NOT included in the engine build.
off_8B3E2C:
	dc.w	loc_8B3E3E-*
	dc.w	loc_8B4082-*
	dc.w	loc_8B4144-*
	dc.w	loc_8B423E-*
	dc.w	loc_8B4402-*
	dc.w	loc_8B469A-*
	dc.w	sub_8B83FE-*
	dc.w	loc_8B46F0-*
	dc.w	sub_8B48EE-*
; -------------------------------------------------------------------------

loc_8B3E3E:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B3E4C(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8B3E4C:
	dc.w	loc_8B3E58-*
	dc.w	sub_8B3E9E-*
	dc.w	sub_8B3F1A-*
	dc.w	sub_8B3F2E-*
	dc.w	sub_8B3F4C-*
	dc.w	loc_8B3F5E-*
; -------------------------------------------------------------------------

loc_8B3E58:
	move.w	a6,word_FFFBC0
	clr.w	4(a6)
	clr.w	$26(a6)
	move.w	#8,word_FFFBC6
	move.w	#$1000,byte_FFFBD4
	clr.w	word_FFFBD2
	move.w	#$B4,word_FFFBD6
	bsr.w	sub_8B4B6C
	bsr.w	sub_8B3FA6
	bsr.w	sub_8B3FF8
	move.w	camera_x,left_bound
	move.w	camera_x,right_bound
	move.w	bottom_bound,top_bound
	addq.b	#2,$25(a6)
	rts

; =============== S U B R O U T I N E =======================================


sub_8B3E9E:
	moveq	#6,d0
	jsr	GetFreeObjectsLeft
	cmpi.w	#$15,d0
	blt.s	locret_8B3F18
	bsr.w	sub_8B4038
	bsr.w	sub_8B3F78
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	AllocateObject
	move.w	6(a6),6(a0)
	move.w	#$400,$24(a0)
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	AllocateObject
	move.w	6(a6),6(a0)
	move.w	#$600,$24(a0)
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	AllocateObject
	move.w	6(a6),6(a0)
	move.w	#$E00,$24(a0)
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	AllocateObject
	move.w	6(a6),6(a0)
	move.w	#$1000,$24(a0)
	addq.b	#2,$25(a6)

locret_8B3F18:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B3F1A:
	btst	#3,byte_FFC21D
	bne.s	locret_8B3F2C
	subq.w	#1,word_FFFBD6
	bne.s	locret_8B3F2C
	addq.b	#2,$25(a6)

locret_8B3F2C:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B3F2E:
	tst.w	word_FFFBC6
	bne.s	loc_8B3F3C
	addq.b	#2,$25(a6)
	clr.w	$28(a6)

loc_8B3F3C:
	addi.w	#$40,byte_FFFBD4
	move.l	#$20000,d0
	bra.w	sub_8B4A3E


; =============== S U B R O U T I N E =======================================


sub_8B3F4C:
	bclr	#7,$29(a6)
	beq.s	locret_8B3F76
	move.w	#$5A,$26(a6)
	addq.b	#2,$25(a6)

loc_8B3F5E:
	subq.w	#1,$26(a6)
	bne.s	locret_8B3F76
	addi.l	#$2710,score
	jsr	sub_891058
	bra.w	sub_8B48E6
; -------------------------------------------------------------------------

locret_8B3F76:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B3F78:
	moveq	#3,d7
	move.w	6(a6),d6
	moveq	#0,d5

loc_8B3F80:
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8B3FA4
	move.w	d6,6(a0)
	move.w	#$800,$24(a0)
	move.b	d5,$28(a0)
	addi.b	#$40,d5
	dbf	d7,loc_8B3F80

locret_8B3FA4:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B3FA6:
	lea	unk_8B3FB0(pc),a0
	jmp	sub_882EF8

; -------------------------------------------------------------------------
unk_8B3FB0:
	dc.b	$56
	dc.b	$3C
	dc.b	$57
	dc.b	1
	dc.b	$FF
	dc.b	0
; -------------------------------------------------------------------------

loc_8B3FB6:
	lea	word_FFFBC8,a0
	move.w	#0,(a0)
	lea	Art_9D2388,a1
	move.l	a1,2(a0)
	move.w	stage_art_bg,d0
	andi.w	#$7FF,d0
	move.w	#$7FFF,d1
	and.w	(a1),d1
	sub.w	d1,d0
	move.w	d0,word_FFFBD0
	lsl.w	#5,d0
	move.w	d0,6(a0)
	jmp	NewPLC

; =============== S U B R O U T I N E =======================================


sub_8B3FE8:
	
	lea	unk_9D2E00,a0
	move.w	#$4C,d0
	moveq	#$2C,d1
	bra.w	sub_8B4B36


; =============== S U B R O U T I N E =======================================


sub_8B3FF8:
	lea	unk_9D2DE0,a0
	move.w	#$3C,d0
	moveq	#$3E,d1
	bra.w	sub_8B4B36


; =============== S U B R O U T I N E =======================================


sub_8B4008:
	lea	unk_9D2E5C,a0
	move.w	#$6F,d0
	moveq	#$A,d1
	bra.w	sub_8B4B36


; =============== S U B R O U T I N E =======================================


sub_8B4018:
	lea	unk_9D2E70,a0
	move.w	#$58,d0
	moveq	#$11,d1
	bsr.w	sub_8B4B36
	lea	unk_9D2E92,a0
	move.w	#$6F,d0
	moveq	#$A,d1
	bra.w	sub_8B4B36


; =============== S U B R O U T I N E =======================================


sub_8B4038:
	move.w	6(a6),d6
	move.w	#$200,d5
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8B4080
	move.w	d6,6(a0)
	move.w	d5,$24(a0)
	addq.w	#4,d5
	moveq	#$B,d7

loc_8B405A:
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8B4080
	move.w	d6,6(a0)
	move.w	d5,$24(a0)
	move.w	d7,d0
	add.w	d0,d0
	add.w	d7,d0
	add.w	d0,d0
	move.w	d0,$26(a0)
	dbf	d7,loc_8B405A

locret_8B4080:
	rts

; -------------------------------------------------------------------------

loc_8B4082:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B4090(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8B4090:
	dc.w	loc_8B4098-*
	dc.w	locret_8B40C2-*
	dc.w	sub_8B40C4-*
	dc.w	loc_8B4106-*
; -------------------------------------------------------------------------

loc_8B4098:
	move.l	#$56,$10(a6)
	move.w	#$2200,$20(a6)
	move.b	#$80,4(a6)
	move.b	#$80,5(a6)
	move.w	#$100,8(a6)
	move.w	#$110,$C(a6)
	addq.b	#2,$25(a6)

locret_8B40C2:
	rts

; =============== S U B R O U T I N E =======================================


sub_8B40C4:
	move.w	$26(a6),d0
	lea	unk_9D303E,a0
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

loc_8B4106:
	move.w	8(a6),d0
	move.w	$C(a6),d1
	add.w	$18(a6),d0
	add.w	$1C(a6),d1
	sub.w	cam_x_target,d0
	sub.w	cam_y_target,d1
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

; -------------------------------------------------------------------------

loc_8B4144:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B4152(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8B4152:
	dc.w	loc_8B415A-*
	dc.w	loc_8B41A2-*
	dc.w	loc_8B41AE-*
	dc.w	locret_8B41CA-*
; -------------------------------------------------------------------------

loc_8B415A:
	move.w	word_FFFBD0,$20(a6)
	move.l	#unk_9D22DA,$10(a6)
	move.b	#$80,4(a6)
	move.b	#$80,5(a6)
	move.w	#$F8,8(a6)
	move.w	#$110,$C(a6)
	lea	$28(a6),a0
	lea	unk_8B421E(pc),a1
	lea	unk_8B4224(pc),a2
	moveq	#0,d1
	moveq	#2,d0

loc_8B4190:
	move.w	(a1)+,(a0)+
	move.w	(a2)+,(a0)+
	move.w	d1,(a0)+
	clr.w	(a0)+
	addq.w	#2,d1
	dbf	d0,loc_8B4190
	addq.b	#2,$25(a6)

loc_8B41A2:
	btst	#3,byte_FFC21D
	bne.s	locret_8B41CA
	addq.b	#2,$25(a6)

loc_8B41AE:
	tst.w	word_FFFBC6
	bne.s	loc_8B41B8
	addq.b	#2,$25(a6)

loc_8B41B8:
	lea	$28(a6),a0
	bsr.s	sub_8B41CC
	lea	$30(a6),a0
	bsr.s	sub_8B41CC
	lea	$38(a6),a0
	bra.s	sub_8B41CC
; -------------------------------------------------------------------------

locret_8B41CA:
	
	rts

; =============== S U B R O U T I N E =======================================


sub_8B41CC:
	subq.b	#1,2(a0)
	bne.s	locret_8B421C
	move.b	3(a0),2(a0)
	moveq	#0,d0
	move.b	0(a0),d0
	lea	md_palette,a1
	adda.w	d0,a1
	lea	off_8B422A(pc),a2
	adda.w	4(a0),a2
	adda.w	(a2),a2
	move.b	6(a0),d0
	moveq	#0,d1
	move.b	1(a0),d1
	move.w	d1,d2
	lsr.w	#1,d2
	subq.w	#1,d2

loc_8B41FE:
	move.w	(a2,d0.w),(a1)+
	addq.w	#2,d0
	cmp.w	d1,d0
	bcs.s	loc_8B420A
	moveq	#0,d0

loc_8B420A:
	dbf	d2,loc_8B41FE
	addq.b	#2,6(a0)
	cmp.b	6(a0),d1
	bgt.s	locret_8B421C
	clr.b	6(a0)

locret_8B421C:
	rts

; -------------------------------------------------------------------------
unk_8B421E:
	dc.b	$E
	dc.b	4
	dc.b	$12
	dc.b	4
	dc.b	$16
	dc.b	6
unk_8B4224:
	dc.b	1
	dc.b	$C
	dc.b	$A
	dc.b	$C
	dc.b	$14
	dc.b	$C
off_8B422A:
	dc.w	unk_8B4230-*
	dc.w	unk_8B4234-*
	dc.w	unk_8B4238-*
unk_8B4230:
	dc.b	0
	dc.b	$E
	dc.b	0
	dc.b	$CC
unk_8B4234:
	dc.b	0
	dc.b	$E0
	dc.b	0
	dc.b	$E
unk_8B4238:
	dc.b	0
	dc.b	$CC
	dc.b	0
	dc.b	$8E
	dc.b	0
	dc.b	$E8
; -------------------------------------------------------------------------

loc_8B423E:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B424C(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8B424C:
	dc.w	loc_8B42B4-*
	dc.w	loc_8B42E8-*
	dc.w	loc_8B42F4-*
	dc.w	loc_8B4258-*
	dc.w	sub_8B42AA-*
	dc.w	sub_8B42AA-*
; -------------------------------------------------------------------------

loc_8B4258:
	subq.w	#1,$26(a6)
	bpl.s	loc_8B42A2
	addi.w	#$400,4(a6)
	moveq	#6,d0
	jsr	AllocateObject
	move.w	6(a6),6(a0)
	move.w	#$C00,$24(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#$F,$30(a0)
	move.w	#$1F,$32(a0)
	move.w	#$78,$26(a0)
	move.b	4(a6),4(a0)
	move.w	#$1E,$26(a6)

loc_8B42A2:
	bne.s	locret_8B42A8
	addq.b	#2,$25(a6)

locret_8B42A8:
	rts

; =============== S U B R O U T I N E =======================================


sub_8B42AA:
	subq.w	#1,$26(a6)
	bra.w	sub_8B48E6

; -------------------------------------------------------------------------
	rts
; -------------------------------------------------------------------------

loc_8B42B4:
	move.w	a6,byte_FFFBC2
	move.w	#$5600,$20(a6)
	move.w	#0,$26(a6)
	move.w	#$FF00,$28(a6)
	move.w	#$134,$C(a6)
	move.b	#$80,5(a6)
	clr.w	word_FFFBD2
	move.w	#$12,$22(a6)
	bsr.w	sub_8B4332
	addq.b	#2,$25(a6)

loc_8B42E8:
	tst.w	word_FFFBD6
	bne.s	locret_8B42F2
	addq.b	#2,$25(a6)

locret_8B42F2:
	rts
; -------------------------------------------------------------------------

loc_8B42F4:
	tst.w	word_FFFBC6
	bne.s	loc_8B4304
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8B4304:
	move.w	$28(a6),d0
	add.w	d0,$26(a6)
	bsr.w	sub_8B4332
	bsr.w	sub_8B437A
	moveq	#$F,d0
	and.w	byte_FFE004,d0
	beq.s	loc_8B431E
	rts
; -------------------------------------------------------------------------

loc_8B431E:
	moveq	#$10,d0
	and.w	byte_FFE004,d0
	lsr.w	#3,d0
	lea	off_8B432E(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8B432E:
	dc.w	sub_8B3FE8-*
	dc.w	sub_8B4008-*

; =============== S U B R O U T I N E =======================================


sub_8B4332:
	moveq	#0,d2
	move.b	$26(a6),d2
	jsr	CalcSine
	asr.w	#8,d0
	addi.w	#$100,d0
	move.w	d0,8(a6)
	move.w	d2,d0
	addq.w	#8,d0
	lsr.w	#3,d0
	andi.w	#$1E,d0
	lea	off_9D2EC6,a0
	adda.w	d0,a0
	adda.w	(a0),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	lea	unk_9D2EA6,a0
	move.b	(a0,d0.w),4(a6)
	move.b	1(a0,d0.w),$22(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B437A:
	tst.b	$22(a6)
	beq.s	loc_8B4394
	movea.w	p1_object,a0
	bsr.w	sub_8B4AB8
	bcs.s	loc_8B439C
	movea.w	p2_object,a0
	bsr.w	sub_8B4AB8
	bcs.s	loc_8B439C

loc_8B4394:
	tst.w	word_FFFBD2
	bgt.s	loc_8B43E0
	rts
; -------------------------------------------------------------------------

loc_8B439C:
	btst	#4,$25(a0)
	bne.s	loc_8B43B6
	movea.w	word_FFFBC4,a1
	move.b	#4,$25(a1)
	moveq	#1,d0
	jmp	sub_88FBB2
; -------------------------------------------------------------------------

loc_8B43B6:
	tst.w	word_FFFBD2
	bgt.s	loc_8B43E0
	movea.w	word_FFFBC4,a0
	move.b	#8,$25(a0)
	moveq	#SFX_BOSS_HIT,d0
	jsr	PlaySound
	move.w	#$3C,word_FFFBD2
	subq.w	#1,word_FFFBC6
	bgt.s	loc_8B43E0
	clr.b	$26(a6)
	rts
; -------------------------------------------------------------------------

loc_8B43E0:
	move.w	word_FFFBD2,d0
	subq.w	#1,word_FFFBD2
	move.w	word_FFFBD2,d1
	eor.w	d1,d0
	btst	#1,d0
	bne.s	loc_8B43F6
	rts
; -------------------------------------------------------------------------

loc_8B43F6:
	btst	#1,d1
	beq.w	sub_8B3FE8
	bra.w	sub_8B4018

; -------------------------------------------------------------------------

loc_8B4402:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B4410(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8B4410:
	dc.w	sub_8B445E-*
	dc.w	loc_8B44A8-*
	dc.w	loc_8B44BC-*
	dc.w	loc_8B4418-*
; -------------------------------------------------------------------------

loc_8B4418:
	subq.w	#1,$26(a6)
	bpl.s	loc_8B4456
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8B4458
	move.w	#$3800,6(a0)
	move.w	#$A,$24(a0)
	moveq	#$FFFFFFF8,d0
	add.b	4(a6),d0
	move.b	d0,4(a0)
	move.b	#$80,5(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#$F,$26(a6)

loc_8B4456:
	bne.s	locret_8B445C

loc_8B4458:
	bra.w	sub_8B48E6
; -------------------------------------------------------------------------

locret_8B445C:
	rts

; =============== S U B R O U T I N E =======================================


sub_8B445E:
	move.w	#$5600,$20(a6)
	clr.w	$26(a6)
	clr.w	$2A(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	moveq	#6,d0
	jsr	AllocateObject
	move.w	6(a6),6(a0)
	move.w	#$A00,$24(a0)
	move.w	a6,$2A(a0)
	bsr.w	sub_8B44DC
	bsr.w	sub_8B457A
	bsr.w	sub_8B466A
	addq.b	#2,$25(a6)

loc_8B44A8:
	bsr.w	sub_8B44DC
	bsr.w	sub_8B457A
	tst.w	word_FFFBD6
	bne.s	locret_8B44BA
	addq.b	#2,$25(a6)

locret_8B44BA:
	rts

; -------------------------------------------------------------------------

loc_8B44BC:
	tst.w	word_FFFBC6
	bne.s	loc_8B44CC
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8B44CC:
	bsr.w	sub_8B44DC
	bsr.w	sub_8B457A
	bsr.w	sub_8B466A
	bra.w	sub_8B45DC

; =============== S U B R O U T I N E =======================================


sub_8B44DC:
	tst.b	byte_FFFBD5
	beq.s	loc_8B44EC
	move.l	$18(a6),d0
	add.l	d0,8(a6)
	rts
; -------------------------------------------------------------------------

loc_8B44EC:
	move.b	#$80,4(a6)
	moveq	#$10,d0
	move.b	byte_FFFBD4,d2
	add.b	$28(a6),d2
	bmi.s	loc_8B4500
	neg.b	d0

loc_8B4500:
	add.b	d0,4(a6)
	jsr	CalcSine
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
	jsr	CalcSine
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


; =============== S U B R O U T I N E =======================================


sub_8B457A:
	tst.b	byte_FFFBD5
	beq.s	loc_8B458A
	move.l	$1C(a6),d0
	add.l	d0,$C(a6)
	rts
; -------------------------------------------------------------------------

loc_8B458A:
	move.b	byte_FFFBD4,d2
	add.b	d2,d2
	add.b	d2,d2
	add.b	$28(a6),d2
	jsr	CalcSine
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
	jsr	CalcSine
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


; =============== S U B R O U T I N E =======================================


sub_8B45DC:
	move.b	byte_FFFBD4,d2
	add.b	$28(a6),d2
	bpl.s	loc_8B45EC
	clr.w	$2A(a6)
	rts
; -------------------------------------------------------------------------

loc_8B45EC:
	moveq	#0,d7
	movea.w	p1_object,a0
	bsr.s	sub_8B45FA
	moveq	#1,d7
	movea.w	p2_object,a0


; =============== S U B R O U T I N E =======================================


sub_8B45FA:
	bsr.w	sub_8B4620
	beq.s	loc_8B4618
	bset	d7,$2A(a6)
	bne.s	loc_8B4608
	rts
; -------------------------------------------------------------------------

loc_8B4608:
	move.l	$18(a6),d0
	move.l	#$20000,d1
	jmp	sub_88FB00
; -------------------------------------------------------------------------

loc_8B4618:
	bclr	d7,$2A(a6)
	bra.w	sub_8B4646


; =============== S U B R O U T I N E =======================================


sub_8B4620:
	move.w	$3A(a6),d0
	sub.w	d0,$C(a6)
	subq.w	#2,$C(a6)
	moveq	#1,d0
	jsr	sub_88F980
	move	sr,d1
	addq.w	#2,$C(a6)
	move.w	$3A(a6),d0
	add.w	d0,$C(a6)
	move	d1,ccr
	rts


; =============== S U B R O U T I N E =======================================


sub_8B4646:
	tst.w	word_FFFBD2
	bne.s	locret_8B4668
	move.w	$3A(a6),d1
	add.w	$C(a6),d1
	move.w	8(a6),d0
	jsr	sub_9D2038
	bcc.s	locret_8B4668
	moveq	#1,d0
	jmp	sub_88FBB2
; -------------------------------------------------------------------------

locret_8B4668:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B466A:
	lea	unk_9D2F2E,a1
	lea	off_9D2F38,a0
	move.b	byte_FFFBD4,d0
	add.b	$28(a6),d0
	bpl.s	loc_8B4686
	lea	off_9D2F58,a0

loc_8B4686:
	jsr	sub_9D1F6C
	beq.s	locret_8B4698
	move.l	a0,$10(a6)
	move.b	#2,$10(a6)

locret_8B4698:
	rts

; -------------------------------------------------------------------------

loc_8B469A:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B46A8(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8B46A8:
	dc.w	loc_8B46AC-*
	dc.w	loc_8B46D0-*
; -------------------------------------------------------------------------

loc_8B46AC:
	move.l	#$156,$10(a6)
	move.w	#$2300,$20(a6)
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	move.w	#$110,$C(a6)
	addq.b	#2,$25(a6)

loc_8B46D0:
	tst.w	word_FFFBC6
	beq.w	sub_8B48E6
	movea.w	$2A(a6),a0
	move.w	8(a0),8(a6)
	move.w	4(a0),4(a6)
	addi.w	#$400,4(a6)
	rts
; -------------------------------------------------------------------------

loc_8B46F0:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B46FE(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8B46FE:
	dc.w	loc_8B4716-*
	dc.w	loc_8B4740-*
	dc.w	loc_8B474C-*
	dc.w	loc_8B475A-*
	dc.w	loc_8B477A-*
	dc.w	loc_8B4788-*
	dc.w	loc_8B47A8-*
	dc.w	loc_8B47F6-*
	dc.w	sub_8B4802-*
	dc.w	sub_8B4830-*
	dc.w	sub_8B4886-*
	dc.w	sub_8B489E-*
; -------------------------------------------------------------------------

loc_8B4716:
	move.w	a6,word_FFFBC4
	move.w	word_FFFBD0,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#$100,8(a6)
	move.w	#$118,$C(a6)

loc_8B4732:
	move.l	#unk_9D22CE,$10(a6)
	move.b	#2,$25(a6)

loc_8B4740:
	move.w	#$1FF,d0
	and.w	byte_FFE004,d0
	beq.s	loc_8B474C
	rts
; -------------------------------------------------------------------------

loc_8B474C:
	
	move.w	#$78,$28(a6)
	clr.w	$26(a6)
	addq.b	#2,$25(a6)

loc_8B475A:
	lea	off_9D22B0,a0
	lea	unk_9D22A6,a1
	jsr	sub_9D1F6C
	beq.s	loc_8B4772
	move.l	a0,$10(a6)

loc_8B4772:
	subq.w	#1,$28(a6)
	beq.s	loc_8B4732
	rts
; -------------------------------------------------------------------------

loc_8B477A:
	tst.w	word_FFFBC6
	beq.s	loc_8B47A8
	clr.w	$26(a6)
	addq.b	#2,$25(a6)

loc_8B4788:
	lea	off_9D228E,a0
	lea	unk_9D2284,a1
	jsr	sub_9D1F6C
	beq.s	loc_8B47A0
	move.l	a0,$10(a6)

loc_8B47A0:
	tst.w	word_FFFBD2
	beq.s	loc_8B4732
	rts
; -------------------------------------------------------------------------

loc_8B47A8:
	
	move.b	#$C,$25(a6)
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8B4800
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

loc_8B47F6:
	subq.w	#1,$26(a6)
	bne.s	locret_8B4800
	addq.b	#2,$25(a6)

locret_8B4800:
	rts

; =============== S U B R O U T I N E =======================================


sub_8B4802:
	subq.w	#1,$26(a6)
	bpl.s	loc_8B4822
	move.w	#$78,$26(a6)
	move.b	#$84,4(a6)
	move.w	#$5701,$20(a6)
	move.l	#unk_9D2F78+$1000000,$10(a6)

loc_8B4822:
	bne.s	locret_8B482E
	move.b	#$80,5(a6)
	addq.b	#2,$25(a6)

locret_8B482E:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B4830:
	moveq	#0,d0
	move.w	8(a6),d0
	subi.w	#$88,d0
	bne.s	loc_8B4846
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8B4846:
	swap	d0
	asr.l	#3,d0
	bmi.s	loc_8B485A
	cmpi.l	#$10000,d0
	bgt.s	loc_8B4868
	moveq	#1,d0
	swap	d0
	bra.s	loc_8B4868
; -------------------------------------------------------------------------

loc_8B485A:
	cmpi.l	#$FFFF0000,d0
	bge.s	loc_8B4868
	move.l	#$FFFF0000,d0

loc_8B4868:
	sub.l	d0,8(a6)
	subi.l	#$4800,$C(a6)

loc_8B4874:
	move.b	byte_FFE005,d2
	jsr	CalcSine
	ext.l	d1
	add.l	d1,$C(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B4886:
	subq.w	#1,$26(a6)
	bpl.s	loc_8B4892
	move.w	#$5A,$26(a6)

loc_8B4892:
	bne.s	loc_8B4874
	clr.b	$21(a6)
	addq.b	#2,$25(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B489E:
	lea	unk_9D2F78,a0
	lea	unk_9D2F7C,a1
	btst	#0,byte_FFE005
	bne.s	loc_8B48B4
	exg.l	a0,a1

loc_8B48B4:
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	cmpi.w	#$17C,$14(a6)
	bgt.s	loc_8B48D4
	addq.w	#4,8(a6)
	subi.l	#$4000,$C(a6)
	rts
; -------------------------------------------------------------------------

loc_8B48D4:
	movea.w	word_FFFBC0,a4
	tst.b	$29(a4)
	bne.s	sub_8B48E6
	move.b	#$80,$29(a4)
	cmp.w	d0,d0


; =============== S U B R O U T I N E =======================================


sub_8B48E6:
	jsr	DeleteObject
	rts


; =============== S U B R O U T I N E =======================================


sub_8B48EE:
	movea.w	byte_FFFBC2,a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B4900(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B4900:
	dc.w	loc_8B49A2-*
	dc.w	loc_8B49B8-*
	dc.w	loc_8B493C-*
	dc.w	loc_8B493C-*
	dc.w	sub_8B4974-*
	dc.w	sub_8B48E6-*
; -------------------------------------------------------------------------

loc_8B490C:
	lea	unk_9D302E,a0
	move.w	#$58,d0
	moveq	#8,d1
	bsr.w	sub_8B4B36
	move.l	#$6000,d0
	cmpi.w	#$A0,$14(a6)
	ble.s	loc_8B492C
	neg.l	d0

loc_8B492C:
	move.l	d0,$18(a6)
	move.l	#$FFFD0000,$1C(a6)
	addq.b	#2,$25(a6)

loc_8B493C:
	lea	unk_9D3014,a0
	bsr.w	sub_8B4A10
	jsr	MoveObject
	addi.l	#$1C00,$1C(a6)
	bmi.s	locret_8B4972
	cmpi.w	#$14C,$C(a6)
	bcs.s	locret_8B4972
	move.l	$1C(a6),d0
	move.l	d0,d1
	neg.l	d1
	asr.l	#3,d0
	add.l	d0,d1
	move.l	d1,$1C(a6)
	addq.b	#2,$25(a6)

locret_8B4972:
	rts

; =============== S U B R O U T I N E =======================================


sub_8B4974:
	lea	unk_9D3014,a0
	bsr.w	sub_8B4A10
	jsr	MoveObject
	addi.l	#$1C00,$1C(a6)
	bmi.s	locret_8B49A0
	moveq	#SFX_31,d0
	jsr	PlaySound
	move.b	#5,$12(a6)
	addq.b	#2,$25(a6)

locret_8B49A0:
	rts

; -------------------------------------------------------------------------

loc_8B49A2:
	move.l	#$56,$10(a6)
	move.b	#6,$26(a6)
	clr.b	$27(a6)
	addq.b	#2,$25(a6)

loc_8B49B8:
	tst.w	word_FFFBC6
	beq.w	loc_8B490C
	move.w	4(a4),4(a6)
	subi.w	#$400,4(a6)
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	addq.w	#2,$C(a6)
	move.b	$26(a4),d0
	addq.w	#8,d0
	andi.w	#$F0,d0
	lsr.w	#3,d0
	lea	off_9D2FC0,a0
	adda.w	d0,a0
	move.w	(a0),d1
	bne.s	loc_8B49FA
	clr.b	5(a6)
	rts
; -------------------------------------------------------------------------

loc_8B49FA:
	move.b	#$80,5(a6)
	adda.w	d1,a0
	lea	unk_9D2FA0,a1
	move.w	(a1,d0.w),d0
	add.w	d0,8(a6)

; =============== S U B R O U T I N E =======================================


sub_8B4A10:
	subq.b	#1,$26(a6)
	bne.s	loc_8B4A30
	move.b	#6,$26(a6)
	addq.b	#2,$27(a6)
	moveq	#0,d0
	move.b	$27(a6),d0
	tst.w	(a0,d0.w)
	bpl.s	loc_8B4A30
	clr.b	$27(a6)

loc_8B4A30:
	moveq	#0,d0
	move.b	$27(a6),d0
	adda.w	d0,a0
	move.w	(a0),$20(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B4A3E:
	movea.w	p1_object,a0
	btst	#0,$25(a0)
	beq.s	loc_8B4A52
	moveq	#0,d1
	jsr	sub_88FB00

loc_8B4A52:
	movea.w	p2_object,a0
	btst	#0,$25(a0)
	beq.s	locret_8B4A66
	moveq	#0,d1
	jmp	sub_88FB00
; -------------------------------------------------------------------------

locret_8B4A66:
	rts

; -------------------------------------------------------------------------
