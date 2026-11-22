; Read-only source excerpt for porting; NOT included in the engine build.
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