; Read-only source excerpt for porting; NOT included in the engine build.
off_8BA896:
	dc.w	loc_8BA8C0-*
	dc.w	loc_8BAD28-*
	dc.w	loc_8BAF3C-*
	dc.w	loc_8BB97A-*
	dc.w	loc_8BB202-*
	dc.w	loc_8BB2A2-*
	dc.w	sub_8BB430-*
	dc.w	loc_8BB53A-*
	dc.w	sub_8BB608-*
	dc.w	loc_8BB888-*
	dc.w	sub_8BBE50-*
	dc.w	sub_8BC16A-*
	dc.w	sub_8BBFCE-*
	dc.w	sub_8BBE50-*
	dc.w	sub_8BC16A-*
	dc.w	sub_8BBFCE-*
	dc.w	sub_8BC434-*
	dc.w	sub_8BC726-*
	dc.w	sub_8BC81E-*
	dc.w	sub_8BC970-*
	dc.w	loc_8BCAF0-*
; -------------------------------------------------------------------------

loc_8BA8C0:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BA8CE(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8BA8CE:
	dc.w	loc_8BA92C-*
	dc.w	loc_8BA96A-*
	dc.w	loc_8BA8E8-*
	dc.w	loc_8BA97C-*
	dc.w	loc_8BA992-*
	dc.w	loc_8BA9E2-*
	dc.w	loc_8BAA42-*
	dc.w	loc_8BA91C-*
	dc.w	loc_8BA8F2-*
	dc.w	loc_8BAA9C-*
	dc.w	loc_8BAAD0-*
	dc.w	loc_8BAB02-*
	dc.w	locret_8BA91A-*
; -------------------------------------------------------------------------

loc_8BA8E8:
	bra.w	loc_8BACC2
; -------------------------------------------------------------------------

loc_8BA8EC:
	move.b	#$10,$25(a6)

loc_8BA8F2:
	subq.w	#1,$26(a6)
	bpl.s	loc_8BA8FE
	move.w	#$77,$26(a6)

loc_8BA8FE:
	bne.s	loc_8BA90A
	move.b	#8,$25(a6)
	bra.w	loc_8BA992
; -------------------------------------------------------------------------

loc_8BA90A:
	movea.w	byte_FFFBC2,a0
	cmpi.l	#unk_9BE8E8,$10(a0)
	bne.w	loc_8BAB68

locret_8BA91A:
	rts
; -------------------------------------------------------------------------

loc_8BA91C:
	tst.b	byte_FFFBDF
	bne.s	locret_8BA92A
	clr.w	$26(a6)
	addq.b	#2,$25(a6)

locret_8BA92A:
	rts
; -------------------------------------------------------------------------

loc_8BA92C:
	move.w	a6,word_FFFBC0
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8BA966
	move.w	6(a6),6(a0)
	move.w	#$200,$24(a0)
	clr.w	$26(a6)
	bsr.w	sub_8BB962
	bsr.w	sub_8BB836
	bsr.w	sub_8BAF08
	bsr.w	sub_8BACDA
	clr.l	word_FFFBD2
	clr.b	byte_FFFBE1
	addq.b	#2,$25(a6)

loc_8BA966:
	bra.w	loc_8BACC2
; -------------------------------------------------------------------------

loc_8BA96A:
	move.w	#$2064,$22(a6)
	addq.b	#2,$25(a6)
	bsr.w	sub_8BAEA6
	bra.w	loc_8BACC2
; -------------------------------------------------------------------------

loc_8BA97C:
	subq.w	#1,$26(a6)
	bpl.s	loc_8BA988
	move.w	#$77,$26(a6)

loc_8BA988:
	bne.s	loc_8BA98E
	addq.b	#2,$25(a6)

loc_8BA98E:
	bra.w	loc_8BACC2
; -------------------------------------------------------------------------

loc_8BA992:
	
	bsr.w	sub_8BB874
	bsr.w	sub_8BAD00
	moveq	#0,d0
	moveq	#$F,d1
	moveq	#1,d2
	btst	#1,time_of_day+1
	beq.s	loc_8BA9AE
	moveq	#1,d0
	neg.w	d1
	neg.w	d2

loc_8BA9AE:
	move.w	d0,$26(a6)
	move.w	d1,$28(a6)
	move.w	d2,$2A(a6)
	move.w	#$BA0,8(a6)
	move.w	#$8A,$C(a6)
	clr.b	5(a6)
	addq.b	#2,$25(a6)
	moveq	#0,d0
	move.b	byte_FFE005,d0
	eori.b	#$5A,d0
	addi.w	#$21C,d0
	move.w	d0,$2E(a6)
	rts
; -------------------------------------------------------------------------

loc_8BA9E2:
	movea.w	byte_FFFBC2,a0
	cmpi.b	#2,$25(a0)
	bne.w	loc_8BAB68
	tst.b	byte_FFFBDE
	bne.w	loc_8BAB68
	moveq	#2,d0
	and.w	byte_FFE004,d0
	add.w	d0,d0
	move.l	word_8BAA3A(pc,d0.w),md_palette+$12
	bsr.w	sub_8BABE8
	bsr.w	loc_8BAB68
	bcs.s	loc_8BAA18
	subq.w	#1,$2E(a6)
	beq.s	loc_8BAA20
	rts
; -------------------------------------------------------------------------

loc_8BAA18:
	moveq	#SFX_BUMPER,d0
	jsr	PlaySound

loc_8BAA20:
	neg.w	$2A(a6)
	clr.b	5(a6)
	move.l	word_8BAA3A(pc),md_palette+$12
	move.w	$26(a6),$2C(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------
word_8BAA3A:
	dc.w	$E
	dc.w	$EE
	dc.w	6
	dc.w	$66
; -------------------------------------------------------------------------

loc_8BAA42:
	bsr.w	sub_8BABE8
	bsr.w	loc_8BAB68
	move.w	$28(a6),d0
	bpl.s	loc_8BAA52
	neg.w	d0

loc_8BAA52:
	cmpi.w	#$F,d0
	ble.s	loc_8BAA5A
	rts
; -------------------------------------------------------------------------

loc_8BAA5A:
	move.b	$26(a6),d0
	cmp.b	$2C(a6),d0
	beq.s	loc_8BAA66
	rts
; -------------------------------------------------------------------------

loc_8BAA66:
	moveq	#$E,d0
	and.b	$26(a6),d0
	cmpi.b	#6,d0
	beq.s	loc_8BAA82
	clr.w	$26(a6)
	bsr.w	sub_8BB860
	bsr.w	sub_8BAD14
	addq.b	#2,$25(a6)

loc_8BAA82:
	lea	off_8BAA8A(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8BAA8A:
	dc.w	loc_8BC40A-*
	dc.w	loc_8BBE22-*
	dc.w	loc_8BB506-*
	dc.w	loc_8BAA94-*
	dc.w	loc_8BB260-*
; -------------------------------------------------------------------------

loc_8BAA94:
	move.b	#$12,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8BAA9C:
	jsr	sub_8905FA

loc_8BAAA2:
	andi.w	#6,d0
	move.w	d0,d1
	cmpi.w	#6,d1
	bne.s	loc_8BAAB0
	moveq	#8,d1

loc_8BAAB0:
	lea	word_FFFBC4,a0
	move.w	(a0,d1.w),d1
	bne.s	loc_8BAABE
	addq.w	#2,d0
	bra.s	loc_8BAAA2
; -------------------------------------------------------------------------

loc_8BAABE:
	movea.w	d1,a0
	addq.b	#2,$25(a0)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	bra.w	loc_8BAB68
; -------------------------------------------------------------------------

loc_8BAAD0:
	bclr	#7,$29(a6)
	beq.s	loc_8BAAFE
	clr.w	$26(a6)
	lea	word_FFFBC4,a0
	move.w	(a0),d0
	or.w	2(a0),d0
	or.w	4(a0),d0
	or.w	8(a0),d0
	bne.w	loc_8BA8EC
	movea.w	word_FFFBCA,a0
	addq.b	#2,$25(a0)
	addq.b	#2,$25(a6)

loc_8BAAFE:
	bra.w	loc_8BAB68
; -------------------------------------------------------------------------

loc_8BAB02:
	moveq	#3,d0
	and.w	byte_FFE004,d0
	bne.s	locret_8BAB66
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	locret_8BAB66
	move.w	#$3800,6(a0)
	move.w	#$8102,$24(a0)
	move.b	4(a6),4(a0)
	jsr	sub_8905FA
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
	add.w	cam_x_target,d0
	add.w	d0,8(a0)
	addi.w	#$90,d1
	add.w	cam_y_target,d1
	add.w	d1,$C(a0)
	clr.l	$18(a0)
	move.w	#$FFFE,$1C(a0)

locret_8BAB66:
	rts
; -------------------------------------------------------------------------

loc_8BAB68:
	movea.w	byte_FFFBC2,a0
	cmpi.l	#unk_9BE8E8,$10(a0)
	bne.s	loc_8BABBE
	movea.w	byte_FFFBC2,a0
	moveq	#$20,d0
	add.w	$C(a0),d0
	move.w	d0,$C(a6)
	move.w	#$2020,$22(a6)
	movea.w	p1_object,a0
	bsr.s	sub_8BAB94
	movea.w	p2_object,a0

; =============== S U B R O U T I N E =======================================


sub_8BAB94:
	moveq	#3,d0
	jsr	sub_88F980
	beq.s	locret_8BABBC
	move.l	#$30000,d0
	move.w	8(a0),d1
	cmp.w	8(a6),d1
	bgt.s	loc_8BABB0
	neg.l	d0

loc_8BABB0:
	move.l	#$FFFA0000,d1
	jmp	sub_88FB26
; -------------------------------------------------------------------------

locret_8BABBC:
	rts

; -------------------------------------------------------------------------

loc_8BABBE:
	movea.w	byte_FFFBC2,a5
	move.w	$C(a5),d0
	move.w	d0,$C(a6)
	move.w	#$1850,$22(a6)
	movea.w	p1_object,a0
	jsr	sub_8B4AB8
	bcs.s	locret_8BABE6
	movea.w	p2_object,a0
	jmp	sub_8B4AB8
; -------------------------------------------------------------------------

locret_8BABE6:
	rts

; =============== S U B R O U T I N E =======================================


sub_8BABE8:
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
	lea	off_8BAC0C(pc,d3.w),a0
	adda.w	(a0),a0
	add.w	d2,d1
	jmp	(a0)

; -------------------------------------------------------------------------
off_8BAC0C:
	dc.w	loc_8BAC14-*
	dc.w	loc_8BAC20-*
	dc.w	loc_8BAC2C-*
	dc.w	loc_8BAC38-*
; -------------------------------------------------------------------------

loc_8BAC14:
	cmpi.w	#$40,d1
	ble.s	loc_8BAC42
	move.w	#$40,d1
	bra.s	loc_8BAC42
; -------------------------------------------------------------------------

loc_8BAC20:
	cmpi.w	#$F,d1
	bge.s	loc_8BAC42
	move.w	#$F,d1
	bra.s	loc_8BAC42
; -------------------------------------------------------------------------

loc_8BAC2C:
	cmpi.w	#$FFF1,d1
	ble.s	loc_8BAC42
	move.w	#$FFF1,d1
	bra.s	loc_8BAC42
; -------------------------------------------------------------------------

loc_8BAC38:
	cmpi.w	#$FFC0,d1
	bge.s	loc_8BAC42
	move.w	#$FFC0,d1

loc_8BAC42:
	add.w	d1,d0
	move.b	d0,$27(a6)
	move.w	d1,$28(a6)
	smi	d2
	ext.w	d2
	lsl.w	#2,d2
	addq.w	#2,d2
	lea	word_FFFBC4,a0
	asr.w	#8,d0
	move.w	d0,d3
	andi.w	#$FFFE,d0

loc_8BAC60:
	bpl.s	loc_8BAC64
	moveq	#8,d0

loc_8BAC64:
	cmpi.w	#$A,d0
	blt.s	loc_8BAC6C
	moveq	#0,d0

loc_8BAC6C:
	move.w	(a0,d0.w),d1
	bne.s	loc_8BAC76
	add.w	d2,d0
	bra.s	loc_8BAC60
; -------------------------------------------------------------------------

loc_8BAC76:
	moveq	#1,d2
	and.b	d3,d2
	or.b	d2,d0
	move.b	$26(a6),d2
	move.b	d0,$26(a6)
	andi.b	#$FE,d0
	andi.b	#$FE,d2
	cmp.b	d0,d2
	beq.s	loc_8BACA0
	movem.w	d1,-(sp)
	moveq	#SFX_39,d0
	jsr	PlaySound
	movem.w	(sp)+,d1

loc_8BACA0:
	movea.w	d1,a0
	moveq	#4,d1
	move.w	#$2000,d2
	lea	word_FFFBC4,a1

loc_8BACAC:
	move.w	(a1)+,d0
	beq.s	loc_8BACB6
	movea.w	d0,a2
	or.w	d2,$20(a2)

loc_8BACB6:
	dbf	d1,loc_8BACAC
	andi.w	#$1FFF,$20(a0)
	rts
; -------------------------------------------------------------------------

loc_8BACC2:
	movea.w	p1_object,a0
	bsr.s	sub_8BACCC
	movea.w	p2_object,a0

; =============== S U B R O U T I N E =======================================


sub_8BACCC:
	move.w	8(a0),d0
	move.w	$C(a0),d1
	jmp	sub_88FFEA


; =============== S U B R O U T I N E =======================================


sub_8BACDA:
	move.w	word_9D3C1E,d1
	ori.w	#$8000,d1
	move.w	#$BC,d0
	jsr	QueueMarsColor
	lea	word_9D3C1E,a0
	move.w	#$3C,d0
	moveq	#$20,d1
	jmp	sub_8B4B36


; =============== S U B R O U T I N E =======================================


sub_8BAD00:
	movea.w	byte_FFFBC2,a5
	tst.b	$28(a5)
	bne.s	locret_8BAD12
	move.b	#$84,$28(a5)
	cmp.w	d0,d0

locret_8BAD12:
	rts


; =============== S U B R O U T I N E =======================================


sub_8BAD14:
	movea.w	byte_FFFBC2,a5
	tst.b	$28(a5)
	bne.s	locret_8BAD26
	move.b	#$86,$28(a5)
	cmp.w	d0,d0

locret_8BAD26:
	rts

; -------------------------------------------------------------------------

loc_8BAD28:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BAD36(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8BAD36:
	dc.w	loc_8BAD4A-*
	dc.w	loc_8BAD80-*
	dc.w	loc_8BADCC-*
	dc.w	loc_8BADD2-*
	dc.w	loc_8BAE48-*
	dc.w	loc_8BAE48-*
	dc.w	loc_8BAE48-*
	dc.w	loc_8BAE80-*
	dc.w	loc_8BADA0-*
	dc.w	loc_8BADB0-*
; -------------------------------------------------------------------------

loc_8BAD4A:
	move.w	a6,byte_FFFBC2
	movea.w	word_FFFBC0,a0
	move.w	$24(a6),d1
	lea	4(a6),a1
	lea	4(a0),a2
	moveq	#$E,d0

loc_8BAD60:
	move.l	(a2)+,(a1)+
	dbf	d0,loc_8BAD60
	move.w	d1,$24(a6)
	clr.w	4(a0)
	clr.b	$2E(a6)
	clr.w	$28(a6)
	move.w	#$1010,$22(a6)
	addq.b	#2,$25(a6)

loc_8BAD80:
	bclr	#7,$28(a6)
	beq.s	locret_8BAD9E
	move.b	$28(a6),d0
	clr.w	$28(a6)
	cmp.b	$2E(a6),d0
	beq.s	locret_8BAD9E
	move.b	d0,$25(a6)
	clr.w	$26(a6)

locret_8BAD9E:
	rts
; -------------------------------------------------------------------------

loc_8BADA0:
	move.l	#unk_9BE948,$10(a6)
	clr.l	$1C(a6)
	addq.b	#2,$25(a6)

loc_8BADB0:
	cmpi.w	#$180,$16(a6)
	bge.w	sub_8BCAE8
	move.l	$1C(a6),d0
	add.l	d0,$C(a6)
	addi.l	#$1000,$1C(a6)
	rts
; -------------------------------------------------------------------------

loc_8BADCC:
	lea	unk_8BAE20(pc),a1
	bra.s	loc_8BADD6
; -------------------------------------------------------------------------

loc_8BADD2:
	lea	unk_8BAE2E(pc),a1

loc_8BADD6:
	lea	unk_8BAE3C(pc),a0
	jsr	sub_9D1F6C
	scs	d1
	sne	d2
	andi.w	#2,d1
	andi.w	#4,d2
	add.w	d2,d1
	lea	off_8BADF6(pc,d1.w),a1
	adda.w	(a1),a1
	jmp	(a1)
; -------------------------------------------------------------------------
off_8BADF6:
	dc.w	locret_8BAE10-*
	dc.w	loc_8BAE02-*
	dc.w	loc_8BAE0C-*
	dc.w	loc_8BADFE-*
; -------------------------------------------------------------------------

loc_8BADFE:
	move.l	(a0),$10(a6)

loc_8BAE02:
	ext.w	d0
	beq.s	loc_8BAE12
	add.w	d0,$C(a6)
	rts
; -------------------------------------------------------------------------

loc_8BAE0C:
	move.l	(a0),$10(a6)

locret_8BAE10:
	rts
; -------------------------------------------------------------------------

loc_8BAE12:
	move.b	$25(a6),$2E(a6)
	move.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------
unk_8BAE20:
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
unk_8BAE2E:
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
unk_8BAE3C:
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	8
	dc.l	unk_9BE8E8
	dc.l	unk_9BE918
; -------------------------------------------------------------------------

loc_8BAE48:
	movea.w	byte_FFFBC2,a0
	cmpi.l	#unk_9BE95A,$10(a0)
	beq.w	sub_8BCAE8
	cmpi.l	#unk_9BE8E8,$10(a0)
	bne.s	loc_8BAE7A
	move.w	8(a0),8(a6)
	move.w	$C(a0),$C(a6)
	ori.b	#$80,5(a6)
	jmp	sub_8BA7DE
; -------------------------------------------------------------------------

loc_8BAE7A:
	clr.b	5(a6)
	rts
; -------------------------------------------------------------------------

loc_8BAE80:
	movea.w	byte_FFFBC2,a0
	cmpi.l	#unk_9BE95A,$10(a0)
	beq.w	sub_8BCAE8
	cmpi.l	#unk_9BE8E8,$10(a0)
	bne.s	loc_8BAE7A
	ori.b	#$80,5(a6)
	jmp	sub_8BA7DE

; =============== S U B R O U T I N E =======================================


sub_8BAEA6:
	moveq	#3,d7
	moveq	#$60,d6
	moveq	#1,d5
	move.w	#$BC02,d4
	move.w	#$208,d3
	movea.w	byte_FFFBC2,a5

loc_8BAEB8:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8BAF06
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
	dbf	d7,loc_8BAEB8

locret_8BAF06:
	rts


; =============== S U B R O U T I N E =======================================


sub_8BAF08:
	moveq	#4,d7
	lea	word_9D3C9E,a5
	move.w	#0,d6

loc_8BAF14:
	move.w	(a5),d0
	add.w	d6,d0
	addi.w	#$100,d6
	jsr	sub_8817FA
	move.w	(a5)+,d1
	subq.w	#1,d1
	lea	(a5),a4
	adda.w	(a4),a4
	addq.w	#2,a5

loc_8BAF2C:
	move.w	(a4)+,(a0)+
	move.w	(a4)+,(a0)+
	clr.w	(a0)+
	dbf	d1,loc_8BAF2C
	dbf	d7,loc_8BAF14
	rts

; -------------------------------------------------------------------------

loc_8BAF3C:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BAF4A(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8BAF4A:
	dc.w	loc_8BAF78-*
	dc.w	loc_8BAF78-*
	dc.w	loc_8BAF78-*
	dc.w	loc_8BAF78-*
	dc.w	loc_8BAF78-*
	dc.w	locret_8BAFAE-*
	dc.w	loc_8BAFB0-*
	dc.w	loc_8BB026-*
unk_8BAF5A:
	dc.b	$FB
	dc.b	$C4
	dc.b	$FB
	dc.b	$C6
	dc.b	$FB
	dc.b	$C8
	dc.b	$FB
	dc.b	$CA
	dc.b	$FB
	dc.b	$CC
off_8BAF64:
	dc.l	unk_9BE984
	dc.l	unk_9BE9AE
	dc.l	unk_9BE9D8
	dc.l	unk_9BEA2C
	dc.l	unk_9BEA02
; -------------------------------------------------------------------------

loc_8BAF78:
	movea.w	unk_8BAF5A(pc,d0.w),a0
	move.w	d0,$2A(a6)
	move.w	a0,$28(a6)
	move.w	a6,(a0)
	add.w	d0,d0
	move.l	off_8BAF64(pc,d0.w),d1
	move.l	d1,$10(a6)
	move.b	#$A,$25(a6)
	ori.w	#$2000,$20(a6)
	move.b	#$A,$25(a6)
	move.w	#$78,$26(a6)
	move.w	#$2414,$22(a6)

locret_8BAFAE:
	rts
; -------------------------------------------------------------------------

loc_8BAFB0:
	subq.w	#1,$26(a6)
	bne.s	loc_8BAFC2
	clr.l	$2C(a6)
	bsr.w	sub_8BB180
	addq.b	#2,$25(a6)

loc_8BAFC2:
	eori.w	#$2000,$20(a6)
	moveq	#3,d0
	and.w	$26(a6),d0
	bne.s	locret_8BB024
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	locret_8BB024
	move.w	#$3800,6(a0)
	move.w	#$8002,$24(a0)
	move.b	4(a6),4(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	jsr	sub_8905FA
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

locret_8BB024:
	rts
; -------------------------------------------------------------------------

loc_8BB026:
	move.w	$2A(a6),d0
	lea	off_8BB05A(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	bne.s	locret_8BB058
	bsr.w	sub_8BB1BC
	clr.l	dword_FFFDC6
	movea.w	$28(a6),a0
	clr.w	(a0)
	movea.w	word_FFFBC0,a4
	tst.b	$29(a4)
	bne.s	loc_8BB054
	move.b	#$80,$29(a4)
	cmp.w	d0,d0

loc_8BB054:
	bra.w	sub_8BCAE8
; -------------------------------------------------------------------------

locret_8BB058:
	rts
; -------------------------------------------------------------------------
off_8BB05A:
	dc.w	loc_8BB064-*
	dc.w	loc_8BB0AC-*
	dc.w	loc_8BB078-*
	dc.w	loc_8BB07C-*
	dc.w	loc_8BB06E-*
; -------------------------------------------------------------------------

loc_8BB064:
	lea	unk_9D3E58,a5
	bra.w	sub_8BB0C8
; -------------------------------------------------------------------------

loc_8BB06E:
	lea	unk_9D3E46,a5
	bra.w	sub_8BB0C8
; -------------------------------------------------------------------------

loc_8BB078:
	cmp.w	d0,d0
	rts
; -------------------------------------------------------------------------

loc_8BB07C:
	lea	unk_9D3F1C,a5
	bsr.w	sub_8BB0C8
	bne.s	locret_8BB0AA
	move.w	#$2600,d6
	moveq	#$13,d7

loc_8BB08E:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8BB0A8
	move.w	6(a6),6(a0)
	move.w	d6,$24(a0)
	addq.b	#2,d6
	dbf	d7,loc_8BB08E

loc_8BB0A8:
	cmp.w	d0,d0

locret_8BB0AA:
	rts
; -------------------------------------------------------------------------

loc_8BB0AC:
	tst.w	$2C(a6)
	bne.s	loc_8BB0C2
	movea.w	word_FFFBD6,a0
	addq.b	#2,$25(a0)
	movea.w	byte_FFFBD8,a0
	addq.b	#2,$25(a0)

loc_8BB0C2:
	lea	unk_9D3ECA,a5

; =============== S U B R O U T I N E =======================================


sub_8BB0C8:
	adda.w	$2C(a6),a5
	move.w	(a5)+,d0
	beq.w	locret_8BB17E
	move.w	(a5)+,d1
	movea.l	stage_chunks_a,a0
	move.w	(a0,d0.w),d7
	move.w	d7,(a0,d1.w)
	move.w	d7,d2
	andi.w	#$3FF,d2
	lsl.w	#3,d2
	movea.l	stage_blocks_a,a0
	movem.l	(a0,d2.w),d0-d1
	btst	#$A,d7
	beq.s	loc_8BB108
	swap	d0
	swap	d1
	eori.l	#$4000400,d0
	eori.l	#$4000400,d1

loc_8BB108:
	btst	#$B,d7
	beq.s	loc_8BB11C
	exg.l	d0,d1
	eori.l	#$8000800,d0
	eori.l	#$8000800,d1

loc_8BB11C:
	move.l	d0,word_FFFBE6
	move.l	d1,dword_FFFBEE
	move.w	(a5)+,d0
	move.w	(a5),d1
	add.w	camera_x,d0
	movem.w	d0-d1,-(sp)
	lea	camera_x,a1
	jsr	sub_8F4F0A
	movem.w	(sp)+,d6-d7
	swap	d2
	move.w	$1A(a1),d2
	move.l	d2,word_FFFBE2
	addi.l	#$800000,d2
	move.l	d2,dword_FFFBEA
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8BB17A
	move.w	#$3800,6(a0)
	move.w	#2,$24(a0)
	move.b	4(a6),4(a0)
	addq.w	#8,d6
	addq.w	#8,d7
	move.w	d6,8(a0)
	move.w	d7,$C(a0)

loc_8BB17A:
	addq.w	#8,$2C(a6)

locret_8BB17E:
	rts


; =============== S U B R O U T I N E =======================================


sub_8BB180:
	lea	word_FFFBE2,a0


; =============== S U B R O U T I N E =======================================


sub_8BB184:
	clr.l	(a0)+
	clr.l	(a0)+
	clr.l	(a0)+
	clr.l	(a0)
	lea	sub_8BB196(pc),a0
	move.l	a0,dword_FFFDC6
	rts


; =============== S U B R O U T I N E =======================================


sub_8BB196:
	lea	word_FFFBE2,a0
	tst.w	(a0)
	beq.s	locret_8BB1BA
	move.l	(a0)+,VDP_CTRL
	move.l	(a0)+,VDP_DATA
	move.l	(a0)+,VDP_CTRL
	move.l	(a0),VDP_DATA
	clr.l	word_FFFBE2

locret_8BB1BA:
	rts


; =============== S U B R O U T I N E =======================================


sub_8BB1BC:
	lea	unk_9D3F96,a0
	moveq	#0,d0
	move.b	byte_FFFBE1,d0
	cmpi.b	#$54,d0
	bgt.s	locret_8BB1EE
	addi.b	#$1C,byte_FFFBE1
	adda.w	d0,a0
	lea	md_palette+$44,a1
	move.l	(a0)+,(a1)+
	move.l	(a0)+,(a1)+
	move.l	(a0)+,(a1)
	move.l	(a0)+,6(a1)
	lea	md_palette+2,a1
	move.l	(a0)+,(a1)+
	move.l	(a0)+,(a1)+
	move.l	(a0),(a1)

locret_8BB1EE:
	rts


; =============== S U B R O U T I N E =======================================


sub_8BB1F0:
	moveq	#0,d0
	lea	word_FFFBC4,a0
	or.w	(a0)+,d0
	or.w	(a0)+,d0
	or.w	(a0)+,d0
	or.w	(a0)+,d0
	or.w	(a0),d0
	rts

; -------------------------------------------------------------------------

loc_8BB202:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BB210(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8BB210:
	dc.w	loc_8BB218-*
	dc.w	loc_8BB21E-*
	dc.w	locret_8BB22A-*
	dc.w	loc_8BB22C-*
; -------------------------------------------------------------------------

loc_8BB218:
	lea	byte_FFFBD8,a0
	bra.s	loc_8BB222
; -------------------------------------------------------------------------

loc_8BB21E:
	lea	word_FFFBD6,a0

loc_8BB222:
	move.w	a6,(a0)
	move.b	#4,$25(a6)

locret_8BB22A:
	rts
; -------------------------------------------------------------------------

loc_8BB22C:
	tst.w	word_FFFBC6
	bne.s	locret_8BB25E
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8BB25A
	move.w	#$3800,6(a0)
	move.w	#$8002,$24(a0)
	move.b	4(a6),4(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)

loc_8BB25A:
	bra.w	sub_8BCAE8
; -------------------------------------------------------------------------

locret_8BB25E:
	rts
; -------------------------------------------------------------------------

loc_8BB260:
	moveq	#3,d7
	lea	unk_8BB268(pc),a5
	bra.s	loc_8BB278
; -------------------------------------------------------------------------
unk_8BB268:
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
; -------------------------------------------------------------------------

loc_8BB278:
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8BB2A0
	move.w	6(a6),6(a0)
	move.w	(a5)+,$24(a0)
	move.w	(a5)+,4(a0)
	move.w	a6,$2A(a6)
	dbf	d7,loc_8BB278
	st	byte_FFFBDF

locret_8BB2A0:
	rts
; -------------------------------------------------------------------------

loc_8BB2A2:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BB2B0(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8BB2B0:
	dc.w	loc_8BB2C4-*
	dc.w	loc_8BB2C4-*
	dc.w	loc_8BB2F8-*
	dc.w	loc_8BB32E-*
	dc.w	loc_8BB380-*
	dc.w	loc_8BB380-*
	dc.w	loc_8BB32E-*
	dc.w	loc_8BB3C2-*
unk_8BB2C0:
	dc.b	$80
	dc.b	0
	dc.b	0
	dc.b	0
; -------------------------------------------------------------------------

loc_8BB2C4:
	move.w	unk_8BB2C0(pc,d0.w),$28(a6)
	bsr.w	sub_8BB406
	move.w	#$5A00,$20(a6)
	move.w	#$1818,$22(a6)
	move.w	#$F0,$C(a6)
	lea	unk_9D3E26,a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	#4,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8BB2F8:
	tst.b	byte_FFFBDE
	bne.s	locret_8BB32C
	bchg	#7,5(a6)
	subq.w	#1,$C(a6)
	cmpi.w	#$BC,$C(a6)
	bne.s	locret_8BB32C
	bset	#7,5(a6)
	clr.w	$2A(a6)
	addq.b	#2,$25(a6)
	tst.b	$28(a6)
	bpl.s	locret_8BB32C
	moveq	#SFX_66,d0
	jsr	PlaySound

locret_8BB32C:
	rts
; -------------------------------------------------------------------------

loc_8BB32E:
	subq.w	#1,$2A(a6)
	bpl.s	loc_8BB33E
	clr.w	$26(a6)
	move.w	#$78,$2A(a6)

loc_8BB33E:
	bne.s	loc_8BB360
	move.b	#$FF,$29(a6)
	addq.b	#2,$25(a6)
	cmpi.b	#$C,$25(a6)
	blt.s	loc_8BB360
	tst.b	$28(a6)
	bpl.s	loc_8BB360
	moveq	#SFX_6a,d0
	jsr	PlaySound

loc_8BB360:
	lea	unk_9D3E22,a0
	lea	unk_9D3E1C,a1
	jsr	sub_9D1F6C
	beq.s	loc_8BB37E
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)

loc_8BB37E:
	bra.s	sub_8BB3E4
; -------------------------------------------------------------------------

loc_8BB380:
	addi.w	#$C0,$28(a6)
	bsr.w	sub_8BB406
	moveq	#$7F,d0
	and.b	$28(a6),d0
	bne.s	loc_8BB3A2
	move.b	#$FF,$29(a6)
	move.w	#$3C,$2A(a6)
	addq.b	#2,$25(a6)

loc_8BB3A2:
	lea	unk_9D3E22,a0
	lea	unk_9D3E1C,a1
	jsr	sub_9D1F6C
	beq.s	loc_8BB3C0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)

loc_8BB3C0:
	bra.s	sub_8BB3E4
; -------------------------------------------------------------------------

loc_8BB3C2:
	ori.b	#$20,5(a6)
	bchg	#7,5(a6)
	addq.w	#1,$C(a6)
	cmpi.w	#$F0,$C(a6)
	bne.s	locret_8BB3E2
	clr.b	byte_FFFBDF
	bra.w	sub_8BCAE8
; -------------------------------------------------------------------------

locret_8BB3E2:
	rts

; =============== S U B R O U T I N E =======================================


sub_8BB3E4:
	movea.w	p1_object,a0
	jsr	CheckObjCollision
	bcs.s	loc_8BB3FE
	movea.w	p2_object,a0
	jsr	CheckObjCollision
	bcs.s	loc_8BB3FE
	rts
; -------------------------------------------------------------------------

loc_8BB3FE:
	moveq	#1,d0
	jmp	sub_88FBB2


; =============== S U B R O U T I N E =======================================


sub_8BB406:
	move.b	$28(a6),d2
	jsr	CalcSine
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
	add.w	cam_x_target,d0
	move.w	d0,8(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8BB430:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BB43E(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8BB43E:
	dc.w	loc_8BB456-*
	dc.w	loc_8BB45E-*
	dc.w	sub_8BB476-*
	dc.w	loc_8BB462-*
	dc.w	loc_8BB4B8-*
	dc.w	loc_8BB4C0-*
	dc.w	sub_8BB476-*
	dc.w	loc_8BB4C2-*
	dc.w	loc_8BB4D2-*
	dc.w	loc_8BB4FA-*
	dc.w	sub_8BB476-*
	dc.w	loc_8BB4FA-*
; -------------------------------------------------------------------------

loc_8BB456:
	bsr.s	sub_8BB476
	move.w	#$BC,$C(a6)

loc_8BB45E:
	bsr.w	loc_8BB49E

loc_8BB462:
	
	movea.w	2(a6),a0
	movea.w	2(a0),a0
	cmpi.b	#$A,$24(a0)
	bne.w	sub_8BCAE8
	rts

; =============== S U B R O U T I N E =======================================


sub_8BB476:
	
	move.l	#$900,$10(a6)
	move.b	#$80,5(a6)
	clr.w	$38(a6)
	move.w	#$13F,$3A(a6)
	clr.w	$3C(a6)
	move.w	#$DF,$3E(a6)
	addq.b	#2,$25(a6)
	rts

; -------------------------------------------------------------------------

loc_8BB49E:
	clr.b	5(a6)
	move.w	$C(a6),d0
	sub.w	cam_y_target,d0
	bmi.s	loc_8BB462
	move.b	#$80,5(a6)
	move.w	d0,$3E(a6)
	rts
; -------------------------------------------------------------------------

loc_8BB4B8:
	bsr.s	sub_8BB476
	move.w	#$B0,$C(a6)

loc_8BB4C0:
	bsr.s	loc_8BB49E

loc_8BB4C2:
	movea.w	word_FFFBD2,a0
	cmpi.w	#4,$2A(a0)
	beq.w	sub_8BCAE8
	rts
; -------------------------------------------------------------------------

loc_8BB4D2:
	move.l	#$900,$10(a6)
	move.b	#$80,5(a6)
	move.w	#$20,$38(a6)
	move.w	#$11F,$3A(a6)
	clr.w	$3C(a6)
	move.w	#$BB,$3E(a6)
	addq.b	#2,$25(a6)

loc_8BB4FA:
	tst.b	byte_FFFBDF
	bne.s	locret_8BB504
	bra.w	sub_8BCAE8
; -------------------------------------------------------------------------

locret_8BB504:
	rts
; -------------------------------------------------------------------------

loc_8BB506:
	moveq	#2,d7
	lea	unk_8BB52E(pc),a5
	bra.w	loc_8BB278
; -------------------------------------------------------------------------
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	AllocateObject
	move.w	6(a6),6(a0)
	move.w	#$E00,$24(a0)
	st	byte_FFFBDF
	rts
; -------------------------------------------------------------------------
unk_8BB52E:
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
; -------------------------------------------------------------------------

loc_8BB53A:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BB548(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8BB548:
	dc.w	loc_8BB55E-*
	dc.w	loc_8BB584-*
	dc.w	loc_8BB590-*
	dc.w	loc_8BB5A8-*
	dc.w	loc_8BB590-*
	dc.w	loc_8BB5A8-*
	dc.w	loc_8BB590-*
	dc.w	loc_8BB5A8-*
	dc.w	loc_8BB590-*
	dc.w	loc_8BB5A8-*
	dc.w	loc_8BB5F8-*
; -------------------------------------------------------------------------

loc_8BB55E:
	move.w	a6,word_FFFBD2
	clr.w	4(a6)
	clr.w	$26(a6)
	clr.w	$28(a6)
	clr.w	$2A(a6)
	move.w	cam_x_target,d0
	addi.w	#$A0,d0
	move.w	d0,8(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8BB584:
	tst.b	byte_FFFBDE
	beq.s	loc_8BB58C
	rts
; -------------------------------------------------------------------------

loc_8BB58C:
	addq.b	#2,$25(a6)

loc_8BB590:
	subq.w	#1,$26(a6)
	bpl.s	loc_8BB59C
	move.w	#$1E,$26(a6)

loc_8BB59C:
	bne.s	loc_8BB5A2
	addq.b	#2,$25(a6)

loc_8BB5A2:
	jmp	sub_8905FA
; -------------------------------------------------------------------------

loc_8BB5A8:
	moveq	#$FFFFFFFF,d0
	move.w	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8BB5F2
	move.w	6(a6),6(a0)
	move.w	#$1000,$24(a0)
	move.w	a6,$2A(a0)
	move.w	$28(a6),$2E(a0)
	addq.w	#1,$28(a6)
	jsr	sub_8905FA
	move.b	d0,d2
	jsr	CalcSine
	ext.l	d0
	move.l	d0,d1
	asl.l	#3,d0
	add.l	d1,d0
	asl.l	#6,d0
	swap	d0
	add.w	8(a6),d0
	move.w	d0,8(a0)

loc_8BB5F2:
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8BB5F8:
	tst.w	$28(a6)
	bne.s	locret_8BB606
	clr.b	byte_FFFBDF
	bra.w	sub_8BCAE8
; -------------------------------------------------------------------------

locret_8BB606:
	rts

; =============== S U B R O U T I N E =======================================


sub_8BB608:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BB616(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8BB616:
	dc.w	loc_8BB626-*
	dc.w	loc_8BB65A-*
	dc.w	loc_8BB674-*
	dc.w	loc_8BB690-*
	dc.w	loc_8BB6C2-*
	dc.w	loc_8BB6F2-*
	dc.w	loc_8BB710-*
	dc.w	loc_8BB72A-*
; -------------------------------------------------------------------------

loc_8BB626:
	clr.w	$26(a6)
	clr.l	$1C(a6)
	move.b	#$80,4(a6)
	move.w	#$5A00,$20(a6)
	move.l	#$E00000,$C(a6)
	move.w	cam_y_target,d0
	add.w	d0,$C(a6)
	bsr.w	sub_8BB814
	addq.b	#2,$25(a6)
	moveq	#SFX_68,d0
	jsr	PlaySound

loc_8BB65A:
	subi.l	#$30000,$C(a6)
	cmpi.w	#$C8,$C(a6)
	bcc.s	locret_8BB672
	clr.w	$26(a6)
	addq.b	#2,$25(a6)

locret_8BB672:
	rts
; -------------------------------------------------------------------------

loc_8BB674:
	subq.w	#1,$26(a6)
	bpl.s	loc_8BB680
	move.w	#$3C,$26(a6)

loc_8BB680:
	bne.s	locret_8BB68E
	addq.b	#2,$25(a6)
	moveq	#SFX_5b,d0
	jsr	PlaySound

locret_8BB68E:
	rts
; -------------------------------------------------------------------------

loc_8BB690:
	bsr.w	sub_8BB814
	tst.b	d0
	beq.s	loc_8BB69C
	bsr.w	sub_8BB7C0

loc_8BB69C:
	addi.l	#-$C000,$1C(a6)
	move.l	$1C(a6),d0
	add.l	d0,$C(a6)
	cmpi.w	#$FFC6,$C(a6)
	bgt.s	locret_8BB6C0
	clr.b	5(a6)
	clr.w	$26(a6)
	addq.b	#2,$25(a6)

locret_8BB6C0:
	rts
; -------------------------------------------------------------------------

loc_8BB6C2:
	subq.w	#1,$26(a6)
	bpl.s	loc_8BB6D6
	movea.w	$2A(a6),a0
	addq.w	#1,$2A(a0)
	move.w	#$1E,$26(a6)

loc_8BB6D6:
	bne.s	locret_8BB6F0
	move.b	#$20,4(a6)
	move.b	#2,$21(a6)
	move.l	#$C0000,$1C(a6)
	addq.b	#2,$25(a6)

locret_8BB6F0:
	rts
; -------------------------------------------------------------------------

loc_8BB6F2:
	bsr.w	sub_8BB814
	move.l	$1C(a6),d0
	add.l	d0,$C(a6)
	cmpi.w	#$9C,$C(a6)
	blt.s	locret_8BB70E
	clr.w	$26(a6)
	addq.b	#2,$25(a6)

locret_8BB70E:
	rts
; -------------------------------------------------------------------------

loc_8BB710:
	clr.b	5(a6)
	move.w	#$1430,$22(a6)
	move.w	#$20,$26(a6)
	addi.w	#$1C,$C(a6)
	addq.b	#2,$25(a6)

loc_8BB72A:
	bsr.s	sub_8BB744
	bsr.w	sub_8BB3E4
	subq.w	#1,$26(a6)
	bne.s	locret_8BB742
	movea.w	word_FFFBD2,a0
	subq.w	#1,$28(a0)
	bra.w	sub_8BCAE8
; -------------------------------------------------------------------------

locret_8BB742:
	rts

; =============== S U B R O U T I N E =======================================


sub_8BB744:
	move.w	$26(a6),d0
	subq.w	#1,d0
	move.l	unk_8BB7BC(pc),d1
	btst	d0,d1
	beq.s	locret_8BB7BA
	moveq	#$FFFFFFFF,d0
	move.w	#8,d0
	jsr	AllocateObject
	bmi.s	locret_8BB7BA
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
	beq.s	locret_8BB7BA
	move.b	byte_FFE005,d2
	jsr	CalcSine
	ext.l	d0
	ext.l	d1
	asl.l	#6,d0
	asl.l	#6,d1
	swap	d0
	swap	d1
	add.w	d0,8(a0)
	add.w	d1,$C(a0)

locret_8BB7BA:
	rts

; -------------------------------------------------------------------------
unk_8BB7BC:
	dc.b	$80
	dc.b	$20
	dc.b	8
	dc.b	0

; =============== S U B R O U T I N E =======================================


sub_8BB7C0:
	moveq	#$FFFFFFFF,d0
	move.w	#8,d0
	jsr	AllocateObject
	bmi.s	locret_8BB812
	move.w	#$3800,6(a0)
	move.w	#$30A,$24(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	moveq	#$10,d0
	btst	#1,$21(a6)
	beq.s	loc_8BB7F2
	neg.w	d0

loc_8BB7F2:
	add.w	d0,$C(a0)
	clr.l	$18(a0)
	move.l	$1C(a6),d0
	asr.l	#1,d0
	move.l	d0,$1C(a0)
	clr.l	$28(a0)
	move.w	4(a6),4(a0)
	addq.b	#4,4(a0)

locret_8BB812:
	rts


; =============== S U B R O U T I N E =======================================


sub_8BB814:
	lea	unk_9D3DF8,a0
	lea	unk_9D3DDE,a1
	jsr	sub_9D1F6C
	scs	d0
	beq.s	locret_8BB834
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)

locret_8BB834:
	rts


; =============== S U B R O U T I N E =======================================


sub_8BB836:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8BB85E
	move.w	6(a6),6(a0)
	move.w	#$1200,$24(a0)
	move.w	#0,$A(a0)
	move.w	#$70,8(a0)
	move.w	#2,$C(a0)

locret_8BB85E:
	rts


; =============== S U B R O U T I N E =======================================


sub_8BB860:
	movea.w	word_FFFBD0,a5
	tst.b	$28(a5)
	bne.s	locret_8BB872
	move.b	#$80,$28(a5)
	cmp.w	d0,d0

locret_8BB872:
	rts


; =============== S U B R O U T I N E =======================================


sub_8BB874:
	movea.w	word_FFFBD0,a5
	tst.b	$28(a5)
	bne.s	locret_8BB886
	move.b	#$81,$28(a5)
	cmp.w	d0,d0

locret_8BB886:
	rts

; -------------------------------------------------------------------------

loc_8BB888:
	lea	camera_x,a5
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BB89A(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8BB89A:
	dc.w	loc_8BB8A8-*
	dc.w	loc_8BB8B8-*
	dc.w	loc_8BB8DC-*
	dc.w	loc_8BB8EC-*
	dc.w	loc_8BB906-*
	dc.w	loc_8BB916-*
	dc.w	loc_8BB94C-*
; -------------------------------------------------------------------------

loc_8BB8A8:
	move.w	a6,word_FFFBD0
	clr.w	4(a6)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)

loc_8BB8B8:
	tst.b	$28(a6)
	beq.s	locret_8BB8DA
	bset	#2,$3F(a5)
	bne.s	locret_8BB8DA
	st	byte_FFFBDE
	moveq	#$7F,d0
	and.b	$28(a6),d0
	add.b	d0,d0
	add.b	d0,d0
	addq.b	#2,d0
	add.b	d0,$25(a6)

locret_8BB8DA:
	rts
; -------------------------------------------------------------------------

loc_8BB8DC:
	move.w	$A(a6),$E(a5)
	move.w	$10(a5),$26(a6)
	addq.b	#2,$25(a6)

loc_8BB8EC:
	move.w	$26(a6),d1
	move.w	d1,$32(a5)
	move.w	$A(a6),d0
	cmp.w	d0,d1
	ble.s	loc_8BB930
	move.w	$C(a6),d0
	sub.w	d0,$26(a6)
	rts
; -------------------------------------------------------------------------

loc_8BB906:
	move.w	8(a6),$C(a5)
	move.w	$10(a5),$26(a6)
	addq.b	#2,$25(a6)

loc_8BB916:
	move.w	$26(a6),d1
	move.w	d1,$32(a5)
	move.w	8(a6),d0
	cmp.w	d0,d1
	bge.s	loc_8BB930
	move.w	$C(a6),d0
	add.w	d0,$26(a6)
	rts
; -------------------------------------------------------------------------

loc_8BB930:
	move.w	d0,$E(a5)
	move.w	d0,$C(a5)
	bclr	#2,$3F(a5)
	move.b	#$C,$25(a6)
	move.w	#4,$26(a6)
	rts
; -------------------------------------------------------------------------

loc_8BB94C:
	subq.w	#1,$26(a6)
	bne.s	locret_8BB960
	clr.b	byte_FFFBDE
	clr.b	$28(a6)
	move.b	#2,$25(a6)

locret_8BB960:
	rts

; =============== S U B R O U T I N E =======================================


sub_8BB962:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8BB978
	move.w	6(a6),6(a0)
	move.w	#$600,$24(a0)

locret_8BB978:
	rts

; -------------------------------------------------------------------------

loc_8BB97A:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BB988(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8BB988:
	dc.w	loc_8BBC42-*
	dc.w	loc_8BBC64-*
	dc.w	loc_8BBD30-*
	dc.w	loc_8BBA8C-*
	dc.w	loc_8BBBAA-*
	dc.w	loc_8BBBBA-*
	dc.w	loc_8BBBCE-*
	dc.w	loc_8BBBE0-*
	dc.w	loc_8BBC1C-*
	dc.w	loc_8BBB68-*
	dc.w	loc_8BBACC-*
	dc.w	loc_8BBAEE-*
	dc.w	loc_8BBB2A-*
	dc.w	loc_8BBAAC-*
	dc.w	loc_8BBA28-*
	dc.w	loc_8BB9AE-*
	dc.w	loc_8BBD58-*
	dc.w	loc_8BBD72-*
	dc.w	loc_8BB9C4-*
; -------------------------------------------------------------------------

loc_8BB9AE:
	clr.b	5(a6)
	move.b	#$24,$25(a6)
	clr.w	$26(a6)
	moveq	#$C,d0
	jmp	sub_8F42CA
; -------------------------------------------------------------------------

loc_8BB9C4:
	bset	#3,byte_FFC21D
	move.b	#$F0,d0
	jsr	PlaySound
	jsr	sub_8F42CA
	moveq	#0,d0
	move.w	$26(a6),d0
	addq.w	#1,$26(a6)
	divu.w	#3,d0
	swap	d0
	tst.w	d0
	bne.s	loc_8BB9FE
	lea	MARS_PALETTE,a0
	move.w	#$80,d0
	jsr	FadeMarsToBlack

loc_8BB9FE:
	cmpi.w	#$64,$26(a6)
	bcc.s	loc_8BBA08
	rts
; -------------------------------------------------------------------------

loc_8BBA08:
	clr.w	scene_sub_id
	move.w	#2,level
	move.w	#$18,scene_id
	movea.l	MARS_ROM_FIXED,sp
	clr.w	time_of_day
	jmp	GameLoop
; -------------------------------------------------------------------------

loc_8BBA28:
	subq.w	#1,$28(a6)
	bgt.s	loc_8BBA86
	bmi.s	loc_8BBA3E
	move.w	#$1F8,$2C(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)

loc_8BBA3E:
	move.l	#$4B,$10(a6)
	move.w	#$600,$20(a6)
	cmpi.w	#4,$18(a6)
	bge.s	loc_8BBA6A
	addi.l	#$6000,$18(a6)
	move.l	#$19,$10(a6)
	move.w	#$400,$20(a6)

loc_8BBA6A:
	move.l	$18(a6),d0
	add.l	d0,8(a6)
	move.w	8(a6),d0
	sub.w	camera_x,d0
	subi.w	#$172,d0
	bcs.s	locret_8BBA84
	addq.b	#2,$25(a6)

locret_8BBA84:
	rts
; -------------------------------------------------------------------------

loc_8BBA86:
	addq.w	#2,$C(a6)
	rts
; -------------------------------------------------------------------------

loc_8BBA8C:
	subq.w	#1,$28(a6)
	bne.s	loc_8BBA96
	addq.b	#2,$25(a6)

loc_8BBA96:
	move.b	$28(a6),d2
	add.b	d2,d2
	jsr	CalcSine
	ext.l	d1
	add.l	d1,$C(a6)
	bra.w	sub_8BBDC8
; -------------------------------------------------------------------------

loc_8BBAAC:
	bsr.w	sub_8BB1F0
	bne.s	locret_8BBACA
	move.w	#$10,$28(a6)
	move.l	#$19,$10(a6)
	move.w	#$500,$20(a6)
	addq.b	#2,$25(a6)

locret_8BBACA:
	rts
; -------------------------------------------------------------------------

loc_8BBACC:
	bsr.w	sub_8BAD00
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	clr.w	$2C(a6)
	moveq	#$FFFFFFCD,d0
	add.w	cam_y_target,d0
	move.w	d0,$C(a6)
	addq.b	#2,$25(a6)

loc_8BBAEE:
	movea.w	byte_FFFBC2,a0
	cmpi.b	#2,$25(a0)
	bne.s	locret_8BBB28
	cmpi.w	#$EF,$C(a6)
	bne.s	loc_8BBB0C
	addi.l	#$800,$C(a6)
	rts
; -------------------------------------------------------------------------

loc_8BBB0C:
	addq.w	#2,$C(a6)
	cmpi.w	#$F4,$C(a6)
	blt.s	locret_8BBB28
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
	moveq	#SFX_68,d0
	jmp	PlaySound
; -------------------------------------------------------------------------

locret_8BBB28:
	rts
; -------------------------------------------------------------------------

loc_8BBB2A:
	bsr.w	loc_8BBDEE
	tst.b	d1
	beq.s	locret_8BBB66
	tst.b	d0
	beq.s	loc_8BBB3E
	moveq	#SFX_SS_RING,d0
	jmp	PlaySound
; -------------------------------------------------------------------------

loc_8BBB3E:
	addq.b	#2,$25(a6)
	move.b	#$64,4(a6)
	movea.w	word_FFFBC0,a0
	addq.b	#2,$25(a0)
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8BBB66
	move.w	6(a6),6(a0)
	move.w	#$2800,$24(a0)

locret_8BBB66:
	rts
; -------------------------------------------------------------------------

loc_8BBB68:
	moveq	#$FFFFFF80,d0
	and.w	$3C(a6),d0
	beq.s	loc_8BBB78
	subq.w	#4,$3C(a6)
	subq.w	#4,$3E(a6)

loc_8BBB78:
	cmpi.w	#$100,$3C(a6)
	bgt.s	loc_8BBBA0
	move.l	$1C(a6),d0
	add.l	d0,$C(a6)
	subi.l	#$2000,d0
	move.l	d0,$1C(a6)
	cmpi.w	#$FFD8,$16(a6)
	bgt.s	locret_8BBB9E
	addq.b	#2,$25(a6)

locret_8BBB9E:
	rts
; -------------------------------------------------------------------------

loc_8BBBA0:
	move.l	#$10000,$1C(a6)
	rts
; -------------------------------------------------------------------------

loc_8BBBAA:
	move.w	#$3C,$28(a6)
	move.b	#1,$2C(a6)
	addq.b	#2,$25(a6)

loc_8BBBBA:
	subq.w	#1,$28(a6)
	bne.s	loc_8BBBC4
	addq.b	#2,$25(a6)

loc_8BBBC4:
	subi.l	#$1000,$C(a6)
	rts
; -------------------------------------------------------------------------

loc_8BBBCE:
	subq.w	#7,$C(a6)
	cmpi.w	#$FFD8,$16(a6)
	bgt.s	locret_8BBBDE
	addq.b	#2,$25(a6)

locret_8BBBDE:
	rts
; -------------------------------------------------------------------------

loc_8BBBE0:
	move.b	#$4B,$20(a6)
	move.w	#$200,$3C(a6)
	move.w	#$200,$3E(a6)
	move.w	#$100,$2C(a6)
	clr.w	$26(a6)
	move.b	#2,$10(a6)
	bsr.w	loc_8BBDEE
	move.w	#$A0,d0
	add.w	cam_x_target,d0
	move.w	d0,8(a6)
	addi.w	#$10,$C(a6)
	addq.b	#2,$25(a6)

loc_8BBC1C:
	addi.l	#$5000,$C(a6)
	cmpi.w	#$18,$16(a6)
	bne.s	locret_8BBC40
	move.l	#$10000,$1C(a6)
	moveq	#SFX_METAL_SONIC_DASH,d0
	jsr	PlaySound
	addq.b	#2,$25(a6)

locret_8BBC40:
	rts
; -------------------------------------------------------------------------

loc_8BBC42:
	move.w	a6,byte_FFFBCE
	move.w	#$1961,d0
	jsr	sub_882EE0
	bsr.w	sub_8BBE12
	clr.b	5(a6)
	move.w	#$78,$26(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8BBC64:
	subq.w	#1,$26(a6)
	beq.s	loc_8BBC6C
	rts
; -------------------------------------------------------------------------

loc_8BBC6C:
	moveq	#MUSIC_1c,d0
	jsr	PlayMusic
	clr.l	$18(a6)
	clr.l	$1C(a6)
	moveq	#$FFFFFFD8,d0
	add.w	cam_x_target,d0
	move.w	d0,8(a6)
	clr.w	$A(a6)
	move.w	#$A0,d0
	add.w	cam_y_target,d0
	move.w	d0,$C(a6)
	clr.w	$E(a6)
	move.w	#$120,d0
	add.w	cam_x_target,d0
	move.w	d0,$28(a6)
	move.w	#$28,d0
	add.w	cam_y_target,d0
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
	jsr	AllocateObject
	bmi.s	loc_8BBD28
	move.w	6(a6),6(a0)
	move.b	$24(a6),$24(a0)
	move.b	#$20,$25(a0)

loc_8BBD28:
	addq.b	#2,$25(a6)
	bsr.w	sub_8BBDC8

loc_8BBD30:
	jsr	MoveObject
	move.w	$28(a6),d0
	ext.l	d0
	sub.l	d0,$18(a6)
	bpl.s	loc_8BBD4C
	move.w	#$3C,$28(a6)
	addq.b	#2,$25(a6)

loc_8BBD4C:
	tst.w	$18(a6)
	bgt.s	locret_8BBD56
	bra.w	sub_8BBDC8
; -------------------------------------------------------------------------

locret_8BBD56:
	rts
; -------------------------------------------------------------------------

loc_8BBD58:
	lea	unk_9D3DCE,a0
	move.l	a0,$10(a6)
	move.b	#2,$10(a6)
	move.w	#$1900,$20(a6)
	addq.b	#2,$25(a6)

loc_8BBD72:
	movea.w	byte_FFFBCE,a0
	cmpi.b	#$1E,$25(a0)
	bge.w	sub_8BCAE8
	clr.b	5(a6)
	tst.b	$2C(a0)
	beq.s	locret_8BBDC6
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
	and.w	byte_FFE004,d0
	ror.b	#1,d0
	move.b	d0,5(a6)

locret_8BBDC6:
	rts

; =============== S U B R O U T I N E =======================================


sub_8BBDC8:
	lea	unk_9D3D9A,a0
	lea	unk_9D3D8C,a1
	jsr	sub_9D1F6C
	beq.s	locret_8BBDEC
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	-2(a0),$2C(a6)

locret_8BBDEC:
	rts

; -------------------------------------------------------------------------

loc_8BBDEE:
	lea	unk_9D3D28,a0
	lea	unk_9D3D12,a1
	jsr	sub_9D1F6C
	scs	d1
	beq.s	locret_8BBE10
	move.b	$10(a6),d2
	move.l	a0,$10(a6)
	move.b	d2,$10(a6)

locret_8BBE10:
	rts

; =============== S U B R O U T I N E =======================================


sub_8BBE12:
	lea	unk_9D3C5E,a0
	move.w	#$60,d0
	moveq	#$20,d1
	bra.w	sub_8B4B36

; -------------------------------------------------------------------------

loc_8BBE22:
	moveq	#8,d7
	lea	unk_8BBE2C(pc),a5
	bra.w	loc_8BB278
; -------------------------------------------------------------------------
unk_8BBE2C:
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

; =============== S U B R O U T I N E =======================================


sub_8BBE50:
	andi.b	#$FE,$25(a6)
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BBE64(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8BBE64:
	dc.w	loc_8BBEE0-*
	dc.w	loc_8BBF2A-*
	dc.w	loc_8BBF76-*
	dc.w	loc_8BBEB8-*
	dc.w	loc_8BBE70-*
	dc.w	loc_8BBE94-*
; -------------------------------------------------------------------------

loc_8BBE70:
	movea.w	word_FFFBD6,a0
	movea.w	byte_FFFBD8,a1
	cmpi.b	#$14,$24(a6)
	beq.s	loc_8BBE82
	exg.l	a0,a1

loc_8BBE82:
	ori.b	#$80,5(a0)
	addq.b	#2,$25(a6)
	ori.b	#1,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8BBE94:
	cmpi.b	#$14,$24(a6)
	bne.s	loc_8BBEAC
	clr.w	word_FFFBD2
	addq.b	#6,$24(a6)
	clr.b	$25(a6)
	bra.w	loc_8BBEE0
; -------------------------------------------------------------------------

loc_8BBEAC:
	clr.w	byte_FFFBD4
	clr.b	byte_FFFBDF
	bra.w	sub_8BCAE8
; -------------------------------------------------------------------------

loc_8BBEB8:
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
; -------------------------------------------------------------------------

loc_8BBEE0:
	
	cmpi.b	#$14,$24(a6)
	beq.s	loc_8BBEF2
	move.w	a6,byte_FFFBD4
	movea.w	byte_FFFBD8,a0
	bra.s	loc_8BBEFA
; -------------------------------------------------------------------------

loc_8BBEF2:
	move.w	a6,word_FFFBD2
	movea.w	word_FFFBD6,a0

loc_8BBEFA:
	bsr.w	sub_8BC3CE
	clr.l	$18(a6)
	clr.l	$1C(a6)
	move.l	#$C0000000,$18(a6)
	move.b	#1,$10(a6)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	ori.b	#1,$25(a6)
	moveq	#SFX_62,d0
	jmp	PlaySound
; -------------------------------------------------------------------------

loc_8BBF2A:
	cmpi.b	#$14,$24(a6)
	beq.s	loc_8BBF38
	tst.w	word_FFFBD2
	bne.s	locret_8BBF74

loc_8BBF38:
	movea.w	word_FFFBD6,a0
	movea.w	byte_FFFBD8,a1
	cmpi.b	#$14,$24(a6)
	beq.s	loc_8BBF4A
	exg.l	a0,a1

loc_8BBF4A:
	andi.b	#$7F,5(a0)
	move.b	#$80,5(a6)
	subi.l	#$6000,$1C(a6)
	cmpi.w	#$FFE8,$1C(a6)
	bne.s	locret_8BBF74
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
	ori.b	#1,$25(a6)

locret_8BBF74:
	rts
; -------------------------------------------------------------------------

loc_8BBF76:
	cmpi.b	#$14,$24(a6)
	bne.s	loc_8BBFA6
	addq.w	#2,$26(a6)
	move.w	$26(a6),d2
	jsr	CalcSine
	asr.w	#4,d1
	move.w	d1,$1A(a6)
	cmpi.w	#$180,$26(a6)
	bne.s	locret_8BBFA4
	addq.b	#2,$25(a6)
	ori.b	#1,$25(a6)

locret_8BBFA4:
	rts
; -------------------------------------------------------------------------

loc_8BBFA6:
	subq.w	#2,$26(a6)
	move.w	$26(a6),d2
	jsr	CalcSine
	asr.w	#4,d1
	move.w	d1,$1A(a6)
	cmpi.b	#0,$27(a6)
	bne.s	locret_8BBFCC
	addq.b	#2,$25(a6)
	ori.b	#1,$25(a6)

locret_8BBFCC:
	rts

; =============== S U B R O U T I N E =======================================


sub_8BBFCE:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BBFDC(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8BBFDC:
	dc.w	loc_8BC062-*
	dc.w	loc_8BC0BA-*
	dc.w	loc_8BC0FC-*
	dc.w	loc_8BBFFC-*
	dc.w	loc_8BBFE6-*
; -------------------------------------------------------------------------

loc_8BBFE6:
	cmpi.b	#$1E,$24(a6)
	beq.s	loc_8BBFF8
	addq.b	#6,$24(a6)
	clr.b	$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8BBFF8:
	bra.w	sub_8BCAE8
; -------------------------------------------------------------------------

loc_8BBFFC:
	move.b	$24(a6),d0
	subq.b	#2,d0
	movea.w	2(a6),a0
	cmp.b	$24(a0),d0
	bne.s	loc_8BC010
	movea.w	2(a0),a0

loc_8BC010:
	movea.w	$2A(a6),a1
	move.l	8(a1),d0
	move.l	$18(a1),d1
	move.l	$C(a1),d2
	move.l	$1C(a1),d3
	move.w	$26(a6),d4
	asr.w	#4,d4
	subq.w	#1,d4

loc_8BC02C:
	add.l	d1,d0
	add.l	d3,d2
	dbf	d4,loc_8BC02C
	move.l	d0,8(a6)
	move.l	d2,$C(a6)
	move.l	$18(a1),d0
	bmi.s	loc_8BC044
	neg.l	d0

loc_8BC044:
	asl.l	#3,d0
	swap	d0
	move.w	$28(a6),d1
	muls.w	d1,d0
	asr.w	#7,d0
	add.w	d0,$C(a6)
	btst	#0,$25(a1)
	beq.s	locret_8BC060
	addq.b	#2,$25(a6)

locret_8BC060:
	rts
; -------------------------------------------------------------------------

loc_8BC062:
	move.b	$24(a6),d0
	subq.b	#2,d0
	movea.w	2(a6),a0
	cmp.b	$24(a0),d0
	bne.s	loc_8BC076
	movea.w	2(a0),a0

loc_8BC076:
	bsr.w	sub_8BC3CE
	clr.l	$1C(a6)
	movea.w	word_FFFBD2,a0
	movea.w	byte_FFFBD4,a1
	cmpi.b	#$18,$24(a6)
	beq.s	loc_8BC090
	exg.l	a0,a1

loc_8BC090:
	move.w	a0,$2A(a6)
	movea.w	(a0),a0
	moveq	#$10,d2

loc_8BC098:
	movea.w	(a0),a0
	cmpa.w	a6,a0
	beq.s	loc_8BC0A4
	addi.w	#$10,d2
	bra.s	loc_8BC098
; -------------------------------------------------------------------------

loc_8BC0A4:
	move.w	d2,$26(a6)
	jsr	CalcSine
	asr.w	#8,d1
	move.w	d1,$28(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8BC0BA:
	movea.w	$2A(a6),a1
	move.b	5(a1),5(a6)
	bpl.s	locret_8BC0FA
	move.b	$24(a6),d0
	subq.b	#2,d0
	movea.w	2(a6),a0
	cmp.b	$24(a0),d0
	bne.s	loc_8BC0DA
	movea.w	2(a0),a0

loc_8BC0DA:
	move.l	8(a0),8(a6)
	move.l	$C(a0),$C(a6)
	move.l	$1C(a1),d0
	add.l	d0,$C(a6)
	btst	#0,$25(a1)
	beq.s	locret_8BC0FA
	addq.b	#2,$25(a6)

locret_8BC0FA:
	rts
; -------------------------------------------------------------------------

loc_8BC0FC:
	move.b	$24(a6),d0
	subq.b	#2,d0
	movea.w	2(a6),a0
	cmp.b	$24(a0),d0
	bne.s	loc_8BC110
	movea.w	2(a0),a0

loc_8BC110:
	move.w	$18(a0),d2
	movea.w	$2A(a6),a1
	add.w	$1A(a1),d2
	move.w	d2,$18(a6)
	bsr.s	sub_8BC136
	btst	#0,$25(a1)
	beq.s	locret_8BC134
	addq.b	#2,$25(a6)
	move.b	#1,$10(a6)

locret_8BC134:
	rts

; =============== S U B R O U T I N E =======================================


sub_8BC136:
	move.b	$18(a6),d2
	jsr	CalcSine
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


; =============== S U B R O U T I N E =======================================


sub_8BC16A:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BC178(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8BC178:
	dc.w	loc_8BC31E-*
	dc.w	loc_8BC380-*
	dc.w	loc_8BC3BC-*
	dc.w	sub_8BC1AC-*
	dc.w	sub_8BC1FC-*
	dc.w	sub_8BC228-*
	dc.w	loc_8BC28A-*
	dc.w	sub_8BC2F4-*
	dc.w	loc_8BC18C-*
	dc.w	nullsub_17-*
; -------------------------------------------------------------------------

loc_8BC18C:
	movea.w	$2A(a6),a1
	btst	#0,$25(a1)
	beq.s	nullsub_17
	cmpi.b	#$1C,$24(a6)
	beq.w	sub_8BCAE8
	addq.b	#6,$24(a6)
	clr.b	$25(a6)

; =============== S U B R O U T I N E =======================================


nullsub_17:
	
	rts


; =============== S U B R O U T I N E =======================================


sub_8BC1AC:
	move.b	#1,$10(a6)
	movea.w	$2A(a6),a0
	move.w	8(a0),d1
	move.w	#$FF1C,d0
	cmpi.b	#$1C,$24(a6)
	bne.s	loc_8BC1C8
	neg.w	d0

loc_8BC1C8:
	add.w	d1,d0
	sub.w	8(a6),d0
	swap	d0
	clr.w	d0
	asr.l	#5,d0
	move.l	d0,$18(a6)
	moveq	#0,d0
	move.w	#$BC,d0
	add.w	cam_y_target,d0
	sub.w	$C(a6),d0
	add.w	d0,d0
	moveq	#$A,d1
	swap	d0
	asr.l	d1,d0
	move.l	d0,$2E(a6)
	clr.l	$1C(a6)
	addq.b	#2,$25(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8BC1FC:
	cmpi.w	#$BC,$16(a6)
	blt.s	loc_8BC216
	addq.b	#2,$25(a6)
	bsr.w	sub_8BB3E4
	moveq	#SFX_BOSS_HIT,d0
	jsr	PlaySound
	rts
; -------------------------------------------------------------------------

loc_8BC216:
	jsr	MoveObject
	move.l	$2E(a6),d0
	add.l	d0,$1C(a6)
	bra.w	sub_8BB3E4


; =============== S U B R O U T I N E =======================================


sub_8BC228:
	move.w	#$BC,d0
	add.w	cam_y_target,d0
	move.w	d0,$C(a6)
	move.w	d0,$26(a6)
	clr.w	$E(a6)
	movea.w	$2A(a6),a0
	move.w	8(a0),8(a6)
	move.w	#$E4,d0
	cmpi.b	#$16,$24(a6)
	bne.s	loc_8BC254
	neg.w	d0

loc_8BC254:
	add.w	d0,8(a6)
	clr.w	$A(a6)
	move.l	#$260000,d0
	cmpi.b	#$1C,$24(a6)
	bne.s	loc_8BC26C
	neg.l	d0

loc_8BC26C:
	moveq	#4,d1
	asr.l	d1,d0
	move.l	d0,$18(a6)
	move.l	#$FF240000,d0
	asr.l	d1,d0
	move.l	d0,$1C(a6)
	asr.l	d1,d0
	move.l	d0,$2E(a6)
	addq.b	#2,$25(a6)

loc_8BC28A:
	jsr	MoveObject
	bsr.w	sub_8BB3E4
	move.l	$2E(a6),d0
	sub.l	d0,$1C(a6)
	bmi.s	loc_8BC2B4
	move.w	$C(a6),d0
	sub.w	$26(a6),d0
	blt.s	loc_8BC2B4
	neg.l	$1C(a6)
	moveq	#SFX_BOSS_HIT,d0
	jsr	PlaySound

loc_8BC2B4:
	movea.w	$2A(a6),a1
	cmpi.b	#$1C,$24(a6)
	beq.s	loc_8BC2DA
	move.w	8(a6),d0
	sub.w	8(a1),d0
	bmi.s	locret_8BC2D8
	move.w	8(a1),8(a6)
	clr.l	$18(a6)
	addq.b	#2,$25(a6)

locret_8BC2D8:
	rts
; -------------------------------------------------------------------------

loc_8BC2DA:
	move.w	8(a6),d0
	sub.w	8(a1),d0
	bpl.s	locret_8BC2F2
	move.w	8(a1),8(a6)
	clr.l	$18(a6)
	addq.b	#2,$25(a6)

locret_8BC2F2:
	rts


; =============== S U B R O U T I N E =======================================


sub_8BC2F4:
	jsr	MoveObject
	bsr.w	sub_8BB3E4
	move.l	$2E(a6),d0
	sub.l	d0,$1C(a6)
	movea.w	$2A(a6),a1
	move.w	$C(a6),d0
	sub.w	$C(a1),d0
	blt.s	locret_8BC31C
	addq.b	#2,$25(a1)
	addq.b	#2,$25(a6)

locret_8BC31C:
	rts

; -------------------------------------------------------------------------

loc_8BC31E:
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
	lea	unk_9D3E36,a1
	move.l	a1,$10(a6)
	move.b	#2,$10(a6)
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	move.w	#$5A00,$20(a6)
	clr.l	$1C(a6)
	addq.b	#2,$25(a6)
	cmpi.b	#$1C,$24(a6)
	beq.s	loc_8BC378
	move.w	word_FFFBD2,$2A(a6)
	rts
; -------------------------------------------------------------------------

loc_8BC378:
	move.w	byte_FFFBD4,$2A(a6)
	rts
; -------------------------------------------------------------------------

loc_8BC380:
	movea.w	$2A(a6),a1
	move.b	5(a1),5(a6)
	bpl.s	locret_8BC3BA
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
	beq.s	locret_8BC3BA
	addq.b	#2,$25(a6)

locret_8BC3BA:
	rts
; -------------------------------------------------------------------------

loc_8BC3BC:
	movea.w	(a6),a0
	movea.w	(a0),a0
	movea.w	(a0),a0
	movea.w	(a0),a0
	movea.w	(a0),a0
	movea.w	(a0),a0
	movea.w	(a0),a0
	bra.w	loc_8BC110

; =============== S U B R O U T I N E =======================================


sub_8BC3CE:
	move.w	8(a0),8(a6)
	move.w	$C(a0),$C(a6)
	move.l	$18(a0),$18(a6)
	move.w	#$C0C,$22(a6)
	lea	unk_9D3E3E,a1
	move.l	a1,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	move.w	#$5A00,$20(a6)
	rts

; -------------------------------------------------------------------------

loc_8BC40A:
	moveq	#7,d7
	lea	unk_8BC414(pc),a5
	bra.w	loc_8BB278
; -------------------------------------------------------------------------
unk_8BC414:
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

; =============== S U B R O U T I N E =======================================


sub_8BC434:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BC442(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8BC442:
	dc.w	loc_8BC44E-*
	dc.w	loc_8BC480-*
	dc.w	loc_8BC4D0-*
	dc.w	loc_8BC4F4-*
	dc.w	loc_8BC4F8-*
	dc.w	loc_8BC516-*
; -------------------------------------------------------------------------

loc_8BC44E:
	tst.b	byte_FFFBDE
	beq.s	loc_8BC456
	rts
; -------------------------------------------------------------------------

loc_8BC456:
	move.w	a6,word_FFFBD2
	bsr.w	sub_8BC6C4
	moveq	#SFX_61,d0
	jsr	PlaySound
	move.w	#1,$20(a6)
	move.w	#$48,$28(a6)
	move.w	camera_x,d0
	addi.w	#$130,d0
	move.w	d0,8(a6)
	bra.s	loc_8BC4A2
; -------------------------------------------------------------------------

loc_8BC480:
	tst.b	byte_FFFBDE
	beq.s	loc_8BC488
	rts
; -------------------------------------------------------------------------

loc_8BC488:
	move.w	a6,byte_FFFBD4
	clr.w	$20(a6)
	move.w	#0,$28(a6)
	move.w	camera_x,d0
	addi.w	#$10,d0
	move.w	d0,8(a6)

loc_8BC4A2:
	move.w	camera_y,d0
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
; -------------------------------------------------------------------------

loc_8BC4D0:
	addq.w	#2,$1A(a6)
	cmpi.w	#$E0,$1A(a6)
	bne.s	loc_8BC4E0
	addq.b	#2,$25(a6)

loc_8BC4E0:
	move.w	$18(a6),d0
	sub.w	$1A(a6),d0
	move.w	d0,$C(a6)
	bsr.w	sub_8BC65C
	bra.w	loc_8BC52E
; -------------------------------------------------------------------------

loc_8BC4F4:
	bra.w	sub_8BC65C
; -------------------------------------------------------------------------

loc_8BC4F8:
	subq.w	#2,$1A(a6)
	bne.s	loc_8BC502
	addq.b	#2,$25(a6)

loc_8BC502:
	move.w	$18(a6),d0
	sub.w	$1A(a6),d0
	move.w	d0,$C(a6)
	bsr.w	sub_8BC65C
	bra.w	loc_8BC52E
; -------------------------------------------------------------------------

loc_8BC516:
	bsr.w	sub_8BC6AE
	moveq	#1,d0
	and.w	$20(a6),d0
	move.b	byte_8BC52C(pc,d0.w),d0
	and.b	d0,byte_FFFBDF
	bra.w	sub_8BCAE8
; -------------------------------------------------------------------------
byte_8BC52C:
	dc.b	$55
	dc.b	$AA
; -------------------------------------------------------------------------

loc_8BC52E:
	lea	camera_x,a1
	lea	word_FFFBE2,a5
	tst.w	$28(a6)
	bne.s	loc_8BC540
	adda.w	#$20,a5

loc_8BC540:
	move.w	$10(a1),d0
	add.w	$1A(a6),d0
	lea	word_FFC71E,a0
	adda.w	$28(a6),a0
	move.w	(a0),d1
	move.w	d0,(a0)
	move.w	d0,4(a0)
	move.w	d0,d2
	eor.w	d1,d2
	btst	#4,d2
	bne.s	loc_8BC566
	clr.l	(a5)
	rts
; -------------------------------------------------------------------------

loc_8BC566:
	cmp.w	d1,d0
	ble.s	loc_8BC56E
	addi.w	#$F0,d0

loc_8BC56E:
	move.w	8(a6),d1
	subi.w	#$10,d1
	exg.l	d0,d1
	move.w	d0,d6
	move.w	d1,d7
	jsr	sub_8F4F0A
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
	bsr.s	sub_8BC5BE
	move.w	d6,d0
	move.w	d7,d1
	addi.w	#$10,d0
	lea	$10(a5),a5

; =============== S U B R O U T I N E =======================================


sub_8BC5BE:
	jsr	sub_8F5458
	move.w	(a0),d1
	andi.w	#$3FF,d1
	asl.w	#3,d1
	lea	(a4,d1.w),a3
	moveq	#$C,d0
	and.b	(a0),d0
	jmp	loc_8BC5D8(pc,d0.w)
; -------------------------------------------------------------------------

loc_8BC5D8:
	bra.w	loc_8BC5E8
; -------------------------------------------------------------------------
	bra.w	loc_8BC5F0
; -------------------------------------------------------------------------
	bra.w	loc_8BC614
; -------------------------------------------------------------------------
	bra.w	loc_8BC638
; -------------------------------------------------------------------------

loc_8BC5E8:
	move.l	(a3)+,(a5)
	move.l	(a3),8(a5)
	rts
; -------------------------------------------------------------------------

loc_8BC5F0:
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
; -------------------------------------------------------------------------

loc_8BC614:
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
; -------------------------------------------------------------------------

loc_8BC638:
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


; =============== S U B R O U T I N E =======================================


sub_8BC65C:
	movea.w	p1_object,a0
	bsr.s	loc_8BC666
	movea.w	p2_object,a0


loc_8BC666:
	moveq	#3,d0
	jsr	sub_88F980
	beq.s	locret_8BC6AC
	move.w	$C(a6),d0
	moveq	#0,d1
	move.b	$23(a6),d1
	sub.w	d1,d0
	move.b	$23(a0),d1
	add.w	d1,d1
	sub.w	d1,d0
	sub.w	camera_y,d0
	bpl.s	locret_8BC6AC
	moveq	#4,d0
	swap	d0
	cmpi.w	#$A0,$14(a0)
	blt.s	loc_8BC698
	neg.l	d0

loc_8BC698:
	moveq	#0,d1
	pea	(a0)
	jsr	sub_88FB26
	movea.l	(sp)+,a0
	moveq	#1,d0
	jmp	sub_88FBB2
; -------------------------------------------------------------------------

locret_8BC6AC:
	rts

; =============== S U B R O U T I N E =======================================


sub_8BC6AE:
	lea	camera_x,a0
	bclr	#0,$3F(a0)
	move.w	#$104,$1E(a0)
	clr.l	dword_FFFDC6
	rts


; =============== S U B R O U T I N E =======================================


sub_8BC6C4:
	lea	word_FFC71E,a0
	move.w	camera_y,d0
	swap	d0
	move.w	word_FFC22E,d0
	moveq	#$13,d1

loc_8BC6D4:
	move.l	d0,(a0)+
	dbf	d1,loc_8BC6D4
	lea	camera_x,a0
	bset	#0,$3F(a0)
	move.w	#$10C,$1E(a0)
	lea	word_FFFBE2,a0
	moveq	#7,d0

loc_8BC6F0:
	clr.l	(a0)+
	clr.l	(a0)+
	dbf	d0,loc_8BC6F0
	lea	sub_8BC702(pc),a0
	move.l	a0,dword_FFFDC6
	rts


; =============== S U B R O U T I N E =======================================


sub_8BC702:
	lea	word_FFFBE2,a0
	lea	VDP_DATA,a1
	lea	VDP_CTRL,a2
	moveq	#7,d0

loc_8BC714:
	tst.l	(a0)
	beq.s	loc_8BC720
	move.l	(a0)+,(a2)
	move.l	(a0)+,(a1)
	dbf	d0,loc_8BC714

loc_8BC720:
	clr.l	word_FFFBE2
	rts


; =============== S U B R O U T I N E =======================================


sub_8BC726:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BC734(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8BC734:
	dc.w	loc_8BC740-*
	dc.w	loc_8BC7A0-*
	dc.w	loc_8BC7CE-*
	dc.w	loc_8BC7D2-*
	dc.w	loc_8BC7DC-*
	dc.w	loc_8BC7FA-*
; -------------------------------------------------------------------------

loc_8BC740:
	clr.b	5(a6)
	movea.w	2(a6),a0
	cmpi.b	#6,$25(a0)
	bne.s	locret_8BC79E
	movea.w	2(a6),a0
	move.w	8(a0),8(a6)
	move.w	camera_y,d0
	addi.w	#$60,d0
	move.w	d0,$C(a6)
	move.w	$20(a0),$20(a6)
	move.b	#$11,$20(a6)
	move.w	#$D60,$22(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	lea	unk_8BC806(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$10,$26(a6)
	ori.b	#$80,5(a6)
	addq.b	#2,$25(a6)

locret_8BC79E:
	rts
; -------------------------------------------------------------------------

loc_8BC7A0:
	subq.w	#1,$26(a6)
	bne.s	loc_8BC7AA
	addq.b	#2,$25(a6)

loc_8BC7AA:
	moveq	#1,d0
	btst	#0,$21(a6)
	beq.s	loc_8BC7B6
	neg.w	d0

loc_8BC7B6:
	add.w	d0,8(a6)
	tst.w	d0
	bpl.s	loc_8BC7CE
	moveq	#$FFFFFFF7,d0
	and.b	$27(a6),d0
	bne.s	loc_8BC7CE
	moveq	#SFX_MIGHTY_WALL_JUMP,d0
	jsr	PlaySound

loc_8BC7CE:
	
	bra.w	sub_8BB3E4
; -------------------------------------------------------------------------

loc_8BC7D2:
	move.w	#$10,$26(a6)
	addq.b	#2,$25(a6)

loc_8BC7DC:
	subq.w	#1,$26(a6)
	bne.s	loc_8BC7E6
	addq.b	#2,$25(a6)

loc_8BC7E6:
	moveq	#$FFFFFFFF,d0
	btst	#0,$21(a6)
	beq.s	loc_8BC7F2
	neg.w	d0

loc_8BC7F2:
	add.w	d0,8(a6)
	bra.w	sub_8BB3E4
; -------------------------------------------------------------------------

loc_8BC7FA:
	movea.w	2(a6),a0
	addq.b	#2,$25(a0)
	bra.w	sub_8BCAE8
; -------------------------------------------------------------------------
unk_8BC806:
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

; =============== S U B R O U T I N E =======================================


sub_8BC81E:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BC82C(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8BC82C:
	dc.w	loc_8BC840-*
	dc.w	sub_8BC8B6-*
	dc.w	sub_8BC8D6-*
	dc.w	sub_8BC8F8-*
	dc.w	sub_8BC940-*
	dc.w	sub_8BC8B6-*
	dc.w	sub_8BC8D6-*
	dc.w	sub_8BC8F8-*
	dc.w	sub_8BC940-*
	dc.w	loc_8BC960-*
; -------------------------------------------------------------------------

loc_8BC840:
	clr.b	5(a6)
	movea.w	2(a6),a0
	cmpi.b	#4,$25(a0)
	beq.s	loc_8BC852
	rts
; -------------------------------------------------------------------------

loc_8BC852:
	move.w	#$E0,d0
	add.w	cam_y_target,d0
	move.w	d0,$C(a6)
	lea	unk_8BC96C(pc),a0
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
	movem.w	word_8BC8AE(pc,d0.w),d1-d2
	add.w	cam_x_target,d1
	move.w	d1,8(a6)
	move.w	d2,$18(a6)
	clr.w	$26(a6)
	move.w	#$7FFF,$16(a6)
	move.w	#$C0C,$22(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------
word_8BC8AE:
	dc.w	$B0
	dc.w	4
	dc.w	$90
	dc.w	$FFFC

; =============== S U B R O U T I N E =======================================


sub_8BC8B6:
	cmpi.w	#$B0,$16(a6)
	bgt.s	loc_8BC8CA
	move.b	#$80,5(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8BC8CA:
	subq.w	#1,$C(a6)
	bchg	#7,5(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8BC8D6:
	subq.w	#1,$26(a6)
	bpl.s	loc_8BC8E2
	move.w	#$1E,$26(a6)

loc_8BC8E2:
	bne.s	locret_8BC8F6
	addq.b	#2,$25(a6)
	tst.w	$18(a6)
	bpl.s	locret_8BC8F6
	moveq	#SFX_TELEPORT,d0
	jsr	PlaySound

locret_8BC8F6:
	rts


; =============== S U B R O U T I N E =======================================


sub_8BC8F8:
	move.w	$18(a6),d0
	bmi.s	loc_8BC910
	cmpi.w	#$104,$14(a6)
	blt.s	loc_8BC922
	neg.w	$18(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8BC910:
	cmpi.w	#$3C,$14(a6)
	bgt.s	loc_8BC922
	neg.w	$18(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8BC922:
	add.w	d0,8(a6)
	moveq	#3,d0
	movea.w	p1_object,a0
	jsr	sub_88F980
	moveq	#3,d0
	movea.w	p2_object,a0
	jmp	sub_88F980

; -------------------------------------------------------------------------
	rts

; =============== S U B R O U T I N E =======================================


sub_8BC940:
	cmpi.w	#$D0,$16(a6)
	blt.s	loc_8BC954
	bchg	#0,$21(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8BC954:
	addq.w	#1,$C(a6)
	bchg	#7,5(a6)
	rts

; -------------------------------------------------------------------------

loc_8BC960:
	movea.w	2(a6),a0
	addq.b	#2,$25(a0)
	bra.w	sub_8BCAE8
; -------------------------------------------------------------------------
unk_8BC96C:
	dc.b	0
	dc.b	0
	dc.b	8
	dc.b	$81

; =============== S U B R O U T I N E =======================================


sub_8BC970:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BC97E(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8BC97E:
	dc.w	sub_8BC9DC-*
	dc.w	sub_8BC9DC-*
	dc.w	sub_8BC9DC-*
	dc.w	sub_8BC9DC-*
	dc.w	sub_8BC9DC-*
	dc.w	sub_8BC9DC-*
	dc.w	sub_8BC9DC-*
	dc.w	sub_8BC9DC-*
	dc.w	sub_8BC9DC-*
	dc.w	sub_8BC9DC-*
	dc.w	sub_8BC9DC-*
	dc.w	sub_8BC9DC-*
	dc.w	sub_8BC9DC-*
	dc.w	sub_8BC9DC-*
	dc.w	sub_8BC9DC-*
	dc.w	sub_8BC9DC-*
	dc.w	sub_8BC9DC-*
	dc.w	sub_8BC9DC-*
	dc.w	sub_8BC9DC-*
	dc.w	sub_8BC9DC-*
	dc.w	loc_8BCA34-*
	dc.w	loc_8BCA56-*

; =============== S U B R O U T I N E =======================================


sub_8BC9AA:
	lea	word_FFFBE2,a0
	lea	VDP_DATA,a1
	lea	4(a1),a2
	moveq	#$13,d7
	move.w	word_FFC1F8,d6
	move.w	#$80,d5
	moveq	#0,d4

loc_8BC9C4:
	move.w	(a0)+,d0
	beq.s	loc_8BC9D6
	move.w	d0,(a2)
	move.w	d6,(a2)
	move.l	d4,(a1)
	add.w	d5,d0
	move.w	d0,(a2)
	move.w	d6,(a2)
	move.l	d4,(a1)

loc_8BC9D6:
	dbf	d7,loc_8BC9C4
	rts


; =============== S U B R O U T I N E =======================================


sub_8BC9DC:
	move.w	d0,$26(a6)
	bne.s	loc_8BC9EE
	bsr.w	sub_8BC6C4
	lea	sub_8BC9AA(pc),a0
	move.l	a0,dword_FFFDC6

loc_8BC9EE:
	clr.w	4(a6)
	move.w	#$1018,$22(a6)
	move.w	$26(a6),d7
	move.w	d7,d1
	lsl.w	#3,d1
	addq.w	#8,d1
	add.w	camera_x,d1
	move.w	d1,8(a6)
	move.l	#$D00000,d1
	move.l	d1,$C(a6)
	clr.l	$28(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	jsr	sub_8905FA
	andi.w	#$1F,d0
	move.w	d0,$2C(a6)
	move.b	#$28,$25(a6)

loc_8BCA34:
	subq.w	#1,$2C(a6)
	bpl.s	loc_8BCA54
	addq.b	#2,$25(a6)
	clr.l	byte_FFE1AA
	cmpi.w	#$14,$26(a6)
	bne.s	loc_8BCA54
	movea.w	byte_FFFBC2,a0
	move.b	#$10,$25(a0)

loc_8BCA54:
	bra.s	loc_8BCAAE
; -------------------------------------------------------------------------

loc_8BCA56:
	move.l	$1C(a6),d0
	cmpi.w	#5,$1C(a6)
	bge.s	loc_8BCA6A
	addi.l	#$1000,$1C(a6)

loc_8BCA6A:
	cmpi.w	#$110,$28(a6)
	bgt.s	loc_8BCAAE
	add.l	d0,$C(a6)
	move.l	$28(a6),d1
	move.l	d1,d2
	sub.l	d0,d1
	move.l	d1,$28(a6)
	move.w	$26(a6),d0
	lea	word_FFFBE2,a2
	clr.w	(a2,d0.w)
	add.w	d0,d0
	swap	d1
	move.w	d1,d3
	add.w	camera_y,d3
	lea	word_FFC71E,a0
	move.w	d3,(a0,d0.w)
	swap	d2
	eor.w	d2,d1
	btst	#3,d1
	beq.s	loc_8BCAAE
	bsr.w	sub_8BCAC8

loc_8BCAAE:
	movea.w	p1_object,a0
	moveq	#3,d0
	jsr	sub_88F980
	movea.w	p2_object,a0
	moveq	#3,d0
	jmp	sub_88F980

; -------------------------------------------------------------------------
	rts

; =============== S U B R O U T I N E =======================================


sub_8BCAC8:
	lea	camera_x,a1
	move.w	8(a6),d0
	move.w	$10(a1),d1
	add.w	$28(a6),d1
	jsr	sub_8F4F0A
	move.w	$26(a6),d3
	move.w	d2,(a2,d3.w)
	rts


; =============== S U B R O U T I N E =======================================


sub_8BCAE8:
	jsr	DeleteObject
	rts

; -------------------------------------------------------------------------

loc_8BCAF0:
	bsr.w	sub_8BB1F0
	beq.s	sub_8BCAE8
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BCB04(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8BCB04:
	dc.w	loc_8BCB0A-*
	dc.w	loc_8BCB22-*
	dc.w	loc_8BCB4E-*
; -------------------------------------------------------------------------

loc_8BCB0A:
	clr.w	4(a6)
	move.l	#$1050000,$30(a6)
	move.l	#unk_9D3F66,$34(a6)
	addq.b	#2,$25(a6)

loc_8BCB22:
	lea	word_FFFBC4,a0
	moveq	#0,d0
	moveq	#4,d1

loc_8BCB2A:
	tst.w	(a0)+
	bpl.s	loc_8BCB30
	addq.b	#1,d0

loc_8BCB30:
	dbf	d1,loc_8BCB2A
	cmpi.b	#3,d0
	bgt.s	loc_8BCB4E
	move.l	#$1020000,$30(a6)
	move.l	#unk_9D3F8C,$34(a6)
	addq.b	#2,$25(a6)

loc_8BCB4E:
	
	lea	$30(a6),a0
	subq.b	#1,(a0)
	bne.s	locret_8BCB80
	move.b	1(a0),(a0)
	move.w	2(a0),d0
	movea.l	4(a0),a1
	moveq	#0,d1

loc_8BCB64:
	move.b	(a1,d0.w),d1
	bpl.s	loc_8BCB72
	clr.w	d0
	move.w	d0,2(a0)
	bra.s	loc_8BCB64
; -------------------------------------------------------------------------

loc_8BCB72:
	swap	d1
	move.b	1(a1,d0.w),d1
	move.l	d1,md_palette+$1C
	addq.w	#2,2(a0)

locret_8BCB80:
	rts

; =============== S U B R O U T I N E =======================================

