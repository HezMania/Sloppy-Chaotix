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
off_8B88F4:
	dc.w	loc_8B8928-*
	dc.w	sub_8B9364-*
	dc.w	sub_8B9364-*
	dc.w	sub_8B936C-*
	dc.w	sub_8B959A-*
	dc.w	sub_8B959A-*
	dc.w	sub_8B96BA-*
	dc.w	sub_8B97B6-*
	dc.w	sub_8B97B6-*
	dc.w	sub_8B9A36-*
	dc.w	sub_8B9A36-*
	dc.w	sub_8B9A36-*
	dc.w	sub_8B9F52-*
	dc.w	sub_8B9F52-*
	dc.w	sub_8B9F52-*
	dc.w	sub_8BA042-*
	dc.w	sub_8BA042-*
	dc.w	sub_8BA042-*
	dc.w	sub_8BA042-*
	dc.w	sub_8BA042-*
	dc.w	sub_8BA042-*
	dc.w	loc_8BA142-*
	dc.w	sub_8BA68A-*
	dc.w	sub_8B9364-*
	dc.w	sub_8BA556-*
	dc.w	sub_8BA800-*
; -------------------------------------------------------------------------

loc_8B8928:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B8936(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
; -------------------------------------------------------------------------
off_8B8936:
	dc.w	loc_8B8974-*
	dc.w	loc_8B8A58-*
	dc.w	loc_8B8A1E-*
	dc.w	loc_8B8AA4-*
	dc.w	loc_8B8B28-*
	dc.w	loc_8B8B4E-*
	dc.w	loc_8B8E02-*
	dc.w	loc_8B8B6A-*
	dc.w	loc_8B8EC8-*
	dc.w	loc_8B8C0C-*
	dc.w	loc_8B8C5A-*
	dc.w	loc_8B8C92-*
	dc.w	loc_8B8CC8-*
	dc.w	loc_8B8D0A-*
	dc.w	loc_8B8D48-*
	dc.w	loc_8B8D8C-*
	dc.w	loc_8B8DC6-*
	dc.w	loc_8B8DFC-*
	dc.w	loc_8B8E02-*
	dc.w	loc_8B8E3C-*
	dc.w	loc_8B8F0C-*
	dc.w	loc_8B8EC8-*
	dc.w	loc_8B8968-*
	dc.w	loc_8B8F60-*
	dc.w	loc_8B8F8A-*
; -------------------------------------------------------------------------

loc_8B8968:
	move.b	#$12,$25(a6)
	bra.w	loc_8B8C0C
; -------------------------------------------------------------------------
	rts
; -------------------------------------------------------------------------

loc_8B8974:
	clr.w	4(a6)
	move.w	#3,d0
	jsr	sub_8817FA
	move.w	#0,(a0)+
	move.w	#$FFEC,(a0)+
	move.w	#0,(a0)+
	move.w	#$14,(a0)+
	move.w	#$14,(a0)+
	move.w	#0,(a0)+
	move.w	#$FFEC,(a0)+
	move.w	#$14,(a0)+
	move.w	#0,(a0)+
	move.w	#$104,d0
	jsr	sub_8817FA
	move.w	#$14,(a0)+
	move.w	#$FFD8,(a0)+
	move.w	#0,(a0)+
	move.w	#$14,(a0)+
	move.w	#$28,(a0)+
	move.w	#0,(a0)+
	move.w	#$FFEC,(a0)+
	move.w	#$28,(a0)+
	move.w	#0,(a0)+
	move.w	#$FFEC,(a0)+
	move.w	#$FFD8,(a0)+
	move.w	#0,(a0)+
	move.w	cam_x_target,8(a6)
	move.w	cam_y_target,$C(a6)
	addi.w	#$A0,8(a6)
	addi.w	#$130,$C(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	clr.w	$26(a6)
	lea	$30(a6),a0
	clr.l	(a0)+
	clr.l	(a0)+
	clr.l	(a0)+
	clr.l	(a0)
	bsr.w	sub_8B4B6C
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8B8A1E:
	lea	unk_8B8A54(pc),a0
	jsr	sub_882EF8
	lea	word_FFFBC0,a0
	move.w	a6,(a0)+
	moveq	#4,d0

loc_8B8A30:
	clr.l	(a0)+
	clr.l	(a0)+
	clr.l	(a0)+
	clr.l	(a0)+
	clr.l	(a0)+
	clr.l	(a0)+
	dbf	d0,loc_8B8A30
	move.w	#8,word_FFFC2E
	bsr.w	sub_8B9A00
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

unk_8B8A54:
	dc.b	$2C
	dc.b	$3C
	dc.b	$FF
	dc.b	0

; =============== S U B R O U T I N E =======================================


loc_8B8A58:
	moveq	#6,d0
	and.w	time_of_day,d0
	add.w	d0,d0
	move.w	d0,-(sp)
	movea.l	off_8B8A84(pc,d0.w),a0
	move.w	#$E0,d0
	moveq	#$1F,d1
	jsr	LoadMarsPalette
	move.w	(sp)+,d0
	movea.l	off_8B8A94(pc,d0.w),a0
	jsr	sub_882F1C
	addq.b	#2,$25(a6)
	rts

; -------------------------------------------------------------------------
off_8B8A84:
	dc.l	word_881BDE
	dc.l	word_881C1E
	dc.l	word_881C5E
	dc.l	word_881C9E
off_8B8A94:
	dc.l	unk_9D8A6C
	dc.l	unk_9D8A6C
	dc.l	unk_9D8A6C
	dc.l	unk_9D8ACA
; -------------------------------------------------------------------------

loc_8B8AA4:
	moveq	#6,d0
	jsr	GetFreeObjectsLeft
	cmpi.w	#$15,d0
	bge.s	loc_8B8AB4
	rts
; -------------------------------------------------------------------------

loc_8B8AB4:
	moveq	#6,d0
	jsr	AllocateObject
	move.w	6(a6),6(a0)
	move.w	#$2A00,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	move.w	a0,word_FFFC2A
	move.w	#$600,d6
	moveq	#5,d7

loc_8B8ADA:
	moveq	#6,d0
	jsr	AllocateObject
	move.w	6(a6),6(a0)
	move.w	d6,$24(a0)
	move.w	a6,$2A(a0)
	clr.w	$28(a0)
	addi.w	#$200,d6
	dbf	d7,loc_8B8ADA
	clr.w	word_FFFBCA
	clr.w	word_FFFBCC
	move.w	#0,byte_FFFBCE
	move.w	#$C000,byte_FFFBC2
	move.w	#$A00,word_FFFBC4
	clr.b	$26(a6)
	move.b	#$81,$28(a6)
	addq.b	#2,$25(a6)
	bra.w	sub_8B9026
; -------------------------------------------------------------------------

loc_8B8B28:
	subq.w	#8,$C(a6)
	move.w	cam_y_target,d0
	addi.w	#$40,d0
	cmp.w	$C(a6),d0
	blt.s	loc_8B8B4A
	move.w	d0,$C(a6)
	clr.b	$26(a6)
	clr.w	$2E(a6)
	addq.b	#2,$25(a6)

loc_8B8B4A:
	bra.w	sub_8B9026
; -------------------------------------------------------------------------

loc_8B8B4E:
	subi.w	#$10,word_FFFBC4
	cmpi.w	#$80,word_FFFBC4
	bne.s	loc_8B8B66
	addq.b	#2,$25(a6)
	move.w	#1,byte_FFFBCE

loc_8B8B66:
	bra.w	sub_8B9026
; -------------------------------------------------------------------------

loc_8B8B6A:
	bclr	#0,byte_FFFBCF
	beq.s	loc_8B8B9A
	move.w	#$2A00,byte_FFFBC2
	move.w	#$FFC0,word_FFFBC4
	move.w	#8,byte_FFFBCE
	move.b	#$80,$28(a6)
	move.b	#$1E,$26(a6)
	movea.w	word_FFFC30,a1
	move.b	#$80,$28(a1)

loc_8B8B9A:
	move.w	word_FFFBC4,d2
	bne.s	loc_8B8BB0
	subq.b	#1,$26(a6)
	bne.s	loc_8B8BB0
	ori.w	#1,byte_FFFBCE
	addq.b	#2,$25(a6)

loc_8B8BB0:
	add.w	d2,byte_FFFBC2
	cmpi.w	#$2400,byte_FFFBC2
	bcc.s	loc_8B8BC0
	clr.w	word_FFFBC4

loc_8B8BC0:
	moveq	#0,d2
	move.b	byte_FFFBC2,d2
	neg.b	d2
	addi.b	#$40,d2
	jsr	CalcSine
	move.w	d1,d2
	ext.l	d0
	move.l	d0,d1
	add.l	d0,d0
	add.l	d0,d0
	add.l	d1,d0
	asl.l	#5,d0
	swap	d0
	move.w	d0,word_FFFC28
	move.w	d2,d0
	ext.l	d0
	move.l	d0,d1
	add.l	d0,d0
	add.l	d0,d0
	add.l	d1,d0
	asl.l	#5,d0
	swap	d0
	move.w	word_FFFC22,d1
	sub.w	d0,d1
	move.w	d1,word_FFFC1A
	move.w	word_FFFC26,d1
	add.w	d0,d1
	move.w	d1,word_FFFC1E
	rts
; -------------------------------------------------------------------------

loc_8B8C0C:
	
	bclr	#0,byte_FFFBCF
	beq.s	loc_8B8C38
	move.w	#$C000,byte_FFFBC2
	move.w	#$100,word_FFFBC4
	clr.w	word_FFFBCA
	clr.w	word_FFFBCC
	clr.b	$26(a6)
	move.b	#$81,$28(a6)
	move.w	#0,byte_FFFBCE

loc_8B8C38:
	addq.b	#1,$26(a6)
	cmpi.b	#$78,$26(a6)
	bne.s	loc_8B8C52
	clr.b	$26(a6)
	ori.w	#1,byte_FFFBCE
	addq.b	#2,$25(a6)

loc_8B8C52:
	bsr.w	sub_8B9026
	bra.w	loc_8B8FA6
; -------------------------------------------------------------------------

loc_8B8C5A:
	bclr	#0,byte_FFFBCF
	beq.s	loc_8B8C7A
	move.w	#4,byte_FFFBCE
	move.w	#$200,word_FFFBC4
	move.w	#4,word_FFFBCA
	move.w	#$80,word_FFFBCC

loc_8B8C7A:
	tst.w	word_FFFBCC
	bne.s	loc_8B8C8A
	ori.w	#1,byte_FFFBCE
	addq.b	#2,$25(a6)

loc_8B8C8A:
	bsr.w	sub_8B9026
	bra.w	loc_8B8FA6
; -------------------------------------------------------------------------

loc_8B8C92:
	bclr	#0,byte_FFFBCF
	beq.s	loc_8B8CB0
	move.w	#$200,word_FFFBC4
	move.w	#6,byte_FFFBCE
	clr.w	word_FFFBCA
	move.w	#$C0,word_FFFBCC

loc_8B8CB0:
	tst.w	word_FFFBCC
	bne.s	loc_8B8CC0
	ori.w	#1,byte_FFFBCE
	addq.b	#2,$25(a6)

loc_8B8CC0:
	bsr.w	sub_8B9026
	bra.w	loc_8B8FA6
; -------------------------------------------------------------------------

loc_8B8CC8:
	bclr	#0,byte_FFFBCF
	beq.s	loc_8B8CEE
	clr.w	$2E(a6)
	move.l	#$FFFF4000,$18(a6)
	move.w	#$200,word_FFFBC4
	move.w	#6,byte_FFFBCE
	move.w	#$C0,word_FFFBCC

loc_8B8CEE:
	move.w	#$3C,d0
	bsr.w	sub_8B8FCC
	bne.s	loc_8B8D02
	ori.w	#1,byte_FFFBCE
	addq.b	#2,$25(a6)

loc_8B8D02:
	bsr.w	sub_8B9026
	bra.w	loc_8B8FA6
; -------------------------------------------------------------------------

loc_8B8D0A:
	bclr	#0,byte_FFFBCF
	beq.s	loc_8B8D2C
	move.l	#$C000,$18(a6)
	move.w	#$200,word_FFFBC4
	move.w	#6,byte_FFFBCE
	move.w	#$FF40,word_FFFBCC

loc_8B8D2C:
	move.w	#$104,d0
	bsr.w	sub_8B8FCC
	bne.s	loc_8B8D40
	ori.w	#1,byte_FFFBCE
	addq.b	#2,$25(a6)

loc_8B8D40:
	bsr.w	sub_8B9026
	bra.w	loc_8B8FA6
; -------------------------------------------------------------------------

loc_8B8D48:
	bclr	#0,byte_FFFBCF
	beq.s	loc_8B8D6A
	move.l	#$FFFF8000,$18(a6)
	move.w	#$200,word_FFFBC4
	move.w	#6,byte_FFFBCE
	move.w	#$C0,word_FFFBCC

loc_8B8D6A:
	move.w	#$A0,d0
	bsr.w	sub_8B8FCC
	bne.s	loc_8B8D84
	tst.b	$2F(a6)
	bne.s	loc_8B8D84
	ori.w	#1,byte_FFFBCE
	addq.b	#2,$25(a6)

loc_8B8D84:
	bsr.w	sub_8B9026
	bra.w	loc_8B8FA6
; -------------------------------------------------------------------------

loc_8B8D8C:
	bclr	#0,byte_FFFBCF
	beq.s	loc_8B8DAA
	clr.l	$18(a6)
	move.w	#$200,word_FFFBC4
	move.w	#2,byte_FFFBCE
	move.w	#$FF40,word_FFFBCC

loc_8B8DAA:
	tst.w	word_FFFBCC
	bne.s	loc_8B8DBA
	ori.w	#1,byte_FFFBCE
	addq.b	#2,$25(a6)

loc_8B8DBA:
	addq.w	#2,$2E(a6)
	bsr.w	sub_8B9026
	bra.w	loc_8B8FA6
; -------------------------------------------------------------------------

loc_8B8DC6:
	bclr	#0,byte_FFFBCF
	beq.s	loc_8B8DE4
	move.w	#$200,word_FFFBC4
	clr.w	byte_FFFBCE
	move.w	#$4000,word_FFFBCA
	move.w	#$FF80,word_FFFBCC

loc_8B8DE4:
	tst.w	word_FFFBCC
	bne.s	loc_8B8DF4
	ori.w	#1,byte_FFFBCE
	addq.b	#2,$25(a6)

loc_8B8DF4:
	bsr.w	sub_8B9026
	bra.w	loc_8B8FA6
; -------------------------------------------------------------------------

loc_8B8DFC:
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8B8E02:
	bclr	#0,byte_FFFBCF
	beq.s	loc_8B8E14
	clr.b	byte_FFFBC3
	move.w	#$100,word_FFFBC4

loc_8B8E14:
	moveq	#$7F,d0
	and.b	byte_FFFBC2,d0
	cmpi.b	#$40,d0
	bne.s	loc_8B8E34
	move.w	#$C000,byte_FFFBC2
	clr.w	word_FFFBC4
	ori.w	#1,byte_FFFBCE
	addq.b	#2,$25(a6)

loc_8B8E34:
	bsr.w	sub_8B9026
	bra.w	loc_8B8FA6
; -------------------------------------------------------------------------

loc_8B8E3C:
	bclr	#0,byte_FFFBCF
	beq.s	loc_8B8E5C
	move.w	#$2A00,byte_FFFBC2
	move.w	#$FFC0,word_FFFBC4
	move.w	#8,byte_FFFBCE
	move.b	#$80,$28(a6)

loc_8B8E5C:
	move.w	word_FFFBC4,d2
	add.w	d2,byte_FFFBC2
	bgt.s	loc_8B8E7C
	clr.w	byte_FFFBC2
	clr.w	word_FFFBC4
	clr.w	$30(a6)
	ori.w	#1,byte_FFFBCE
	addq.b	#2,$25(a6)

loc_8B8E7C:
	moveq	#0,d2
	move.b	byte_FFFBC2,d2
	neg.b	d2
	addi.b	#$40,d2
	jsr	CalcSine
	move.w	d1,d2
	ext.l	d0
	move.l	d0,d1
	add.l	d0,d0
	add.l	d0,d0
	add.l	d1,d0
	asl.l	#5,d0
	swap	d0
	move.w	d0,word_FFFC28
	move.w	d2,d0
	ext.l	d0
	move.l	d0,d1
	add.l	d0,d0
	add.l	d0,d0
	add.l	d1,d0
	asl.l	#5,d0
	swap	d0
	move.w	word_FFFC22,d1
	sub.w	d0,d1
	move.w	d1,word_FFFC1A
	move.w	word_FFFC26,d1
	add.w	d0,d1
	move.w	d1,word_FFFC1E
	rts
; -------------------------------------------------------------------------

loc_8B8EC8:
	bclr	#0,byte_FFFBCF
	beq.s	loc_8B8EE6
	move.w	#$40,word_FFFBC4
	move.b	#$80,$28(a6)
	movea.w	word_FFFC2A,a0
	move.b	#$80,$28(a0)

loc_8B8EE6:
	move.w	word_FFFBC4,d2
	add.w	d2,byte_FFFBC2
	cmpi.b	#$2B,byte_FFFBC2
	blt.s	loc_8B8E7C
	clr.w	word_FFFBC4
	clr.w	$30(a6)
	ori.w	#1,byte_FFFBCE
	addq.b	#2,$25(a6)
	bra.w	loc_8B8E7C
; -------------------------------------------------------------------------

loc_8B8F0C:
	bclr	#0,byte_FFFBCF
	beq.s	loc_8B8F34
	clr.b	$29(a6)
	move.b	#$82,$28(a6)
	movea.w	word_FFFC2A,a0
	move.b	#$82,$28(a0)
	move.w	#$C,$30(a6)
	move.w	#$C,byte_FFFC2C

loc_8B8F34:
	tst.w	word_FFFC2E
	ble.s	loc_8B8F52
	bclr	#7,$29(a6)
	beq.s	locret_8B8F50
	clr.w	$28(a6)
	ori.w	#1,byte_FFFBCE
	addq.b	#2,$25(a6)

locret_8B8F50:
	rts
; -------------------------------------------------------------------------

loc_8B8F52:
	ori.w	#1,byte_FFFBCE
	move.b	#$2E,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8B8F60:
	bclr	#0,byte_FFFBCF
	beq.s	loc_8B8F78
	move.b	#$83,$28(a6)
	movea.w	word_FFFC2A,a0
	move.b	#$83,$28(a0)

loc_8B8F78:
	bclr	#7,$29(a6)
	beq.s	locret_8B8F88
	clr.b	$26(a6)
	addq.b	#2,$25(a6)

locret_8B8F88:
	rts
; -------------------------------------------------------------------------

loc_8B8F8A:
	addq.b	#2,$26(a6)
	bcc.s	locret_8B8FA4
	addi.l	#$2710,score
	jsr	sub_891058
	jsr	DeleteObject

locret_8B8FA4:
	rts
; -------------------------------------------------------------------------

loc_8B8FA6:
	movea.w	p1_object,a0
	bsr.w	sub_8B4AB8
	bcc.s	loc_8B8FB8
	moveq	#1,d0
	jmp	sub_88FBB2
; -------------------------------------------------------------------------

loc_8B8FB8:
	movea.w	p2_object,a0
	bsr.w	sub_8B4AB8
	bcc.s	locret_8B8FCA
	moveq	#1,d0
	jmp	sub_88FBB2
; -------------------------------------------------------------------------

locret_8B8FCA:
	rts

; =============== S U B R O U T I N E =======================================


sub_8B8FCC:
	move.w	cam_x_target,d3
	add.w	d0,d3
	move.w	$2E(a6),d2
	addq.w	#2,$2E(a6)
	jsr	CalcSine
	ext.l	d1
	add.l	d1,d1
	add.l	d1,d1
	add.l	d1,d1
	add.l	d1,$C(a6)
	move.l	8(a6),d0
	move.l	$18(a6),d1
	bmi.s	loc_8B9010
	bpl.s	loc_8B8FFA
	rts
; -------------------------------------------------------------------------

loc_8B8FFA:
	add.l	d0,d1
	move.l	d1,8(a6)
	swap	d1
	cmp.w	d3,d1
	blt.s	locret_8B900E
	move.w	d3,8(a6)
	clr.l	$18(a6)

locret_8B900E:
	rts
; -------------------------------------------------------------------------

loc_8B9010:
	add.l	d0,d1
	move.l	d1,8(a6)
	swap	d1
	cmp.w	d3,d1
	bgt.s	locret_8B9024
	move.w	d3,8(a6)
	clr.l	$18(a6)

locret_8B9024:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B9026:
	lea	word_FFFBCA,a0
	lea	word_FFFBCC,a1
	moveq	#6,d0
	and.w	byte_FFFBCE,d0
	lea	off_8B903C(pc,d0.w),a2
	adda.w	(a2),a2
	jmp	(a2)

; -------------------------------------------------------------------------
off_8B903C:
	dc.w	sub_8B9044-*
	dc.w	sub_8B9048-*
	dc.w	sub_8B904E-*
	dc.w	sub_8B9052-*

; =============== S U B R O U T I N E =======================================


sub_8B9044:
	bsr.s	sub_8B9058
	bra.s	sub_8B909E


; =============== S U B R O U T I N E =======================================


sub_8B9048:
	bsr.s	sub_8B9058
	bra.w	sub_8B920A


; =============== S U B R O U T I N E =======================================


sub_8B904E:
	bsr.s	sub_8B906C
	bra.s	sub_8B909E


; =============== S U B R O U T I N E =======================================


sub_8B9052:
	bsr.s	sub_8B9072
	bra.w	sub_8B920A


; =============== S U B R O U T I N E =======================================


sub_8B9058:
	move.w	(a0),d0
	move.w	word_FFFBCC,d1
	beq.s	locret_8B906A
	add.w	d0,d1
	move.w	d1,(a0)
	tst.b	(a0)
	bne.s	locret_8B906A
	clr.l	(a0)

locret_8B906A:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B906C:
	move.w	#64,d2
	bra.s	sub_8B9076


; =============== S U B R O U T I N E =======================================


sub_8B9072:
	move.w	#$30,d2


; =============== S U B R O U T I N E =======================================


sub_8B9076:
	move.w	(a0),d0
	move.w	(a1),d1
	bmi.s	loc_8B908E
	bpl.s	loc_8B9080
	rts
; -------------------------------------------------------------------------

loc_8B9080:
	add.w	d0,d1
	move.w	d1,(a0)
	cmp.b	(a0),d2
	bgt.s	locret_8B908C
	move.b	d2,(a0)
	clr.w	(a1)

locret_8B908C:
	rts
; -------------------------------------------------------------------------

loc_8B908E:
	neg.w	d2
	add.w	d0,d1
	move.w	d1,(a0)
	cmp.b	(a0),d2
	blt.s	locret_8B909C
	move.b	d2,(a0)
	clr.w	(a1)

locret_8B909C:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B909E:
	move.b	word_FFFBCA,d2
	jsr	CalcSine
	move.w	d1,d3
	asr.w	#6,d3
	ext.l	d0
	move.l	d0,d1
	add.l	d0,d0
	add.l	d0,d0
	add.l	d1,d0
	asl.l	#5,d0
	swap	d0
	move.b	#$20,$22(a6)
	move.b	d0,$23(a6)
	bpl.s	loc_8B90CA
	neg.b	$22(a6)

loc_8B90CA:
	move.w	d0,word_FFFBC6
	move.w	d0,d1
	asr.w	#1,d1
	add.w	d1,d0
	move.w	d0,word_FFFBC8
	moveq	#0,d2
	move.b	byte_FFFBC2,d2
	jsr	CalcSine
	ext.l	d0
	move.l	d0,d4
	add.l	d0,d0
	add.l	d0,d0
	add.l	d4,d0
	asl.l	#5,d0
	swap	d0
	muls.w	d3,d1
	move.l	d1,d4
	add.l	d1,d1
	add.l	d1,d1
	add.l	d4,d1
	asr.l	#3,d1
	swap	d1
	movem.w	d0-d1,word_FFFBD0
	neg.w	d0
	neg.w	d1
	movem.w	d0-d1,byte_FFFBDC
	addi.w	#$55,d2
	jsr	CalcSine
	ext.l	d0
	move.l	d0,d4
	add.l	d0,d0
	add.l	d0,d0
	add.l	d4,d0
	asl.l	#5,d0
	swap	d0
	muls.w	d3,d1
	move.l	d1,d4
	add.l	d1,d1
	add.l	d1,d1
	add.l	d4,d1
	asr.l	#3,d1
	swap	d1
	movem.w	d0-d1,byte_FFFBD4
	neg.w	d0
	neg.w	d1
	movem.w	d0-d1,byte_FFFBE0
	addi.w	#$55,d2
	jsr	CalcSine
	ext.l	d0
	move.l	d0,d4
	add.l	d0,d0
	add.l	d0,d0
	add.l	d4,d0
	asl.l	#5,d0
	swap	d0
	muls.w	d3,d1
	move.l	d1,d4
	add.l	d1,d1
	add.l	d1,d1
	add.l	d4,d1
	asr.l	#3,d1
	swap	d1
	movem.w	d0-d1,byte_FFFBD8
	neg.w	d0
	neg.w	d1
	movem.w	d0-d1,word_FFFBE4
	movea.w	word_FFFBC0,a2
	move.w	8(a2),d4
	move.w	$C(a2),d5
	sub.w	cam_x_target,d4
	sub.w	cam_y_target,d5
	move.w	word_FFFBC8,d0
	move.w	d0,d1
	neg.w	d0
	add.w	d5,d0
	add.w	d5,d1
	lea	word_FFFC18,a0
	move.w	d4,(a0)+
	move.w	d0,(a0)+
	move.w	d4,(a0)+
	move.w	d1,(a0)+
	move.w	word_FFFBC6,d0
	move.w	d0,d1
	neg.w	d0
	add.w	d5,d0
	add.w	d5,d1
	move.w	d4,(a0)+
	move.w	d0,(a0)+
	move.w	d4,(a0)+
	move.w	d1,(a0)
	move.w	byte_FFFBC2,d0
	move.w	word_FFFBC4,d1
	add.w	d1,d0
	move.w	d0,byte_FFFBC2
	move.w	word_FFFBC6,d7
	lea	word_FFFBD0,a0
	lea	word_FFFBE8,a1
	movea.w	word_FFFBC0,a2
	move.w	8(a2),d4
	move.w	$C(a2),d5
	sub.w	cam_x_target,d4
	sub.w	cam_y_target,d5
	moveq	#5,d6

loc_8B91EC:
	move.w	(a0)+,d0
	move.w	(a0)+,d1
	move.w	d1,d3
	sub.w	d7,d1
	add.w	d7,d3
	add.w	d4,d0
	add.w	d5,d1
	add.w	d5,d3
	move.w	d0,(a1)+
	move.w	d1,(a1)+
	move.w	d0,(a1)+
	move.w	d3,(a1)+
	dbf	d6,loc_8B91EC
	rts


; =============== S U B R O U T I N E =======================================


sub_8B920A:
	move.b	word_FFFBCA,d2
	jsr	CalcSine
	move.w	d0,d3
	asr.w	#6,d3
	move.w	d1,d0
	ext.l	d0
	move.l	d0,d1
	add.l	d0,d0
	add.l	d0,d0
	add.l	d1,d0
	asl.l	#5,d0
	swap	d0
	move.b	#$20,$23(a6)
	move.b	d0,$22(a6)
	bpl.s	loc_8B9238
	neg.b	$22(a6)

loc_8B9238:
	move.w	d0,word_FFFBC6
	move.w	d0,d1
	asr.w	#1,d1
	add.w	d1,d0
	move.w	d0,word_FFFBC8
	moveq	#0,d2
	move.b	byte_FFFBC2,d2
	jsr	CalcSine
	ext.l	d1
	move.l	d1,d4
	add.l	d1,d1
	add.l	d1,d1
	add.l	d4,d1
	asl.l	#5,d1
	swap	d1
	muls.w	d3,d0
	move.l	d0,d4
	add.l	d0,d0
	add.l	d0,d0
	add.l	d4,d0
	asr.l	#3,d0
	swap	d0
	movem.w	d0-d1,word_FFFBD0
	neg.w	d0
	neg.w	d1
	movem.w	d0-d1,byte_FFFBDC
	addi.w	#$55,d2
	jsr	CalcSine
	ext.l	d1
	move.l	d1,d4
	add.l	d1,d1
	add.l	d1,d1
	add.l	d4,d1
	asl.l	#5,d1
	swap	d1
	muls.w	d3,d0
	move.l	d0,d4
	add.l	d0,d0
	add.l	d0,d0
	add.l	d4,d0
	asr.l	#3,d0
	swap	d0
	movem.w	d0-d1,byte_FFFBD4
	neg.w	d0
	neg.w	d1
	movem.w	d0-d1,byte_FFFBE0
	addi.w	#$55,d2
	jsr	CalcSine
	ext.l	d1
	move.l	d1,d4
	add.l	d1,d1
	add.l	d1,d1
	add.l	d4,d1
	asl.l	#5,d1
	swap	d1
	muls.w	d3,d0
	move.l	d0,d4
	add.l	d0,d0
	add.l	d0,d0
	add.l	d4,d0
	asr.l	#3,d0
	swap	d0
	movem.w	d0-d1,byte_FFFBD8
	neg.w	d0
	neg.w	d1
	movem.w	d0-d1,word_FFFBE4
	move.w	word_FFFBC6,d7
	lea	word_FFFBD0,a0
	lea	word_FFFBE8,a1
	movea.w	word_FFFBC0,a2
	move.w	8(a2),d4
	move.w	$C(a2),d5
	sub.w	cam_x_target,d4
	sub.w	cam_y_target,d5
	moveq	#5,d6

loc_8B930C:
	move.w	(a0)+,d0
	move.w	(a0)+,d1
	move.w	d0,d2
	sub.w	d7,d0
	add.w	d7,d2
	add.w	d4,d0
	add.w	d4,d2
	add.w	d5,d1
	move.w	d0,(a1)+
	move.w	d1,(a1)+
	move.w	d2,(a1)+
	move.w	d1,(a1)+
	dbf	d6,loc_8B930C
	move.w	word_FFFBC8,d0
	move.w	d0,d1
	neg.w	d0
	add.w	d4,d0
	add.w	d4,d1
	lea	word_FFFC18,a0
	move.w	d0,(a0)+
	move.w	d5,(a0)+
	move.w	d1,(a0)+
	move.w	d5,(a0)+
	move.w	word_FFFBC6,d0
	move.w	d0,d1
	neg.w	d0
	add.w	d4,d0
	add.w	d4,d1
	move.w	d0,(a0)+
	move.w	d5,(a0)+
	move.w	d1,(a0)+
	move.w	d5,(a0)
	move.w	byte_FFFBC2,d0
	move.w	word_FFFBC4,d1
	add.w	d1,d0
	move.w	d0,byte_FFFBC2
	rts


; =============== S U B R O U T I N E =======================================


sub_8B9364:
	jsr	DeleteObject
	rts


; =============== S U B R O U T I N E =======================================


sub_8B936C:
	movea.w	$2A(a6),a4
	tst.b	$25(a6)
	beq.s	loc_8B939C
	bclr	#7,$28(a4)
	beq.s	loc_8B939C
	moveq	#0,d0
	move.b	$28(a4),d0
	move.b	d0,d1
	move.b	unk_8B93AA(pc,d0.w),d0
	move.b	d0,$25(a6)
	movea.w	(a6),a0
	ori.b	#$80,d1
	move.b	d1,$28(a0)
	move.b	d1,$29(a6)

loc_8B939C:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B93AE(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
unk_8B93AA:
	dc.b	4
	dc.b	2
	dc.b	$A
	dc.b	6
off_8B93AE:
	dc.w	loc_8B9422-*
	dc.w	loc_8B9484-*
	dc.w	loc_8B9488-*
	dc.w	sub_8B94D8-*
	dc.w	loc_8B9560-*
	dc.w	loc_8B93BC-*
	dc.w	sub_8B93E6-*
; -------------------------------------------------------------------------

loc_8B93BC:
	move.w	$32(a6),d0
	addq.w	#4,d0
	move.w	d0,$32(a6)
	move.w	d0,$36(a6)
	move.w	$3A(a6),d1
	subq.w	#4,d1
	move.w	d1,$3A(a6)
	move.w	d1,$3E(a6)
	cmp.w	d0,d1
	bgt.s	locret_8B93E4
	clr.b	5(a6)
	addq.b	#2,$25(a6)

locret_8B93E4:
	rts

; =============== S U B R O U T I N E =======================================


sub_8B93E6:
	movea.w	$2C(a6),a0
	cmpi.b	#$E,$25(a0)
	blt.s	locret_8B9420
	move.b	#$80,5(a6)
	move.w	$32(a6),d0
	subq.w	#4,d0
	move.w	d0,$32(a6)
	move.w	d0,$36(a6)
	move.w	$3A(a6),d1
	addq.w	#4,d1
	move.w	d1,$3A(a6)
	move.w	d1,$3E(a6)
	cmp.w	8(a6),d0
	bne.s	locret_8B9420
	move.b	#4,$25(a6)

locret_8B9420:
	rts

; -------------------------------------------------------------------------

loc_8B9422:
	move.w	$24(a6),d1
	move.w	6(a6),d2
	moveq	#6,d0
	jsr	AllocateObject
	addi.w	#$C00,d1
	move.w	d2,6(a0)
	move.w	d1,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	clr.w	$26(a0)
	moveq	#6,d0
	jsr	AllocateObject
	move.w	d2,6(a0)
	addi.w	#$C00,d1
	move.w	d1,$24(a0)
	move.w	a6,$2A(a0)
	move.w	#8,$26(a0)
	move.l	#$306,$10(a6)
	move.w	#$203,$20(a6)
	move.w	#$8080,4(a6)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)

loc_8B9484:
	bra.w	loc_8B98C2
; -------------------------------------------------------------------------

loc_8B9488:
	move.b	#$80,5(a6)
	movea.w	word_FFFC2A,a0
	move.b	4(a0),4(a6)
	addi.w	#$800,4(a6)
	moveq	#0,d2
	move.b	byte_FFFBC2,d2
	lsr.w	#1,d2
	move.w	d2,$1C(a6)
	jsr	CalcSine
	ext.l	d0
	move.l	d0,d1
	add.l	d0,d0
	add.l	d0,d0
	add.l	d1,d0
	asl.l	#5,d0
	swap	d0
	move.w	d0,$18(a6)
	move.w	$30(a6),d1
	add.w	d0,d1
	move.w	d1,$34(a6)
	move.w	$3C(a6),d1
	add.w	d0,d1
	move.w	d1,$38(a6)
	rts

; =============== S U B R O U T I N E =======================================


sub_8B94D8:
	move.b	$13(a6),d0
	move.l	#$400,$10(a6)
	move.b	d0,$20(a6)
	move.b	#2,$21(a6)
	move.w	$30(a6),d0
	add.w	$38(a6),d0
	asr.w	#1,d0
	add.w	cam_x_target,d0
	move.w	d0,8(a6)
	move.w	$32(a6),d0
	add.w	$3A(a6),d0
	asr.w	#1,d0
	add.w	cam_y_target,d0
	move.w	d0,$C(a6)
	bsr.w	sub_8BA7DE
	clr.b	$37(a6)
	clr.b	$38(a6)
	clr.b	$39(a6)
	move.w	#$100,$3E(a6)
	move.b	#1,$36(a6)
	moveq	#$FFFFFFFA,d0
	add.b	$24(a6),d0
	ext.w	d0
	asr.w	#1,d0
	move.b	byte_8B955A(pc,d0.w),$26(a6)
	move.l	#$30000,d1
	cmpi.w	#3,d0
	bcs.s	loc_8B954C
	neg.l	d1

loc_8B954C:
	move.l	d1,$18(a6)
	clr.l	$1C(a6)
	addq.b	#2,$25(a6)
	rts

; -------------------------------------------------------------------------
byte_8B955A:
	dc.b	$28
	dc.b	$14
	dc.b	0
	dc.b	$28
	dc.b	$14
	dc.b	0
; -------------------------------------------------------------------------

loc_8B9560:
	subq.b	#1,$26(a6)
	bpl.s	locret_8B9598
	move.b	#$FF,$26(a6)
	moveq	#8,d0
	tst.w	$18(a6)
	bpl.s	loc_8B9576
	neg.b	d0

loc_8B9576:
	add.b	d0,$38(a6)
	jsr	MoveObject
	bsr.w	sub_8BA7DE
	move.w	$3A(a6),d0
	bpl.s	loc_8B958C
	neg.w	d0

loc_8B958C:
	cmpi.w	#$B8,d0
	bcs.s	locret_8B9598
	jsr	DeleteObject

locret_8B9598:
	rts

; =============== S U B R O U T I N E =======================================


sub_8B959A:
	tst.b	$25(a6)
	beq.s	loc_8B95CA
	bclr	#7,$28(a6)
	beq.s	loc_8B95CA
	moveq	#0,d0
	move.b	$28(a6),d0
	move.b	d0,d1
	move.b	byte_8B95D8(pc,d0.w),d0
	move.b	d0,$25(a6)
	movea.w	(a6),a0
	ori.b	#$80,d1
	move.b	d1,$28(a0)
	clr.b	$28(a6)
	move.b	d1,$29(a6)

loc_8B95CA:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B95DC(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
byte_8B95D8:
	dc.b	4 
	dc.b	2
	dc.b	4
	dc.b	6
off_8B95DC:
	dc.w	loc_8B95E6-*
	dc.w	loc_8B9648-*
	dc.w	loc_8B964C-*
	dc.w	sub_8B94D8-*
	dc.w	loc_8B9560-*
; -------------------------------------------------------------------------

loc_8B95E6:
	move.w	$24(a6),d1
	move.w	6(a6),d2
	moveq	#6,d0
	jsr	AllocateObject
	addi.w	#$C00,d1
	move.w	d2,6(a0)
	move.w	d1,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	clr.w	$26(a0)
	moveq	#6,d0
	jsr	AllocateObject
	move.w	d2,6(a0)
	addi.w	#$C00,d1
	move.w	d1,$24(a0)
	move.w	a6,$2A(a0)
	move.w	#8,$26(a0)
	move.l	#$305,$10(a6)
	move.w	#$203,$20(a6)
	move.w	#$8080,4(a6)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)

loc_8B9648:
	bra.w	loc_8B98C2
; -------------------------------------------------------------------------

loc_8B964C:
	movea.w	2(a6),a0
	move.w	4(a0),4(a6)
	moveq	#0,d2
	move.b	byte_FFFBC2,d2
	add.w	$1C(a0),d2
	move.w	d2,$1C(a6)
	beq.s	loc_8B966C
	subi.w	#$800,4(a6)

loc_8B966C:
	jsr	CalcSine
	ext.l	d0
	move.l	d0,d1
	add.l	d0,d0
	add.l	d0,d0
	add.l	d1,d0
	asl.l	#5,d0
	swap	d0
	move.w	d0,$18(a6)
	move.w	$34(a0),d1
	move.w	d1,$30(a6)
	add.w	d0,d1
	move.w	d1,$34(a6)
	move.w	$38(a0),d1
	move.w	d1,$3C(a6)
	add.w	d0,d1
	move.w	d1,$38(a6)
	move.w	$32(a0),$32(a6)
	move.w	$36(a0),$36(a6)
	move.w	$3A(a0),$3A(a6)
	move.w	$3E(a0),$3E(a6)
	rts

; =============== S U B R O U T I N E =======================================


sub_8B96BA:
	tst.b	$25(a6)
	beq.s	loc_8B96EA
	bclr	#7,$28(a6)
	beq.s	loc_8B96EA
	moveq	#0,d0
	move.b	$28(a6),d0
	move.b	d0,d1
	move.b	byte_8B96F8(pc,d0.w),d0
	move.b	d0,$25(a6)
	movea.w	(a6),a0
	ori.b	#$80,d1
	move.b	d1,$28(a0)
	clr.b	$28(a6)
	move.b	d1,$29(a6)

loc_8B96EA:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B96FC(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
byte_8B96F8:
	dc.b	4 
	dc.b	2
	dc.b	4
	dc.b	6
off_8B96FC:
	dc.w	loc_8B9706-*
	dc.w	loc_8B9768-*
	dc.w	loc_8B976C-*
	dc.w	sub_8B94D8-*
	dc.w	loc_8B9560-*
; -------------------------------------------------------------------------

loc_8B9706:
	move.w	$24(a6),d1
	move.w	6(a6),d2
	moveq	#6,d0
	jsr	AllocateObject
	addi.w	#$C00,d1
	move.w	d2,6(a0)
	move.w	d1,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	clr.w	$26(a0)
	moveq	#6,d0
	jsr	AllocateObject
	move.w	d2,6(a0)
	addi.w	#$C00,d1
	move.w	d1,$24(a0)
	move.w	a6,$2A(a0)
	move.w	#8,$26(a0)
	move.l	#$305,$10(a6)
	move.w	#$203,$20(a6)
	move.w	#$8080,4(a6)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)

loc_8B9768:
	bra.w	loc_8B98C2
; -------------------------------------------------------------------------

loc_8B976C:
	move.b	#$80,$27(a6)
	movea.w	2(a6),a1
	movea.w	2(a1),a0
	movea.w	2(a0),a0
	move.w	4(a0),4(a6)
	move.w	$18(a0),d0
	move.w	$30(a6),d1
	sub.w	d0,d1
	move.w	d1,$34(a6)
	move.w	$3C(a6),d1
	sub.w	d0,d1
	move.w	d1,$38(a6)
	move.w	$32(a0),$32(a6)
	move.w	$36(a0),$36(a6)
	move.w	$3A(a0),$3A(a6)
	move.w	$3E(a0),$3E(a6)
	rts

; =============== S U B R O U T I N E =======================================


sub_8B97B6:
	tst.b	$25(a6)
	beq.s	loc_8B97EE
	bclr	#7,$28(a6)
	beq.s	loc_8B97EE
	moveq	#0,d0
	move.b	$28(a6),d0
	move.b	d0,d1
	move.b	byte_8B97FC(pc,d0.w),d0
	move.b	d0,$25(a6)
	ori.b	#$80,d1
	clr.b	$28(a6)
	move.b	d1,$29(a6)
	cmpi.b	#$10,$24(a6)
	beq.s	loc_8B97EE
	movea.w	(a6),a0
	move.b	d1,$28(a0)

loc_8B97EE:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B9800(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
byte_8B97FC:
	dc.b	4 
	dc.b	2
	dc.b	4
	dc.b	6
off_8B9800:
	dc.w	loc_8B980A-*
	dc.w	loc_8B986C-*
	dc.w	loc_8B9870-*
	dc.w	sub_8B94D8-*
	dc.w	loc_8B9560-*
; -------------------------------------------------------------------------

loc_8B980A:
	move.w	$24(a6),d1
	move.w	6(a6),d2
	moveq	#6,d0
	jsr	AllocateObject
	addi.w	#$C00,d1
	move.w	d2,6(a0)
	move.w	d1,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	clr.w	$26(a0)
	moveq	#6,d0
	jsr	AllocateObject
	move.w	d2,6(a0)
	addi.w	#$C00,d1
	move.w	d1,$24(a0)
	move.w	a6,$2A(a0)
	move.w	#8,$26(a0)
	move.l	#$305,$10(a6)
	move.w	#$203,$20(a6)
	move.w	#$8080,4(a6)
	clr.w	$28(a6)
	addq.b	#2,$25(a6)

loc_8B986C:
	bra.w	loc_8B98C2
; -------------------------------------------------------------------------

loc_8B9870:
	move.b	#$80,$27(a6)
	movea.w	2(a6),a1
	movea.w	2(a1),a0
	movea.w	2(a0),a0
	move.w	4(a0),4(a6)
	move.w	$18(a0),d0
	move.w	$34(a1),d1
	move.w	d1,$30(a6)
	sub.w	d0,d1
	move.w	d1,$34(a6)
	move.w	$38(a1),d1
	move.w	d1,$3C(a6)
	sub.w	d0,d1
	move.w	d1,$38(a6)
	move.w	$32(a0),$32(a6)
	move.w	$36(a0),$36(a6)
	move.w	$3A(a0),$3A(a6)
	move.w	$3E(a0),$3E(a6)
	rts
; -------------------------------------------------------------------------

loc_8B98C2:
	moveq	#0,d0
	move.b	$24(a6),d0
	subq.w	#6,d0
	move.w	d0,d5
	move.b	#$80,$27(a6)
	ori.b	#$80,5(a6)
	add.w	d0,d0
	add.w	d0,d0
	lea	unk_8B99D0(pc),a0
	movem.w	(a0,d0.w),a0-a3
	lea	$30(a6),a4
	move.l	(a0),(a4)+
	move.l	(a1),(a4)+
	move.l	(a2),(a4)+
	move.l	(a3),(a4)
	btst	#1,byte_FFFBCF
	beq.w	loc_8B998A
	tst.w	word_FFFBCA
	bmi.s	loc_8B9946
	move.b	#$78,4(a6)
	moveq	#0,d2
	moveq	#$40,d0
	add.b	byte_FFFBC2,d0
	ext.w	d0
	add.w	word_8B9976(pc,d5.w),d0
	ext.w	d0
	bpl.s	loc_8B9930
	move.b	#$80,4(a6)
	andi.b	#$7F,5(a6)
	clr.b	$27(a6)
	moveq	#7,d2
	andi.w	#$7F,d0

loc_8B9930:
	lsr.w	#4,d0
	eor.w	d2,d0
	cmpi.w	#7,d0
	bne.s	loc_8B993C
	moveq	#6,d0

loc_8B993C:
	addi.w	#$70,d0
	move.b	d0,$13(a6)
	rts
; -------------------------------------------------------------------------

loc_8B9946:
	move.b	#$78,4(a6)
	moveq	#7,d2
	moveq	#$FFFFFFC0,d0
	add.b	byte_FFFBC2,d0
	ext.w	d0
	add.w	word_8B9976(pc,d5.w),d0
	ext.w	d0
	bpl.s	loc_8B9930
	move.b	#$80,4(a6)
	andi.b	#$7F,5(a6)
	clr.b	$27(a6)
	moveq	#0,d2
	andi.w	#$7F,d0
	bra.s	loc_8B9930
; -------------------------------------------------------------------------
word_8B9976:
	dc.w	$16
	dc.w	$40
	dc.w	$6B
	dc.w	-$14
	dc.w	-$3F
	dc.w	-$6A
byte_8B9982:
	dc.b	$7C
	dc.b	$78
	dc.b	$78
	dc.b	$7C
	dc.b	$84
	dc.b	$88
	dc.b	$88
	dc.b	$80
; -------------------------------------------------------------------------

loc_8B998A:
	moveq	#0,d2
	move.b	byte_FFFBC2,d0
	ext.w	d0
	add.w	word_8B9976(pc,d5.w),d0
	moveq	#0,d1
	move.b	d0,d1
	lsr.w	#5,d1
	move.b	byte_8B9982(pc,d1.w),4(a6)
	ext.w	d0
	bpl.s	loc_8B99B6
	andi.b	#$7F,5(a6)
	clr.b	$27(a6)
	moveq	#3,d2
	andi.w	#$7F,d0

loc_8B99B6:
	lsr.w	#5,d0
	eor.w	d2,d0
	addi.w	#$70,d0
	move.b	d0,$13(a6)
	move.w	$32(a6),8(a6)
	move.w	$3A(a6),$A(a6)
	rts
; -------------------------------------------------------------------------
unk_8B99D0:
	dc.b	$FB
	dc.b	$E8
	dc.b	$FC
	dc.b	$10
	dc.b	$FC
	dc.b	$14
	dc.b	$FB
	dc.b	$EC
	dc.b	$FC
	dc.b	$10
	dc.b	$FB
	dc.b	$F0
	dc.b	$FB
	dc.b	$F4
	dc.b	$FC
	dc.b	$14
	dc.b	$FB
	dc.b	$F0
	dc.b	$FC
	dc.b	0
	dc.b	$FC
	dc.b	4
	dc.b	$FB
	dc.b	$F4
	dc.b	$FB
	dc.b	$E8
	dc.b	$FC
	dc.b	8
	dc.b	$FC
	dc.b	$C
	dc.b	$FB
	dc.b	$EC
	dc.b	$FC
	dc.b	8
	dc.b	$FB
	dc.b	$F8
	dc.b	$FB
	dc.b	$FC
	dc.b	$FC
	dc.b	$C
	dc.b	$FB
	dc.b	$F8
	dc.b	$FC
	dc.b	0
	dc.b	$FC
	dc.b	4
	dc.b	$FB
	dc.b	$FC

; =============== S U B R O U T I N E =======================================


sub_8B9A00:
	lea	unk_892F92,a0
	moveq	#$3C,d0
	moveq	#$32,d1
	jsr	LoadMarsPalette

loc_8B9A10:
	move.w	word_FFFC2E,d1
	subq.w	#1,d1
	bpl.s	loc_8B9A1A
	rts
; -------------------------------------------------------------------------

loc_8B9A1A:
	lea	off_9D38EA,a0
	moveq	#6,d0
	and.w	time_of_day,d0
	adda.w	d0,a0
	adda.w	(a0),a0
	lsl.w	#4,d1
	adda.w	d1,a0
	moveq	#$6F,d0
	moveq	#8,d1
	bra.w	sub_8B4B36


; =============== S U B R O U T I N E =======================================


sub_8B9A36:
	moveq	#0,d1
	movea.w	$2A(a6),a4
	tst.b	$25(a6)
	beq.s	loc_8B9A6E
	cmpi.w	#$110,6(a4)
	bne.s	loc_8B9A6E
	bclr	#7,$29(a4)
	beq.s	loc_8B9A6E
	moveq	#0,d0
	move.b	$29(a4),d0
	move.b	byte_8B9A7C(pc,d0.w),$25(a6)
	ori.b	#$80,d0
	movea.w	(a6),a0
	move.b	d0,$28(a0)
	moveq	#$FFFFFFFF,d1
	clr.w	$28(a6)

loc_8B9A6E:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B9A80(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
byte_8B9A7C:
	dc.b	4 
	dc.b	2
	dc.b	6
	dc.b	$14
off_8B9A80:
	dc.w	loc_8B9A98-*
	dc.w	loc_8B9A9E-*
	dc.w	loc_8B9ACA-*
	dc.w	sub_8B9B26-*
	dc.w	loc_8B9BDE-*
	dc.w	sub_8B9BF0-*
	dc.w	loc_8B9CAE-*
	dc.w	loc_8B9DF2-*
	dc.w	sub_8B9E4E-*
	dc.w	sub_8B9EE0-*
	dc.w	sub_8B9EEA-*
	dc.w	sub_8B9F34-*
; -------------------------------------------------------------------------

loc_8B9A98:
	moveq	#$FFFFFFFF,d1
	addq.b	#2,$25(a6)

loc_8B9A9E:
	tst.w	d1
	beq.s	loc_8B9AB6
	move.l	#$305,$10(a6)
	move.w	#$202,$20(a6)
	move.b	#$80,5(a6)

loc_8B9AB6:
	move.b	4(a4),4(a6)
	subi.w	#$800,4(a6)
	lea	word_FFFC18,a2
	bra.w	sub_8BA10A
; -------------------------------------------------------------------------

loc_8B9ACA:
	tst.w	d1
	beq.s	loc_8B9AE2
	move.l	#$305,$10(a6)
	move.w	#$202,$20(a6)
	move.b	#$80,5(a6)

loc_8B9AE2:
	move.b	4(a4),4(a6)
	subi.w	#$800,4(a6)
	move.w	$1C(a4),d2
	jsr	CalcSine
	move.w	word_FFFC28,d0
	muls.w	d0,d1
	add.l	d1,d1
	add.l	d1,d1
	swap	d1
	move.w	d1,$2E(a6)
	lea	word_FFFC18,a2
	bsr.w	sub_8BA10A
	move.w	$2E(a6),d1
	move.w	$38(a6),d0
	add.w	$3C(a6),d0
	asr.w	#1,d0
	sub.w	d1,d0
	move.w	d0,$34(a6)
	rts

; =============== S U B R O U T I N E =======================================


sub_8B9B26:
	movea.w	word_FFFC2A,a0
	move.b	4(a0),4(a6)
	subi.w	#$400,4(a6)
	move.b	$13(a6),d0
	move.b	d0,$30(a6)
	move.b	#0,$36(a6)
	move.l	#$400,$10(a6)
	move.w	#2,$20(a6)
	move.b	d0,$20(a6)
	moveq	#0,d0
	moveq	#0,d1
	move.w	$38(a6),d0
	add.w	$3C(a6),d0
	asr.w	#1,d0
	moveq	#$FFFFFFEC,d1
	clr.b	$39(a6)
	cmpi.b	#$1C,$24(a6)
	ble.s	loc_8B9B7A
	moveq	#$14,d1
	move.b	#$80,$39(a6)

loc_8B9B7A:
	add.w	$3A(a6),d1
	add.w	cam_x_target,d0
	add.w	cam_y_target,d1
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	clr.w	$A(a6)
	clr.w	$E(a6)
	sub.w	8(a0),d0
	sub.w	$C(a0),d1
	swap	d0
	swap	d1
	asr.l	#5,d0
	asr.l	#5,d1
	move.l	d0,$18(a6)
	move.l	d1,$1C(a6)
	clr.b	$37(a6)
	clr.b	$38(a6)
	move.w	#$100,$3E(a6)
	moveq	#$FFFFFFEE,d0
	add.b	$24(a6),d0
	ext.w	d0
	lsr.w	#1,d0
	move.b	byte_8B9BD2(pc,d0.w),$31(a6)
	addq.b	#2,$25(a6)
	bra.s	loc_8B9BDE
; -------------------------------------------------------------------------
byte_8B9BD2:
	dc.b	2 
	dc.b	1
	dc.b	0
	dc.b	3
	dc.b	4
	dc.b	5
	dc.b	8
	dc.b	7
	dc.b	6
	dc.b	9
	dc.b	$A
	dc.b	$B
; -------------------------------------------------------------------------

loc_8B9BDE:
	
	tst.b	$31(a6)
	bne.s	loc_8B9BE8
	addq.b	#2,$25(a6)

loc_8B9BE8:
	subq.b	#1,$31(a6)
	bra.w	sub_8BA7DE


; =============== S U B R O U T I N E =======================================


sub_8B9BF0:
	movea.w	word_FFFC2A,a0
	move.b	4(a0),4(a6)
	subi.w	#$800,4(a6)
	move.l	8(a6),d0
	sub.l	$18(a6),d0
	move.l	d0,8(a6)
	swap	d0
	cmp.w	8(a0),d0
	bne.s	loc_8B9C18
	clr.l	$18(a6)

loc_8B9C18:
	move.l	$C(a6),d0
	sub.l	$1C(a6),d0
	move.l	d0,$C(a6)
	swap	d0
	cmp.w	$C(a0),d0
	bne.s	loc_8B9C30
	clr.l	$1C(a6)

loc_8B9C30:
	moveq	#2,d0
	cmpi.b	#$40,$39(a6)
	bne.s	loc_8B9CA2
	move.l	$18(a6),d0
	or.l	$18(a6),d0
	bne.s	loc_8B9C9E
	btst	#2,time_of_day+1
	beq.s	loc_8B9C68
	move.b	byte_FFFC2D,$22(a6)
	subq.w	#1,byte_FFFC2C
	move.b	#2,$21(a6)
	addq.b	#2,$25(a6)
	clr.w	$32(a6)
	bra.w	sub_8BA7DE
; -------------------------------------------------------------------------

loc_8B9C68:
	subq.w	#1,byte_FFFC2C
	moveq	#2,d0
	cmpi.b	#$12,$24(a6)
	beq.s	loc_8B9C88
	cmpi.b	#$14,$24(a6)
	beq.s	loc_8B9C8C
	moveq	#0,d0
	andi.b	#$7F,5(a6)
	bra.s	loc_8B9C8C
; -------------------------------------------------------------------------

loc_8B9C88:
	move.w	a6,word_FFFC32

loc_8B9C8C:
	move.b	d0,$21(a6)
	move.b	byte_FFFC2D,$22(a6)
	addq.b	#2,$25(a6)
	clr.w	$32(a6)

loc_8B9C9E:
	bra.w	sub_8BA7DE
; -------------------------------------------------------------------------

loc_8B9CA2:
	bcs.s	loc_8B9CA6
	neg.b	d0

loc_8B9CA6:
	add.b	d0,$39(a6)
	bra.w	sub_8BA7DE

; -------------------------------------------------------------------------

loc_8B9CAE:
	btst	#2,time_of_day+1
	beq.s	loc_8B9CCA
	bsr.w	loc_8B9D2C
	cmpi.b	#$C,$22(a6)
	bne.s	loc_8B9CC6
	bsr.w	sub_8B9DC8

loc_8B9CC6:
	bra.w	loc_8B9DA4
; -------------------------------------------------------------------------

loc_8B9CCA:
	tst.w	byte_FFFC2C
	beq.s	loc_8B9CD2
	rts
; -------------------------------------------------------------------------

loc_8B9CD2:
	tst.b	$21(a6)
	bne.s	loc_8B9D04
	movea.w	word_FFFC32,a0
	move.w	8(a0),8(a6)
	move.w	$C(a0),$C(a6)
	move.b	4(a0),4(a6)
	move.b	$37(a0),$37(a6)
	move.b	$38(a0),$38(a6)
	move.b	$39(a0),$39(a6)
	bra.w	loc_8B9DA4
; -------------------------------------------------------------------------

loc_8B9D04:
	bsr.w	sub_8B9D10
	bsr.w	sub_8B9DC8
	bra.w	loc_8B9DA4

; =============== S U B R O U T I N E =======================================


sub_8B9D10:
	cmpa.w	word_FFFC32,a6
	beq.s	loc_8B9D2C
	move.b	$32(a6),d2
	move.b	d2,$37(a6)
	jsr	CalcSine
	asr.w	#2,d1
	moveq	#0,d0
	exg.l	d0,d1
	bra.s	loc_8B9D56
; -------------------------------------------------------------------------

loc_8B9D2C:
	move.b	$32(a6),d2
	move.b	d2,$37(a6)
	jsr	CalcSine
	move.w	d1,d3
	move.b	$33(a6),d2
	jsr	CalcSine
	addi.b	#$40,d2
	move.b	d2,$39(a6)
	muls.w	d3,d0
	muls.w	d3,d1
	swap	d0
	swap	d1

loc_8B9D56:
	asr.w	#6,d0
	asr.w	#6,d1
	movea.w	word_FFFC2A,a0
	add.w	8(a0),d0
	add.w	$C(a0),d1
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	movea.w	word_FFFC2A,a0
	move.b	4(a0),4(a6)
	moveq	#$40,d2
	add.b	$32(a6),d2
	bmi.s	loc_8B9D88
	subi.w	#$800,4(a6)
	bra.s	loc_8B9D8E
; -------------------------------------------------------------------------

loc_8B9D88:
	addi.w	#$800,4(a6)

loc_8B9D8E:
	moveq	#$70,d0
	and.b	$38(a6),d0
	asr.b	#4,d0
	addi.b	#$6F,d0
	move.b	d0,$20(a6)
	addq.b	#8,$38(a6)
	rts

; -------------------------------------------------------------------------

loc_8B9DA4:
	movea.w	word_FFFC2A,a0
	cmpi.b	#$10,$25(a0)
	bne.s	loc_8B9DBA
	tst.w	$32(a6)
	bne.s	loc_8B9DBA
	addq.b	#2,$25(a6)

loc_8B9DBA:
	bsr.w	sub_8BA7DE
	addq.b	#4,$32(a6)
	addq.b	#1,$33(a6)
	rts

; =============== S U B R O U T I N E =======================================


sub_8B9DC8:
	movea.w	p1_object,a0
	jsr	sub_9D1FF2
	bcc.s	loc_8B9DDC
	moveq	#1,d0
	jmp	sub_88FBB2
; -------------------------------------------------------------------------

loc_8B9DDC:
	movea.w	p2_object,a0
	jsr	sub_9D1FF2
	bcc.s	locret_8B9DF0
	moveq	#1,d0
	jmp	sub_88FBB2
; -------------------------------------------------------------------------

locret_8B9DF0:
	rts

; -------------------------------------------------------------------------

loc_8B9DF2:
	ori.b	#$80,5(a6)
	move.b	#2,$21(a6)
	moveq	#0,d1
	moveq	#$14,d2
	move.w	$26(a6),d0
	bne.s	loc_8B9E0A
	neg.w	d2

loc_8B9E0A:
	asr.w	#2,d0
	add.w	8(a4,d0.w),d2
	add.w	$30(a4),d1
	add.w	$34(a4),d1
	asr.w	#1,d1
	add.w	cam_x_target,d1
	add.w	cam_y_target,d2
	sub.w	8(a6),d1
	sub.w	$C(a6),d2
	swap	d1
	swap	d2
	asr.l	#5,d1
	asr.l	#5,d2
	move.l	d1,$18(a6)
	move.l	d2,$1C(a6)
	move.b	$30(a6),$20(a6)
	clr.b	$38(a6)
	clr.b	$37(a6)
	addq.b	#2,$25(a6)
	rts

; =============== S U B R O U T I N E =======================================


sub_8B9E4E:
	movea.w	word_FFFC2A,a0
	move.b	4(a0),4(a6)
	subi.w	#$800,4(a6)
	ori.b	#$80,5(a6)
	moveq	#0,d1
	moveq	#$FFFFFFEC,d2
	move.w	$26(a6),d0
	beq.s	loc_8B9E70
	neg.w	d2

loc_8B9E70:
	lea	$30(a4,d0.w),a0
	move.w	(a0)+,d1
	add.w	(a0)+,d2
	add.w	(a0),d1
	asr.w	#1,d1
	add.w	cam_x_target,d1
	add.w	cam_y_target,d2
	move.l	8(a6),d0
	add.l	$18(a6),d0
	move.l	d0,8(a6)
	swap	d0
	cmp.w	d1,d0
	bne.s	loc_8B9E9A
	clr.l	$18(a6)

loc_8B9E9A:
	move.l	$C(a6),d0
	add.l	$1C(a6),d0
	move.l	d0,$C(a6)
	swap	d0
	cmp.w	d2,d0
	bne.s	loc_8B9EB0
	clr.l	$1C(a6)

loc_8B9EB0:
	moveq	#$7F,d1
	and.b	$39(a6),d1
	bne.s	loc_8B9ECE
	move.l	$18(a6),d0
	or.l	$1C(a6),d0
	bne.s	loc_8B9ECA
	addq.w	#1,byte_FFFC2C
	addq.b	#2,$25(a6)

loc_8B9ECA:
	bra.w	sub_8BA7DE
; -------------------------------------------------------------------------

loc_8B9ECE:
	tst.w	$26(a6)
	seq	d0
	add.b	d0,d0
	addq.b	#1,d0
	add.b	d0,$39(a6)
	bra.w	sub_8BA7DE


; =============== S U B R O U T I N E =======================================


sub_8B9EE0:
	move.b	4(a4),4(a6)
	bra.w	sub_8BA7DE


; =============== S U B R O U T I N E =======================================


sub_8B9EEA:
	move.b	#$80,5(a6)
	move.b	#2,$21(a6)
	move.b	$30(a6),$20(a6)
	moveq	#$FFFFFFEE,d2
	add.b	$24(a6),d2
	ext.w	d2
	asr.w	#1,d2
	move.b	byte_8B9F28(pc,d2.w),d2
	jsr	CalcSine
	ext.l	d0
	ext.l	d1
	asl.l	#3,d0
	asl.l	#3,d1
	move.l	d1,$18(a6)
	move.l	d0,$1C(a6)
	addq.b	#2,$25(a6)
	bra.w	sub_8BA7DE

; -------------------------------------------------------------------------
byte_8B9F28:
	dc.b	0 
	dc.b	$15
	dc.b	$2A
	dc.b	$40
	dc.b	$55
	dc.b	$6A
	dc.b	$80
	dc.b	$95
	dc.b	$AA
	dc.b	$C0
	dc.b	$D5
	dc.b	$EA

; =============== S U B R O U T I N E =======================================


sub_8B9F34:
	jsr	MoveObject
	bsr.w	sub_8BA7DE
	addq.b	#4,$38(a6)
	btst	#6,5(a6)
	beq.s	locret_8B9F50
	jsr	DeleteObject

locret_8B9F50:
	rts


; =============== S U B R O U T I N E =======================================


sub_8B9F52:
	moveq	#0,d1
	movea.w	$2A(a6),a4
	tst.b	$25(a6)
	beq.s	loc_8B9F8A
	cmpi.w	#$110,6(a4)
	bne.s	loc_8B9F8A
	bclr	#7,$29(a4)
	beq.s	loc_8B9F8A
	moveq	#0,d0
	move.b	$29(a4),d0
	move.b	byte_8B9F98(pc,d0.w),$25(a6)
	ori.b	#$80,d0
	movea.w	(a6),a0
	move.b	d0,$28(a0)
	moveq	#$FFFFFFFF,d1
	clr.w	$28(a6)

loc_8B9F8A:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8B9F9C(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
byte_8B9F98:
	dc.b	4 
	dc.b	2
	dc.b	6
	dc.b	$14
off_8B9F9C:
	dc.w	loc_8B9FB4-*
	dc.w	loc_8B9FBA-*
	dc.w	loc_8B9FE6-*
	dc.w	sub_8B9B26-*
	dc.w	loc_8B9BDE-*
	dc.w	sub_8B9BF0-*
	dc.w	loc_8B9CAE-*
	dc.w	loc_8B9DF2-*
	dc.w	sub_8B9E4E-*
	dc.w	sub_8B9EE0-*
	dc.w	sub_8B9EEA-*
	dc.w	sub_8B9F34-*
; -------------------------------------------------------------------------

loc_8B9FB4:
	moveq	#$FFFFFFFF,d1
	addq.b	#2,$25(a6)

loc_8B9FBA:
	tst.w	d1
	beq.s	loc_8B9FD2
	move.l	#$305,$10(a6)
	move.w	#$202,$20(a6)
	move.b	#$80,5(a6)

loc_8B9FD2:
	move.b	4(a4),4(a6)
	subi.w	#$800,4(a6)
	lea	word_FFFC18,a2
	bra.w	sub_8BA10A
; -------------------------------------------------------------------------

loc_8B9FE6:
	tst.w	d1
	beq.s	loc_8B9FFE
	move.l	#$305,$10(a6)
	move.w	#$202,$20(a6)
	move.b	#$80,5(a6)

loc_8B9FFE:
	move.b	4(a4),4(a6)
	subi.w	#$800,4(a6)
	lea	word_FFFC18,a2
	bsr.w	sub_8BA10A
	move.w	$38(a6),d0
	add.w	$3C(a6),d0
	asr.w	#1,d0
	movea.w	$2A(a6),a0
	movea.w	2(a0),a0
	movea.w	2(a0),a0
	movea.w	2(a0),a0
	movea.w	$2C(a0),a0
	move.w	$2E(a0),d1
	add.w	d1,d0
	move.w	d0,$34(a6)
	neg.w	d1
	move.w	d1,$2E(a6)
	rts

; =============== S U B R O U T I N E =======================================


sub_8BA042:
	moveq	#0,d1
	tst.b	$25(a6)
	beq.s	loc_8BA064
	bclr	#7,$28(a6)
	beq.s	loc_8BA064
	moveq	#0,d0
	move.b	$28(a6),d0
	move.b	byte_8BA072(pc,d0.w),$25(a6)
	moveq	#$FFFFFFFF,d1
	clr.w	$28(a6)

loc_8BA064:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BA076(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
byte_8BA072:
	dc.b	4 
	dc.b	2
	dc.b	6
	dc.b	$14
off_8BA076:
	dc.w	loc_8BA08E-*
	dc.w	loc_8BA098-*
	dc.w	loc_8BA0C4-*
	dc.w	sub_8B9B26-*
	dc.w	loc_8B9BDE-*
	dc.w	sub_8B9BF0-*
	dc.w	loc_8B9CAE-*
	dc.w	loc_8B9DF2-*
	dc.w	sub_8B9E4E-*
	dc.w	sub_8B9EE0-*
	dc.w	sub_8B9EEA-*
	dc.w	sub_8B9F34-*
; -------------------------------------------------------------------------

loc_8BA08E:
	clr.w	$28(a6)
	moveq	#$FFFFFFFF,d1
	addq.b	#2,$25(a6)

loc_8BA098:
	tst.w	d1
	beq.s	loc_8BA0B0
	move.l	#$305,$10(a6)
	move.w	#$202,$20(a6)
	move.b	#$80,5(a6)

loc_8BA0B0:
	move.b	4(a4),4(a6)
	addi.w	#$800,4(a6)
	lea	byte_FFFC1C,a2
	bra.w	sub_8BA10A
; -------------------------------------------------------------------------

loc_8BA0C4:
	tst.w	d1
	beq.s	loc_8BA0DC
	move.l	#$305,$10(a6)
	move.w	#$202,$20(a6)
	move.b	#$80,5(a6)

loc_8BA0DC:
	move.b	4(a4),4(a6)
	addi.w	#$800,4(a6)
	lea	byte_FFFC1C,a2
	bsr.w	sub_8BA10A
	move.w	$38(a6),d0
	add.w	$3C(a6),d0
	asr.w	#1,d0
	movea.w	2(a6),a0
	move.w	$2E(a0),d1
	sub.w	d1,d0
	move.w	d0,$34(a6)
	rts

; =============== S U B R O U T I N E =======================================


sub_8BA10A:
	move.w	$26(a6),d0
	lea	$30(a4,d0.w),a0
	lea	$34(a6),a3
	move.l	(a2),(a3)+
	move.l	(a0)+,(a3)+
	move.l	(a0),(a3)
	move.b	$13(a4),d0
	moveq	#$FFFFFFFF,d1
	cmpi.b	#$1E,$24(a6)
	blt.s	loc_8BA12C
	moveq	#1,d1

loc_8BA12C:
	add.b	d1,d0
	move.b	d0,$13(a6)
	btst	#7,$27(a4)
	bne.s	locret_8BA140
	addi.w	#$400,4(a6)

locret_8BA140:
	rts

; -------------------------------------------------------------------------

loc_8BA142:
	movea.w	$2A(a6),a4
	bclr	#7,$28(a6)
	beq.s	loc_8BA162
	moveq	#0,d0
	move.b	$28(a6),d0
	move.b	byte_8BA19A(pc,d0.w),$25(a6)
	clr.b	$28(a6)
	clr.w	$2E(a6)

loc_8BA162:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BA19E(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	tst.b	$25(a6)
	bmi.s	loc_8BA17E
	bsr.w	sub_8BA4E6
	bra.w	loc_8BA1C0
; -------------------------------------------------------------------------

loc_8BA17E:
	clr.w	word_FFFC2A
	movea.w	$2A(a6),a4
	move.b	#$80,$29(a4)
	movea.w	word_FFFC30,a0
	move.b	#8,$25(a0)
	bra.w	sub_8B9364
; -------------------------------------------------------------------------
byte_8BA19A:
	dc.b	2 
	dc.b	2
	dc.b	4
	dc.b	$14
off_8BA19E:
	dc.w	loc_8BA28A-*
	dc.w	loc_8BA304-*
	dc.w	sub_8BA33E-*
	dc.w	sub_8BA350-*
	dc.w	sub_8BA368-*
	dc.w	sub_8BA350-*
	dc.w	sub_8BA368-*
	dc.w	sub_8BA380-*
	dc.w	sub_8BA3B2-*
	dc.w	loc_8BA1B6-*
	dc.w	sub_8BA3C6-*
	dc.w	sub_8BA454-*
; -------------------------------------------------------------------------

loc_8BA1B6:
	move.b	#2,$25(a6)
	bra.w	loc_8BA304
; -------------------------------------------------------------------------

loc_8BA1C0:
	cmpi.b	#6,$25(a6)
	blt.s	locret_8BA1E8
	cmpi.b	#$14,$25(a6)
	bcc.s	locret_8BA1E8
	moveq	#0,d0
	move.b	$27(a6),d0
	move.w	word_8BA1EA(pc,d0.w),$22(a6)
	movea.w	p1_object,a0
	bsr.s	sub_8BA1F4
	movea.w	p2_object,a0
	bsr.s	sub_8BA1F4

locret_8BA1E8:
	rts
; -------------------------------------------------------------------------
word_8BA1EA:
	dc.w	$1C1C
	dc.w	$181C
	dc.w	$121C
	dc.w	$181C
	dc.w	$1C1C

; =============== S U B R O U T I N E =======================================


sub_8BA1F4:
	bsr.w	sub_8B4AB8
	scs	d1
	moveq	#0,d0
	btst	#4,$25(a0)
	beq.s	loc_8BA206
	addq.w	#2,d0

loc_8BA206:
	tst.b	$34(a6)
	bmi.s	loc_8BA20E
	addq.w	#4,d0

loc_8BA20E:
	lea	off_8BA216(pc,d0.w),a1
	adda.w	(a1),a1
	jmp	(a1)

; -------------------------------------------------------------------------
off_8BA216:
	dc.w	loc_8BA21E-*
	dc.w	sub_8BA236-*
	dc.w	sub_8BA25C-*
	dc.w	sub_8BA25C-*
; -------------------------------------------------------------------------

loc_8BA21E:
	tst.b	d1
	beq.s	locret_8BA234
	moveq	#1,d0
	jsr	sub_88FBB2
	movea.w	word_FFFC30,a1
	move.b	#$80,$28(a1)

locret_8BA234:
	rts

; =============== S U B R O U T I N E =======================================


sub_8BA236:
	tst.b	d1
	beq.s	locret_8BA25A
	movea.w	word_FFFC30,a1
	move.b	#$81,$28(a1)
	move.b	#$59,$34(a6)
	moveq	#SFX_BOSS_HIT,d0
	jsr	PlaySound
	subq.w	#1,word_FFFC2E
	bsr.w	loc_8B9A10

locret_8BA25A:
	rts


; =============== S U B R O U T I N E =======================================


sub_8BA25C:
	cmpa.w	p1_object,a0
	bne.s	locret_8BA280
	subq.b	#1,$34(a6)
	moveq	#3,d0
	and.b	$34(a6),d0
	bclr	#0,d0
	bne.s	locret_8BA280
	add.w	d0,d0
	movea.l	off_8BA282(pc,d0.w),a0
	moveq	#$32,d1
	moveq	#$3C,d0
	bra.w	sub_8B4B36
; -------------------------------------------------------------------------

locret_8BA280:
	rts

; -------------------------------------------------------------------------
off_8BA282:
	dc.l	unk_892F92
	dc.l	unk_9D3AF2
; -------------------------------------------------------------------------

loc_8BA28A:
	moveq	#6,d0
	jsr	GetFreeObjectsLeft
	cmpi.w	#2,d0
	bge.s	loc_8BA29A
	rts
; -------------------------------------------------------------------------

loc_8BA29A:
	moveq	#6,d0
	jsr	AllocateObject
	move.w	6(a6),6(a0)
	move.w	#$2C00,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	moveq	#6,d0
	jsr	AllocateObject
	move.w	6(a6),6(a0)
	move.w	#$3000,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,word_FFFC30
	move.w	#$2C00,$20(a6)
	move.w	#$100,$3C(a6)
	move.w	#$100,$3E(a6)
	move.w	#$8080,4(a6)
	move.b	#4,$27(a6)
	clr.l	$18(a6)
	clr.l	$1C(a6)
	st	$26(a6)
	st	$34(a6)
	addq.b	#2,$25(a6)

loc_8BA304:
	
	move.b	#128,4(a6)
	cmpi.b	#$FF,$34(a6)
	beq.s	loc_8BA318
	subq.b	#1,$34(a6)
	bra.s	loc_8BA32C
; -------------------------------------------------------------------------

loc_8BA318:
	ori.b	#$80,5(a6)
	btst	#3,byte_FFFBCF
	bne.s	loc_8BA32C
	andi.b	#$7F,5(a6)

loc_8BA32C:
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	clr.w	$30(a6)
	rts

; =============== S U B R O U T I N E =======================================


sub_8BA33E:
	tst.w	byte_FFFC2C
	bne.s	locret_8BA34E
	subi.w	#$1000,4(a6)
	addq.b	#2,$25(a6)

locret_8BA34E:
	rts


; =============== S U B R O U T I N E =======================================


sub_8BA350:
	move.l	#$FFFF8000,$18(a6)
	move.w	#$28,d0
	bsr.w	sub_8BA484
	bne.s	locret_8BA366
	addq.b	#2,$25(a6)

locret_8BA366:
	rts


; =============== S U B R O U T I N E =======================================


sub_8BA368:
	move.l	#$8000,$18(a6)
	move.w	#$118,d0
	bsr.w	sub_8BA484
	bne.s	locret_8BA37E
	addq.b	#2,$25(a6)

locret_8BA37E:
	rts


; =============== S U B R O U T I N E =======================================


sub_8BA380:
	move.w	#$A0,d0
	move.w	d0,d1
	move.l	#$8000,d2
	add.w	cam_x_target,d1
	cmp.w	8(a6),d1
	bcc.s	loc_8BA398
	neg.l	d2

loc_8BA398:
	move.l	d2,$18(a6)
	bsr.w	sub_8BA484
	bne.s	locret_8BA3B0
	tst.b	$31(a6)
	bne.s	locret_8BA3B0
	clr.w	$28(a6)
	addq.b	#2,$25(a6)

locret_8BA3B0:
	rts


; =============== S U B R O U T I N E =======================================


sub_8BA3B2:
	cmpi.w	#$C,byte_FFFC2C
	bne.s	locret_8BA3C4
	move.b	#$80,$29(a4)
	addq.b	#2,$25(a6)

locret_8BA3C4:
	rts


; =============== S U B R O U T I N E =======================================


sub_8BA3C6:
	move.b	#$80,5(a6)
	cmpi.w	#$168,$2E(a6)
	bne.s	loc_8BA3E8
	move.l	#$40000,$18(a6)
	move.l	#$FFFF0000,$1C(a6)
	addq.b	#2,$25(a6)

loc_8BA3E8:
	moveq	#$F,d0
	and.w	byte_FFE004,d0
	bne.s	loc_8BA446
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8BA446
	move.w	#$3800,6(a0)
	move.w	#$8102,$24(a0)
	moveq	#$FFFFFFF0,d0
	add.b	4(a6),d0
	move.b	d0,4(a0)
	clr.l	$18(a0)
	move.l	#$FFFF8000,$1C(a0)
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
	clr.l	$28(a0)

loc_8BA446:
	addq.w	#1,$2E(a6)
	addi.l	#$1000,$C(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8BA454:
	jsr	MoveObject
	move.b	#2,$10(a6)
	cmpi.w	#$20,$3C(a6)
	ble.s	loc_8BA470
	subq.w	#3,$3C(a6)
	subq.w	#3,$3E(a6)

loc_8BA470:
	move.w	$14(a6),d0
	bpl.s	loc_8BA478
	neg.w	d0

loc_8BA478:
	cmpi.w	#$150,d0
	bcs.s	locret_8BA482
	st	$25(a6)

locret_8BA482:
	rts


; =============== S U B R O U T I N E =======================================


sub_8BA484:
	move.w	cam_x_target,d3
	add.w	d0,d3
	move.w	$30(a6),d2
	addq.w	#2,$30(a6)
	jsr	CalcSine
	ext.l	d1
	lsl.l	#3,d1
	add.l	d1,$C(a6)
	move.l	8(a6),d0
	move.l	$18(a6),d1
	bmi.s	loc_8BA4BC
	bpl.s	loc_8BA4AE
	rts
; -------------------------------------------------------------------------

loc_8BA4AE:
	add.l	d0,d1
	move.l	d1,8(a6)
	swap	d1
	cmp.w	d3,d1
	bge.s	loc_8BA4C8
	rts
; -------------------------------------------------------------------------

loc_8BA4BC:
	add.l	d0,d1
	move.l	d1,8(a6)
	swap	d1
	cmp.w	d3,d1
	bgt.s	locret_8BA4D0

loc_8BA4C8:
	move.w	d3,8(a6)
	clr.l	$18(a6)

locret_8BA4D0:
	rts

; -------------------------------------------------------------------------
unk_8BA4D2:
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$80
unk_8BA4D6:
	dc.b	0
	dc.b	0
	dc.b	1
	dc.b	$80
unk_8BA4DA:
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	$80
unk_8BA4DE:
	dc.b	0
	dc.b	0
	dc.b	1
	dc.b	$81
unk_8BA4E2:
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$81

; =============== S U B R O U T I N E =======================================


sub_8BA4E6:
	tst.l	$18(a6)
	bmi.s	loc_8BA50C
	bgt.s	loc_8BA520
	cmpi.b	#4,$27(a6)
	beq.s	loc_8BA534
	sgt	d0
	subi.b	#$34,$26(a6)
	bcc.s	loc_8BA534
	add.b	d0,d0
	add.b	d0,d0
	addq.b	#2,d0
	add.b	d0,$27(a6)
	bra.s	loc_8BA534
; -------------------------------------------------------------------------

loc_8BA50C:
	tst.b	$27(a6)
	beq.s	loc_8BA534
	subi.b	#$34,$26(a6)
	bcc.s	loc_8BA534
	subq.b	#2,$27(a6)
	bra.s	loc_8BA534
; -------------------------------------------------------------------------

loc_8BA520:
	cmpi.b	#8,$27(a6)
	beq.s	loc_8BA534
	subi.b	#$34,$26(a6)
	bcc.s	loc_8BA534
	addq.b	#2,$27(a6)

loc_8BA534:
	moveq	#0,d0
	move.b	$27(a6),d0
	lea	off_8BA54C(pc,d0.w),a0
	adda.w	(a0),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	rts

; -------------------------------------------------------------------------
off_8BA54C:
	dc.w	unk_8BA4D2-*
	dc.w	unk_8BA4D6-*
	dc.w	unk_8BA4DA-*
	dc.w	unk_8BA4DE-*
	dc.w	unk_8BA4E2-*

; =============== S U B R O U T I N E =======================================


sub_8BA556:
	bclr	#7,$28(a6)
	beq.s	loc_8BA56C
	moveq	#0,d0
	move.b	$28(a6),d0
	move.b	byte_8BA5C0(pc,d0.w),d0
	move.b	d0,$25(a6)

loc_8BA56C:
	movea.w	$2A(a6),a4
	move.w	$3C(a4),$3C(a6)
	move.w	$3E(a4),$3E(a6)
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	move.b	4(a4),4(a6)
	subi.w	#$400,4(a6)
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BA5B0(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	move.b	5(a4),d0
	and.b	$22(a6),d0
	and.b	d0,5(a6)
	rts

; -------------------------------------------------------------------------
off_8BA5B0:
	dc.w	loc_8BA5C8-*
	dc.w	sub_8BA5CE-*
	dc.w	loc_8BA5DE-*
	dc.w	loc_8BA634-*
	dc.w	sub_8B9364-*
	dc.w	sub_8BA5CE-*
	dc.w	sub_8BA5CE-*
	dc.w	sub_8BA5CE-*
byte_8BA5C0:
	dc.b	4 
	dc.b	6
	dc.b	8
	dc.b	2
	dc.b	2
	dc.b	2
	dc.b	2
	dc.b	0
; -------------------------------------------------------------------------

loc_8BA5C8:
	move.w	#$2C00,$20(a6)

; =============== S U B R O U T I N E =======================================


sub_8BA5CE:
	clr.w	$26(a6)
	clr.w	$2E(a6)

loc_8BA5D6:
	andi.b	#$7F,5(a6)
	rts

; -------------------------------------------------------------------------

loc_8BA5DE:
	move.w	$20(a6),$30(a6)
	moveq	#0,d0
	move.b	$27(a4),d0
	btst	#1,d0
	bne.s	loc_8BA5D6
	lsr.w	#1,d0
	lea	off_9D3B9A,a1
	adda.w	d0,a1
	adda.w	(a1),a1
	lea	off_9D3BE8,a0
	jsr	sub_9D1F6C
	sne	d0
	bcc.s	loc_8BA61E
	addq.w	#1,$2E(a6)
	cmpi.w	#6,$2E(a6)
	bne.s	loc_8BA61E
	move.b	#2,$25(a6)

loc_8BA61E:
	tst.b	d0
	beq.s	locret_8BA632
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	5(a6),$22(a6)

locret_8BA632:
	rts
; -------------------------------------------------------------------------

loc_8BA634:
	move.w	$20(a6),$30(a6)
	moveq	#0,d0
	move.b	$27(a4),d0
	btst	#1,d0
	bne.s	loc_8BA5D6
	lsr.w	#1,d0
	lea	off_9D3BC4,a1
	adda.w	d0,a1
	adda.w	(a1),a1
	lea	off_9D3BE8,a0
	jsr	sub_9D1F6C
	sne	d0
	bcc.s	loc_8BA674
	addq.w	#1,$2E(a6)
	cmpi.w	#6,$2E(a6)
	bne.s	loc_8BA674
	move.b	#2,$25(a6)

loc_8BA674:
	tst.b	d0
	beq.s	locret_8BA688
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	5(a6),$22(a6)

locret_8BA688:
	rts

; =============== S U B R O U T I N E =======================================


sub_8BA68A:
	movea.w	$2A(a6),a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	off_8BA6A6(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	tst.b	$25(a6)
	bmi.w	sub_8B9364
	rts

; -------------------------------------------------------------------------
off_8BA6A6:
	dc.w	loc_8BA74E-*
	dc.w	loc_8BA762-*
	dc.w	loc_8BA6CC-*
	dc.w	loc_8BA70E-*
	dc.w	loc_8BA6B2-*
	dc.w	loc_8BA6C6-*
; -------------------------------------------------------------------------

loc_8BA6B2:
	moveq	#SFX_31,d0
	jsr	PlaySound
	move.b	#5,$12(a6)
	addq.b	#2,$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8BA6C6:
	st	$25(a6)
	rts
; -------------------------------------------------------------------------

loc_8BA6CC:
	bsr.w	sub_8BA78E
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_8BA70C
	move.w	6(a6),6(a0)
	move.w	#$3200,$24(a0)
	clr.l	$1C(a6)
	move.l	#$6000,d1
	move.w	8(a6),d0
	sub.w	cam_x_target,d0
	subi.w	#$A0,d0
	bmi.s	loc_8BA700
	neg.l	d1

loc_8BA700:
	move.l	d1,$18(a6)
	clr.b	$26(a6)
	addq.b	#2,$25(a6)

locret_8BA70C:
	rts
; -------------------------------------------------------------------------

loc_8BA70E:
	move.w	#$1100,$20(a6)
	addi.l	#$1C00,$1C(a6)
	jsr	MoveObject
	moveq	#$14,d1
	move.w	8(a6),d0
	add.w	$C(a6),d1
	jsr	sub_8F5558
	beq.s	loc_8BA742
	move.l	$1C(a6),d0
	asr.l	#3,d0
	neg.l	$1C(a6)
	add.l	d0,$1C(a6)

loc_8BA742:
	addq.b	#1,$26(a6)
	bcc.s	locret_8BA74C
	addq.b	#2,$25(a6)

locret_8BA74C:
	rts
; -------------------------------------------------------------------------

loc_8BA74E:
	move.l	#$2C,$10(a6)
	clr.w	$26(a6)
	movea.w	$2A(a6),a4
	addq.b	#2,$25(a6)

loc_8BA762:
	bsr.w	sub_8BA78E
	lea	off_9D3B6A,a0
	lea	unk_9D3B50,a1
	jsr	sub_9D1F6C
	beq.s	loc_8BA77E
	move.w	(a0),$20(a6)

loc_8BA77E:
	cmpi.b	#$14,$25(a4)
	blt.s	locret_8BA78C
	move.b	#4,$25(a6)

locret_8BA78C:
	rts

; =============== S U B R O U T I N E =======================================


sub_8BA78E:
	move.w	$3C(a4),$3C(a6)
	move.w	$3E(a4),$3E(a6)
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	moveq	#0,d0
	move.b	$27(a4),d0
	add.w	d0,d0
	movem.w	word_8BA7CA(pc,d0.w),d0-d1
	add.w	d0,8(a6)
	add.w	d1,$C(a6)
	move.w	4(a4),4(a6)
	addi.w	#$400,4(a6)
	rts

; -------------------------------------------------------------------------
word_8BA7CA:
	dc.w	$FFEC
	dc.w	$FFFD
	dc.w	$FFF1
	dc.w	0
	dc.w	0
	dc.w	3
	dc.w	$F
word_8BA7D8:
	dc.w	0
	dc.w	$14
	dc.w	$FFFD

; =============== S U B R O U T I N E =======================================


sub_8BA7DE:
	move.w	#$FF60,d0
	add.w	8(a6),d0
	sub.w	cam_x_target,d0
	move.w	d0,$3A(a6)
	move.w	#$FF90,d0
	add.w	$C(a6),d0
	sub.w	cam_y_target,d0
	move.w	d0,$3C(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8BA800:
	move.w	word_FFFC2A,d0
	beq.w	sub_8B9364
	movea.w	d0,a4
	bset	#1,$25(a6)
	bne.s	loc_8BA820
	move.l	#$346,$10(a6)
	move.w	#$205,$20(a6)

loc_8BA820:
	move.w	4(a4),4(a6)
	addi.w	#$800,4(a6)
	move.w	8(a4),d2
	move.w	$C(a4),d3
	sub.w	cam_x_target,d2
	sub.w	cam_y_target,d3
	moveq	#0,d0
	move.b	$27(a4),d0
	add.w	d0,d0
	movem.w	word_8BA86A(pc,d0.w),d0-d1
	add.w	d0,d2
	add.w	d1,d3
	lea	$28(a6),a0
	lea	unk_8BA87E(pc),a1
	moveq	#5,d4

loc_8BA858:
	move.w	(a1)+,d0
	add.w	d2,d0
	move.w	d0,(a0)+
	move.w	(a1)+,d0
	add.w	d3,d0
	move.w	d0,(a0)+
	dbf	d4,loc_8BA858
	rts

; -------------------------------------------------------------------------
word_8BA86A:
	dc.w	$FFEC
	dc.b	$FF
	dc.b	$FD
	dc.b	$FF
	dc.b	$F1
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	3
	dc.b	0
	dc.b	$F
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$14
	dc.b	$FF
	dc.b	$FD
unk_8BA87E:
	dc.b	$FF
	dc.b	$F2
	dc.b	0
	dc.b	$B
	dc.b	0
	dc.b	$E
	dc.b	0
	dc.b	$B
	dc.b	0
	dc.b	$E
	dc.b	0
	dc.b	$16
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	$20
	dc.b	$FF
	dc.b	$F8
	dc.b	0
	dc.b	$20
	dc.b	$FF
	dc.b	$F2
	dc.b	0
	dc.b	$16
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


