; Read-only source excerpt for porting; NOT included in the engine build.
off_8B639C:
	dc.w	loc_8B63DA-*
	dc.w	loc_8B6610-*
	dc.w	sub_8B6B1A-*
	dc.w	sub_8B6C10-*
	dc.w	sub_8B6CD4-*
	dc.w	loc_8B6F48-*
	dc.w	sub_8B70E0-*
	dc.w	sub_8B7144-*
	dc.w	sub_8B73EA-*
	dc.w	sub_8B7360-*
	dc.w	sub_8B749E-*
	dc.w	sub_8B74F2-*
	dc.w	sub_8B762A-*
	dc.w	sub_8B759A-*
	dc.w	sub_8B773A-*
	dc.w	sub_8B7908-*
	dc.w	sub_8B7A0E-*
	dc.w	sub_8B7B0A-*
	dc.w	sub_8B7B0A-*
	dc.w	sub_8B7B12-*
	dc.w	sub_8B7FE4-*
	dc.w	sub_8B7D22-*
	dc.w	sub_8B7C4E-*
	dc.w	sub_8B8306-*
	dc.w	sub_8B835E-*
	dc.w	sub_8B8492-*
	dc.w	sub_8B85D0-*
	dc.w	sub_8B8764-*
	dc.w	sub_8B87A8-*
	dc.w	sub_8B83FE-*
	dc.w	sub_8B8828-*
; -------------------------------------------------------------------------

loc_8B63DA:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B63E8(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8B63E8:
	dc.w	loc_8B63FA-*
	dc.w	loc_8B6468-*
	dc.w	loc_8B6470-*
	dc.w	loc_8B6478-*
	dc.w	loc_8B64DA-*
	dc.w	loc_8B64EC-*
	dc.w	loc_8B6508-*
	dc.w	loc_8B64C8-*
	dc.w	loc_8B64A0-*
; -------------------------------------------------------------------------

loc_8B63FA:
	move.w	a6,word_FFFBC0
	move.w	cam_x_target,d0
	addi.w	#$A0,d0
	move.w	d0,8(a6)
	move.w	cam_y_target,d0
	addi.w	#$30,d0
	move.w	d0,$C(a6)
	clr.w	4(a6)
	clr.w	$26(a6)
	clr.l	byte_FFFBC2
	clr.l	word_FFFBC6
	clr.w	byte_FFFBD4
	move.w	#$78,word_FFFBD6
	move.w	#8,word_FFFBD2
	bsr.w	sub_8B70B0
	lea	obj_pool_head_3,a0

loc_8B643E:
	move.w	0(a0),d0
	beq.s	loc_8B645C
	movea.w	d0,a0
	cmpi.b	#$58,6(a0)
	bne.s	loc_8B645A
	cmpi.b	#$24,$24(a0)
	bne.s	loc_8B645A
	move.w	a0,byte_FFFBD8

loc_8B645A:
	bra.s	loc_8B643E
; -------------------------------------------------------------------------

loc_8B645C:
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	bra.w	sub_8B4B6C
; -------------------------------------------------------------------------

loc_8B6468:
	addq.b	#2,$25(a6)
	bra.w	loc_8B65D8
; -------------------------------------------------------------------------

loc_8B6470:
	addq.b	#2,$25(a6)
	bra.w	loc_8B887C
; -------------------------------------------------------------------------

loc_8B6478:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8B649E
	move.w	6(a6),6(a0)
	move.w	#$3400,$24(a0)
	bsr.w	sub_8B657A
	bsr.w	sub_8B6548
	bsr.w	sub_8B6514
	addq.b	#2,$25(a6)

locret_8B649E:
	rts
; -------------------------------------------------------------------------

loc_8B64A0:
	tst.w	(a6)
	bne.s	locret_8B64C6
	subq.w	#1,$26(a6)
	bpl.s	loc_8B64B0
	move.w	#$B4,$26(a6)

loc_8B64B0:
	bne.s	locret_8B64C6
	addi.l	#$2710,score
	jsr	sub_891058
	jsr	DeleteObject

locret_8B64C6:
	rts
; -------------------------------------------------------------------------

loc_8B64C8:
	bclr	#7,$29(a6)
	beq.s	locret_8B64D8
	addq.b	#2,$25(a6)
	clr.w	$26(a6)

locret_8B64D8:
	rts
; -------------------------------------------------------------------------

loc_8B64DA:
	bclr	#7,$29(a6)
	beq.s	locret_8B64EA
	addq.b	#2,$25(a6)
	clr.w	$28(a6)

locret_8B64EA:
	rts
; -------------------------------------------------------------------------

loc_8B64EC:
	cmpi.w	#$10,bottom_bound
	bne.s	loc_8B64FA
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8B64FA:
	spl	d0
	add.b	d0,d0
	addq.b	#1,d0
	ext.w	d0
	add.w	d0,bottom_bound
	rts
; -------------------------------------------------------------------------

loc_8B6508:
	subq.w	#1,word_FFFBD6
	bne.s	locret_8B6512
	addq.b	#2,$25(a6)

locret_8B6512:
	rts

; =============== S U B R O U T I N E =======================================


sub_8B6514:
	move.w	#$E00,d6
	moveq	#$F,d7
	bra.s	loc_8B652A
; -------------------------------------------------------------------------

loc_8B651C:
	move.w	6(a6),6(a0)
	move.w	d6,$24(a0)
	addi.w	#$200,d6

loc_8B652A:
	moveq	#6,d0
	jsr	AllocateObject
	dbmi	d7,loc_8B651C
	bmi.s	locret_8B6546
	pea	(a6)
	movea.l	a0,a6
	jsr	DeleteObject
	movem.l	(sp)+,a6

locret_8B6546:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B6548:
	move.w	#$800,d6
	moveq	#3,d7
	bra.s	loc_8B655C
; -------------------------------------------------------------------------

loc_8B6550:
	move.w	6(a6),6(a0)
	move.w	d6,$24(a0)
	addq.w	#8,d6

loc_8B655C:
	moveq	#6,d0
	jsr	AllocateObject
	dbmi	d7,loc_8B6550
	bmi.s	locret_8B6578
	pea	(a6)
	movea.l	a0,a6
	jsr	DeleteObject
	movem.l	(sp)+,a6

locret_8B6578:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B657A:
	moveq	#4,d7
	moveq	#6,d0
	and.w	time_of_day,d0
	move.w	d0,d1
	add.w	d0,d0
	add.w	d1,d0
	add.w	d0,d0
	add.w	d0,d0
	lea	unk_9D35EA,a2
	adda.w	d0,a2
	lea	byte_FFFBC2,a1
	bra.s	loc_8B65BA
; -------------------------------------------------------------------------

loc_8B659A:
	move.w	a1,$2E(a0)
	clr.w	$30(a0)
	move.w	a0,(a1)+
	move.w	6(a6),6(a0)
	move.w	a6,$2A(a0)
	move.w	(a2)+,$24(a0)
	move.w	(a2)+,8(a0)
	move.w	(a2)+,$C(a0)

loc_8B65BA:
	moveq	#6,d0
	jsr	AllocateObject
	dbmi	d7,loc_8B659A
	bmi.s	locret_8B65D6
	pea	(a6)
	movea.l	a0,a6
	jsr	DeleteObject
	movem.l	(sp)+,a6

locret_8B65D6:
	rts

; -------------------------------------------------------------------------

loc_8B65D8:
	lea	loc_8B65E2(pc),a0
	jmp	sub_882EF8
; -------------------------------------------------------------------------

loc_8B65E2:
	move.w	#$FF00,-(a3)

; =============== S U B R O U T I N E =======================================


sub_8B65E6:
	move.w	$2C(a6),d0
	beq.s	loc_8B6608
	movea.w	d0,a5
	move.w	6(a5),d0
	cmp.w	6(a6),d0
	bne.s	loc_8B6608
	move.b	$24(a5),d0
	cmp.b	$24(a6),d0
	bne.s	loc_8B6608
	ori.b	#8,$25(a5)

loc_8B6608:
	move.b	#$FF,$25(a6)
	rts

; -------------------------------------------------------------------------

loc_8B6610:
	tst.w	word_FFFBD2
	beq.w	sub_8B7B0A
	movea.w	$2A(a6),a4
	movea.w	$2C(a6),a5
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B6630(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	bra.s	loc_8B6650
; -------------------------------------------------------------------------
off_8B6630:
	dc.w	loc_8B6730-*
	dc.w	loc_8B67CA-*
	dc.w	sub_8B6726-*
	dc.w	loc_8B67CA-*
	dc.w	sub_8B6838-*
	dc.w	loc_8B67CA-*
	dc.w	sub_8B6726-*
	dc.w	loc_8B67B2-*
	dc.w	unk_8B68CC-*
	dc.w	loc_8B68D2-*
	dc.w	unk_8B68CC-*
	dc.w	loc_8B68D2-*
	dc.w	unk_8B68CC-*
	dc.w	loc_8B68D2-*
	dc.w	unk_8B68CC-*
	dc.w	loc_8B68E2-*
; -------------------------------------------------------------------------

loc_8B6650:
	movea.w	$2A(a6),a4
	movea.w	$2C(a6),a5
	tst.b	$25(a6)
	bmi.w	loc_8B66F8
	bsr.w	sub_8B6912
	move.w	$38(a6),d0
	move.w	$3C(a6),d1
	cmp.w	d0,d1
	bgt.s	loc_8B6672
	exg.l	d0,d1

loc_8B6672:
	move.w	$3A(a6),d2
	move.w	$3E(a6),d3
	cmp.w	d2,d3
	bgt.s	loc_8B6680
	exg.l	d2,d3

loc_8B6680:
	cmpi.w	#$140,d0
	bgt.s	loc_8B66F8
	tst.w	d1
	bmi.s	loc_8B66F8
	tst.w	d3
	bmi.s	loc_8B66F8
	cmpi.w	#$E0,d2
	bgt.s	loc_8B66F8
	cmpi.w	#$384,$26(a6)
	beq.s	loc_8B66F8
	addq.w	#1,$26(a6)
	addq.w	#1,$2E(a6)
	cmpi.w	#$C,$26(a6)
	bne.s	loc_8B66BC
	movea.w	$2A(a6),a0
	cmpa.w	a0,a6
	bne.s	loc_8B66BC
	moveq	#SFX_ELECTRIC,d0
	jsr	PlaySound

loc_8B66BC:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B66CA(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8B66CA:
	dc.w	locret_8B66F6-*
	dc.w	loc_8B66EE-*
	dc.w	locret_8B66F6-*
	dc.w	loc_8B66EE-*
	dc.w	locret_8B66F6-*
	dc.w	loc_8B66EE-*
	dc.w	locret_8B66F6-*
	dc.w	loc_8B66EA-*
	dc.w	locret_8B66F6-*
	dc.w	loc_8B66EE-*
	dc.w	locret_8B66F6-*
	dc.w	loc_8B66EE-*
	dc.w	locret_8B66F6-*
	dc.w	loc_8B66EE-*
	dc.w	locret_8B66F6-*
	dc.w	loc_8B66EA-*
; -------------------------------------------------------------------------

loc_8B66EA:
	bsr.w	nullsub_16

loc_8B66EE:
	bsr.w	sub_8B6964
	bra.w	loc_8B693A
; -------------------------------------------------------------------------

locret_8B66F6:
	rts
; -------------------------------------------------------------------------

loc_8B66F8:
	bsr.w	sub_8B65E6
	move.w	$34(a6),d0
	beq.s	loc_8B670C
	movea.w	d0,a0
	subq.b	#1,$29(a0)
	clr.w	$34(a6)

loc_8B670C:
	movea.w	$36(a6),a0
	cmpi.b	#$30,$24(a0)
	bne.s	loc_8B671E
	move.b	#4,$25(a0)

loc_8B671E:
	jsr	DeleteObject
	rts

; =============== S U B R O U T I N E =======================================


sub_8B6726:
	bra.w	sub_8B65E6

; -------------------------------------------------------------------------
	jmp	Exception
; -------------------------------------------------------------------------

loc_8B6730:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.w	locret_8B67B0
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
	jsr	CalcSine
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

locret_8B67B0:
	rts
; -------------------------------------------------------------------------

loc_8B67B2:
	move.w	$30(a6),d0
	ext.l	d0
	asl.l	#3,d0
	move.w	$32(a6),d1
	ext.l	d1
	asl.l	#3,d1
	add.l	d0,$18(a6)
	add.l	d1,$1C(a6)

loc_8B67CA:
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
	bcc.s	loc_8B680A
	bsr.w	sub_8B69EE
	bcs.s	loc_8B6802
	move.w	d6,d0
	move.w	d7,d1
	bsr.w	sub_8B6AA8
	bcc.s	loc_8B681A

loc_8B6802:
	addq.b	#1,$29(a0)
	move.w	a0,$34(a6)

loc_8B680A:
	bsr.w	sub_8B69B8
	ori.b	#$10,$25(a6)
	movem.l	(sp)+,d0-d1
	bra.s	loc_8B6826
; -------------------------------------------------------------------------

loc_8B681A:
	movem.l	(sp)+,d0-d1
	move.l	d0,8(a6)
	move.l	d1,$C(a6)

loc_8B6826:
	cmpi.w	#$1E,$2E(a6)
	blt.s	loc_8B6834
	ori.b	#4,$25(a6)

loc_8B6834:
	bra.w	loc_8B68FA

; =============== S U B R O U T I N E =======================================


sub_8B6838:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.w	locret_8B68CA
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
	jsr	CalcSine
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
	bsr.w	sub_8B6AA8
	bcs.w	sub_8B65E6
	ori.b	#2,$25(a6)
	move.w	a6,$2A(a6)

locret_8B68CA:
	rts

; -------------------------------------------------------------------------
unk_8B68CC:
	dc.b	0
	dc.b	$2E
	dc.b	0
	dc.b	2
	dc.b	0
	dc.b	$25
; -------------------------------------------------------------------------

loc_8B68D2:
	cmpi.w	#$1E,$2E(a6)
	bne.s	locret_8B68E0
	ori.b	#4,$25(a6)

locret_8B68E0:
	rts
; -------------------------------------------------------------------------

loc_8B68E2:
	move.w	$30(a6),d0
	ext.l	d0
	asl.l	#3,d0
	move.w	$32(a6),d1
	ext.l	d1

; =============== S U B R O U T I N E =======================================


sub_8B68F0:
	asl.l	#3,d1
	add.l	d0,$18(a6)
	add.l	d1,$1C(a6)

loc_8B68FA:
	move.w	$18(a6),d0
	cmp.w	8(a6),d0
	bne.s	locret_8B6910
	move.w	$1C(a6),d0
	cmp.w	$C(a6),d0
	beq.w	sub_8B65E6

locret_8B6910:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B6912:
	move.w	cam_x_target,d0
	move.w	cam_y_target,d1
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

; -------------------------------------------------------------------------

loc_8B693A:
	tst.w	word_FFFBD2
	bne.s	loc_8B6942
	rts
; -------------------------------------------------------------------------

loc_8B6942:
	
	movea.w	p1_object,a0
	jsr	sub_9D1FF2
	bcs.s	loc_8B695C
	movea.w	p2_object,a0
	jsr	sub_9D1FF2
	bcs.s	loc_8B695C
	rts
; -------------------------------------------------------------------------

loc_8B695C:
	moveq	#1,d0
	jmp	sub_88FBB2

; =============== S U B R O U T I N E =======================================


sub_8B6964:
	tst.w	word_FFFBD2
	beq.s	locret_8B699A
	move.w	8(a6),d0
	add.w	$18(a6),d0
	asr.w	#1,d0
	move.w	$C(a6),d1
	add.w	$1C(a6),d1
	asr.w	#1,d1
	movem.w	d0-d1,-(sp)
	movea.w	p1_object,a0
	jsr	sub_9D2038
	bcc.s	loc_8B699C
	moveq	#1,d0
	jsr	sub_88FBB2
	movem.w	(sp)+,d0-d1

locret_8B699A:
	rts
; -------------------------------------------------------------------------

loc_8B699C:
	movem.w	(sp)+,d0-d1
	movea.w	p2_object,a0
	jsr	sub_9D2038
	bcc.s	locret_8B69B4
	moveq	#1,d0
	jmp	sub_88FBB2
; -------------------------------------------------------------------------

locret_8B69B4:
	rts


; =============== S U B R O U T I N E =======================================


nullsub_16:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B69B8:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8B69EC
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

locret_8B69EC:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B69EE:
	move.w	d0,d6
	move.w	d1,d7
	moveq	#3,d5
	lea	byte_FFFBC2,a1

loc_8B69F8:
	move.w	(a1)+,d0
	beq.s	loc_8B6A0C
	movea.w	d0,a0
	moveq	#0,d2
	move.b	$24(a0),d2
	move.w	d6,d0
	move.w	d7,d1
	jsr	locret_8B6A14(pc,d2.w)

loc_8B6A0C:
	dbcs	d5,loc_8B69F8
	subq.w	#2,a1
	rts

; -------------------------------------------------------------------------

locret_8B6A14:
	rts
; -------------------------------------------------------------------------
	rts
; -------------------------------------------------------------------------
	bra.s	loc_8B6A1C
; -------------------------------------------------------------------------
	bra.s	loc_8B6A56
; -------------------------------------------------------------------------

loc_8B6A1C:
	jsr	sub_9D2038
	bcs.s	loc_8B6A26
	rts
; -------------------------------------------------------------------------

loc_8B6A26:
	cmp.w	d0,d1
	bgt.s	loc_8B6A36
	moveq	#$40,d3
	btst	#0,d2
	bne.s	loc_8B6A34
	moveq	#$FFFFFFC0,d3

loc_8B6A34:
	bra.s	loc_8B6A40
; -------------------------------------------------------------------------

loc_8B6A36:
	moveq	#0,d3
	btst	#1,d2
	beq.s	loc_8B6A40
	moveq	#$FFFFFF80,d3

loc_8B6A40:
	move.b	d3,d2
	move.b	$22(a6),d3
	sub.b	d2,d3
	tst.b	d3
	bgt.s	loc_8B6A50
	cmp.w	d0,d0
	rts
; -------------------------------------------------------------------------

loc_8B6A50:
	ori	#1,ccr
	rts
; -------------------------------------------------------------------------

loc_8B6A56:
	jsr	sub_9D2038
	bcs.s	loc_8B6A60
	rts
; -------------------------------------------------------------------------

loc_8B6A60:
	neg.w	d0
	neg.w	d1
	move.b	$22(a0),d3
	sub.b	byte_8B6A8E(pc,d1.w),d3
	sub.w	d0,d3
	bcs.s	loc_8B6A72
	rts
; -------------------------------------------------------------------------

loc_8B6A72:
	move.b	byte_8B6A8A(pc,d2.w),d2
	move.b	$22(a6),d3
	sub.b	d2,d3
	tst.b	d3
	bgt.s	loc_8B6A84
	cmp.w	d0,d0
	rts
; -------------------------------------------------------------------------

loc_8B6A84:
	ori	#1,ccr
	rts
; -------------------------------------------------------------------------
byte_8B6A8A:
	dc.b	$D5
	dc.b	$2A
	dc.b	$AA
	dc.b	$55
byte_8B6A8E:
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

; =============== S U B R O U T I N E =======================================


sub_8B6AA8:
	movea.w	word_FFFBCC,a0
	move.w	8(a0),d3
	move.w	d0,d4
	sub.w	d3,d4
	move.w	d4,d3
	bpl.s	loc_8B6ABA
	neg.w	d3

loc_8B6ABA:
	moveq	#0,d2
	move.b	$22(a0),d2
	cmp.w	d2,d3
	bcs.s	loc_8B6AC6
	rts
; -------------------------------------------------------------------------

loc_8B6AC6:
	move.w	$C(a0),d3
	move.w	d1,d5
	sub.w	d3,d5
	move.w	d5,d3
	bpl.s	loc_8B6AD4
	neg.w	d3

loc_8B6AD4:
	moveq	#0,d2
	move.b	$23(a0),d2
	cmp.w	d2,d3
	bcs.s	loc_8B6AE0
	rts
; -------------------------------------------------------------------------

loc_8B6AE0:
	moveq	#0,d3
	lea	unk_9D3512,a1
	move.b	(a1,d5.w),d3
	ext.l	d4
	bpl.s	loc_8B6AF2
	neg.w	d4

loc_8B6AF2:
	cmp.b	d3,d4
	bcs.s	loc_8B6AF8
	rts
; -------------------------------------------------------------------------

loc_8B6AF8:
	lea	unk_9D35A2,a1
	move.b	(a1,d5.w),d2
	tst.l	d4
	bpl.s	loc_8B6B08
	neg.b	d2

loc_8B6B08:
	move.b	$22(a6),d3
	sub.b	d2,d3
	tst.b	d3
	bgt.s	loc_8B6B14
	rts
; -------------------------------------------------------------------------

loc_8B6B14:
	ori	#1,ccr
	rts


; =============== S U B R O U T I N E =======================================


sub_8B6B1A:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B6B3A(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	tst.b	$25(a6)
	bpl.s	locret_8B6B38
	movea.w	$2E(a6),a0
	clr.w	(a0)
	bra.w	sub_8B7B0A
; -------------------------------------------------------------------------

locret_8B6B38:
	rts

; -------------------------------------------------------------------------
off_8B6B3A:
	dc.w	sub_8B6B46-*
	dc.w	sub_8B6B6E-*
	dc.w	sub_8B6B46-*
	dc.w	sub_8B6B6E-*
	dc.w	sub_8B6B94-*
	dc.w	sub_8B6BAE-*

; =============== S U B R O U T I N E =======================================


sub_8B6B46:
	clr.w	$A(a6)
	clr.w	$E(a6)
	move.l	#$37,$10(a6)
	move.w	unk_9D366E,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#$1010,$22(a6)
	addq.b	#2,$25(a6)


; =============== S U B R O U T I N E =======================================


sub_8B6B6E:
	lea	off_9D3658,a0
	lea	unk_9D364A,a1
	jsr	sub_9D1F6C
	beq.s	loc_8B6B86
	move.w	(a0),$20(a6)

loc_8B6B86:
	tst.w	word_FFFBD2
	bne.s	locret_8B6B92
	move.b	#8,$25(a6)

locret_8B6B92:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B6B94:
	move.w	#$10,$26(a6)
	jsr	sub_8905FA
	andi.w	#7,d0
	add.w	d0,$26(a6)
	addq.b	#2,$25(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B6BAE:
	subq.w	#1,$26(a6)
	beq.s	loc_8B6BB6
	rts
; -------------------------------------------------------------------------

loc_8B6BB6:
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8B6C04
	move.w	#$3800,6(a0)
	move.w	#$20A,$24(a0)
	moveq	#$FFFFFFF0,d0
	add.b	4(a6),d0
	move.b	d0,4(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	jsr	sub_8905FA
	move.w	d0,d1
	andi.w	#$1F,d0
	subi.w	#$A,d0
	add.w	d0,8(a0)
	rol.w	#3,d1
	andi.w	#$1F,d1
	subi.w	#$A,d1
	add.w	d1,$C(a0)

loc_8B6C04:
	movea.w	$2E(a6),a0
	clr.w	(a0)
	st	$25(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B6C10:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B6C30(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	tst.b	$25(a6)
	bpl.s	locret_8B6C2E
	movea.w	$2E(a6),a0
	clr.w	(a0)
	bra.w	sub_8B7B0A
; -------------------------------------------------------------------------

locret_8B6C2E:
	rts

; -------------------------------------------------------------------------
off_8B6C30:
	dc.w	sub_8B6C62-*
	dc.w	sub_8B6CAE-*
	dc.w	sub_8B6C4E-*
	dc.w	sub_8B6C8C-*
	dc.w	sub_8B6C48-*
	dc.w	sub_8B6C8C-*
	dc.w	sub_8B6B94-*
	dc.w	sub_8B6BAE-*
	dc.w	sub_8B6C42-*

; =============== S U B R O U T I N E =======================================


sub_8B6C42:
	st	$25(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B6C48:
	move.w	#$8000,$30(a6)


; =============== S U B R O U T I N E =======================================


sub_8B6C4E:
	move.w	8(a6),$18(a6)
	move.w	$C(a6),$1C(a6)
	clr.w	$1A(a6)
	clr.w	$1E(a6)


; =============== S U B R O U T I N E =======================================


sub_8B6C62:
	move.w	#$8080,4(a6)
	move.w	#$C18,$22(a6)
	move.l	#$37,$10(a6)
	move.w	unk_9D3694,$20(a6)
	clr.w	$26(a6)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B6C8C:
	tst.b	$29(a6)
	bne.s	sub_8B6CAE
	addi.w	#$80,$30(a6)
	move.b	$30(a6),d2
	jsr	CalcSine
	ext.l	d1
	asl.l	#8,d1
	add.l	$18(a6),d1
	move.l	d1,8(a6)


; =============== S U B R O U T I N E =======================================


sub_8B6CAE:
	
	lea	off_9D367E,a0
	lea	unk_9D3670,a1
	jsr	sub_9D1F6C
	beq.s	loc_8B6CC6
	move.w	(a0),$20(a6)

loc_8B6CC6:
	tst.w	word_FFFBD2
	bne.s	locret_8B6CD2
	move.b	#$C,$25(a6)

locret_8B6CD2:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B6CD4:
	tst.w	word_FFFBD2
	bne.s	loc_8B6CF6
	cmpi.b	#$18,$25(a6)
	beq.s	loc_8B6CF6
	move.b	#$18,$25(a6)
	clr.w	$26(a6)
	moveq	#6,d0
	and.b	$25(a6),d0
	move.b	d0,$26(a6)

loc_8B6CF6:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B6D04(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B6D04:
	dc.w	sub_8B6DBE-*
	dc.w	sub_8B6E62-*
	dc.w	sub_8B6F00-*
	dc.w	sub_8B6D1E-*
	dc.w	sub_8B6DDC-*
	dc.w	sub_8B6ECC-*
	dc.w	sub_8B6F44-*
	dc.w	sub_8B6D1E-*
	dc.w	sub_8B6DFC-*
	dc.w	sub_8B6E98-*
	dc.w	sub_8B6F40-*
	dc.w	sub_8B6D1E-*
	dc.w	sub_8B6D24-*

; =============== S U B R O U T I N E =======================================


sub_8B6D1E:
	subq.b	#4,$25(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B6D24:
	subq.b	#1,$26(a6)
	bcc.s	locret_8B6D8E
	move.b	#$C,$26(a6)
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8B6D7E
	move.w	#$3800,6(a0)
	move.w	#$A,$24(a0)
	moveq	#$FFFFFFE0,d0
	add.b	4(a6),d0
	move.b	d0,4(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	jsr	sub_8905FA
	move.w	d0,d1
	andi.w	#$1F,d0
	subi.w	#$A,d0
	add.w	d0,8(a0)
	rol.w	#3,d1
	andi.w	#$1F,d1
	subi.w	#$A,d1
	add.w	d1,$C(a0)

loc_8B6D7E:
	addq.b	#1,$27(a6)
	cmpi.b	#4,$27(a6)
	bne.s	locret_8B6D8E
	bra.w	sub_8B7B0A
; -------------------------------------------------------------------------

locret_8B6D8E:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B6D90:
	moveq	#6,d7
	and.w	time_of_day,d7
	add.w	d7,d7
	move.w	word_8B6DAE(pc,d7.w),$2E(a6)
	jsr	sub_8905FA
	and.w	word_8B6DB0(pc,d7.w),d0
	add.w	d0,$2E(a6)
	rts

; -------------------------------------------------------------------------
word_8B6DAE:
	dc.w	$12C
word_8B6DB0:
	dc.w	$7F
	dc.w	$B4
	dc.w	$BF
	dc.w	$78
	dc.w	$BF
	dc.w	$4B0
	dc.w	$BF

; =============== S U B R O U T I N E =======================================


sub_8B6DBE:
	moveq	#2,d0
	and.w	time_of_day,d0
	beq.w	sub_8B7B0A
	move.w	#$1100,$20(a6)
	move.w	#$140,8(a6)
	move.w	#$57,$C(a6)
	bra.s	sub_8B6E1A


; =============== S U B R O U T I N E =======================================


sub_8B6DDC:
	moveq	#6,d0
	and.w	time_of_day,d0
	subq.w	#2,d0
	beq.w	sub_8B7B0A
	move.w	#$1201,$20(a6)
	move.w	#$1A8,8(a6)
	move.w	#$4C,$C(a6)
	bra.s	sub_8B6E1A


; =============== S U B R O U T I N E =======================================


sub_8B6DFC:
	moveq	#6,d0
	and.w	time_of_day,d0
	subq.w	#2,d0
	beq.w	sub_8B7B0A
	move.w	#$1200,$20(a6)
	move.w	#$D8,8(a6)
	move.w	#$4C,$C(a6)


; =============== S U B R O U T I N E =======================================


sub_8B6E1A:
	move.w	8(a6),$18(a6)
	move.w	$C(a6),$1A(a6)
	moveq	#6,d0
	and.w	time_of_day,d0
	move.w	word_8B6E5A(pc,d0.w),$1C(a6)
	move.l	#$37,$10(a6)
	move.b	#$F8,4(a6)
	move.b	#$80,5(a6)
	clr.w	$2E(a6)
	clr.w	$28(a6)
	tst.w	word_FFFBD6
	bne.s	locret_8B6E58
	addq.b	#2,$25(a6)

locret_8B6E58:
	rts

; -------------------------------------------------------------------------
word_8B6E5A:
	dc.w	1 
	dc.b	0
	dc.b	2
	dc.b	0
	dc.b	1
	dc.b	0
	dc.b	0

; =============== S U B R O U T I N E =======================================


sub_8B6E62:
	subq.w	#1,$2E(a6)
	bpl.s	loc_8B6E6C
	bsr.w	sub_8B6D90

loc_8B6E6C:
	beq.s	sub_8B6E8E
	move.w	$1C(a6),d0
	add.w	d0,8(a6)
	move.w	8(a6),d0
	sub.w	$18(a6),d0
	bpl.s	loc_8B6E82
	neg.w	d0

loc_8B6E82:
	cmpi.w	#$34,d0
	bcs.s	locret_8B6E8C
	neg.w	$1C(a6)

locret_8B6E8C:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B6E8E:
	clr.w	$2E(a6)
	addq.b	#2,$25(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B6E98:
	subq.w	#1,$2E(a6)
	bpl.s	loc_8B6EA2
	bsr.w	sub_8B6D90

loc_8B6EA2:
	beq.s	sub_8B6E8E
	moveq	#0,d0
	move.w	$1C(a6),d0
	swap	d0
	sub.l	d0,8(a6)
	asr.l	#1,d0
	sub.l	d0,$C(a6)
	move.w	8(a6),d0
	sub.w	$18(a6),d0
	beq.s	loc_8B6EC6
	cmpi.w	#$FFB0,d0
	bne.s	locret_8B6ECA

loc_8B6EC6:
	neg.w	$1C(a6)

locret_8B6ECA:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B6ECC:
	subq.w	#1,$2E(a6)
	bpl.s	loc_8B6ED6
	bsr.w	sub_8B6D90

loc_8B6ED6:
	beq.s	sub_8B6E8E
	moveq	#0,d0
	move.w	$1C(a6),d0
	swap	d0
	add.l	d0,8(a6)
	asr.l	#1,d0
	sub.l	d0,$C(a6)
	move.w	8(a6),d0
	sub.w	$18(a6),d0
	beq.s	loc_8B6EFA
	cmpi.w	#$50,d0
	bne.s	locret_8B6EFE

loc_8B6EFA:
	neg.w	$1C(a6)

locret_8B6EFE:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B6F00:
	moveq	#0,d1

loc_8B6F02:
	subq.w	#1,$2E(a6)
	bpl.s	loc_8B6F3A
	clr.w	$28(a6)
	tst.w	$1C(a6)
	beq.w	sub_8B6E8E
	moveq	#6,d0
	jsr	AllocateObject
	bmi.w	sub_8B6E8E
	move.b	#$A,$24(a0)
	move.b	d1,$25(a0)
	move.w	6(a6),6(a0)
	move.w	a6,$2A(a0)
	move.w	#$78,$2E(a6)

loc_8B6F3A:
	beq.w	sub_8B6E8E
	rts


; =============== S U B R O U T I N E =======================================


sub_8B6F40:
	moveq	#$C,d1
	bra.s	loc_8B6F02


; =============== S U B R O U T I N E =======================================


sub_8B6F44:
	moveq	#$18,d1
	bra.s	loc_8B6F02

; -------------------------------------------------------------------------

loc_8B6F48:
	movea.w	$2A(a6),a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B6F66(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	tst.b	$25(a6)
	bmi.w	sub_8B7B0A
	bra.w	sub_8BA7DE
; -------------------------------------------------------------------------
off_8B6F66:
	dc.w	sub_8B6F8A-*
	dc.w	sub_8B7004-*
	dc.w	sub_8B700A-*
	dc.w	sub_8B7026-*
	dc.w	sub_8B707A-*
	dc.w	sub_8B7094-*
	dc.w	sub_8B6F9C-*
	dc.w	sub_8B7004-*
	dc.w	sub_8B700A-*
	dc.w	sub_8B7026-*
	dc.w	sub_8B707A-*
	dc.w	sub_8B7094-*
	dc.w	sub_8B6FAE-*
	dc.w	sub_8B7004-*
	dc.w	sub_8B700A-*
	dc.w	sub_8B7026-*
	dc.w	sub_8B707A-*
	dc.w	sub_8B7094-*

; =============== S U B R O U T I N E =======================================


sub_8B6F8A:
	lea	unk_8B6F96(pc),a0
	move.w	#0,$2E(a6)
	bra.s	sub_8B6FC0

; -------------------------------------------------------------------------
unk_8B6F96:
	dc.b	$E
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$40
	dc.b	0

; =============== S U B R O U T I N E =======================================


sub_8B6F9C:
	lea	unk_8B6FA8(pc),a0
	move.w	#4,$2E(a6)
	bra.s	sub_8B6FC0

; -------------------------------------------------------------------------
unk_8B6FA8:
	dc.b	$F
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$14
	dc.b	0

; =============== S U B R O U T I N E =======================================


sub_8B6FAE:
	lea	unk_8B6FBA(pc),a0
	move.w	#8,$2E(a6)
	bra.s	sub_8B6FC0

; -------------------------------------------------------------------------
unk_8B6FBA:
	dc.b	$F
	dc.b	0
	dc.b	$80
	dc.b	0
	dc.b	$6C
	dc.b	0

; =============== S U B R O U T I N E =======================================


sub_8B6FC0:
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


; =============== S U B R O U T I N E =======================================


sub_8B7004:
	
	addq.b	#2,$25(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B700A:
	subq.w	#1,$26(a6)
	bpl.s	loc_8B701C
	move.b	#$80,5(a6)
	move.w	#$E,$26(a6)

loc_8B701C:
	beq.s	sub_8B7004
	bchg	#7,5(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B7026:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8B7070
	move.w	6(a6),6(a0)
	move.w	#$C00,$24(a0)
	move.w	a6,$2A(a0)
	clr.w	$2E(a0)
	move.w	$2E(a6),d0
	move.l	dword_8B7088(pc,d0.w),$30(a0)
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8B7070
	move.w	6(a6),6(a0)
	move.w	a6,$2A(a0)
	move.w	#$208,$24(a0)
	move.b	$22(a6),d0
	move.b	d0,$22(a0)

loc_8B7070:
	move.w	#$1E,$26(a6)
	addq.b	#2,$25(a6)


; =============== S U B R O U T I N E =======================================


sub_8B707A:
	subq.w	#1,$26(a6)
	beq.s	sub_8B7004
	bchg	#7,5(a6)
	rts

; -------------------------------------------------------------------------
dword_8B7088:
	dc.l	$22
	dc.b	0
	dc.b	$18
	dc.b	0
	dc.b	$E
	dc.b	$FF
	dc.b	$E8
	dc.b	0
	dc.b	$E

; =============== S U B R O U T I N E =======================================


sub_8B7094:
	subq.w	#1,$26(a6)
	bpl.s	loc_8B70A0
	move.w	#$1D,$26(a6)

loc_8B70A0:
	beq.s	loc_8B70AA
	bchg	#7,5(a6)
	rts
; -------------------------------------------------------------------------

loc_8B70AA:
	st	$25(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B70B0:
	move.w	#$E00,d7
	lea	unk_9D3696,a1
	bsr.w	sub_8B70C2
	addi.w	#$100,d7


; =============== S U B R O U T I N E =======================================


sub_8B70C2:
	move.w	(a1)+,d6
	moveq	#$FFFFFFFF,d5
	add.w	d6,d5
	move.w	d6,d0
	or.w	d7,d0
	jsr	sub_8817FA

loc_8B70D2:
	move.w	(a1)+,(a0)+
	move.w	(a1)+,(a0)+
	move.w	#0,(a0)+
	dbf	d5,loc_8B70D2
	rts


; =============== S U B R O U T I N E =======================================


sub_8B70E0:
	movea.w	$2A(a6),a4
	subq.w	#1,$2E(a6)
	bpl.s	loc_8B712C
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

loc_8B712C:
	beq.w	sub_8B7B0A
	addq.b	#1,$20(a6)
	cmpi.b	#$17,$20(a6)
	bne.s	locret_8B7142
	move.w	#$1400,$20(a6)

locret_8B7142:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B7144:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B7152(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B7152:
	dc.w	sub_8B7160-*
	dc.w	sub_8B71C8-*
	dc.w	sub_8B723C-*
	dc.w	sub_8B7280-*
	dc.w	sub_8B72D4-*
	dc.w	sub_8B7328-*
	dc.w	sub_8B7350-*

; =============== S U B R O U T I N E =======================================


sub_8B7160:
	move.w	a6,word_FFFBCC
	clr.l	$10(a6)
	move.b	#$37,$20(a6)
	move.b	#$E0,4(a6)
	clr.b	5(a6)
	move.w	#$140,8(a6)
	move.w	#$98,$C(a6)
	move.w	#$3B48,$22(a6)
	moveq	#6,d0
	and.w	time_of_day,d0
	add.w	d0,d0
	move.l	dword_8B71B8(pc,d0.w),d1
	btst	#1,byte_FFE005
	bne.s	loc_8B71A0
	neg.l	d1

loc_8B71A0:
	move.l	d1,$18(a6)
	clr.l	$1C(a6)
	tst.w	word_FFFBD6
	bne.s	locret_8B71B6
	clr.w	$28(a6)
	addq.b	#2,$25(a6)

locret_8B71B6:
	rts

; -------------------------------------------------------------------------
dword_8B71B8:
	dc.l	$C000
	dc.l	$10000
	dc.l	$C000
	dc.l	$6B00

; =============== S U B R O U T I N E =======================================


sub_8B71C8:
	tst.w	word_FFFBD2
	beq.s	loc_8B71F2
	tst.b	$29(a6)
	bne.s	locret_8B71F0
	jsr	MoveObject
	move.w	8(a6),d0
	subi.w	#$140,d0
	bpl.s	loc_8B71E6
	neg.w	d0

loc_8B71E6:
	cmpi.w	#$100,d0
	bcs.s	locret_8B71F0
	neg.l	$18(a6)

locret_8B71F0:
	rts
; -------------------------------------------------------------------------

loc_8B71F2:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8B722C
	move.w	6(a6),6(a0)
	move.w	#$3A00,$24(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#$1F,$30(a0)
	move.w	#$3F,$32(a0)
	move.w	#$5A,$26(a0)
	move.b	4(a6),4(a0)

loc_8B722C:
	move.w	#$1E,$26(a6)
	move.w	#$A,$2E(a6)
	addq.b	#2,$25(a6)


; =============== S U B R O U T I N E =======================================


sub_8B723C:
	subq.w	#1,$26(a6)
	bne.s	loc_8B724C
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8B724C:
	move.w	$2E(a6),d0
	bmi.s	locret_8B727E
	subq.w	#1,$2E(a6)
	lea	off_9D37E4,a1
	adda.w	d0,a1
	adda.w	d0,a1
	adda.w	(a1),a1
	move.w	(a1)+,d1
	move.w	d1,d2
	lsl.w	#8,d0
	or.w	d1,d0
	jsr	sub_8817FA
	subq.w	#1,d2

loc_8B7272:
	move.w	(a1)+,(a0)+
	move.w	(a1)+,(a0)+
	move.w	#0,(a0)+
	dbf	d2,loc_8B7272

locret_8B727E:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B7280:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8B72D2
	move.w	6(a6),6(a0)
	move.w	4(a6),4(a0)
	move.w	#$3200,$24(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	$26(a6),d0
	move.w	d0,$2E(a0)
	addq.w	#1,$26(a6)
	cmpi.w	#$15,d0
	bne.s	loc_8B72C2
	addq.b	#2,$25(a6)
	clr.w	$26(a6)

loc_8B72C2:
	moveq	#1,d1
	and.w	d0,d1
	lsr.w	#1,d0
	ror.b	#1,d1
	move.b	d0,$36(a0)
	move.b	d1,$38(a0)

locret_8B72D2:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B72D4:
	moveq	#2,d0
	and.w	byte_FFE004,d0
	ror.b	#2,d0
	move.b	d0,5(a6)
	subq.w	#1,$26(a6)
	bpl.s	loc_8B731C
	move.w	#$5A,$26(a6)
	lea	unk_8B7358(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	#$80,5(a6)
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8B731A
	move.w	6(a6),6(a0)
	move.w	#$2E00,$24(a0)
	move.w	a0,$2C(a6)

locret_8B731A:
	rts
; -------------------------------------------------------------------------

loc_8B731C:
	bne.s	locret_8B7326
	addq.b	#2,$25(a6)
	clr.w	$26(a6)

locret_8B7326:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B7328:
	moveq	#2,d0
	and.w	byte_FFE004,d0
	ror.b	#2,d0
	move.b	d0,5(a6)
	subq.w	#1,$26(a6)
	bpl.s	loc_8B7348
	move.w	#6,$26(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)

loc_8B7348:
	bne.s	locret_8B734E
	addq.b	#2,$25(a6)

locret_8B734E:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B7350:
	clr.w	word_FFFBCC
	bra.w	sub_8B7B0A

; -------------------------------------------------------------------------
unk_8B7358:
	dc.b	0
	dc.b	0
	dc.b	6
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	6
	dc.b	$81

; =============== S U B R O U T I N E =======================================


sub_8B7360:
	movea.w	word_FFFBCC,a4
	tst.w	$10(a4)
	bne.w	sub_8B7B0A
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B737A(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B737A:
	dc.w	loc_8B737E-*
	dc.w	loc_8B73C0-*
; -------------------------------------------------------------------------

loc_8B737E:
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

loc_8B73C0:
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

; =============== S U B R O U T I N E =======================================


sub_8B73EA:
	movea.w	word_FFFBCC,a4
	tst.w	$10(a4)
	bne.w	sub_8B7B0A
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B7404(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B7404:
	dc.w	sub_8B740A-*
	dc.w	sub_8B7422-*
	dc.w	sub_8B7450-*

; =============== S U B R O U T I N E =======================================


sub_8B740A:
	move.l	#$900,$10(a6)
	move.w	4(a4),4(a6)
	addi.w	#$400,4(a6)
	addq.b	#2,$25(a6)


; =============== S U B R O U T I N E =======================================


sub_8B7422:
	bsr.s	sub_8B7450
	btst	#3,byte_FFC21D
	bne.s	loc_8B7430
	addq.b	#2,$25(a6)

loc_8B7430:
	tst.b	5(a6)
	beq.s	locret_8B744E
	movea.w	byte_FFFBD8,a0
	move.w	$30(a0),d0
	cmp.w	$3E(a6),d0
	bgt.s	loc_8B7490
	cmp.w	$3C(a6),d0
	ble.s	loc_8B744A+2		; ???

loc_8B744A:
	move.w	d0,$3C(a6)

locret_8B744E:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B7450:
	
	move.b	#$80,5(a6)
	move.w	8(a4),d0
	move.w	d0,8(a6)
	move.w	$C(a4),d1
	move.w	d1,$C(a6)
	sub.w	cam_x_target,d0
	sub.w	cam_y_target,d1
	movem.w	word_8B7496(pc),d2-d5
	add.w	d0,d2
	cmpi.w	#$13F,d2
	cmpi.w	#$13F,d2
	bgt.s	loc_8B7490
	add.w	d0,d3
	ble.s	loc_8B7490
	add.w	d1,d4
	add.w	d1,d5
	movem.w	d2-d5,$38(a6)
	rts
; -------------------------------------------------------------------------

loc_8B7490:
	clr.b	5(a6)
	rts

; -------------------------------------------------------------------------
word_8B7496:
	dc.w	-$30
	dc.w	$30
	dc.w	-$2C
	dc.w	$2C

; =============== S U B R O U T I N E =======================================


sub_8B749E:
	movea.w	word_FFFBCC,a4
	tst.w	$10(a4)
	bne.w	sub_8B7B0A
	bset	#1,$25(a6)
	bne.s	loc_8B74D8
	move.w	4(a4),4(a6)
	subi.w	#$400,4(a6)
	move.b	#$80,5(a6)
	lea	unk_8B74EA(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$3700,$20(a6)

loc_8B74D8:
	move.w	8(a4),d0
	move.w	d0,8(a6)
	move.w	$C(a4),d1
	move.w	d1,$C(a6)
	rts

; -------------------------------------------------------------------------
unk_8B74EA:
	dc.b	0
	dc.b	0
	dc.b	9
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	9
	dc.b	$81

; =============== S U B R O U T I N E =======================================


sub_8B74F2:
	movea.w	word_FFFBCC,a4
	tst.w	$10(a4)
	bne.w	sub_8B7B0A
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B750C(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B750C:
	dc.w	sub_8B7514-*
	dc.w	sub_8B753A-*
	dc.w	sub_8B7572-*
	dc.w	sub_8B7584-*

; =============== S U B R O U T I N E =======================================


sub_8B7514:
	move.l	#$900,$10(a6)
	move.w	4(a4),4(a6)
	subi.w	#$800,4(a6)
	move.l	#$13F,$38(a6)
	addq.b	#2,$25(a6)
	move.b	#$80,5(a6)


; =============== S U B R O U T I N E =======================================


sub_8B753A:
	btst	#3,byte_FFC21D
	bne.s	loc_8B7546
	addq.b	#2,$25(a6)

loc_8B7546:
	move.w	byte_FFFBD8,d0
	beq.s	loc_8B7562
	movea.w	d0,a0
	move.w	$30(a0),d0
	move.w	d0,$3C(a6)
	neg.w	d0
	addi.w	#$E0,d0
	move.w	d0,$3E(a6)
	rts
; -------------------------------------------------------------------------

loc_8B7562:
	lea	dword_8B7592(pc),a0
	lea	$38(a6),a1
	move.l	(a0)+,(a1)+
	move.l	(a0),(a1)
	addq.b	#2,$25(a6)


; =============== S U B R O U T I N E =======================================


sub_8B7572:
	movea.w	word_FFFBC0,a0
	cmpi.b	#$A,$25(a0)
	bcc.s	loc_8B7580
	rts
; -------------------------------------------------------------------------

loc_8B7580:
	addq.b	#2,$25(a6)


; =============== S U B R O U T I N E =======================================


sub_8B7584:
	move.w	#$DF,d0
	sub.w	cam_y_target,d0
	move.w	d0,$3E(a6)
	rts

; -------------------------------------------------------------------------
dword_8B7592:
	dc.l	$13F
	dc.l	$DF

; =============== S U B R O U T I N E =======================================


sub_8B759A:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B75A8(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B75A8:
	dc.w	sub_8B75B0-*
	dc.w	sub_8B75DA-*
	dc.w	sub_8B75FE-*
	dc.w	sub_8B761A-*

; =============== S U B R O U T I N E =======================================


sub_8B75B0:
	movea.w	word_FFFBCC,a4
	move.w	4(a4),4(a6)
	subi.w	#$C00,4(a6)
	move.b	#$80,5(a6)
	lea	unk_8B7622(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$3700,$20(a6)


; =============== S U B R O U T I N E =======================================


sub_8B75DA:
	movea.w	word_FFFBCC,a4
	tst.w	word_FFFBD2
	bne.s	loc_8B75EC
	addq.b	#2,$25(a6)
	clr.w	$26(a6)

loc_8B75EC:
	move.w	8(a4),d0
	move.w	d0,8(a6)
	move.w	$C(a4),d1
	move.w	d1,$C(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B75FE:
	subq.w	#1,$26(a6)
	bcc.s	loc_8B760A
	move.w	#$2D,$26(a6)

loc_8B760A:
	bne.s	locret_8B7618
	addq.b	#2,$25(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)

locret_8B7618:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B761A:
	move.w	#$126,d2
	bra.w	sub_8B79F0

; -------------------------------------------------------------------------
unk_8B7622:
	dc.b	0
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	8
	dc.b	$81

; =============== S U B R O U T I N E =======================================


sub_8B762A:
	movea.w	word_FFFBCC,a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B763C(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B763C:
	dc.w	sub_8B7646-*
	dc.w	sub_8B7670-*
	dc.w	sub_8B768E-*
	dc.w	sub_8B76A2-*
	dc.w	sub_8B7B0A-*

; =============== S U B R O U T I N E =======================================


sub_8B7646:
	move.w	4(a4),4(a6)
	subi.w	#$1000,4(a6)
	move.b	#$80,5(a6)
	lea	unk_8B7732(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$3700,$20(a6)
	addq.b	#2,$25(a6)


; =============== S U B R O U T I N E =======================================


sub_8B7670:
	move.w	8(a4),d0
	move.w	d0,8(a6)
	move.w	$C(a4),d1
	move.w	d1,$C(a6)
	cmpi.b	#8,$25(a4)
	bne.s	locret_8B768C
	addq.b	#2,$25(a6)

locret_8B768C:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B768E:
	moveq	#$38,d0
	add.w	$C(a6),d0
	move.w	d0,$1C(a6)
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B76A2:
	subq.w	#1,$26(a6)
	bpl.s	loc_8B76AE
	move.w	#$B4,$26(a6)

loc_8B76AE:
	bne.s	loc_8B76B4
	addq.b	#2,$25(a6)

loc_8B76B4:
	bsr.w	sub_8B2F92
	moveq	#3,d0
	and.w	byte_FFE004,d0
	bne.s	loc_8B771E
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8B771E
	move.w	#$3800,6(a0)
	move.w	#$810A,$24(a0)
	move.b	4(a6),4(a0)
	move.w	8(a6),8(a0)
	move.w	$1C(a6),$C(a0)
	clr.l	$18(a0)
	clr.l	$1C(a0)
	clr.w	$28(a0)
	move.w	#$E000,$2A(a0)
	jsr	sub_8905FA
	eori.w	#$A5A5,d0
	asr.b	#3,d0
	ext.w	d0
	move.w	d0,d1
	add.w	d0,d0
	add.w	d1,d0
	add.w	d0,8(a0)
	moveq	#$E,d0
	and.w	byte_FFE004,d0
	lsr.w	#1,d0
	add.w	d0,$C(a0)

loc_8B771E:
	tst.w	word_FFFBCC
	bne.s	locret_8B7730
	moveq	#2,d0
	and.w	byte_FFE004,d0
	ror.b	#2,d0
	move.b	d0,5(a6)

locret_8B7730:
	rts

; -------------------------------------------------------------------------
unk_8B7732:
	dc.b	0
	dc.b	0
	dc.b	$13
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$13
	dc.b	$81

; =============== S U B R O U T I N E =======================================


sub_8B773A:
	movea.w	word_FFFBCC,a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B7756(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	tst.b	$25(a6)
	bmi.w	sub_8B7B0A
	rts

; -------------------------------------------------------------------------
off_8B7756:
	dc.w	loc_8B7764-*
	dc.w	loc_8B779A-*
	dc.w	loc_8B77D6-*
	dc.w	loc_8B781E-*
	dc.w	loc_8B786C-*
	dc.w	loc_8B78BA-*
	dc.w	loc_8B78E2-*
; -------------------------------------------------------------------------

loc_8B7764:
	move.w	a6,byte_FFFBCE
	move.w	4(a4),4(a6)
	subi.w	#$1000,4(a6)
	move.b	#$80,5(a6)
	clr.w	$28(a6)
	move.w	#$3700,$20(a6)

loc_8B7784:
	move.b	#2,$25(a6)
	lea	unk_9D3776,a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)

loc_8B779A:
	move.w	8(a4),d0
	move.w	d0,8(a6)
	move.w	$C(a4),d1
	move.w	d1,$C(a6)
	tst.w	word_FFFBD2
	beq.w	loc_8B7868
	tst.w	byte_FFFBD4
	bne.s	loc_8B77CC
	movea.w	p1_object,a0
	movea.w	p2_object,a1
	move.w	$30(a0),d0
	or.w	$30(a1),d0
	bne.s	loc_8B7814
	rts
; -------------------------------------------------------------------------

loc_8B77CC:
	clr.w	$26(a6)
	move.b	#4,$25(a6)

loc_8B77D6:
	tst.w	word_FFFBD2
	beq.w	loc_8B7868
	tst.w	byte_FFFBD4
	beq.s	loc_8B7784
	lea	unk_9D36E6,a1
	lea	off_9D3704,a0
	jsr	sub_9D1F6C
	beq.s	loc_8B7802
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)

loc_8B7802:
	move.w	8(a4),d0
	move.w	d0,8(a6)
	move.w	$C(a4),d1
	move.w	d1,$C(a6)
	rts
; -------------------------------------------------------------------------

loc_8B7814:
	clr.w	$26(a6)
	move.b	#6,$25(a6)

loc_8B781E:
	tst.w	word_FFFBD2
	beq.s	loc_8B7868
	movea.w	p1_object,a0
	movea.w	p2_object,a1
	move.w	$30(a0),d0
	or.w	$30(a1),d0
	beq.w	loc_8B7784
	lea	unk_9D36F0,a1
	lea	off_9D3704,a0
	jsr	sub_9D1F6C
	beq.s	loc_8B7856
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)

loc_8B7856:
	move.w	8(a4),d0
	move.w	d0,8(a6)
	move.w	$C(a4),d1
	move.w	d1,$C(a6)
	rts
; -------------------------------------------------------------------------

loc_8B7868:
	addq.b	#2,$25(a6)

loc_8B786C:
	cmpi.b	#8,$25(a4)
	beq.s	loc_8B7894
	lea	unk_9D36FA,a1
	lea	off_9D3704,a0
	jsr	sub_9D1F6C
	beq.s	locret_8B7892
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)

locret_8B7892:
	rts
; -------------------------------------------------------------------------

loc_8B7894:
	move.w	#$18,$26(a6)
	move.b	4(a4),4(a6)
	addi.w	#$400,4(a6)
	lea	unk_9D377E,a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	addq.b	#2,$25(a6)

loc_8B78BA:
	tst.w	$10(a4)
	beq.s	locret_8B78CA
	subq.w	#2,$C(a6)
	subq.w	#1,$26(a6)
	beq.s	loc_8B78CC

locret_8B78CA:
	rts
; -------------------------------------------------------------------------

loc_8B78CC:
	move.b	#2,$10(a6)
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	addq.b	#2,$25(a6)

loc_8B78E2:
	subq.w	#5,$3C(a6)
	subq.w	#5,$3E(a6)
	subq.w	#2,$C(a6)
	bpl.s	locret_8B7906
	movea.w	word_FFFBC0,a4
	tst.b	$29(a4)
	bne.s	loc_8B7902
	move.b	#$80,$29(a4)
	cmp.w	d0,d0

loc_8B7902:
	st	$25(a6)

locret_8B7906:
	rts

; =============== S U B R O U T I N E =======================================


sub_8B7908:
	movea.w	word_FFFBCC,a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B791A(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B791A:
	dc.w	sub_8B7920-*
	dc.w	sub_8B7950-*
	dc.w	sub_8B79E4-*

; =============== S U B R O U T I N E =======================================


sub_8B7920:
	move.w	4(a4),4(a6)
	subi.w	#$1400,4(a6)
	move.b	#$80,5(a6)
	lea	unk_8B79E8(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$3700,$20(a6)
	move.w	#$E10,$22(a6)
	addq.b	#2,$25(a6)


; =============== S U B R O U T I N E =======================================


sub_8B7950:
	move.w	8(a4),d0
	move.w	d0,8(a6)
	moveq	#$FFFFFFFC,d1
	add.w	$C(a4),d1
	move.w	d1,$C(a6)
	tst.w	word_FFFBD2
	bne.s	loc_8B7972
	addq.b	#2,$25(a6)
	clr.w	$26(a6)
	rts
; -------------------------------------------------------------------------

loc_8B7972:
	tst.w	word_FFFBD6
	beq.s	loc_8B797A
	rts
; -------------------------------------------------------------------------

loc_8B797A:
	movea.w	p1_object,a0
	bsr.w	sub_8B4AB8
	bcs.s	loc_8B7996
	movea.w	p2_object,a0
	bsr.w	sub_8B4AB8
	bcs.s	loc_8B7996
	tst.w	byte_FFFBD4
	bgt.s	loc_8B79D2
	rts
; -------------------------------------------------------------------------

loc_8B7996:
	btst	#4,$25(a0)
	bne.s	loc_8B79A6
	moveq	#1,d0
	jmp	sub_88FBB2
; -------------------------------------------------------------------------

loc_8B79A6:
	tst.w	byte_FFFBD4
	bgt.s	loc_8B79D2
	moveq	#SFX_BOSS_HIT,d0
	jsr	PlaySound
	move.w	#$3C,byte_FFFBD4
	subq.w	#1,word_FFFBD2
	bgt.s	loc_8B79D2
	clr.w	word_FFFBD2
	move.w	camera_x,d0
	move.w	d0,right_bound
	move.w	d0,left_bound
	rts
; -------------------------------------------------------------------------

loc_8B79D2:
	subq.w	#1,byte_FFFBD4
	btst	#0,byte_FFFBD5
	beq.w	sub_8B88E6
	bra.w	sub_8B886E


; =============== S U B R O U T I N E =======================================


sub_8B79E4:
	bra.w	sub_8B7FD8


; -------------------------------------------------------------------------

unk_8B79E8:
	dc.b	4
	dc.b	0
	dc.b	1
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	1
	dc.b	$81

; =============== S U B R O U T I N E =======================================


sub_8B79F0:
	addi.l	#$3000,$1C(a6)
	jsr	MoveObject
	move.w	8(a6),d0
	move.w	$C(a6),d1
	cmp.w	d2,d1
	bcc.w	sub_8B7B0A
	rts


; =============== S U B R O U T I N E =======================================


sub_8B7A0E:
	movea.w	word_FFFBCC,a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B7A20(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B7A20:
	dc.w	sub_8B7A2C-*
	dc.w	sub_8B7A56-*
	dc.w	sub_8B7A76-*
	dc.w	sub_8B7A92-*
	dc.w	sub_8B7A76-*
	dc.w	sub_8B7AEA-*

; =============== S U B R O U T I N E =======================================


sub_8B7A2C:
	move.w	4(a4),4(a6)
	subi.w	#$1400,4(a6)
	move.b	#$80,5(a6)
	lea	unk_8B7AF2(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$3700,$20(a6)
	addq.b	#2,$25(a6)


; =============== S U B R O U T I N E =======================================


sub_8B7A56:
	move.w	8(a4),d0
	move.w	d0,8(a6)
	move.w	$C(a4),d1
	move.w	d1,$C(a6)
	tst.w	word_FFFBD2
	bne.s	locret_8B7A74
	addq.b	#2,$25(a6)
	clr.w	$26(a6)

locret_8B7A74:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B7A76:
	subq.w	#1,$26(a6)
	bpl.s	loc_8B7A82
	move.w	#$3C,$26(a6)

loc_8B7A82:
	bne.s	locret_8B7A90
	clr.l	$18(a6)
	clr.l	$1C(a6)
	addq.b	#2,$25(a6)

locret_8B7A90:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B7A92:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8B7AE8
	move.w	4(a6),4(a0)
	move.w	6(a6),6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	lea	unk_8B7B02(pc),a1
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

locret_8B7AE8:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B7AEA:
	move.w	#$110,d2
	bra.w	sub_8B79F0

; -------------------------------------------------------------------------
unk_8B7AF2:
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
unk_8B7B02:
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	3
	dc.b	$81

; =============== S U B R O U T I N E =======================================


sub_8B7B0A:
	jsr	DeleteObject
	rts


; =============== S U B R O U T I N E =======================================


sub_8B7B12:
	movea.w	word_FFFBCC,a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B7B24(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B7B24:
	dc.w	sub_8B7BBC-*
	dc.w	sub_8B7BEC-*
	dc.w	sub_8B7B30-*
	dc.w	sub_8B7B6C-*
	dc.w	sub_8B7BA8-*
	dc.w	sub_8B7B0A-*

; =============== S U B R O U T I N E =======================================


sub_8B7B30:
	clr.b	$2E(a6)
	clr.l	$1C(a6)
	move.l	#$4000,$18(a6)
	cmpi.w	#$A0,$14(a6)
	bcs.s	loc_8B7B4C
	neg.l	$18(a6)

loc_8B7B4C:
	bset	#7,5(a6)
	subi.w	#$800,4(a6)
	lea	unk_9D34B4,a0
	move.w	#$3C,d0
	moveq	#$B,d1
	bsr.w	sub_8B4B36
	addq.b	#2,$25(a6)


; =============== S U B R O U T I N E =======================================


sub_8B7B6C:
	bsr.w	sub_8B7C0C
	addi.l	#$1C00,$1C(a6)
	jsr	MoveObject
	moveq	#$D,d1
	move.w	8(a6),d0
	add.w	$C(a6),d1
	cmpi.w	#$E0,d1
	bcs.s	loc_8B7B9C
	move.l	$1C(a6),d0
	asr.l	#4,d0
	neg.l	$1C(a6)
	add.l	d0,$1C(a6)

loc_8B7B9C:
	addq.b	#3,$2E(a6)
	bcc.s	locret_8B7BA6
	addq.b	#2,$25(a6)

locret_8B7BA6:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B7BA8:
	moveq	#SFX_31,d0
	jsr	PlaySound
	move.b	#5,$12(a6)
	addq.b	#2,$25(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B7BBC:
	move.w	a6,word_FFFBD0
	move.w	4(a4),4(a6)
	subi.w	#$1800,4(a6)
	move.b	#$80,5(a6)
	move.l	#$37,$10(a6)
	move.w	word_8B7C34(pc),$20(a6)
	clr.w	$26(a6)
	addq.b	#2,$25(a6)
	clr.w	$28(a6)


; =============== S U B R O U T I N E =======================================


sub_8B7BEC:
	move.w	8(a4),d0
	move.w	d0,8(a6)
	move.w	$C(a4),d1
	move.w	d1,$C(a6)
	tst.w	word_FFFBD2
	bne.s	loc_8B7C06
	addq.b	#2,$25(a6)

loc_8B7C06:
	bchg	#7,5(a6)


; =============== S U B R O U T I N E =======================================


sub_8B7C0C:
	subq.b	#1,$26(a6)
	bcc.s	locret_8B7C32
	move.b	#4,$26(a6)
	moveq	#0,d0

loc_8B7C1A:
	move.b	$27(a6),d0
	move.w	word_8B7C34(pc,d0.w),d1
	bpl.s	loc_8B7C2A
	clr.b	$27(a6)
	bra.s	loc_8B7C1A
; -------------------------------------------------------------------------

loc_8B7C2A:
	move.w	d1,$20(a6)
	addq.b	#2,$27(a6)

locret_8B7C32:
	rts

; -------------------------------------------------------------------------
word_8B7C34:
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

; =============== S U B R O U T I N E =======================================


sub_8B7C4E:
	tst.w	word_FFFBD2
	beq.w	sub_8B7B0A
	movea.w	$2A(a6),a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B7C68(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B7C68:
	dc.w	loc_8B7C78-*
	dc.w	loc_8B7CBA-*
	dc.w	loc_8B7CBA-*
	dc.w	loc_8B7CBA-*
	dc.w	loc_8B7C82-*
	dc.w	loc_8B7CAC-*
	dc.w	loc_8B7CAC-*
	dc.w	loc_8B7CAC-*
; -------------------------------------------------------------------------

loc_8B7C78:
	move.l	#byte_FFFBDA,$10(a6)
	bra.s	loc_8B7C8A
; -------------------------------------------------------------------------

loc_8B7C82:
	move.l	#byte_FFFBF6,$10(a6)

loc_8B7C8A:
	move.w	#$3700,$20(a6)
	move.b	#1,$10(a6)
	move.w	4(a4),4(a6)
	addi.w	#$400,4(a6)
	clr.b	5(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8B7CAC:
	cmpi.b	#4,$25(a4)
	bgt.s	loc_8B7CC8
	clr.b	5(a6)
	rts
; -------------------------------------------------------------------------

loc_8B7CBA:
	cmpi.b	#2,$25(a4)
	bgt.s	loc_8B7CC8
	clr.b	5(a6)
	rts
; -------------------------------------------------------------------------

loc_8B7CC8:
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

loc_8B7CFE:
	swap	d3
	move.b	d3,(a0)+
	swap	d3
	swap	d2
	move.b	d2,(a0)+
	swap	d2
	move.w	#$1700,(a0)+
	add.l	d0,d2
	add.l	d1,d3
	dbf	d6,loc_8B7CFE
	ori.b	#$80,-(a0)
	move.b	#$80,5(a6)
	rts

; =============== S U B R O U T I N E =======================================


sub_8B7D22:
	movea.w	word_FFFBCC,a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B7D56(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)


; =============== S U B R O U T I N E =======================================


sub_8B7D34:
	tst.w	word_FFFBD2
	bne.s	locret_8B7D54
	cmpi.b	#4,$25(a6)
	bne.s	loc_8B7D46
	addq.l	#4,$10(a6)

loc_8B7D46:
	move.b	#$10,$25(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)

locret_8B7D54:
	rts

; -------------------------------------------------------------------------
off_8B7D56:
	dc.w	loc_8B7D80-*
	dc.w	loc_8B7E02-*
	dc.w	loc_8B7E4E-*
	dc.w	loc_8B7EEA-*
	dc.w	loc_8B7F22-*
	dc.w	loc_8B7F64-*
	dc.w	loc_8B7F06-*
	dc.w	loc_8B7D76-*
	dc.w	sub_8B7FD8-*
	dc.w	sub_8B7FA2-*
	dc.w	sub_8B7FA2-*
	dc.w	sub_8B7D6E-*

; =============== S U B R O U T I N E =======================================


sub_8B7D6E:
	move.w	#$F0,d2
	bra.w	sub_8B79F0

; -------------------------------------------------------------------------

loc_8B7D76:
	move.b	#4,$25(a6)
	bra.w	loc_8B7E4E
; -------------------------------------------------------------------------

loc_8B7D80:
	move.w	4(a4),4(a6)
	subi.w	#$2000,4(a6)
	move.b	#$80,5(a6)
	lea	unk_9D37A8,a0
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
	tst.w	word_FFFBD6
	bne.s	loc_8B7DFE
	moveq	#6,d0
	jsr	AllocateObject
	bpl.s	loc_8B7DE4
	rts
; -------------------------------------------------------------------------

loc_8B7DE4:
	move.w	6(a6),6(a0)
	move.w	#$2C08,$24(a0)
	move.w	a6,$2A(a0)
	move.w	#$1E,$2E(a6)
	addq.b	#2,$25(a6)

loc_8B7DFE:
	bra.w	sub_8B7D34
; -------------------------------------------------------------------------

loc_8B7E02:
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
	lea	unk_9D3786,a1
	lea	off_9D3790,a0
	jsr	sub_9D1F6C
	beq.s	loc_8B7E40
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)

loc_8B7E40:
	subq.w	#1,$2E(a6)
	bne.s	loc_8B7E4A
	addq.b	#2,$25(a6)

loc_8B7E4A:
	bra.w	sub_8B7D34
; -------------------------------------------------------------------------

loc_8B7E4E:
	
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
	lea	unk_9D3786,a1
	lea	off_9D3790,a0
	jsr	sub_9D1F6C
	beq.s	loc_8B7E8C
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)

loc_8B7E8C:
	subq.w	#1,$2E(a6)
	bpl.s	loc_8B7EA4
	move.w	#$3701,$20(a6)
	moveq	#6,d0
	and.w	time_of_day,d0
	move.w	word_8B7EE2(pc,d0.w),$2E(a6)

loc_8B7EA4:
	bne.s	loc_8B7EDE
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

loc_8B7EDE:
	bra.w	sub_8B7D34
; -------------------------------------------------------------------------
word_8B7EE2:
	dc.w	$77
	dc.w	$B3
	dc.w	$B3
	dc.w	$3B
; -------------------------------------------------------------------------

loc_8B7EEA:
	moveq	#$24,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	bsr.w	sub_8B826A
	bra.w	sub_8B7D34
; -------------------------------------------------------------------------

loc_8B7F06:
	moveq	#$24,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	bsr.w	sub_8B82B8
	bra.w	sub_8B7D34
; -------------------------------------------------------------------------

loc_8B7F22:
	subq.w	#1,$2E(a6)
	bpl.s	loc_8B7F3A
	move.w	#$3700,$20(a6)
	moveq	#6,d0
	and.w	time_of_day,d0
	move.w	word_8B7F5C(pc,d0.w),$2E(a6)

loc_8B7F3A:
	bne.s	loc_8B7F40
	addq.b	#2,$25(a6)

loc_8B7F40:
	moveq	#$24,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	bsr.w	sub_8B81FC
	bra.w	sub_8B7D34
; -------------------------------------------------------------------------
word_8B7F5C:
	dc.w	$D1
	dc.w	$D1
	dc.w	$B3
	dc.w	$EF
; -------------------------------------------------------------------------

loc_8B7F64:
	tst.b	$35(a6)
	bne.s	loc_8B7F86
	move.w	#$FFFE,$1A(a6)
	move.w	#8,$38(a6)
	move.w	#$FFFF,$1E(a6)
	move.w	#$FFFA,$3A(a6)
	addq.b	#2,$25(a6)

loc_8B7F86:
	moveq	#$24,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	bsr.w	sub_8B81FC
	bra.w	sub_8B7D34

; =============== S U B R O U T I N E =======================================


sub_8B7FA2:
	addi.l	#$2000,$1C(a6)
	jsr	MoveObject
	moveq	#$14,d1
	move.w	8(a6),d0
	add.w	$C(a6),d1
	cmpi.w	#$E0,d1
	bcs.s	locret_8B7FD6
	move.l	$1C(a6),d0
	asr.l	#2,d0
	neg.l	$1C(a6)
	add.l	$1C(a6),d0
	move.l	d0,$1C(a6)
	addq.b	#2,$25(a6)

locret_8B7FD6:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B7FD8:
	
	addq.w	#4,6(a6)
	move.w	#$800A,$24(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B7FE4:
	movea.w	word_FFFBCC,a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B7FF6(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B7FF6:
	dc.w	loc_8B8034-*
	dc.w	sub_8B80B4-*
	dc.w	loc_8B814A-*
	dc.w	loc_8B8182-*
	dc.w	loc_8B81BC-*
	dc.w	loc_8B8166-*
	dc.w	loc_8B8014-*
	dc.w	sub_8B7FD8-*
	dc.w	sub_8B7FA2-*
	dc.w	sub_8B7FA2-*
	dc.w	sub_8B800C-*

; =============== S U B R O U T I N E =======================================


sub_8B800C:
	move.w	#$F0,d2
	bra.w	sub_8B79F0

; -------------------------------------------------------------------------

loc_8B8014:
	move.b	#2,$25(a6)
	bra.w	sub_8B80B4

; =============== S U B R O U T I N E =======================================


sub_8B801E:
	tst.w	word_FFFBD2
	bne.s	locret_8B8032
	move.b	#$E,$25(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)

locret_8B8032:
	rts

; -------------------------------------------------------------------------

loc_8B8034:
	move.w	4(a4),4(a6)
	subi.w	#$2000,4(a6)
	move.b	#$80,5(a6)
	lea	unk_9D37A8,a0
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
	tst.w	word_FFFBD6
	bne.s	loc_8B80B0
	moveq	#6,d0
	jsr	AllocateObject
	bpl.s	loc_8B8098
	rts
; -------------------------------------------------------------------------

loc_8B8098:
	move.w	6(a6),6(a0)
	move.w	#$2C00,$24(a0)
	move.w	a6,$2A(a0)
	clr.w	$2E(a6)
	addq.b	#2,$25(a6)

loc_8B80B0:
	bra.w	sub_8B801E

; =============== S U B R O U T I N E =======================================


sub_8B80B4:
	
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
	lea	unk_9D3786,a1
	lea	off_9D3790,a0
	jsr	sub_9D1F6C
	beq.s	loc_8B80F2
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)

loc_8B80F2:
	subq.w	#1,$2E(a6)
	bpl.s	loc_8B8104
	moveq	#6,d0
	and.w	time_of_day,d0
	move.w	word_8B8142(pc,d0.w),$2E(a6)

loc_8B8104:
	bne.s	loc_8B813E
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

loc_8B813E:
	bra.w	sub_8B801E

; -------------------------------------------------------------------------
word_8B8142:
	dc.w	$77
	dc.w	$B3
	dc.w	$B3
	dc.w	$3B
; -------------------------------------------------------------------------

loc_8B814A:
	moveq	#$FFFFFFDC,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	bsr.w	sub_8B826A
	bra.w	sub_8B801E
; -------------------------------------------------------------------------

loc_8B8166:
	moveq	#$FFFFFFDC,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	bsr.w	sub_8B82B8
	bra.w	sub_8B801E
; -------------------------------------------------------------------------

loc_8B8182:
	subq.w	#1,$2E(a6)
	bpl.s	loc_8B8194
	moveq	#6,d0
	and.w	time_of_day,d0
	move.w	word_8B81B4(pc,d0.w),$2E(a6)

loc_8B8194:
	bne.s	loc_8B819A
	addq.b	#2,$25(a6)

loc_8B819A:
	moveq	#$FFFFFFDC,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	bsr.s	sub_8B81FC
	bra.w	sub_8B801E
; -------------------------------------------------------------------------
word_8B81B4:
	dc.w	$D1
	dc.w	$D1
	dc.w	$B3
	dc.w	$EF
; -------------------------------------------------------------------------

loc_8B81BC:
	move.b	#$80,d0
	cmp.b	$35(a6),d0
	bne.s	loc_8B81E2
	addq.b	#2,$25(a6)
	move.w	#2,$1A(a6)
	move.w	#$FFF8,$38(a6)
	move.w	#$FFFF,$1E(a6)
	move.w	#$FFFA,$3A(a6)

loc_8B81E2:
	moveq	#$FFFFFFDC,d0
	moveq	#$FFFFFFE4,d1
	add.w	8(a4),d0
	add.w	$C(a4),d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	bsr.s	sub_8B81FC
	bra.w	sub_8B801E

; =============== S U B R O U T I N E =======================================


sub_8B81FC:
	move.w	d0,d3
	move.w	d1,d4
	move.w	$34(a6),d0
	move.w	$36(a6),d1
	add.w	d1,d0
	move.w	d0,$34(a6)
	moveq	#0,d2
	move.b	$35(a6),d2
	jsr	CalcSine
	asr.w	#8,d0
	asr.w	#8,d1
	add.w	d3,d0
	add.w	d4,d1
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	addi.b	#$10,d2
	andi.w	#$E0,d2
	lsr.w	#4,d2
	lea	off_9D3798,a0
	adda.w	d2,a0
	adda.w	(a0),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	movea.w	p1_object,a0
	jsr	CheckObjCollision
	bcs.s	loc_8B8260
	movea.w	p2_object,a0
	jsr	CheckObjCollision
	bcc.s	locret_8B8268

loc_8B8260:
	moveq	#1,d0
	jmp	sub_88FBB2
; -------------------------------------------------------------------------

locret_8B8268:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B826A:
	move.w	$1E(a6),d2
	beq.s	loc_8B828C
	add.w	$1C(a6),d2
	move.w	d2,$1C(a6)
	move.w	$3A(a6),d3
	cmp.w	d2,d3
	bne.s	loc_8B8284
	clr.w	$1E(a6)

loc_8B8284:
	add.w	d2,d1
	move.w	d1,$C(a6)
	rts
; -------------------------------------------------------------------------

loc_8B828C:
	move.w	$18(a6),d2
	add.w	$1A(a6),d2
	move.w	d2,$18(a6)
	move.w	$38(a6),d3
	cmp.w	d2,d3
	bne.s	loc_8B82B0
	addq.b	#2,$25(a6)
	clr.w	$26(a6)
	clr.w	$2E(a6)
	neg.w	$1A(a6)

loc_8B82B0:
	add.w	d2,d0
	move.w	d0,8(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B82B8:
	move.w	$1A(a6),d2
	beq.s	loc_8B82DA
	add.w	$18(a6),d2
	move.w	d2,$18(a6)
	move.w	$38(a6),d3
	cmp.w	d2,d3
	bne.s	loc_8B82D2
	clr.w	$1A(a6)

loc_8B82D2:
	add.w	d2,d0
	move.w	d0,8(a6)
	rts
; -------------------------------------------------------------------------

loc_8B82DA:
	move.w	$1C(a6),d2
	add.w	$1E(a6),d2
	move.w	d2,$1C(a6)
	move.w	$3A(a6),d3
	cmp.w	d2,d3
	bne.s	loc_8B82FE
	addq.b	#2,$25(a6)
	clr.w	$26(a6)
	clr.w	$2E(a6)
	neg.w	$1E(a6)

loc_8B82FE:
	add.w	d2,d1
	move.w	d1,$C(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8B8306:
	move.w	word_FFFBCC,d0
	movea.w	d0,a4
	bset	#1,$25(a6)
	bne.s	loc_8B833A
	move.w	4(a4),4(a6)
	addi.w	#$800,4(a6)
	move.b	#$80,5(a6)
	lea	unk_8B8356(pc),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$3700,$20(a6)

loc_8B833A:
	move.w	8(a4),d0
	move.w	d0,8(a6)
	move.w	$C(a4),d1
	move.w	d1,$C(a6)
	cmpi.b	#$C,$25(a4)
	beq.w	sub_8B7B0A
	rts

; -------------------------------------------------------------------------
unk_8B8356:
	dc.b	0
	dc.b	0
	dc.b	7
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	7
	dc.b	$81

; =============== S U B R O U T I N E =======================================


sub_8B835E:
	tst.w	word_FFFBD2
	beq.w	sub_8B7B0A
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B8374(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B8374:
	dc.w	loc_8B8382-*
	dc.w	loc_8B83B2-*
	dc.w	sub_8B7B0A-*
	dc.w	sub_8B7B0A-*
	dc.w	sub_8B7B0A-*
	dc.w	sub_8B7B0A-*
	dc.w	sub_8B7B0A-*
; -------------------------------------------------------------------------

loc_8B8382:
	move.l	#$305,$10(a6)
	move.w	#$6080,4(a6)
	move.w	#$203,$20(a6)
	moveq	#$10,d0
	add.b	$22(a1),d0
	andi.w	#$E0,d0
	lsr.w	#3,d0
	movem.w	word_8B83DE(pc,d0.w),d1-d2
	movem.w	d1-d2,$18(a6)
	addq.b	#2,$25(a6)

loc_8B83B2:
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
; -------------------------------------------------------------------------
word_8B83DE:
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

; =============== S U B R O U T I N E =======================================


sub_8B83FE:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B840C(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B840C:
	dc.w	loc_8B8410-*
	dc.w	loc_8B8436-*
; -------------------------------------------------------------------------

loc_8B8410:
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

loc_8B8436:
	subq.w	#1,$26(a6)
	ble.w	sub_8B7B0A
	moveq	#7,d0
	and.w	$26(a6),d0
	bne.s	locret_8B8490
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	locret_8B8490
	move.w	#$3800,6(a0)
	move.w	#$8002,$24(a0)
	move.b	4(a6),4(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	jsr	sub_8905FA
	move.w	d0,d1
	rol.w	#3,d1
	and.w	$30(a6),d0
	and.w	$32(a6),d1
	sub.w	$34(a6),d0
	sub.w	$36(a6),d1
	add.w	d0,8(a0)
	add.w	d1,$C(a0)

locret_8B8490:
	rts

; =============== S U B R O U T I N E =======================================


sub_8B8492:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B84A0(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B84A0:
	dc.w	loc_8B84CE-*
	dc.w	loc_8B854C-*
	dc.w	loc_8B8530-*
	dc.w	loc_8B8566-*
	dc.w	loc_8B8590-*
	dc.w	sub_8B7B0A-*
byte_8B84AC:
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
unk_8B84B8:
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
; -------------------------------------------------------------------------

loc_8B84CE:
	subi.w	#$800,4(a6)
	move.b	#$80,5(a6)
	move.l	#$400,$10(a6)
	move.w	#$501,$20(a6)
	move.l	#$2000,$18(a6)
	tst.b	$38(a6)
	beq.s	loc_8B84FA
	neg.l	$18(a6)

loc_8B84FA:
	clr.l	$1C(a6)
	move.b	#0,$37(a6)
	move.b	#0,$39(a6)
	move.w	#$100,$3E(a6)
	moveq	#0,d0
	move.b	$36(a6),d0
	move.b	byte_8B84AC(pc,d0.w),d1
	ext.w	d1
	move.w	d1,$28(a6)
	move.b	#3,$26(a6)
	move.w	$2E(a6),$30(a6)
	addq.b	#2,$25(a6)

loc_8B8530:
	subq.b	#1,$26(a6)
	bne.s	loc_8B8548
	move.w	$2E(a6),d0
	lea	unk_8B84B8(pc),a0
	move.b	(a0,d0.w),$26(a6)
	addq.b	#2,$25(a6)

loc_8B8548:
	bra.w	sub_8BA7DE
; -------------------------------------------------------------------------

loc_8B854C:
	subq.b	#1,$26(a6)
	bne.s	loc_8B8562
	move.b	#2,$21(a6)
	move.b	#6,$26(a6)
	addq.b	#2,$25(a6)

loc_8B8562:
	bra.w	sub_8BA7DE
; -------------------------------------------------------------------------

loc_8B8566:
	subq.b	#1,$26(a6)
	bne.w	sub_8BA7DE
	move.w	$2E(a6),d0
	move.b	byte_8B85BA(pc,d0.w),d2
	jsr	CalcSine
	ext.l	d0
	ext.l	d1
	lsl.l	#4,d0
	lsl.l	#4,d1
	move.l	d0,$18(a6)
	move.l	d1,$1C(a6)
	addq.b	#2,$25(a6)

loc_8B8590:
	bchg	#7,5(a6)
	addi.l	#$E00,$1C(a6)
	jsr	MoveObject
	move.w	$C(a6),d0
	add.w	$28(a6),d0
	cmpi.w	#$E0,d0
	bcs.s	loc_8B85B6
	addq.b	#2,$25(a6)

loc_8B85B6:
	bra.w	sub_8BA7DE
; -------------------------------------------------------------------------
byte_8B85BA:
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

; =============== S U B R O U T I N E =======================================


sub_8B85D0:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B85DE(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B85DE:
	dc.w	loc_8B85EE-*
	dc.w	loc_8B866A-*
	dc.w	loc_8B867C-*
	dc.w	loc_8B86B8-*
	dc.w	loc_8B86FA-*
	dc.w	loc_8B8718-*
	dc.w	loc_8B8744-*
	dc.w	loc_8B875C-*
; -------------------------------------------------------------------------

loc_8B85EE:
	move.w	#$2C80,4(a6)
	move.w	#$3700,$20(a6)
	move.w	#$140,8(a6)
	move.w	#$158,$C(a6)
	clr.l	$18(a6)
	move.l	#$FFFF4000,$1C(a6)
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8B8666
	move.w	6(a6),6(a0)
	move.w	4(a6),4(a0)
	move.w	#$3600,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_8B8666
	move.w	6(a6),6(a0)
	move.w	4(a6),4(a0)
	move.w	#$3800,$24(a0)
	move.w	a6,$2A(a0)
	lea	unk_9D38E2,a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)

loc_8B8666:
	addq.b	#2,$25(a6)

loc_8B866A:
	btst	#3,byte_FFC21D
	bne.s	loc_8B867A
	addq.b	#2,$25(a6)
	clr.w	$28(a6)

loc_8B867A:
	bra.s	loc_8B869C
; -------------------------------------------------------------------------

loc_8B867C:
	jsr	MoveObject
	cmpi.w	#$B8,$C(a6)
	bcc.s	loc_8B869C
	clr.w	$26(a6)
	movea.w	word_FFFBC0,a4
	move.b	#$80,$29(a4)
	addq.b	#2,$25(a6)

loc_8B869C:
	move.w	8(a6),d6
	moveq	#$20,d7
	add.w	$C(a6),d7
	movea.w	p1_object,a0
	bsr.s	sub_8B86B0
	movea.w	p2_object,a0

; =============== S U B R O U T I N E =======================================


sub_8B86B0:
	move.w	d6,d0
	move.w	d7,d1
	bra.w	sub_8B4B5E

; -------------------------------------------------------------------------

loc_8B86B8:
	lea	off_9D38CC,a0
	lea	unk_9D38B4,a1
	jsr	sub_9D1F6C
	bcc.s	loc_8B86EC
	addq.b	#2,$25(a6)
	clr.b	$26(a6)
	movea.w	p1_object,a0
	bsr.s	sub_8B86DE
	movea.w	p2_object,a0

; =============== S U B R O U T I N E =======================================


sub_8B86DE:
	moveq	#0,d0
	move.l	#$FFFF0000,d1
	jmp	sub_88FB26

; -------------------------------------------------------------------------

loc_8B86EC:
	beq.s	loc_8B86F8
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)

loc_8B86F8:
	bra.s	loc_8B869C
; -------------------------------------------------------------------------

loc_8B86FA:
	subq.b	#1,$26(a6)
	bpl.s	loc_8B870C
	move.w	#$5080,4(a6)
	move.b	#$1D,$26(a6)

loc_8B870C:
	bne.s	locret_8B8716
	addq.b	#2,$25(a6)
	clr.w	$26(a6)

locret_8B8716:
	rts
; -------------------------------------------------------------------------

loc_8B8718:
	lea	off_9D38CC,a0
	lea	unk_9D38C0,a1
	jsr	sub_9D1F6C
	bcc.s	loc_8B8736
	addq.b	#2,$25(a6)
	neg.l	$1C(a6)
	rts
; -------------------------------------------------------------------------

loc_8B8736:
	beq.s	locret_8B8742
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)

locret_8B8742:
	rts
; -------------------------------------------------------------------------

loc_8B8744:
	jsr	MoveObject
	cmpi.w	#$108,$16(a6)
	bcs.s	locret_8B875A
	addq.b	#2,$25(a6)
	clr.w	4(a6)

locret_8B875A:
	rts
; -------------------------------------------------------------------------

loc_8B875C:
	move.w	#$3C00,$24(a6)
	rts

; =============== S U B R O U T I N E =======================================


sub_8B8764:
	movea.w	$2A(a6),a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B8776(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B8776:
	dc.w	loc_8B877A-*
	dc.w	loc_8B8792-*
; -------------------------------------------------------------------------

loc_8B877A:
	move.w	#$5480,4(a6)
	move.l	#$37,$10(a6)
	move.w	#$3800,$20(a6)
	addq.b	#2,$25(a6)

loc_8B8792:
	tst.w	4(a4)
	beq.w	sub_8B7B0A
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	rts

; =============== S U B R O U T I N E =======================================


sub_8B87A8:
	movea.w	$2A(a6),a4
	tst.w	4(a4)
	beq.w	sub_8B7B0A
	btst	#1,$25(a6)
	bne.s	loc_8B87E6
	move.w	#$2880,4(a6)
	move.w	#$140,8(a6)
	move.w	#$104,$C(a6)
	move.l	#$300,$10(a6)
	move.w	#$203,$20(a6)
	move.w	#$1C24,$22(a6)
	addq.b	#2,$25(a6)

loc_8B87E6:
	move.w	8(a6),d4
	move.w	$C(a6),d5
	sub.w	cam_x_target,d4
	sub.w	cam_y_target,d5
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


; =============== S U B R O U T I N E =======================================


sub_8B8828:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B8836(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B8836:
	dc.w	loc_8B883A-*
	dc.w	loc_8B885E-*
; -------------------------------------------------------------------------

loc_8B883A:
	move.l	#$900,$10(a6)
	move.w	#$5C80,4(a6)
	move.l	#$13F,$38(a6)
	move.l	#$EF,$3C(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8B885E:
	movea.w	word_FFFBC0,a0
	cmpi.b	#$10,$25(a0)
	beq.w	sub_8B7B0A
	rts

; =============== S U B R O U T I N E =======================================


sub_8B886E:
	movea.l	word_FFFC16,a0
	move.w	#$3C,d0
	moveq	#$F,d1
	bra.w	sub_8B4B36

; -------------------------------------------------------------------------

loc_8B887C:
	moveq	#6,d0
	and.w	time_of_day,d0
	lea	off_9D3234,a0
	lea	8(a0),a1
	adda.w	d0,a0
	adda.w	d0,a1
	adda.w	(a0),a0
	adda.w	(a1),a1
	move.l	a0,dword_FFFC12
	move.l	a1,word_FFFC16
	moveq	#6,d0
	and.w	time_of_day,d0
	move.w	word_8B88D8(pc,d0.w),d0
	jsr	ConvMarsColorToMd
	ori.w	#$8000,d0
	move.w	#$7A,d1
	exg.l	d0,d1
	jsr	QueueMarsColor
	lea	word_8B88E0(pc),a0
	move.w	#$7B,d0
	moveq	#3,d1
	bsr.w	sub_8B4B36
	movea.l	dword_FFFC12,a0
	move.w	#$3C,d0
	moveq	#$3D,d1
	bra.w	sub_8B4B36
; -------------------------------------------------------------------------
word_8B88D8:
	dc.w	$640
	dc.w	$8E00
	dc.w	$424
	dc.w	$400
word_8B88E0:
	dc.w	$214
	dc.w	$318
	dc.w	$3DD

; =============== S U B R O U T I N E =======================================


sub_8B88E6:
	movea.l	dword_FFFC12,a0
	move.w	#$3C,d0
	moveq	#$10,d1
	bra.w	sub_8B4B36

; -------------------------------------------------------------------------