; Derived from Chaotix main.asm off_8B88F4..off_8BA896.
; Regenerate with tools/import_egg_barrier.py; adapters: Egg Barrier.asm.
EB_off_8B88F4:
	dc.w	EB_loc_8B8928-*
	dc.w	EB_sub_8B9364-*
	dc.w	EB_sub_8B9364-*
	dc.w	EB_sub_8B936C-*
	dc.w	EB_sub_8B959A-*
	dc.w	EB_sub_8B959A-*
	dc.w	EB_sub_8B96BA-*
	dc.w	EB_sub_8B97B6-*
	dc.w	EB_sub_8B97B6-*
	dc.w	EB_sub_8B9A36-*
	dc.w	EB_sub_8B9A36-*
	dc.w	EB_sub_8B9A36-*
	dc.w	EB_sub_8B9F52-*
	dc.w	EB_sub_8B9F52-*
	dc.w	EB_sub_8B9F52-*
	dc.w	EB_sub_8BA042-*
	dc.w	EB_sub_8BA042-*
	dc.w	EB_sub_8BA042-*
	dc.w	EB_sub_8BA042-*
	dc.w	EB_sub_8BA042-*
	dc.w	EB_sub_8BA042-*
	dc.w	EB_loc_8BA142-*
	dc.w	EB_sub_8BA68A-*
	dc.w	EB_sub_8B9364-*
	dc.w	EB_sub_8BA556-*
	dc.w	EB_sub_8BA800-*
EB_loc_8B8928:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	EB_off_8B8936(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
EB_off_8B8936:
	dc.w	EB_loc_8B8974-*
	dc.w	EB_loc_8B8A58-*
	dc.w	EB_loc_8B8A1E-*
	dc.w	EB_loc_8B8AA4-*
	dc.w	EB_loc_8B8B28-*
	dc.w	EB_loc_8B8B4E-*
	dc.w	EB_loc_8B8E02-*
	dc.w	EB_loc_8B8B6A-*
	dc.w	EB_loc_8B8EC8-*
	dc.w	EB_loc_8B8C0C-*
	dc.w	EB_loc_8B8C5A-*
	dc.w	EB_loc_8B8C92-*
	dc.w	EB_loc_8B8CC8-*
	dc.w	EB_loc_8B8D0A-*
	dc.w	EB_loc_8B8D48-*
	dc.w	EB_loc_8B8D8C-*
	dc.w	EB_loc_8B8DC6-*
	dc.w	EB_loc_8B8DFC-*
	dc.w	EB_loc_8B8E02-*
	dc.w	EB_loc_8B8E3C-*
	dc.w	EB_loc_8B8F0C-*
	dc.w	EB_loc_8B8EC8-*
	dc.w	EB_loc_8B8968-*
	dc.w	EB_loc_8B8F60-*
	dc.w	EB_loc_8B8F8A-*
EB_loc_8B8968:
	move.b	#$12,$25(a6)
	bra.w	EB_loc_8B8C0C
	rts
EB_loc_8B8974:
	clr.w	4(a6)
	move.w	v_screenposx,8(a6)
	move.w	v_screenposy,$C(a6)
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
	bsr.w	EB_NoOp
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	rts
EB_loc_8B8A1E:
	lea	EB_unk_8B8A54(pc),a0
	jsr	EB_NoOp
	lea	EB_word_FFFBC0,a0
	move.w	a6,(a0)+
	moveq	#4,d0
EB_loc_8B8A30:
	clr.l	(a0)+
	clr.l	(a0)+
	clr.l	(a0)+
	clr.l	(a0)+
	clr.l	(a0)+
	clr.l	(a0)+
	dbf	d0,EB_loc_8B8A30
	move.w	#8,EB_word_FFFC2E
	bsr.w	EB_sub_8B9A00
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
	rts
EB_unk_8B8A54:
	dc.b	$2C
	dc.b	$3C
	dc.b	$FF
	dc.b	0
EB_loc_8B8A58:
	moveq	#6,d0
	and.w	v_mm_time,d0
	add.w	d0,d0
	move.w	d0,-(sp)
	movea.l	EB_off_8B8A84(pc,d0.w),a0
	move.w	#$E0,d0
	moveq	#$1F,d1
	jsr	EB_NoOp
	move.w	(sp)+,d0
	movea.l	EB_off_8B8A94(pc,d0.w),a0
	jsr	EB_NoOp
	addq.b	#2,$25(a6)
	rts
EB_off_8B8A84:
	dc.l	EB_word_881BDE
	dc.l	EB_word_881C1E
	dc.l	EB_word_881C5E
	dc.l	EB_word_881C9E
EB_off_8B8A94:
	dc.l	EB_unk_9D8A6C
	dc.l	EB_unk_9D8A6C
	dc.l	EB_unk_9D8A6C
	dc.l	EB_unk_9D8ACA
EB_loc_8B8AA4:
	moveq	#6,d0
	jsr	EB_FreeCount
	cmpi.w	#$15,d0
	bge.s	EB_loc_8B8AB4
	rts
EB_loc_8B8AB4:
	moveq	#6,d0
	jsr	EB_Allocate
	move.w	6(a6),6(a0)
	move.w	#$2A00,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	move.w	a0,EB_word_FFFC2A
	move.w	#$600,d6
	moveq	#5,d7
EB_loc_8B8ADA:
	moveq	#6,d0
	jsr	EB_Allocate
	move.w	6(a6),6(a0)
	move.w	d6,$24(a0)
	move.w	a6,$2A(a0)
	clr.w	$28(a0)
	addi.w	#$200,d6
	dbf	d7,EB_loc_8B8ADA
	clr.w	EB_word_FFFBCA
	clr.w	EB_word_FFFBCC
	move.w	#0,EB_byte_FFFBCE
	move.w	#$C000,EB_byte_FFFBC2
	move.w	#$A00,EB_word_FFFBC4
	clr.b	$26(a6)
	move.b	#$81,$28(a6)
	addq.b	#2,$25(a6)
	bra.w	EB_sub_8B9026
EB_loc_8B8B28:
	subq.w	#8,$C(a6)
	move.w	v_screenposy,d0
	addi.w	#$40,d0
	cmp.w	$C(a6),d0
	blt.s	EB_loc_8B8B4A
	move.w	d0,$C(a6)
	clr.b	$26(a6)
	clr.w	$2E(a6)
	addq.b	#2,$25(a6)
EB_loc_8B8B4A:
	bra.w	EB_sub_8B9026
EB_loc_8B8B4E:
	subi.w	#$10,EB_word_FFFBC4
	cmpi.w	#$80,EB_word_FFFBC4
	bne.s	EB_loc_8B8B66
	addq.b	#2,$25(a6)
	move.w	#1,EB_byte_FFFBCE
EB_loc_8B8B66:
	bra.w	EB_sub_8B9026
EB_loc_8B8B6A:
	bclr	#0,EB_byte_FFFBCF
	beq.s	EB_loc_8B8B9A
	move.w	#$2A00,EB_byte_FFFBC2
	move.w	#$FFC0,EB_word_FFFBC4
	move.w	#8,EB_byte_FFFBCE
	move.b	#$80,$28(a6)
	move.b	#$1E,$26(a6)
	movea.w	EB_word_FFFC30,a1
	move.b	#$80,$28(a1)
EB_loc_8B8B9A:
	move.w	EB_word_FFFBC4,d2
	bne.s	EB_loc_8B8BB0
	subq.b	#1,$26(a6)
	bne.s	EB_loc_8B8BB0
	ori.w	#1,EB_byte_FFFBCE
	addq.b	#2,$25(a6)
EB_loc_8B8BB0:
	add.w	d2,EB_byte_FFFBC2
	cmpi.w	#$2400,EB_byte_FFFBC2
	bcc.s	EB_loc_8B8BC0
	clr.w	EB_word_FFFBC4
EB_loc_8B8BC0:
	moveq	#0,d2
	move.b	EB_byte_FFFBC2,d2
	neg.b	d2
	addi.b	#$40,d2
	jsr	EB_Sine
	move.w	d1,d2
	ext.l	d0
	move.l	d0,d1
	add.l	d0,d0
	add.l	d0,d0
	add.l	d1,d0
	asl.l	#5,d0
	swap	d0
	move.w	d0,EB_word_FFFC28
	move.w	d2,d0
	ext.l	d0
	move.l	d0,d1
	add.l	d0,d0
	add.l	d0,d0
	add.l	d1,d0
	asl.l	#5,d0
	swap	d0
	move.w	EB_word_FFFC22,d1
	sub.w	d0,d1
	move.w	d1,EB_word_FFFC1A
	move.w	EB_word_FFFC26,d1
	add.w	d0,d1
	move.w	d1,EB_word_FFFC1E
	rts
EB_loc_8B8C0C:
	bclr	#0,EB_byte_FFFBCF
	beq.s	EB_loc_8B8C38
	move.w	#$C000,EB_byte_FFFBC2
	move.w	#$100,EB_word_FFFBC4
	clr.w	EB_word_FFFBCA
	clr.w	EB_word_FFFBCC
	clr.b	$26(a6)
	move.b	#$81,$28(a6)
	move.w	#0,EB_byte_FFFBCE
EB_loc_8B8C38:
	addq.b	#1,$26(a6)
	cmpi.b	#$78,$26(a6)
	bne.s	EB_loc_8B8C52
	clr.b	$26(a6)
	ori.w	#1,EB_byte_FFFBCE
	addq.b	#2,$25(a6)
EB_loc_8B8C52:
	bsr.w	EB_sub_8B9026
	bra.w	EB_loc_8B8FA6
EB_loc_8B8C5A:
	bclr	#0,EB_byte_FFFBCF
	beq.s	EB_loc_8B8C7A
	move.w	#4,EB_byte_FFFBCE
	move.w	#$200,EB_word_FFFBC4
	move.w	#4,EB_word_FFFBCA
	move.w	#$80,EB_word_FFFBCC
EB_loc_8B8C7A:
	tst.w	EB_word_FFFBCC
	bne.s	EB_loc_8B8C8A
	ori.w	#1,EB_byte_FFFBCE
	addq.b	#2,$25(a6)
EB_loc_8B8C8A:
	bsr.w	EB_sub_8B9026
	bra.w	EB_loc_8B8FA6
EB_loc_8B8C92:
	bclr	#0,EB_byte_FFFBCF
	beq.s	EB_loc_8B8CB0
	move.w	#$200,EB_word_FFFBC4
	move.w	#6,EB_byte_FFFBCE
	clr.w	EB_word_FFFBCA
	move.w	#$C0,EB_word_FFFBCC
EB_loc_8B8CB0:
	tst.w	EB_word_FFFBCC
	bne.s	EB_loc_8B8CC0
	ori.w	#1,EB_byte_FFFBCE
	addq.b	#2,$25(a6)
EB_loc_8B8CC0:
	bsr.w	EB_sub_8B9026
	bra.w	EB_loc_8B8FA6
EB_loc_8B8CC8:
	bclr	#0,EB_byte_FFFBCF
	beq.s	EB_loc_8B8CEE
	clr.w	$2E(a6)
	move.l	#$FFFF4000,$18(a6)
	move.w	#$200,EB_word_FFFBC4
	move.w	#6,EB_byte_FFFBCE
	move.w	#$C0,EB_word_FFFBCC
EB_loc_8B8CEE:
	move.w	#$3C,d0
	bsr.w	EB_sub_8B8FCC
	bne.s	EB_loc_8B8D02
	ori.w	#1,EB_byte_FFFBCE
	addq.b	#2,$25(a6)
EB_loc_8B8D02:
	bsr.w	EB_sub_8B9026
	bra.w	EB_loc_8B8FA6
EB_loc_8B8D0A:
	bclr	#0,EB_byte_FFFBCF
	beq.s	EB_loc_8B8D2C
	move.l	#$C000,$18(a6)
	move.w	#$200,EB_word_FFFBC4
	move.w	#6,EB_byte_FFFBCE
	move.w	#$FF40,EB_word_FFFBCC
EB_loc_8B8D2C:
	move.w	#$104,d0
	bsr.w	EB_sub_8B8FCC
	bne.s	EB_loc_8B8D40
	ori.w	#1,EB_byte_FFFBCE
	addq.b	#2,$25(a6)
EB_loc_8B8D40:
	bsr.w	EB_sub_8B9026
	bra.w	EB_loc_8B8FA6
EB_loc_8B8D48:
	bclr	#0,EB_byte_FFFBCF
	beq.s	EB_loc_8B8D6A
	move.l	#$FFFF8000,$18(a6)
	move.w	#$200,EB_word_FFFBC4
	move.w	#6,EB_byte_FFFBCE
	move.w	#$C0,EB_word_FFFBCC
EB_loc_8B8D6A:
	move.w	#$A0,d0
	bsr.w	EB_sub_8B8FCC
	bne.s	EB_loc_8B8D84
	tst.b	$2F(a6)
	bne.s	EB_loc_8B8D84
	ori.w	#1,EB_byte_FFFBCE
	addq.b	#2,$25(a6)
EB_loc_8B8D84:
	bsr.w	EB_sub_8B9026
	bra.w	EB_loc_8B8FA6
EB_loc_8B8D8C:
	bclr	#0,EB_byte_FFFBCF
	beq.s	EB_loc_8B8DAA
	clr.l	$18(a6)
	move.w	#$200,EB_word_FFFBC4
	move.w	#2,EB_byte_FFFBCE
	move.w	#$FF40,EB_word_FFFBCC
EB_loc_8B8DAA:
	tst.w	EB_word_FFFBCC
	bne.s	EB_loc_8B8DBA
	ori.w	#1,EB_byte_FFFBCE
	addq.b	#2,$25(a6)
EB_loc_8B8DBA:
	addq.w	#2,$2E(a6)
	bsr.w	EB_sub_8B9026
	bra.w	EB_loc_8B8FA6
EB_loc_8B8DC6:
	bclr	#0,EB_byte_FFFBCF
	beq.s	EB_loc_8B8DE4
	move.w	#$200,EB_word_FFFBC4
	clr.w	EB_byte_FFFBCE
	move.w	#$4000,EB_word_FFFBCA
	move.w	#$FF80,EB_word_FFFBCC
EB_loc_8B8DE4:
	tst.w	EB_word_FFFBCC
	bne.s	EB_loc_8B8DF4
	ori.w	#1,EB_byte_FFFBCE
	addq.b	#2,$25(a6)
EB_loc_8B8DF4:
	bsr.w	EB_sub_8B9026
	bra.w	EB_loc_8B8FA6
EB_loc_8B8DFC:
	addq.b	#2,$25(a6)
	rts
EB_loc_8B8E02:
	bclr	#0,EB_byte_FFFBCF
	beq.s	EB_loc_8B8E14
	clr.b	EB_byte_FFFBC3
	move.w	#$100,EB_word_FFFBC4
EB_loc_8B8E14:
	moveq	#$7F,d0
	and.b	EB_byte_FFFBC2,d0
	cmpi.b	#$40,d0
	bne.s	EB_loc_8B8E34
	move.w	#$C000,EB_byte_FFFBC2
	clr.w	EB_word_FFFBC4
	ori.w	#1,EB_byte_FFFBCE
	addq.b	#2,$25(a6)
EB_loc_8B8E34:
	bsr.w	EB_sub_8B9026
	bra.w	EB_loc_8B8FA6
EB_loc_8B8E3C:
	bclr	#0,EB_byte_FFFBCF
	beq.s	EB_loc_8B8E5C
	move.w	#$2A00,EB_byte_FFFBC2
	move.w	#$FFC0,EB_word_FFFBC4
	move.w	#8,EB_byte_FFFBCE
	move.b	#$80,$28(a6)
EB_loc_8B8E5C:
	move.w	EB_word_FFFBC4,d2
	add.w	d2,EB_byte_FFFBC2
	bgt.s	EB_loc_8B8E7C
	clr.w	EB_byte_FFFBC2
	clr.w	EB_word_FFFBC4
	clr.w	$30(a6)
	ori.w	#1,EB_byte_FFFBCE
	addq.b	#2,$25(a6)
EB_loc_8B8E7C:
	moveq	#0,d2
	move.b	EB_byte_FFFBC2,d2
	neg.b	d2
	addi.b	#$40,d2
	jsr	EB_Sine
	move.w	d1,d2
	ext.l	d0
	move.l	d0,d1
	add.l	d0,d0
	add.l	d0,d0
	add.l	d1,d0
	asl.l	#5,d0
	swap	d0
	move.w	d0,EB_word_FFFC28
	move.w	d2,d0
	ext.l	d0
	move.l	d0,d1
	add.l	d0,d0
	add.l	d0,d0
	add.l	d1,d0
	asl.l	#5,d0
	swap	d0
	move.w	EB_word_FFFC22,d1
	sub.w	d0,d1
	move.w	d1,EB_word_FFFC1A
	move.w	EB_word_FFFC26,d1
	add.w	d0,d1
	move.w	d1,EB_word_FFFC1E
	rts
EB_loc_8B8EC8:
	bclr	#0,EB_byte_FFFBCF
	beq.s	EB_loc_8B8EE6
	move.w	#$40,EB_word_FFFBC4
	move.b	#$80,$28(a6)
	movea.w	EB_word_FFFC2A,a0
	move.b	#$80,$28(a0)
EB_loc_8B8EE6:
	move.w	EB_word_FFFBC4,d2
	add.w	d2,EB_byte_FFFBC2
	cmpi.b	#$2B,EB_byte_FFFBC2
	blt.w	EB_loc_8B8E7C
	clr.w	EB_word_FFFBC4
	clr.w	$30(a6)
	ori.w	#1,EB_byte_FFFBCE
	addq.b	#2,$25(a6)
	bra.w	EB_loc_8B8E7C
EB_loc_8B8F0C:
	bclr	#0,EB_byte_FFFBCF
	beq.s	EB_loc_8B8F34
	clr.b	$29(a6)
	move.b	#$82,$28(a6)
	movea.w	EB_word_FFFC2A,a0
	move.b	#$82,$28(a0)
	move.w	#$C,$30(a6)
	move.w	#$C,EB_byte_FFFC2C
EB_loc_8B8F34:
	tst.w	EB_word_FFFC2E
	ble.s	EB_loc_8B8F52
	bclr	#7,$29(a6)
	beq.s	EB_locret_8B8F50
	clr.w	$28(a6)
	ori.w	#1,EB_byte_FFFBCE
	addq.b	#2,$25(a6)
EB_locret_8B8F50:
	rts
EB_loc_8B8F52:
	ori.w	#1,EB_byte_FFFBCE
	move.b	#$2E,$25(a6)
	rts
EB_loc_8B8F60:
	bclr	#0,EB_byte_FFFBCF
	beq.s	EB_loc_8B8F78
	move.b	#$83,$28(a6)
	movea.w	EB_word_FFFC2A,a0
	move.b	#$83,$28(a0)
EB_loc_8B8F78:
	bclr	#7,$29(a6)
	beq.s	EB_locret_8B8F88
	clr.b	$26(a6)
	addq.b	#2,$25(a6)
EB_locret_8B8F88:
	rts
EB_loc_8B8F8A:
	addq.b	#2,$26(a6)
	bcc.s	EB_locret_8B8FA4
	move.w	#1000,d0
	jsr	AddPoints
	jsr	EB_Finish
	jsr	EB_Delete
EB_locret_8B8FA4:
	rts
EB_loc_8B8FA6:
	movea.w	EB_PlayerPointer,a0
	bsr.w	EB_OverlapBounce
	bcc.s	EB_loc_8B8FB8
	moveq	#1,d0
	jmp	EB_Hurt
EB_loc_8B8FB8:
	movea.w	EB_PartnerPointer,a0
	bsr.w	EB_OverlapBounce
	bcc.s	EB_locret_8B8FCA
	moveq	#1,d0
	jmp	EB_Hurt
EB_locret_8B8FCA:
	rts
EB_sub_8B8FCC:
	move.w	v_screenposx,d3
	add.w	d0,d3
	move.w	$2E(a6),d2
	addq.w	#2,$2E(a6)
	jsr	EB_Sine
	ext.l	d1
	add.l	d1,d1
	add.l	d1,d1
	add.l	d1,d1
	add.l	d1,$C(a6)
	move.l	8(a6),d0
	move.l	$18(a6),d1
	bmi.s	EB_loc_8B9010
	bpl.s	EB_loc_8B8FFA
	rts
EB_loc_8B8FFA:
	add.l	d0,d1
	move.l	d1,8(a6)
	swap	d1
	cmp.w	d3,d1
	blt.s	EB_locret_8B900E
	move.w	d3,8(a6)
	clr.l	$18(a6)
EB_locret_8B900E:
	rts
EB_loc_8B9010:
	add.l	d0,d1
	move.l	d1,8(a6)
	swap	d1
	cmp.w	d3,d1
	bgt.s	EB_locret_8B9024
	move.w	d3,8(a6)
	clr.l	$18(a6)
EB_locret_8B9024:
	rts
EB_sub_8B9026:
	lea	EB_word_FFFBCA,a0
	lea	EB_word_FFFBCC,a1
	moveq	#6,d0
	and.w	EB_byte_FFFBCE,d0
	lea	EB_off_8B903C(pc,d0.w),a2
	adda.w	(a2),a2
	jmp	(a2)
EB_off_8B903C:
	dc.w	EB_sub_8B9044-*
	dc.w	EB_sub_8B9048-*
	dc.w	EB_sub_8B904E-*
	dc.w	EB_sub_8B9052-*
EB_sub_8B9044:
	bsr.s	EB_sub_8B9058
	bra.s	EB_sub_8B909E
EB_sub_8B9048:
	bsr.s	EB_sub_8B9058
	bra.w	EB_sub_8B920A
EB_sub_8B904E:
	bsr.s	EB_sub_8B906C
	bra.s	EB_sub_8B909E
EB_sub_8B9052:
	bsr.s	EB_sub_8B9072
	bra.w	EB_sub_8B920A
EB_sub_8B9058:
	move.w	(a0),d0
	move.w	EB_word_FFFBCC,d1
	beq.s	EB_locret_8B906A
	add.w	d0,d1
	move.w	d1,(a0)
	tst.b	(a0)
	bne.s	EB_locret_8B906A
	clr.l	(a0)
EB_locret_8B906A:
	rts
EB_sub_8B906C:
	move.w	#64,d2
	bra.s	EB_sub_8B9076
EB_sub_8B9072:
	move.w	#$30,d2
EB_sub_8B9076:
	move.w	(a0),d0
	move.w	(a1),d1
	bmi.s	EB_loc_8B908E
	bpl.s	EB_loc_8B9080
	rts
EB_loc_8B9080:
	add.w	d0,d1
	move.w	d1,(a0)
	cmp.b	(a0),d2
	bgt.s	EB_locret_8B908C
	move.b	d2,(a0)
	clr.w	(a1)
EB_locret_8B908C:
	rts
EB_loc_8B908E:
	neg.w	d2
	add.w	d0,d1
	move.w	d1,(a0)
	cmp.b	(a0),d2
	blt.s	EB_locret_8B909C
	move.b	d2,(a0)
	clr.w	(a1)
EB_locret_8B909C:
	rts
EB_sub_8B909E:
	move.b	EB_word_FFFBCA,d2
	jsr	EB_Sine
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
	bpl.s	EB_loc_8B90CA
	neg.b	$22(a6)
EB_loc_8B90CA:
	move.w	d0,EB_word_FFFBC6
	move.w	d0,d1
	asr.w	#1,d1
	add.w	d1,d0
	move.w	d0,EB_word_FFFBC8
	moveq	#0,d2
	move.b	EB_byte_FFFBC2,d2
	jsr	EB_Sine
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
	movem.w	d0-d1,EB_word_FFFBD0
	neg.w	d0
	neg.w	d1
	movem.w	d0-d1,EB_byte_FFFBDC
	addi.w	#$55,d2
	jsr	EB_Sine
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
	movem.w	d0-d1,EB_byte_FFFBD4
	neg.w	d0
	neg.w	d1
	movem.w	d0-d1,EB_byte_FFFBE0
	addi.w	#$55,d2
	jsr	EB_Sine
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
	movem.w	d0-d1,EB_byte_FFFBD8
	neg.w	d0
	neg.w	d1
	movem.w	d0-d1,EB_word_FFFBE4
	movea.w	EB_word_FFFBC0,a2
	move.w	8(a2),d4
	move.w	$C(a2),d5
	sub.w	v_screenposx,d4
	sub.w	v_screenposy,d5
	move.w	EB_word_FFFBC8,d0
	move.w	d0,d1
	neg.w	d0
	add.w	d5,d0
	add.w	d5,d1
	lea	EB_word_FFFC18,a0
	move.w	d4,(a0)+
	move.w	d0,(a0)+
	move.w	d4,(a0)+
	move.w	d1,(a0)+
	move.w	EB_word_FFFBC6,d0
	move.w	d0,d1
	neg.w	d0
	add.w	d5,d0
	add.w	d5,d1
	move.w	d4,(a0)+
	move.w	d0,(a0)+
	move.w	d4,(a0)+
	move.w	d1,(a0)
	move.w	EB_byte_FFFBC2,d0
	move.w	EB_word_FFFBC4,d1
	add.w	d1,d0
	move.w	d0,EB_byte_FFFBC2
	move.w	EB_word_FFFBC6,d7
	lea	EB_word_FFFBD0,a0
	lea	EB_word_FFFBE8,a1
	movea.w	EB_word_FFFBC0,a2
	move.w	8(a2),d4
	move.w	$C(a2),d5
	sub.w	v_screenposx,d4
	sub.w	v_screenposy,d5
	moveq	#5,d6
EB_loc_8B91EC:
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
	dbf	d6,EB_loc_8B91EC
	rts
EB_sub_8B920A:
	move.b	EB_word_FFFBCA,d2
	jsr	EB_Sine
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
	bpl.s	EB_loc_8B9238
	neg.b	$22(a6)
EB_loc_8B9238:
	move.w	d0,EB_word_FFFBC6
	move.w	d0,d1
	asr.w	#1,d1
	add.w	d1,d0
	move.w	d0,EB_word_FFFBC8
	moveq	#0,d2
	move.b	EB_byte_FFFBC2,d2
	jsr	EB_Sine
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
	movem.w	d0-d1,EB_word_FFFBD0
	neg.w	d0
	neg.w	d1
	movem.w	d0-d1,EB_byte_FFFBDC
	addi.w	#$55,d2
	jsr	EB_Sine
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
	movem.w	d0-d1,EB_byte_FFFBD4
	neg.w	d0
	neg.w	d1
	movem.w	d0-d1,EB_byte_FFFBE0
	addi.w	#$55,d2
	jsr	EB_Sine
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
	movem.w	d0-d1,EB_byte_FFFBD8
	neg.w	d0
	neg.w	d1
	movem.w	d0-d1,EB_word_FFFBE4
	move.w	EB_word_FFFBC6,d7
	lea	EB_word_FFFBD0,a0
	lea	EB_word_FFFBE8,a1
	movea.w	EB_word_FFFBC0,a2
	move.w	8(a2),d4
	move.w	$C(a2),d5
	sub.w	v_screenposx,d4
	sub.w	v_screenposy,d5
	moveq	#5,d6
EB_loc_8B930C:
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
	dbf	d6,EB_loc_8B930C
	move.w	EB_word_FFFBC8,d0
	move.w	d0,d1
	neg.w	d0
	add.w	d4,d0
	add.w	d4,d1
	lea	EB_word_FFFC18,a0
	move.w	d0,(a0)+
	move.w	d5,(a0)+
	move.w	d1,(a0)+
	move.w	d5,(a0)+
	move.w	EB_word_FFFBC6,d0
	move.w	d0,d1
	neg.w	d0
	add.w	d4,d0
	add.w	d4,d1
	move.w	d0,(a0)+
	move.w	d5,(a0)+
	move.w	d1,(a0)+
	move.w	d5,(a0)
	move.w	EB_byte_FFFBC2,d0
	move.w	EB_word_FFFBC4,d1
	add.w	d1,d0
	move.w	d0,EB_byte_FFFBC2
	rts
EB_sub_8B9364:
	jsr	EB_Delete
	rts
EB_sub_8B936C:
	movea.w	$2A(a6),a4
	tst.b	$25(a6)
	beq.s	EB_loc_8B939C
	bclr	#7,$28(a4)
	beq.s	EB_loc_8B939C
	moveq	#0,d0
	move.b	$28(a4),d0
	move.b	d0,d1
	move.b	EB_unk_8B93AA(pc,d0.w),d0
	move.b	d0,$25(a6)
	movea.w	(a6),a0
	ori.b	#$80,d1
	move.b	d1,$28(a0)
	move.b	d1,$29(a6)
EB_loc_8B939C:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	EB_off_8B93AE(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
EB_unk_8B93AA:
	dc.b	4
	dc.b	2
	dc.b	$A
	dc.b	6
EB_off_8B93AE:
	dc.w	EB_loc_8B9422-*
	dc.w	EB_loc_8B9484-*
	dc.w	EB_loc_8B9488-*
	dc.w	EB_sub_8B94D8-*
	dc.w	EB_loc_8B9560-*
	dc.w	EB_loc_8B93BC-*
	dc.w	EB_sub_8B93E6-*
EB_loc_8B93BC:
	move.w	$32(a6),d0
	addq.w	#4,d0
	move.w	d0,$32(a6)
	move.w	d0,$36(a6)
	move.w	$3A(a6),d1
	subq.w	#4,d1
	move.w	d1,$3A(a6)
	move.w	d1,$3E(a6)
	cmp.w	d0,d1
	bgt.s	EB_locret_8B93E4
	clr.b	5(a6)
	addq.b	#2,$25(a6)
EB_locret_8B93E4:
	rts
EB_sub_8B93E6:
	movea.w	$2C(a6),a0
	cmpi.b	#$E,$25(a0)
	blt.s	EB_locret_8B9420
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
	bne.s	EB_locret_8B9420
	move.b	#4,$25(a6)
EB_locret_8B9420:
	rts
EB_loc_8B9422:
	move.w	$24(a6),d1
	move.w	6(a6),d2
	moveq	#6,d0
	jsr	EB_Allocate
	addi.w	#$C00,d1
	move.w	d2,6(a0)
	move.w	d1,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	clr.w	$26(a0)
	moveq	#6,d0
	jsr	EB_Allocate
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
EB_loc_8B9484:
	bra.w	EB_loc_8B98C2
EB_loc_8B9488:
	move.b	#$80,5(a6)
	movea.w	EB_word_FFFC2A,a0
	move.b	4(a0),4(a6)
	addi.w	#$800,4(a6)
	moveq	#0,d2
	move.b	EB_byte_FFFBC2,d2
	lsr.w	#1,d2
	move.w	d2,$1C(a6)
	jsr	EB_Sine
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
EB_sub_8B94D8:
	move.b	$13(a6),d0
	move.l	#$400,$10(a6)
	move.b	d0,$20(a6)
	move.b	#2,$21(a6)
	move.w	$30(a6),d0
	add.w	$38(a6),d0
	asr.w	#1,d0
	add.w	v_screenposx,d0
	move.w	d0,8(a6)
	move.w	$32(a6),d0
	add.w	$3A(a6),d0
	asr.w	#1,d0
	add.w	v_screenposy,d0
	move.w	d0,$C(a6)
	bsr.w	EB_sub_8BA7DE
	clr.b	$37(a6)
	clr.b	$38(a6)
	clr.b	$39(a6)
	move.w	#$100,$3E(a6)
	move.b	#1,$36(a6)
	moveq	#$FFFFFFFA,d0
	add.b	$24(a6),d0
	ext.w	d0
	asr.w	#1,d0
	move.b	EB_byte_8B955A(pc,d0.w),$26(a6)
	move.l	#$30000,d1
	cmpi.w	#3,d0
	bcs.s	EB_loc_8B954C
	neg.l	d1
EB_loc_8B954C:
	move.l	d1,$18(a6)
	clr.l	$1C(a6)
	addq.b	#2,$25(a6)
	rts
EB_byte_8B955A:
	dc.b	$28
	dc.b	$14
	dc.b	0
	dc.b	$28
	dc.b	$14
	dc.b	0
EB_loc_8B9560:
	subq.b	#1,$26(a6)
	bpl.s	EB_locret_8B9598
	move.b	#$FF,$26(a6)
	moveq	#8,d0
	tst.w	$18(a6)
	bpl.s	EB_loc_8B9576
	neg.b	d0
EB_loc_8B9576:
	add.b	d0,$38(a6)
	jsr	EB_Move
	bsr.w	EB_sub_8BA7DE
	move.w	$3A(a6),d0
	bpl.s	EB_loc_8B958C
	neg.w	d0
EB_loc_8B958C:
	cmpi.w	#$B8,d0
	bcs.s	EB_locret_8B9598
	jsr	EB_Delete
EB_locret_8B9598:
	rts
EB_sub_8B959A:
	tst.b	$25(a6)
	beq.s	EB_loc_8B95CA
	bclr	#7,$28(a6)
	beq.s	EB_loc_8B95CA
	moveq	#0,d0
	move.b	$28(a6),d0
	move.b	d0,d1
	move.b	EB_byte_8B95D8(pc,d0.w),d0
	move.b	d0,$25(a6)
	movea.w	(a6),a0
	ori.b	#$80,d1
	move.b	d1,$28(a0)
	clr.b	$28(a6)
	move.b	d1,$29(a6)
EB_loc_8B95CA:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	EB_off_8B95DC(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
EB_byte_8B95D8:
	dc.b	4 
	dc.b	2
	dc.b	4
	dc.b	6
EB_off_8B95DC:
	dc.w	EB_loc_8B95E6-*
	dc.w	EB_loc_8B9648-*
	dc.w	EB_loc_8B964C-*
	dc.w	EB_sub_8B94D8-*
	dc.w	EB_loc_8B9560-*
EB_loc_8B95E6:
	move.w	$24(a6),d1
	move.w	6(a6),d2
	moveq	#6,d0
	jsr	EB_Allocate
	addi.w	#$C00,d1
	move.w	d2,6(a0)
	move.w	d1,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	clr.w	$26(a0)
	moveq	#6,d0
	jsr	EB_Allocate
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
EB_loc_8B9648:
	bra.w	EB_loc_8B98C2
EB_loc_8B964C:
	movea.w	2(a6),a0
	move.w	4(a0),4(a6)
	moveq	#0,d2
	move.b	EB_byte_FFFBC2,d2
	add.w	$1C(a0),d2
	move.w	d2,$1C(a6)
	beq.s	EB_loc_8B966C
	subi.w	#$800,4(a6)
EB_loc_8B966C:
	jsr	EB_Sine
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
EB_sub_8B96BA:
	tst.b	$25(a6)
	beq.s	EB_loc_8B96EA
	bclr	#7,$28(a6)
	beq.s	EB_loc_8B96EA
	moveq	#0,d0
	move.b	$28(a6),d0
	move.b	d0,d1
	move.b	EB_byte_8B96F8(pc,d0.w),d0
	move.b	d0,$25(a6)
	movea.w	(a6),a0
	ori.b	#$80,d1
	move.b	d1,$28(a0)
	clr.b	$28(a6)
	move.b	d1,$29(a6)
EB_loc_8B96EA:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	EB_off_8B96FC(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
EB_byte_8B96F8:
	dc.b	4 
	dc.b	2
	dc.b	4
	dc.b	6
EB_off_8B96FC:
	dc.w	EB_loc_8B9706-*
	dc.w	EB_loc_8B9768-*
	dc.w	EB_loc_8B976C-*
	dc.w	EB_sub_8B94D8-*
	dc.w	EB_loc_8B9560-*
EB_loc_8B9706:
	move.w	$24(a6),d1
	move.w	6(a6),d2
	moveq	#6,d0
	jsr	EB_Allocate
	addi.w	#$C00,d1
	move.w	d2,6(a0)
	move.w	d1,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	clr.w	$26(a0)
	moveq	#6,d0
	jsr	EB_Allocate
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
EB_loc_8B9768:
	bra.w	EB_loc_8B98C2
EB_loc_8B976C:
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
EB_sub_8B97B6:
	tst.b	$25(a6)
	beq.s	EB_loc_8B97EE
	bclr	#7,$28(a6)
	beq.s	EB_loc_8B97EE
	moveq	#0,d0
	move.b	$28(a6),d0
	move.b	d0,d1
	move.b	EB_byte_8B97FC(pc,d0.w),d0
	move.b	d0,$25(a6)
	ori.b	#$80,d1
	clr.b	$28(a6)
	move.b	d1,$29(a6)
	cmpi.b	#$10,$24(a6)
	beq.s	EB_loc_8B97EE
	movea.w	(a6),a0
	move.b	d1,$28(a0)
EB_loc_8B97EE:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	EB_off_8B9800(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
EB_byte_8B97FC:
	dc.b	4 
	dc.b	2
	dc.b	4
	dc.b	6
EB_off_8B9800:
	dc.w	EB_loc_8B980A-*
	dc.w	EB_loc_8B986C-*
	dc.w	EB_loc_8B9870-*
	dc.w	EB_sub_8B94D8-*
	dc.w	EB_loc_8B9560-*
EB_loc_8B980A:
	move.w	$24(a6),d1
	move.w	6(a6),d2
	moveq	#6,d0
	jsr	EB_Allocate
	addi.w	#$C00,d1
	move.w	d2,6(a0)
	move.w	d1,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	clr.w	$26(a0)
	moveq	#6,d0
	jsr	EB_Allocate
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
EB_loc_8B986C:
	bra.w	EB_loc_8B98C2
EB_loc_8B9870:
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
EB_loc_8B98C2:
	moveq	#0,d0
	move.b	$24(a6),d0
	subq.w	#6,d0
	move.w	d0,d5
	move.b	#$80,$27(a6)
	ori.b	#$80,5(a6)
	add.w	d0,d0
	add.w	d0,d0
	lea	EB_unk_8B99D0(pc),a0
	movem.w	(a0,d0.w),a0-a3
	lea	$30(a6),a4
	move.l	(a0),(a4)+
	move.l	(a1),(a4)+
	move.l	(a2),(a4)+
	move.l	(a3),(a4)
	btst	#1,EB_byte_FFFBCF
	beq.w	EB_loc_8B998A
	tst.w	EB_word_FFFBCA
	bmi.s	EB_loc_8B9946
	move.b	#$78,4(a6)
	moveq	#0,d2
	moveq	#$40,d0
	add.b	EB_byte_FFFBC2,d0
	ext.w	d0
	add.w	EB_word_8B9976(pc,d5.w),d0
	ext.w	d0
	bpl.s	EB_loc_8B9930
	move.b	#$80,4(a6)
	andi.b	#$7F,5(a6)
	clr.b	$27(a6)
	moveq	#7,d2
	andi.w	#$7F,d0
EB_loc_8B9930:
	lsr.w	#4,d0
	eor.w	d2,d0
	cmpi.w	#7,d0
	bne.s	EB_loc_8B993C
	moveq	#6,d0
EB_loc_8B993C:
	addi.w	#$70,d0
	move.b	d0,$13(a6)
	rts
EB_loc_8B9946:
	move.b	#$78,4(a6)
	moveq	#7,d2
	moveq	#$FFFFFFC0,d0
	add.b	EB_byte_FFFBC2,d0
	ext.w	d0
	add.w	EB_word_8B9976(pc,d5.w),d0
	ext.w	d0
	bpl.s	EB_loc_8B9930
	move.b	#$80,4(a6)
	andi.b	#$7F,5(a6)
	clr.b	$27(a6)
	moveq	#0,d2
	andi.w	#$7F,d0
	bra.s	EB_loc_8B9930
EB_word_8B9976:
	dc.w	$16
	dc.w	$40
	dc.w	$6B
	dc.w	-$14
	dc.w	-$3F
	dc.w	-$6A
EB_byte_8B9982:
	dc.b	$7C
	dc.b	$78
	dc.b	$78
	dc.b	$7C
	dc.b	$84
	dc.b	$88
	dc.b	$88
	dc.b	$80
EB_loc_8B998A:
	moveq	#0,d2
	move.b	EB_byte_FFFBC2,d0
	ext.w	d0
	add.w	EB_word_8B9976(pc,d5.w),d0
	moveq	#0,d1
	move.b	d0,d1
	lsr.w	#5,d1
	move.b	EB_byte_8B9982(pc,d1.w),4(a6)
	ext.w	d0
	bpl.s	EB_loc_8B99B6
	andi.b	#$7F,5(a6)
	clr.b	$27(a6)
	moveq	#3,d2
	andi.w	#$7F,d0
EB_loc_8B99B6:
	lsr.w	#5,d0
	eor.w	d2,d0
	addi.w	#$70,d0
	move.b	d0,$13(a6)
	move.w	$32(a6),8(a6)
	move.w	$3A(a6),$A(a6)
	rts
EB_unk_8B99D0:
 dc.w EB_Work+$28,EB_Work+$50,EB_Work+$54,EB_Work+$2C
 dc.w EB_Work+$50,EB_Work+$30,EB_Work+$34,EB_Work+$54
 dc.w EB_Work+$30,EB_Work+$40,EB_Work+$44,EB_Work+$34
 dc.w EB_Work+$28,EB_Work+$48,EB_Work+$4C,EB_Work+$2C
 dc.w EB_Work+$48,EB_Work+$38,EB_Work+$3C,EB_Work+$4C
 dc.w EB_Work+$38,EB_Work+$40,EB_Work+$44,EB_Work+$3C
EB_sub_8B9A00:
	lea	EB_unk_892F92,a0
	moveq	#$3C,d0
	moveq	#$32,d1
	jsr	EB_NoOp
EB_loc_8B9A10:
	move.w	EB_word_FFFC2E,d1
	subq.w	#1,d1
	bpl.s	EB_loc_8B9A1A
	rts
EB_loc_8B9A1A:
	lea	EB_off_9D38EA,a0
	moveq	#6,d0
	and.w	v_mm_time,d0
	adda.w	d0,a0
	adda.w	(a0),a0
	lsl.w	#4,d1
	adda.w	d1,a0
	moveq	#$6F,d0
	moveq	#8,d1
	bra.w	EB_NoOp
EB_sub_8B9A36:
	moveq	#0,d1
	movea.w	$2A(a6),a4
	tst.b	$25(a6)
	beq.s	EB_loc_8B9A6E
	cmpi.w	#$110,6(a4)
	bne.s	EB_loc_8B9A6E
	bclr	#7,$29(a4)
	beq.s	EB_loc_8B9A6E
	moveq	#0,d0
	move.b	$29(a4),d0
	move.b	EB_byte_8B9A7C(pc,d0.w),$25(a6)
	ori.b	#$80,d0
	movea.w	(a6),a0
	move.b	d0,$28(a0)
	moveq	#$FFFFFFFF,d1
	clr.w	$28(a6)
EB_loc_8B9A6E:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	EB_off_8B9A80(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
EB_byte_8B9A7C:
	dc.b	4 
	dc.b	2
	dc.b	6
	dc.b	$14
EB_off_8B9A80:
	dc.w	EB_loc_8B9A98-*
	dc.w	EB_loc_8B9A9E-*
	dc.w	EB_loc_8B9ACA-*
	dc.w	EB_sub_8B9B26-*
	dc.w	EB_loc_8B9BDE-*
	dc.w	EB_sub_8B9BF0-*
	dc.w	EB_loc_8B9CAE-*
	dc.w	EB_loc_8B9DF2-*
	dc.w	EB_sub_8B9E4E-*
	dc.w	EB_sub_8B9EE0-*
	dc.w	EB_sub_8B9EEA-*
	dc.w	EB_sub_8B9F34-*
EB_loc_8B9A98:
	moveq	#$FFFFFFFF,d1
	addq.b	#2,$25(a6)
EB_loc_8B9A9E:
	tst.w	d1
	beq.s	EB_loc_8B9AB6
	move.l	#$305,$10(a6)
	move.w	#$202,$20(a6)
	move.b	#$80,5(a6)
EB_loc_8B9AB6:
	move.b	4(a4),4(a6)
	subi.w	#$800,4(a6)
	lea	EB_word_FFFC18,a2
	bra.w	EB_sub_8BA10A
EB_loc_8B9ACA:
	tst.w	d1
	beq.s	EB_loc_8B9AE2
	move.l	#$305,$10(a6)
	move.w	#$202,$20(a6)
	move.b	#$80,5(a6)
EB_loc_8B9AE2:
	move.b	4(a4),4(a6)
	subi.w	#$800,4(a6)
	move.w	$1C(a4),d2
	jsr	EB_Sine
	move.w	EB_word_FFFC28,d0
	muls.w	d0,d1
	add.l	d1,d1
	add.l	d1,d1
	swap	d1
	move.w	d1,$2E(a6)
	lea	EB_word_FFFC18,a2
	bsr.w	EB_sub_8BA10A
	move.w	$2E(a6),d1
	move.w	$38(a6),d0
	add.w	$3C(a6),d0
	asr.w	#1,d0
	sub.w	d1,d0
	move.w	d0,$34(a6)
	rts
EB_sub_8B9B26:
	movea.w	EB_word_FFFC2A,a0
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
	ble.s	EB_loc_8B9B7A
	moveq	#$14,d1
	move.b	#$80,$39(a6)
EB_loc_8B9B7A:
	add.w	$3A(a6),d1
	add.w	v_screenposx,d0
	add.w	v_screenposy,d1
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
	move.b	EB_byte_8B9BD2(pc,d0.w),$31(a6)
	addq.b	#2,$25(a6)
	bra.s	EB_loc_8B9BDE
EB_byte_8B9BD2:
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
EB_loc_8B9BDE:
	tst.b	$31(a6)
	bne.s	EB_loc_8B9BE8
	addq.b	#2,$25(a6)
EB_loc_8B9BE8:
	subq.b	#1,$31(a6)
	bra.w	EB_sub_8BA7DE
EB_sub_8B9BF0:
	movea.w	EB_word_FFFC2A,a0
	move.b	4(a0),4(a6)
	subi.w	#$800,4(a6)
	move.l	8(a6),d0
	sub.l	$18(a6),d0
	move.l	d0,8(a6)
	swap	d0
	cmp.w	8(a0),d0
	bne.s	EB_loc_8B9C18
	clr.l	$18(a6)
EB_loc_8B9C18:
	move.l	$C(a6),d0
	sub.l	$1C(a6),d0
	move.l	d0,$C(a6)
	swap	d0
	cmp.w	$C(a0),d0
	bne.s	EB_loc_8B9C30
	clr.l	$1C(a6)
EB_loc_8B9C30:
	moveq	#2,d0
	cmpi.b	#$40,$39(a6)
	bne.s	EB_loc_8B9CA2
	move.l	$18(a6),d0
	or.l	$18(a6),d0
	bne.s	EB_loc_8B9C9E
	btst	#2,v_mm_time+1
	beq.s	EB_loc_8B9C68
	move.b	EB_byte_FFFC2D,$22(a6)
	subq.w	#1,EB_byte_FFFC2C
	move.b	#2,$21(a6)
	addq.b	#2,$25(a6)
	clr.w	$32(a6)
	bra.w	EB_sub_8BA7DE
EB_loc_8B9C68:
	subq.w	#1,EB_byte_FFFC2C
	moveq	#2,d0
	cmpi.b	#$12,$24(a6)
	beq.s	EB_loc_8B9C88
	cmpi.b	#$14,$24(a6)
	beq.s	EB_loc_8B9C8C
	moveq	#0,d0
	andi.b	#$7F,5(a6)
	bra.s	EB_loc_8B9C8C
EB_loc_8B9C88:
	move.w	a6,EB_word_FFFC32
EB_loc_8B9C8C:
	move.b	d0,$21(a6)
	move.b	EB_byte_FFFC2D,$22(a6)
	addq.b	#2,$25(a6)
	clr.w	$32(a6)
EB_loc_8B9C9E:
	bra.w	EB_sub_8BA7DE
EB_loc_8B9CA2:
	bcs.s	EB_loc_8B9CA6
	neg.b	d0
EB_loc_8B9CA6:
	add.b	d0,$39(a6)
	bra.w	EB_sub_8BA7DE
EB_loc_8B9CAE:
	btst	#2,v_mm_time+1
	beq.s	EB_loc_8B9CCA
	bsr.w	EB_loc_8B9D2C
	cmpi.b	#$C,$22(a6)
	bne.s	EB_loc_8B9CC6
	bsr.w	EB_sub_8B9DC8
EB_loc_8B9CC6:
	bra.w	EB_loc_8B9DA4
EB_loc_8B9CCA:
	tst.w	EB_byte_FFFC2C
	beq.s	EB_loc_8B9CD2
	rts
EB_loc_8B9CD2:
	tst.b	$21(a6)
	bne.s	EB_loc_8B9D04
	movea.w	EB_word_FFFC32,a0
	move.w	8(a0),8(a6)
	move.w	$C(a0),$C(a6)
	move.b	4(a0),4(a6)
	move.b	$37(a0),$37(a6)
	move.b	$38(a0),$38(a6)
	move.b	$39(a0),$39(a6)
	bra.w	EB_loc_8B9DA4
EB_loc_8B9D04:
	bsr.w	EB_sub_8B9D10
	bsr.w	EB_sub_8B9DC8
	bra.w	EB_loc_8B9DA4
EB_sub_8B9D10:
	cmpa.w	EB_word_FFFC32,a6
	beq.s	EB_loc_8B9D2C
	move.b	$32(a6),d2
	move.b	d2,$37(a6)
	jsr	EB_Sine
	asr.w	#2,d1
	moveq	#0,d0
	exg.l	d0,d1
	bra.s	EB_loc_8B9D56
EB_loc_8B9D2C:
	move.b	$32(a6),d2
	move.b	d2,$37(a6)
	jsr	EB_Sine
	move.w	d1,d3
	move.b	$33(a6),d2
	jsr	EB_Sine
	addi.b	#$40,d2
	move.b	d2,$39(a6)
	muls.w	d3,d0
	muls.w	d3,d1
	swap	d0
	swap	d1
EB_loc_8B9D56:
	asr.w	#6,d0
	asr.w	#6,d1
	movea.w	EB_word_FFFC2A,a0
	add.w	8(a0),d0
	add.w	$C(a0),d1
	move.w	d0,8(a6)
	move.w	d1,$C(a6)
	movea.w	EB_word_FFFC2A,a0
	move.b	4(a0),4(a6)
	moveq	#$40,d2
	add.b	$32(a6),d2
	bmi.s	EB_loc_8B9D88
	subi.w	#$800,4(a6)
	bra.s	EB_loc_8B9D8E
EB_loc_8B9D88:
	addi.w	#$800,4(a6)
EB_loc_8B9D8E:
	moveq	#$70,d0
	and.b	$38(a6),d0
	asr.b	#4,d0
	addi.b	#$6F,d0
	move.b	d0,$20(a6)
	addq.b	#8,$38(a6)
	rts
EB_loc_8B9DA4:
	movea.w	EB_word_FFFC2A,a0
	cmpi.b	#$10,$25(a0)
	bne.s	EB_loc_8B9DBA
	tst.w	$32(a6)
	bne.s	EB_loc_8B9DBA
	addq.b	#2,$25(a6)
EB_loc_8B9DBA:
	bsr.w	EB_sub_8BA7DE
	addq.b	#4,$32(a6)
	addq.b	#1,$33(a6)
	rts
EB_sub_8B9DC8:
	movea.w	EB_PlayerPointer,a0
	jsr	EB_PointOverlap
	bcc.s	EB_loc_8B9DDC
	moveq	#1,d0
	jmp	EB_Hurt
EB_loc_8B9DDC:
	movea.w	EB_PartnerPointer,a0
	jsr	EB_PointOverlap
	bcc.s	EB_locret_8B9DF0
	moveq	#1,d0
	jmp	EB_Hurt
EB_locret_8B9DF0:
	rts
EB_loc_8B9DF2:
	ori.b	#$80,5(a6)
	move.b	#2,$21(a6)
	moveq	#0,d1
	moveq	#$14,d2
	move.w	$26(a6),d0
	bne.s	EB_loc_8B9E0A
	neg.w	d2
EB_loc_8B9E0A:
	asr.w	#2,d0
	add.w	8(a4,d0.w),d2
	add.w	$30(a4),d1
	add.w	$34(a4),d1
	asr.w	#1,d1
	add.w	v_screenposx,d1
	add.w	v_screenposy,d2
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
EB_sub_8B9E4E:
	movea.w	EB_word_FFFC2A,a0
	move.b	4(a0),4(a6)
	subi.w	#$800,4(a6)
	ori.b	#$80,5(a6)
	moveq	#0,d1
	moveq	#$FFFFFFEC,d2
	move.w	$26(a6),d0
	beq.s	EB_loc_8B9E70
	neg.w	d2
EB_loc_8B9E70:
	lea	$30(a4,d0.w),a0
	move.w	(a0)+,d1
	add.w	(a0)+,d2
	add.w	(a0),d1
	asr.w	#1,d1
	add.w	v_screenposx,d1
	add.w	v_screenposy,d2
	move.l	8(a6),d0
	add.l	$18(a6),d0
	move.l	d0,8(a6)
	swap	d0
	cmp.w	d1,d0
	bne.s	EB_loc_8B9E9A
	clr.l	$18(a6)
EB_loc_8B9E9A:
	move.l	$C(a6),d0
	add.l	$1C(a6),d0
	move.l	d0,$C(a6)
	swap	d0
	cmp.w	d2,d0
	bne.s	EB_loc_8B9EB0
	clr.l	$1C(a6)
EB_loc_8B9EB0:
	moveq	#$7F,d1
	and.b	$39(a6),d1
	bne.s	EB_loc_8B9ECE
	move.l	$18(a6),d0
	or.l	$1C(a6),d0
	bne.s	EB_loc_8B9ECA
	addq.w	#1,EB_byte_FFFC2C
	addq.b	#2,$25(a6)
EB_loc_8B9ECA:
	bra.w	EB_sub_8BA7DE
EB_loc_8B9ECE:
	tst.w	$26(a6)
	seq	d0
	add.b	d0,d0
	addq.b	#1,d0
	add.b	d0,$39(a6)
	bra.w	EB_sub_8BA7DE
EB_sub_8B9EE0:
	move.b	4(a4),4(a6)
	bra.w	EB_sub_8BA7DE
EB_sub_8B9EEA:
	move.b	#$80,5(a6)
	move.b	#2,$21(a6)
	move.b	$30(a6),$20(a6)
	moveq	#$FFFFFFEE,d2
	add.b	$24(a6),d2
	ext.w	d2
	asr.w	#1,d2
	move.b	EB_byte_8B9F28(pc,d2.w),d2
	jsr	EB_Sine
	ext.l	d0
	ext.l	d1
	asl.l	#3,d0
	asl.l	#3,d1
	move.l	d1,$18(a6)
	move.l	d0,$1C(a6)
	addq.b	#2,$25(a6)
	bra.w	EB_sub_8BA7DE
EB_byte_8B9F28:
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
EB_sub_8B9F34:
	jsr	EB_Move
	bsr.w	EB_sub_8BA7DE
	addq.b	#4,$38(a6)
	btst	#6,5(a6)
	beq.s	EB_locret_8B9F50
	jsr	EB_Delete
EB_locret_8B9F50:
	rts
EB_sub_8B9F52:
	moveq	#0,d1
	movea.w	$2A(a6),a4
	tst.b	$25(a6)
	beq.s	EB_loc_8B9F8A
	cmpi.w	#$110,6(a4)
	bne.s	EB_loc_8B9F8A
	bclr	#7,$29(a4)
	beq.s	EB_loc_8B9F8A
	moveq	#0,d0
	move.b	$29(a4),d0
	move.b	EB_byte_8B9F98(pc,d0.w),$25(a6)
	ori.b	#$80,d0
	movea.w	(a6),a0
	move.b	d0,$28(a0)
	moveq	#$FFFFFFFF,d1
	clr.w	$28(a6)
EB_loc_8B9F8A:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	EB_off_8B9F9C(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
EB_byte_8B9F98:
	dc.b	4 
	dc.b	2
	dc.b	6
	dc.b	$14
EB_off_8B9F9C:
	dc.w	EB_loc_8B9FB4-*
	dc.w	EB_loc_8B9FBA-*
	dc.w	EB_loc_8B9FE6-*
	dc.w	EB_sub_8B9B26-*
	dc.w	EB_loc_8B9BDE-*
	dc.w	EB_sub_8B9BF0-*
	dc.w	EB_loc_8B9CAE-*
	dc.w	EB_loc_8B9DF2-*
	dc.w	EB_sub_8B9E4E-*
	dc.w	EB_sub_8B9EE0-*
	dc.w	EB_sub_8B9EEA-*
	dc.w	EB_sub_8B9F34-*
EB_loc_8B9FB4:
	moveq	#$FFFFFFFF,d1
	addq.b	#2,$25(a6)
EB_loc_8B9FBA:
	tst.w	d1
	beq.s	EB_loc_8B9FD2
	move.l	#$305,$10(a6)
	move.w	#$202,$20(a6)
	move.b	#$80,5(a6)
EB_loc_8B9FD2:
	move.b	4(a4),4(a6)
	subi.w	#$800,4(a6)
	lea	EB_word_FFFC18,a2
	bra.w	EB_sub_8BA10A
EB_loc_8B9FE6:
	tst.w	d1
	beq.s	EB_loc_8B9FFE
	move.l	#$305,$10(a6)
	move.w	#$202,$20(a6)
	move.b	#$80,5(a6)
EB_loc_8B9FFE:
	move.b	4(a4),4(a6)
	subi.w	#$800,4(a6)
	lea	EB_word_FFFC18,a2
	bsr.w	EB_sub_8BA10A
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
EB_sub_8BA042:
	moveq	#0,d1
	tst.b	$25(a6)
	beq.s	EB_loc_8BA064
	bclr	#7,$28(a6)
	beq.s	EB_loc_8BA064
	moveq	#0,d0
	move.b	$28(a6),d0
	move.b	EB_byte_8BA072(pc,d0.w),$25(a6)
	moveq	#$FFFFFFFF,d1
	clr.w	$28(a6)
EB_loc_8BA064:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	EB_off_8BA076(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)
EB_byte_8BA072:
	dc.b	4 
	dc.b	2
	dc.b	6
	dc.b	$14
EB_off_8BA076:
	dc.w	EB_loc_8BA08E-*
	dc.w	EB_loc_8BA098-*
	dc.w	EB_loc_8BA0C4-*
	dc.w	EB_sub_8B9B26-*
	dc.w	EB_loc_8B9BDE-*
	dc.w	EB_sub_8B9BF0-*
	dc.w	EB_loc_8B9CAE-*
	dc.w	EB_loc_8B9DF2-*
	dc.w	EB_sub_8B9E4E-*
	dc.w	EB_sub_8B9EE0-*
	dc.w	EB_sub_8B9EEA-*
	dc.w	EB_sub_8B9F34-*
EB_loc_8BA08E:
	clr.w	$28(a6)
	moveq	#$FFFFFFFF,d1
	addq.b	#2,$25(a6)
EB_loc_8BA098:
	tst.w	d1
	beq.s	EB_loc_8BA0B0
	move.l	#$305,$10(a6)
	move.w	#$202,$20(a6)
	move.b	#$80,5(a6)
EB_loc_8BA0B0:
	move.b	4(a4),4(a6)
	addi.w	#$800,4(a6)
	lea	EB_byte_FFFC1C,a2
	bra.w	EB_sub_8BA10A
EB_loc_8BA0C4:
	tst.w	d1
	beq.s	EB_loc_8BA0DC
	move.l	#$305,$10(a6)
	move.w	#$202,$20(a6)
	move.b	#$80,5(a6)
EB_loc_8BA0DC:
	move.b	4(a4),4(a6)
	addi.w	#$800,4(a6)
	lea	EB_byte_FFFC1C,a2
	bsr.w	EB_sub_8BA10A
	move.w	$38(a6),d0
	add.w	$3C(a6),d0
	asr.w	#1,d0
	movea.w	2(a6),a0
	move.w	$2E(a0),d1
	sub.w	d1,d0
	move.w	d0,$34(a6)
	rts
EB_sub_8BA10A:
	move.w	$26(a6),d0
	lea	$30(a4,d0.w),a0
	lea	$34(a6),a3
	move.l	(a2),(a3)+
	move.l	(a0)+,(a3)+
	move.l	(a0),(a3)
	move.b	$13(a4),d0
	moveq	#$FFFFFFFF,d1
	cmpi.b	#$1E,$24(a6)
	blt.s	EB_loc_8BA12C
	moveq	#1,d1
EB_loc_8BA12C:
	add.b	d1,d0
	move.b	d0,$13(a6)
	btst	#7,$27(a4)
	bne.s	EB_locret_8BA140
	addi.w	#$400,4(a6)
EB_locret_8BA140:
	rts
EB_loc_8BA142:
	movea.w	$2A(a6),a4
	bclr	#7,$28(a6)
	beq.s	EB_loc_8BA162
	moveq	#0,d0
	move.b	$28(a6),d0
	move.b	EB_byte_8BA19A(pc,d0.w),$25(a6)
	clr.b	$28(a6)
	clr.w	$2E(a6)
EB_loc_8BA162:
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	EB_off_8BA19E(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	tst.b	$25(a6)
	bmi.s	EB_loc_8BA17E
	bsr.w	EB_sub_8BA4E6
	bra.w	EB_loc_8BA1C0
EB_loc_8BA17E:
	clr.w	EB_word_FFFC2A
	movea.w	$2A(a6),a4
	move.b	#$80,$29(a4)
	movea.w	EB_word_FFFC30,a0
	move.b	#8,$25(a0)
	bra.w	EB_sub_8B9364
EB_byte_8BA19A:
	dc.b	2 
	dc.b	2
	dc.b	4
	dc.b	$14
EB_off_8BA19E:
	dc.w	EB_loc_8BA28A-*
	dc.w	EB_loc_8BA304-*
	dc.w	EB_sub_8BA33E-*
	dc.w	EB_sub_8BA350-*
	dc.w	EB_sub_8BA368-*
	dc.w	EB_sub_8BA350-*
	dc.w	EB_sub_8BA368-*
	dc.w	EB_sub_8BA380-*
	dc.w	EB_sub_8BA3B2-*
	dc.w	EB_loc_8BA1B6-*
	dc.w	EB_sub_8BA3C6-*
	dc.w	EB_sub_8BA454-*
EB_loc_8BA1B6:
	move.b	#2,$25(a6)
	bra.w	EB_loc_8BA304
EB_loc_8BA1C0:
	cmpi.b	#6,$25(a6)
	blt.s	EB_locret_8BA1E8
	cmpi.b	#$14,$25(a6)
	bcc.s	EB_locret_8BA1E8
	moveq	#0,d0
	move.b	$27(a6),d0
	move.w	EB_word_8BA1EA(pc,d0.w),$22(a6)
	movea.w	EB_PlayerPointer,a0
	bsr.s	EB_sub_8BA1F4
	movea.w	EB_PartnerPointer,a0
	bsr.s	EB_sub_8BA1F4
EB_locret_8BA1E8:
	rts
EB_word_8BA1EA:
	dc.w	$1C1C
	dc.w	$181C
	dc.w	$121C
	dc.w	$181C
	dc.w	$1C1C
EB_sub_8BA1F4:
	bsr.w	EB_OverlapBounce
	scs	d1
	moveq	#0,d0
	bsr.w	EB_IsAttacking
	beq.s	EB_loc_8BA206
	addq.w	#2,d0
EB_loc_8BA206:
	tst.b	$34(a6)
	bmi.s	EB_loc_8BA20E
	addq.w	#4,d0
EB_loc_8BA20E:
	lea	EB_off_8BA216(pc,d0.w),a1
	adda.w	(a1),a1
	jmp	(a1)
EB_off_8BA216:
	dc.w	EB_loc_8BA21E-*
	dc.w	EB_sub_8BA236-*
	dc.w	EB_sub_8BA25C-*
	dc.w	EB_sub_8BA25C-*
EB_loc_8BA21E:
	tst.b	d1
	beq.s	EB_locret_8BA234
	moveq	#1,d0
	jsr	EB_Hurt
	movea.w	EB_word_FFFC30,a1
	move.b	#$80,$28(a1)
EB_locret_8BA234:
	rts
EB_sub_8BA236:
	tst.b	d1
	beq.s	EB_locret_8BA25A
	movea.w	EB_word_FFFC30,a1
	move.b	#$81,$28(a1)
	move.b	#$59,$34(a6)
	moveq	#-84,d0
	jsr	EB_Sound
	subq.w	#1,EB_word_FFFC2E
	bsr.w	EB_loc_8B9A10
EB_locret_8BA25A:
	rts
EB_sub_8BA25C:
	cmpa.w	EB_PlayerPointer,a0
	bne.s	EB_locret_8BA280
	subq.b	#1,$34(a6)
	moveq	#3,d0
	and.b	$34(a6),d0
	bclr	#0,d0
	bne.s	EB_locret_8BA280
	add.w	d0,d0
	movea.l	EB_off_8BA282(pc,d0.w),a0
	moveq	#$32,d1
	moveq	#$3C,d0
	bra.w	EB_NoOp
EB_locret_8BA280:
	rts
EB_off_8BA282:
	dc.l	EB_unk_892F92
	dc.l	EB_unk_9D3AF2
EB_loc_8BA28A:
	moveq	#6,d0
	jsr	EB_FreeCount
	cmpi.w	#2,d0
	bge.s	EB_loc_8BA29A
	rts
EB_loc_8BA29A:
	moveq	#6,d0
	jsr	EB_Allocate
	move.w	6(a6),6(a0)
	move.w	#$2C00,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,$2C(a6)
	moveq	#6,d0
	jsr	EB_Allocate
	move.w	6(a6),6(a0)
	move.w	#$3000,$24(a0)
	move.w	a6,$2A(a0)
	move.w	a0,EB_word_FFFC30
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
EB_loc_8BA304:
	move.b	#128,4(a6)
	cmpi.b	#$FF,$34(a6)
	beq.s	EB_loc_8BA318
	subq.b	#1,$34(a6)
	bra.s	EB_loc_8BA32C
EB_loc_8BA318:
	ori.b	#$80,5(a6)
	btst	#3,EB_byte_FFFBCF
	bne.s	EB_loc_8BA32C
	andi.b	#$7F,5(a6)
EB_loc_8BA32C:
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	clr.w	$30(a6)
	rts
EB_sub_8BA33E:
	tst.w	EB_byte_FFFC2C
	bne.s	EB_locret_8BA34E
	subi.w	#$1000,4(a6)
	addq.b	#2,$25(a6)
EB_locret_8BA34E:
	rts
EB_sub_8BA350:
	move.l	#$FFFF8000,$18(a6)
	move.w	#$28,d0
	bsr.w	EB_sub_8BA484
	bne.s	EB_locret_8BA366
	addq.b	#2,$25(a6)
EB_locret_8BA366:
	rts
EB_sub_8BA368:
	move.l	#$8000,$18(a6)
	move.w	#$118,d0
	bsr.w	EB_sub_8BA484
	bne.s	EB_locret_8BA37E
	addq.b	#2,$25(a6)
EB_locret_8BA37E:
	rts
EB_sub_8BA380:
	move.w	#$A0,d0
	move.w	d0,d1
	move.l	#$8000,d2
	add.w	v_screenposx,d1
	cmp.w	8(a6),d1
	bcc.s	EB_loc_8BA398
	neg.l	d2
EB_loc_8BA398:
	move.l	d2,$18(a6)
	bsr.w	EB_sub_8BA484
	bne.s	EB_locret_8BA3B0
	tst.b	$31(a6)
	bne.s	EB_locret_8BA3B0
	clr.w	$28(a6)
	addq.b	#2,$25(a6)
EB_locret_8BA3B0:
	rts
EB_sub_8BA3B2:
	cmpi.w	#$C,EB_byte_FFFC2C
	bne.s	EB_locret_8BA3C4
	move.b	#$80,$29(a4)
	addq.b	#2,$25(a6)
EB_locret_8BA3C4:
	rts
EB_sub_8BA3C6:
	move.b	#$80,5(a6)
	cmpi.w	#$168,$2E(a6)
	bne.s	EB_loc_8BA3E8
	move.l	#$40000,$18(a6)
	move.l	#$FFFF0000,$1C(a6)
	addq.b	#2,$25(a6)
EB_loc_8BA3E8:
	moveq	#$F,d0
	and.w	v_framecount,d0
	bne.s	EB_loc_8BA446
	moveq	#8,d0
	jsr	EB_Allocate
	bmi.s	EB_loc_8BA446
	move.w	#$3800,6(a0)
	move.w	#$8102,$24(a0)
	moveq	#$FFFFFFF0,d0
	add.b	4(a6),d0
	move.b	d0,4(a0)
	clr.l	$18(a0)
	move.l	#$FFFF8000,$1C(a0)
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
	clr.l	$28(a0)
EB_loc_8BA446:
	addq.w	#1,$2E(a6)
	addi.l	#$1000,$C(a6)
	rts
EB_sub_8BA454:
	jsr	EB_Move
	move.b	#2,$10(a6)
	cmpi.w	#$20,$3C(a6)
	ble.s	EB_loc_8BA470
	subq.w	#3,$3C(a6)
	subq.w	#3,$3E(a6)
EB_loc_8BA470:
	move.w	$14(a6),d0
	bpl.s	EB_loc_8BA478
	neg.w	d0
EB_loc_8BA478:
	cmpi.w	#$150,d0
	bcs.s	EB_locret_8BA482
	st	$25(a6)
EB_locret_8BA482:
	rts
EB_sub_8BA484:
	move.w	v_screenposx,d3
	add.w	d0,d3
	move.w	$30(a6),d2
	addq.w	#2,$30(a6)
	jsr	EB_Sine
	ext.l	d1
	lsl.l	#3,d1
	add.l	d1,$C(a6)
	move.l	8(a6),d0
	move.l	$18(a6),d1
	bmi.s	EB_loc_8BA4BC
	bpl.s	EB_loc_8BA4AE
	rts
EB_loc_8BA4AE:
	add.l	d0,d1
	move.l	d1,8(a6)
	swap	d1
	cmp.w	d3,d1
	bge.s	EB_loc_8BA4C8
	rts
EB_loc_8BA4BC:
	add.l	d0,d1
	move.l	d1,8(a6)
	swap	d1
	cmp.w	d3,d1
	bgt.s	EB_locret_8BA4D0
EB_loc_8BA4C8:
	move.w	d3,8(a6)
	clr.l	$18(a6)
EB_locret_8BA4D0:
	rts
EB_unk_8BA4D2:
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$80
EB_unk_8BA4D6:
	dc.b	0
	dc.b	0
	dc.b	1
	dc.b	$80
EB_unk_8BA4DA:
	dc.b	0
	dc.b	0
	dc.b	2
	dc.b	$80
EB_unk_8BA4DE:
	dc.b	0
	dc.b	0
	dc.b	1
	dc.b	$81
EB_unk_8BA4E2:
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	$81
EB_sub_8BA4E6:
	tst.l	$18(a6)
	bmi.s	EB_loc_8BA50C
	bgt.s	EB_loc_8BA520
	cmpi.b	#4,$27(a6)
	beq.s	EB_loc_8BA534
	sgt	d0
	subi.b	#$34,$26(a6)
	bcc.s	EB_loc_8BA534
	add.b	d0,d0
	add.b	d0,d0
	addq.b	#2,d0
	add.b	d0,$27(a6)
	bra.s	EB_loc_8BA534
EB_loc_8BA50C:
	tst.b	$27(a6)
	beq.s	EB_loc_8BA534
	subi.b	#$34,$26(a6)
	bcc.s	EB_loc_8BA534
	subq.b	#2,$27(a6)
	bra.s	EB_loc_8BA534
EB_loc_8BA520:
	cmpi.b	#8,$27(a6)
	beq.s	EB_loc_8BA534
	subi.b	#$34,$26(a6)
	bcc.s	EB_loc_8BA534
	addq.b	#2,$27(a6)
EB_loc_8BA534:
	moveq	#0,d0
	move.b	$27(a6),d0
	lea	EB_off_8BA54C(pc,d0.w),a0
	adda.w	(a0),a0
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	rts
EB_off_8BA54C:
	dc.w	EB_unk_8BA4D2-*
	dc.w	EB_unk_8BA4D6-*
	dc.w	EB_unk_8BA4DA-*
	dc.w	EB_unk_8BA4DE-*
	dc.w	EB_unk_8BA4E2-*
EB_sub_8BA556:
	bclr	#7,$28(a6)
	beq.s	EB_loc_8BA56C
	moveq	#0,d0
	move.b	$28(a6),d0
	move.b	EB_byte_8BA5C0(pc,d0.w),d0
	move.b	d0,$25(a6)
EB_loc_8BA56C:
	movea.w	$2A(a6),a4
	move.w	$3C(a4),$3C(a6)
	move.w	$3E(a4),$3E(a6)
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	move.b	4(a4),4(a6)
	subi.w	#$400,4(a6)
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	EB_off_8BA5B0(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	move.b	5(a4),d0
	and.b	$22(a6),d0
	and.b	d0,5(a6)
	rts
EB_off_8BA5B0:
	dc.w	EB_loc_8BA5C8-*
	dc.w	EB_sub_8BA5CE-*
	dc.w	EB_loc_8BA5DE-*
	dc.w	EB_loc_8BA634-*
	dc.w	EB_sub_8B9364-*
	dc.w	EB_sub_8BA5CE-*
	dc.w	EB_sub_8BA5CE-*
	dc.w	EB_sub_8BA5CE-*
EB_byte_8BA5C0:
	dc.b	4 
	dc.b	6
	dc.b	8
	dc.b	2
	dc.b	2
	dc.b	2
	dc.b	2
	dc.b	0
EB_loc_8BA5C8:
	move.w	#$2C00,$20(a6)
EB_sub_8BA5CE:
	clr.w	$26(a6)
	clr.w	$2E(a6)
EB_loc_8BA5D6:
	andi.b	#$7F,5(a6)
	rts
EB_loc_8BA5DE:
	move.w	$20(a6),$30(a6)
	moveq	#0,d0
	move.b	$27(a4),d0
	btst	#1,d0
	bne.s	EB_loc_8BA5D6
	lsr.w	#1,d0
	lea	EB_off_9D3B9A,a1
	adda.w	d0,a1
	adda.w	(a1),a1
	lea	EB_off_9D3BE8,a0
	jsr	EB_Animate
	sne	d0
	bcc.s	EB_loc_8BA61E
	addq.w	#1,$2E(a6)
	cmpi.w	#6,$2E(a6)
	bne.s	EB_loc_8BA61E
	move.b	#2,$25(a6)
EB_loc_8BA61E:
	tst.b	d0
	beq.s	EB_locret_8BA632
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	5(a6),$22(a6)
EB_locret_8BA632:
	rts
EB_loc_8BA634:
	move.w	$20(a6),$30(a6)
	moveq	#0,d0
	move.b	$27(a4),d0
	btst	#1,d0
	bne.s	EB_loc_8BA5D6
	lsr.w	#1,d0
	lea	EB_off_9D3BC4,a1
	adda.w	d0,a1
	adda.w	(a1),a1
	lea	EB_off_9D3BE8,a0
	jsr	EB_Animate
	sne	d0
	bcc.s	EB_loc_8BA674
	addq.w	#1,$2E(a6)
	cmpi.w	#6,$2E(a6)
	bne.s	EB_loc_8BA674
	move.b	#2,$25(a6)
EB_loc_8BA674:
	tst.b	d0
	beq.s	EB_locret_8BA688
	move.l	a0,$10(a6)
	move.b	#1,$10(a6)
	move.b	5(a6),$22(a6)
EB_locret_8BA688:
	rts
EB_sub_8BA68A:
	movea.w	$2A(a6),a4
	moveq	#$7E,d0
	and.b	$25(a6),d0
	lea	EB_off_8BA6A6(pc,d0.w),a0
	adda.w	(a0),a0
	jsr	(a0)
	tst.b	$25(a6)
	bmi.w	EB_sub_8B9364
	rts
EB_off_8BA6A6:
	dc.w	EB_loc_8BA74E-*
	dc.w	EB_loc_8BA762-*
	dc.w	EB_loc_8BA6CC-*
	dc.w	EB_loc_8BA70E-*
	dc.w	EB_loc_8BA6B2-*
	dc.w	EB_loc_8BA6C6-*
EB_loc_8BA6B2:
	moveq	#-84,d0
	jsr	EB_Sound
	move.b	#5,$12(a6)
	addq.b	#2,$25(a6)
	rts
EB_loc_8BA6C6:
	st	$25(a6)
	rts
EB_loc_8BA6CC:
	bsr.w	EB_sub_8BA78E
	moveq	#6,d0
	jsr	EB_Allocate
	bmi.s	EB_locret_8BA70C
	move.w	6(a6),6(a0)
	move.w	#$3200,$24(a0)
	clr.l	$1C(a6)
	move.l	#$6000,d1
	move.w	8(a6),d0
	sub.w	v_screenposx,d0
	subi.w	#$A0,d0
	bmi.s	EB_loc_8BA700
	neg.l	d1
EB_loc_8BA700:
	move.l	d1,$18(a6)
	clr.b	$26(a6)
	addq.b	#2,$25(a6)
EB_locret_8BA70C:
	rts
EB_loc_8BA70E:
	move.w	#$1100,$20(a6)
	addi.l	#$1C00,$1C(a6)
	jsr	EB_Move
	moveq	#$14,d1
	move.w	8(a6),d0
	add.w	$C(a6),d1
	jsr	EB_Floor
	beq.s	EB_loc_8BA742
	move.l	$1C(a6),d0
	asr.l	#3,d0
	neg.l	$1C(a6)
	add.l	d0,$1C(a6)
EB_loc_8BA742:
	addq.b	#1,$26(a6)
	bcc.s	EB_locret_8BA74C
	addq.b	#2,$25(a6)
EB_locret_8BA74C:
	rts
EB_loc_8BA74E:
	move.l	#$2C,$10(a6)
	clr.w	$26(a6)
	movea.w	$2A(a6),a4
	addq.b	#2,$25(a6)
EB_loc_8BA762:
	bsr.w	EB_sub_8BA78E
	lea	EB_off_9D3B6A,a0
	lea	EB_unk_9D3B50,a1
	jsr	EB_Animate
	beq.s	EB_loc_8BA77E
	move.w	(a0),$20(a6)
EB_loc_8BA77E:
	cmpi.b	#$14,$25(a4)
	blt.s	EB_locret_8BA78C
	move.b	#4,$25(a6)
EB_locret_8BA78C:
	rts
EB_sub_8BA78E:
	move.w	$3C(a4),$3C(a6)
	move.w	$3E(a4),$3E(a6)
	move.w	8(a4),8(a6)
	move.w	$C(a4),$C(a6)
	moveq	#0,d0
	move.b	$27(a4),d0
	add.w	d0,d0
	movem.w	EB_word_8BA7CA(pc,d0.w),d0-d1
	add.w	d0,8(a6)
	add.w	d1,$C(a6)
	move.w	4(a4),4(a6)
	addi.w	#$400,4(a6)
	rts
EB_word_8BA7CA:
	dc.w	$FFEC
	dc.w	$FFFD
	dc.w	$FFF1
	dc.w	0
	dc.w	0
	dc.w	3
	dc.w	$F
EB_word_8BA7D8:
	dc.w	0
	dc.w	$14
	dc.w	$FFFD
EB_sub_8BA7DE:
	move.w	#$FF60,d0
	add.w	8(a6),d0
	sub.w	v_screenposx,d0
	move.w	d0,$3A(a6)
	move.w	#$FF90,d0
	add.w	$C(a6),d0
	sub.w	v_screenposy,d0
	move.w	d0,$3C(a6)
	rts
EB_sub_8BA800:
	move.w	EB_word_FFFC2A,d0
	beq.w	EB_sub_8B9364
	movea.w	d0,a4
	bset	#1,$25(a6)
	bne.s	EB_loc_8BA820
	move.l	#$346,$10(a6)
	move.w	#$205,$20(a6)
EB_loc_8BA820:
	move.w	4(a4),4(a6)
	addi.w	#$800,4(a6)
	move.w	8(a4),d2
	move.w	$C(a4),d3
	sub.w	v_screenposx,d2
	sub.w	v_screenposy,d3
	moveq	#0,d0
	move.b	$27(a4),d0
	add.w	d0,d0
	movem.w	EB_word_8BA86A(pc,d0.w),d0-d1
	add.w	d0,d2
	add.w	d1,d3
	lea	$28(a6),a0
	lea	EB_unk_8BA87E(pc),a1
	moveq	#5,d4
EB_loc_8BA858:
	move.w	(a1)+,d0
	add.w	d2,d0
	move.w	d0,(a0)+
	move.w	(a1)+,d0
	add.w	d3,d0
	move.w	d0,(a0)+
	dbf	d4,EB_loc_8BA858
	rts
EB_word_8BA86A:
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
EB_unk_8BA87E:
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
EB_Animate:
	subq.b	#1,$26(a6)
	bpl.s	EB_loc_9D1F76
	clr.b	$27(a6)
EB_loc_9D1F76:
	beq.s	EB_loc_9D1F7C
	cmp.w	d0,d0
	rts
EB_loc_9D1F7C:
	moveq	#0,d1
	moveq	#0,d2
EB_loc_9D1F80:
	moveq	#0,d0
	move.b	$27(a6),d0
	move.b	(a1,d0.w),d1
	bmi.s	EB_loc_9D1FA6
	move.b	d1,$26(a6)
	move.b	1(a1,d0.w),d1
	add.w	d1,d1
	adda.w	(a0,d1.w),a0
	addq.b	#2,$27(a6)
	ori.w	#$80,4(a6)
	rts
EB_loc_9D1FA6:
	add.b	d1,d1
	jmp	EB_loc_9D1FAC(pc,d1.w)
EB_loc_9D1FAC:
	bra.s	EB_loc_9D1FB6
	bra.s	EB_loc_9D1FBC
	bra.s	EB_loc_9D1FC8
	bra.s	EB_loc_9D1FDE
	rts
EB_loc_9D1FB6:
	clr.b	$27(a6)
	bra.s	EB_loc_9D1F80
EB_loc_9D1FBC:
	move.b	1(a1,d0.w),d1
	add.b	d1,d1
	add.b	d1,$27(a6)
	bra.s	EB_loc_9D1F80
EB_loc_9D1FC8:
	move.b	1(a1,d0.w),d1
	move.w	d1,-(sp)
	addq.b	#2,$27(a6)
	bsr.s	EB_loc_9D1F80
	movem.w	(sp)+,d0
	ori	#1,ccr
	rts
EB_loc_9D1FDE:
	andi.w	#$FF7F,4(a6)
	addq.b	#2,$27(a6)
	move.b	1(a1,d0.w),d1
	move.b	d1,$26(a6)
	rts
EB_byte_FFFBC2: equ EB_Work+$2
EB_byte_FFFBC3: equ EB_Work+$3
EB_byte_FFFBCE: equ EB_Work+$E
EB_byte_FFFBCF: equ EB_Work+$F
EB_byte_FFFBD4: equ EB_Work+$14
EB_byte_FFFBD8: equ EB_Work+$18
EB_byte_FFFBDC: equ EB_Work+$1C
EB_byte_FFFBE0: equ EB_Work+$20
EB_byte_FFFC1C: equ EB_Work+$5C
EB_byte_FFFC2C: equ EB_Work+$6C
EB_byte_FFFC2D: equ EB_Work+$6D
EB_word_FFFBC0: equ EB_Work+$0
EB_word_FFFBC4: equ EB_Work+$4
EB_word_FFFBC6: equ EB_Work+$6
EB_word_FFFBC8: equ EB_Work+$8
EB_word_FFFBCA: equ EB_Work+$A
EB_word_FFFBCC: equ EB_Work+$C
EB_word_FFFBD0: equ EB_Work+$10
EB_word_FFFBE4: equ EB_Work+$24
EB_word_FFFBE8: equ EB_Work+$28
EB_word_FFFC18: equ EB_Work+$58
EB_word_FFFC1A: equ EB_Work+$5A
EB_word_FFFC1E: equ EB_Work+$5E
EB_word_FFFC22: equ EB_Work+$62
EB_word_FFFC26: equ EB_Work+$66
EB_word_FFFC28: equ EB_Work+$68
EB_word_FFFC2A: equ EB_Work+$6A
EB_word_FFFC2E: equ EB_Work+$6E
EB_word_FFFC30: equ EB_Work+$70
EB_word_FFFC32: equ EB_Work+$72
 even
EB_Data_9D38EA: incbin "32x/generated/egg-source-9D38EA.bin"
EB_off_9D38EA: equ EB_Data_9D38EA+$0
EB_unk_9D3AF2: equ EB_Data_9D38EA+$208
 even
EB_Data_9D3B50: incbin "32x/generated/egg-source-9D3B50.bin"
EB_unk_9D3B50: equ EB_Data_9D3B50+$0
EB_off_9D3B6A: equ EB_Data_9D3B50+$1A
EB_off_9D3B9A: equ EB_Data_9D3B50+$4A
EB_off_9D3BC4: equ EB_Data_9D3B50+$74
EB_off_9D3BE8: equ EB_Data_9D3B50+$98
 even
EB_Data_892F92: incbin "32x/generated/egg-source-892F92.bin"
EB_unk_892F92: equ EB_Data_892F92+$0
EB_word_881BDE: equ EB_NoOp
EB_word_881C1E: equ EB_NoOp
EB_word_881C5E: equ EB_NoOp
EB_word_881C9E: equ EB_NoOp
EB_unk_9D8A6C: equ EB_NoOp
EB_unk_9D8ACA: equ EB_NoOp
