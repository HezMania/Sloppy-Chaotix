Obj2_0290:
	moveq	#0,d0
	move.b	$28(a6),d0
	lea	off_8B6194(pc,d0.w),a0
	adda.w	(a0),a0
	jmp	(a0)

; -------------------------------------------------------------------------
off_8B6194:
	dc.w	sub_8B6198-*
	dc.w	sub_8B61E8-*

; =============== S U B R O U T I N E =======================================


sub_8B6198:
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
	movea.w	p1_object,a0
	move.w	8(a6),d0
	move.w	8(a0),d1
	cmp.w	d0,d1
	bcc.s	loc_8B61E4
	neg.l	$18(a6)

loc_8B61E4:
	addq.b	#2,$28(a6)


; =============== S U B R O U T I N E =======================================


sub_8B61E8:
	bsr.w	sub_8B5D88
	bsr.w	sub_8B5E46
	bsr.w	sub_8B5DB2
	tst.w	$2C(a6)
	bne.s	loc_8B6238
	moveq	#8,d0
	jsr	AllocateObject
	bmi.s	loc_8B621A
	move.b	#$48,6(a0)
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	clr.w	$28(a0)

loc_8B621A:
	addi.l	#100,score
	move.b	#SFX_BREAK_2,d0
	jsr	PlaySound
	jsr	sub_8A3160
	jmp	sub_8B188A
; -------------------------------------------------------------------------

loc_8B6238:
	move.w	$2E(a6),d0
	move.w	$30(a6),d1
	jsr	sub_89B844
	bcc.s	locret_8B6256
	jsr	CheckObjOnScreen
	bcc.s	locret_8B6256
	jmp	DespawnObject
; -------------------------------------------------------------------------

locret_8B6256:
	rts

; -------------------------------------------------------------------------

