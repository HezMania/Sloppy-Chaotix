Obj2_0234:
	move.b	$28(a6),d0
	bne.s	loc_8A5772
	move.b	#1,$28(a6)
	move.w	#$E080,4(a6)
	move.l	#$24,$10(a6)
	move.w	#$1504,$20(a6)
	move.w	#$1006,$22(a6)
	moveq	#0,d0
	move.b	$29(a6),d0
	lea	off_9BF766,a0
	adda.w	d0,a0
	adda.w	(a0),a0
	move.l	(a0)+,$2E(a6)
	move.l	(a0)+,$32(a6)
	move.l	(a0)+,$36(a6)
	move.w	8(a6),$3A(a6)
	move.w	$C(a6),$3C(a6)
	clr.w	$2C(a6)

loc_8A5772:
	move.w	$2C(a6),d0
	jmp	loc_8A577A(pc,d0.w)

; -------------------------------------------------------------------------

loc_8A577A:
	bra.w	loc_8A579E
; -------------------------------------------------------------------------
	bra.w	loc_8A57B6
; -------------------------------------------------------------------------
	bra.w	loc_8A5828
; -------------------------------------------------------------------------
	bra.w	loc_8A587C
; -------------------------------------------------------------------------
	bra.w	loc_8A592E
; -------------------------------------------------------------------------
	bra.w	loc_8A58AC
; -------------------------------------------------------------------------
	bra.w	loc_8A59AC
; -------------------------------------------------------------------------
	bra.w	loc_8A59FE
; -------------------------------------------------------------------------
	bra.w	loc_8A5ABC
; -------------------------------------------------------------------------

loc_8A579E:
	bsr.w	sub_8A580E
	btst	#4,byte_FFC21D
	bne.s	locret_8A57B4
	addq.w	#4,$2C(a6)
	bset	#4,byte_FFC21D

locret_8A57B4:
	rts
; -------------------------------------------------------------------------

loc_8A57B6:
	bsr.w	sub_8A580E
	moveq	#0,d0
	tst.w	dword_FFC262
	bne.s	loc_8A57C6
	moveq	#1,d0
	bra.s	loc_8A57DA
; -------------------------------------------------------------------------

loc_8A57C6:
	blt.s	loc_8A57D2
	subi.l	#$10000,dword_FFC262
	bra.s	loc_8A57DA
; -------------------------------------------------------------------------

loc_8A57D2:
	addi.l	#$10000,dword_FFC262

loc_8A57DA:
	tst.w	dword_FFC266
	bne.s	loc_8A57E4
	tst.b	d0
	bne.s	loc_8A57FA

loc_8A57E4:
	blt.s	loc_8A57F0
	subi.l	#$10000,dword_FFC266
	bra.s	locret_8A57F8
; -------------------------------------------------------------------------

loc_8A57F0:
	addi.l	#$10000,dword_FFC266

locret_8A57F8:
	rts
; -------------------------------------------------------------------------

loc_8A57FA:
	addq.w	#4,$2C(a6)
	moveq	#0,d0
	move.l	d0,word_FFC25E
	move.l	d0,dword_FFC262
	move.l	d0,dword_FFC266
	rts

; =============== S U B R O U T I N E =======================================


sub_8A580E:
	move.w	$3A(a6),d0
	add.w	word_FFE1B2,d0
	move.w	d0,8(a6)
	move.w	$3C(a6),d0
	add.w	word_FFE1B4,d0
	move.w	d0,$C(a6)
	rts

; -------------------------------------------------------------------------

loc_8A5828:
	bsr.w	sub_8A580E
	movea.w	p1_object,a0
	move.w	#1,d0
	jsr	sub_88F980
	bne.s	loc_8A584C
	movea.w	p2_object,a0
	move.w	#1,d0
	jsr	sub_88F980
	beq.s	locret_8A587A

loc_8A584C:
	cmpa.w	p1_object,a0
	bne.s	loc_8A5858
	movea.w	p2_object,a1
	bra.s	loc_8A585C
; -------------------------------------------------------------------------

loc_8A5858:
	movea.w	p1_object,a1

loc_8A585C:
	move.w	a0,$26(a6)
	jsr	sub_88FF5A
	move.b	#SFX_SWITCH,d0
	jsr	PlaySound
	move.w	#$1604,$20(a6)
	addq.w	#4,$2C(a6)

locret_8A587A:
	rts
; -------------------------------------------------------------------------

loc_8A587C:
	move.w	8(a6),d0
	move.w	$C(a6),d1
	movea.w	$26(a6),a0
	jsr	sub_8B4B5E
	movea.w	p1_object,a0
	cmpi.b	#$1A,7(a0)
	beq.s	locret_8A58AA
	movea.w	p2_object,a0
	cmpi.b	#$1A,7(a0)
	beq.s	locret_8A58AA
	addq.w	#4,$2C(a6)

locret_8A58AA:
	rts
; -------------------------------------------------------------------------

loc_8A58AC:
	moveq	#0,d7
	lea	camera_x,a1
	move.w	$34(a6),d0
	tst.w	d0
	beq.s	loc_8A58DC
	blt.s	loc_8A58CC
	cmp.w	8(a1),d0
	blt.s	loc_8A58DC
	subq.w	#1,$30(a1)
	subq.w	#1,$34(a6)
	moveq	#1,d7

loc_8A58CC:
	cmp.w	$A(a1),d0
	bge.s	loc_8A58DC
	addq.w	#1,$30(a1)
	addq.w	#1,$34(a6)
	moveq	#1,d7

loc_8A58DC:
	move.w	$36(a6),d0
	tst.w	d0
	beq.s	loc_8A5906
	blt.s	loc_8A58F6
	cmp.w	$C(a1),d0
	blt.s	loc_8A5906
	subq.w	#1,$32(a1)
	subq.w	#1,$36(a6)
	moveq	#1,d7

loc_8A58F6:
	cmp.w	$E(a1),d0
	bge.s	loc_8A5906
	addq.w	#1,$32(a1)
	addq.w	#1,$36(a6)
	moveq	#1,d7

loc_8A5906:
	tst.w	d7
	bne.s	loc_8A592A
	bset	#0,byte_FFC25D
	move.b	#SFX_64,d0
	jsr	PlaySound
	move.w	8(a6),$3A(a6)
	move.w	$C(a6),$3C(a6)
	addq.w	#4,$2C(a6)

loc_8A592A:
	bra.w	sub_8A5986
; -------------------------------------------------------------------------

loc_8A592E:
	bsr.s	sub_8A5986
	lea	camera_x,a1
	move.w	0(a1),d0
	cmp.w	word_FFDFEC,d0
	bne.w	locret_8A5984
	move.w	$10(a1),d0
	cmp.w	word_FFDFEE,d0
	bne.w	locret_8A5984
	lea	camera_x,a1
	move.w	0(a1),d0
	move.w	d0,$30(a1)
	add.w	d0,$34(a6)
	move.w	$10(a1),d0
	move.w	d0,$32(a1)
	add.w	d0,$36(a6)
	bset	#1,$3F(a1)
	bset	#2,$3F(a1)
	jsr	LoadGlobalMarsPalettes
	moveq	#1,d0
	bsr.w	sub_8A5AA4
	addq.w	#4,$2C(a6)

locret_8A5984:
	rts

; =============== S U B R O U T I N E =======================================


sub_8A5986:
	move.w	8(a6),d0
	move.w	$C(a6),d1
	subq.w	#8,d1
	movem.w	d0-d2,-(sp)
	movea.w	p1_object,a0
	jsr	sub_8B4B5E
	movem.w	(sp)+,d0-d2
	movea.w	p2_object,a0
	jmp	sub_8B4B5E

; -------------------------------------------------------------------------

loc_8A59AC:
	bchg	#7,5(a6)
	move.w	$3A(a6),8(a6)
	move.w	$3C(a6),$C(a6)
	lea	camera_x,a1
	move.w	$30(a1),d0
	move.w	$32(a1),d1
	move.w	$34(a6),d2
	move.w	$36(a6),d3
	move.w	$38(a6),d4
	bsr.w	sub_8A5B44
	bne.s	loc_8A59EA
	move.b	#SFX_68,d0
	jsr	PlaySound
	addq.w	#4,$2C(a6)

loc_8A59EA:
	add.w	d2,$30(a1)
	add.w	d3,$32(a1)
	add.w	d2,$3A(a6)
	add.w	d3,$3C(a6)
	bra.w	sub_8A5986
; -------------------------------------------------------------------------

loc_8A59FE:
	bsr.w	sub_8A5986
	bsr.w	sub_8A5A3A
	bsr.w	sub_8A5AE0
	lea	word_FFC21E,a1
	move.w	$34(a6),d0
	move.w	d0,0(a1)
	move.w	d0,2(a1)
	move.w	$36(a6),d0
	move.w	d0,$10(a1)
	move.w	d0,$12(a1)
	lea	word_FF0B84,a3
	lea	word_FF0C86,a4
	jsr	sub_8897AC
	rts

; =============== S U B R O U T I N E =======================================


sub_8A5A3A:
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8A5A6E
	move.w	#$3800,6(a0)
	move.w	#$8308,$24(a0)
	move.w	#$1080,4(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#0,$28(a0)
	move.w	#$C000,$2A(a0)

loc_8A5A6E:
	move.b	#0,5(a6)
	lea	camera_x,a0
	lea	word_FFC21E,a1
	bclr	#0,$3F(a1)
	bclr	#1,$3F(a0)
	bclr	#2,$3F(a0)
	moveq	#0,d0
	move.b	$29(a6),d0
	lsr.b	#1,d0
	bset	d0,byte_FFFDC1
	moveq	#0,d0
	bsr.s	sub_8A5AA4
	addq.w	#4,$2C(a6)
	rts


; =============== S U B R O U T I N E =======================================


sub_8A5AA4:
	movea.w	p1_object,a0
	move.l	d0,-(sp)
	jsr	sub_8900B8
	movea.w	p2_object,a0
	move.l	(sp)+,d0
	jmp	sub_8900B8

; -------------------------------------------------------------------------

loc_8A5ABC:
	lea	camera_x,a1
	move.w	$32(a1),d0
	sub.w	$10(a1),d0
	bge.s	loc_8A5ACC
	neg.w	d0

loc_8A5ACC:
	cmpi.w	#$C0,d0
	bcs.s	locret_8A5ADE
	bclr	#4,$3F(a1)
	jmp	sub_8B188A
; -------------------------------------------------------------------------

locret_8A5ADE:
	rts

; =============== S U B R O U T I N E =======================================


sub_8A5AE0:
	lea	word_FFC21E,a1
	moveq	#0,d0
	move.b	6(a1),d0
	movea.l	$20(a1),a0
	movea.l	a0,a3
	moveq	#0,d1
	move.b	$2F(a6),d1
	asl.w	d0,d1
	add.b	$2E(a6),d1
	adda.w	d1,a0
	moveq	#0,d1
	move.b	$2F(a6),d1
	add.b	$33(a6),d1
	ext.w	d1
	asl.w	d0,d1
	moveq	#0,d2
	move.b	$2E(a6),d2
	add.b	$32(a6),d2
	ext.w	d2
	add.b	d2,d1
	adda.w	d1,a3
	moveq	#1,d1
	asl.w	d0,d1
	moveq	#0,d6
	move.b	$30(a6),d6
	sub.w	d6,d1
	subq.w	#1,d1
	moveq	#0,d7
	move.b	$31(a6),d7

loc_8A5B30:
	move.w	d6,d5

loc_8A5B32:
	move.b	(a0),(a3)+
	clr.b	(a0)+
	dbf	d5,loc_8A5B32
	adda.w	d1,a0
	adda.w	d1,a3
	dbf	d7,loc_8A5B30
	rts


; =============== S U B R O U T I N E =======================================


sub_8A5B44:
	
	lea	camera_x,a1
	lea	word_FFC21E,a0
	tst.w	$2C(a1)
	bne.s	loc_8A5B82
	sub.w	d0,d2
	sub.w	d1,d3
	swap	d2
	swap	d3
	clr.w	d2
	clr.w	d3
	move.w	d4,d0
	moveq	#$F,d1

loc_8A5B62:
	add.w	d0,d0
	dbcs	d1,loc_8A5B62
	asr.l	d1,d2
	asr.l	d1,d3
	move.l	d2,$34(a1)
	move.l	d3,$38(a1)
	clr.l	$34(a0)
	clr.l	$38(a0)
	addq.w	#1,d4
	move.w	d4,$2C(a1)

loc_8A5B82:
	move.l	$34(a0),d0
	swap	d0
	move.l	$34(a1),d2
	add.l	d2,$34(a0)
	move.l	$34(a0),d2
	swap	d2
	sub.w	d0,d2
	move.l	$38(a0),d0
	swap	d0
	move.l	$38(a1),d3
	add.l	d3,$38(a0)
	move.l	$38(a0),d3
	swap	d3
	sub.w	d0,d3
	subq.w	#1,$2C(a1)
	bne.s	locret_8A5BB8
	clr.w	$2C(a1)

locret_8A5BB8:
	rts


; =============== S U B R O U T I N E =======================================


