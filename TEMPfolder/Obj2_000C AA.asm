Obj2_000C:
	move.b	$28(a6),d0
	bne.s	loc_89F2CE
	move.b	#1,$28(a6)
	move.l	#0,$10(a6)
	move.w	#0,$20(a6)
	move.w	#$8000,4(a6)
	move.w	#0,$26(a6)
	clr.l	$2A(a6)
	move.b	#$3C,$2E(a6)
	clr.w	$30(a6)
	clr.l	$36(a6)
	clr.w	$3A(a6)
	clr.l	$3C(a6)

loc_89F2CE:
	move.w	$30(a6),d0
	bne.s	loc_89F2DA
	jsr	sub_89F47E

loc_89F2DA:
	move.w	$2A(a6),d0
	jsr	loc_89F318(pc,d0.w)
	jsr	CheckObjOnScreen
	bcc.s	locret_89F316
	move.b	$2C(a6),d0
	beq.s	loc_89F300
	jsr	GetObjectState
	ori.b	#$10,d0
	jsr	SetObjectState

loc_89F300:
	tst.w	$30(a6)
	beq.s	loc_89F310
	movea.w	$30(a6),a0
	move.b	#1,$2E(a0)

loc_89F310:
	jsr	DespawnObject

locret_89F316:
	rts

; -------------------------------------------------------------------------

loc_89F318:
	bra.w	loc_89F328
; -------------------------------------------------------------------------
	bra.w	loc_89F370
; -------------------------------------------------------------------------
	bra.w	loc_89F3D0
; -------------------------------------------------------------------------
	bra.w	loc_89F42C
; -------------------------------------------------------------------------

loc_89F328:
	move.w	#$504,d0
	jsr	sub_8817FA
	move.w	#0,(a0)+
	move.w	#$FFDE,(a0)+
	move.w	#0,(a0)+
	move.w	#4,(a0)+
	move.w	#0,(a0)+
	move.w	#0,(a0)+
	move.w	#0,(a0)+
	move.w	#5,(a0)+
	move.w	#0,(a0)+
	move.w	#$FFFC,(a0)+
	move.w	#0,(a0)+
	move.w	#0,(a0)+
	move.b	#1,$28(a6)
	move.w	#4,$2A(a6)
	rts
; -------------------------------------------------------------------------

loc_89F370:
	move.l	#$400,$10(a6)
	move.b	#$69,$20(a6)
	move.b	#2,$21(a6)
	move.w	#$8080,4(a6)
	move.b	#5,$36(a6)
	move.b	#0,$37(a6)
	move.b	#0,$38(a6)
	move.b	#0,$39(a6)
	move.w	8(a6),d0
	sub.w	cam_x_target,d0
	subi.w	#$A0,d0
	move.w	d0,$3A(a6)
	move.w	$C(a6),d0
	sub.w	cam_y_target,d0
	subi.w	#$70,d0
	move.w	d0,$3C(a6)
	move.w	#$100,$3E(a6)
	move.w	#8,$2A(a6)
	rts
; -------------------------------------------------------------------------

loc_89F3D0:
	move.w	$30(a6),d0
	beq.s	loc_89F3E0
	movea.w	$30(a6),a0
	move.b	$2C(a0),$2C(a6)

loc_89F3E0:
	jsr	GetObjectState
	andi.b	#$F0,d0
	beq.s	loc_89F3F2
	ori.b	#1,$2C(a6)

loc_89F3F2:
	move.b	$2C(a6),d0
	beq.s	loc_89F404
	move.w	#$C,$2A(a6)
	bset	#5,byte_FFC21D

loc_89F404:
	move.w	8(a6),d0
	sub.w	cam_x_target,d0
	subi.w	#$A0,d0
	move.w	d0,$3A(a6)
	move.w	$C(a6),d0
	sub.w	cam_y_target,d0
	subi.w	#$70,d0
	move.w	d0,$3C(a6)
	move.w	#$100,$3E(a6)
	rts
; -------------------------------------------------------------------------

loc_89F42C:
	subq.b	#1,$2E(a6)
	bne.s	loc_89F43C
	addq.b	#1,$39(a6)
	move.b	#2,$2E(a6)

loc_89F43C:
	move.w	8(a6),d0
	sub.w	cam_x_target,d0
	subi.w	#$A0,d0
	move.w	d0,$3A(a6)
	move.w	$C(a6),d0
	sub.w	cam_y_target,d0
	subi.w	#$70,d0
	move.w	d0,$3C(a6)
	move.w	#$100,$3E(a6)
	addq.b	#1,$33(a6)
	cmpi.b	#$3C,$33(a6)
	bcs.s	locret_89F47C
	clr.b	$33(a6)
	move.b	#SFX_CLOCK_TICK,d0
	jsr	PlaySound

locret_89F47C:
	rts

; =============== S U B R O U T I N E =======================================


sub_89F47E:
	moveq	#0,d0
	move.b	$29(a6),d0
	add.w	d0,d0
	add.w	d0,d0
	jsr	loc_89F48E(pc,d0.w)
	rts

; -------------------------------------------------------------------------

loc_89F48E:
	bra.w	loc_89F4A2
; -------------------------------------------------------------------------
	bra.w	loc_89F4D6
; -------------------------------------------------------------------------
	bra.w	loc_89F50A
; -------------------------------------------------------------------------
	bra.w	loc_89F53E
; -------------------------------------------------------------------------
	bra.w	loc_89F572
; -------------------------------------------------------------------------

loc_89F4A2:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_89F4D4
	move.w	#$700,8(a0)
	move.w	#$FAE,$C(a0)
	move.w	#$248,6(a0)
	move.w	#0,$28(a0)
	move.b	#0,$2C(a0)
	move.b	#0,$2E(a0)
	move.w	a0,$30(a6)

locret_89F4D4:
	rts
; -------------------------------------------------------------------------

loc_89F4D6:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_89F508
	move.w	#$780,8(a0)
	move.w	#$AA7,$C(a0)
	move.w	#$248,6(a0)
	move.w	#0,$28(a0)
	move.b	#0,$2C(a0)
	move.b	#0,$2E(a0)
	move.w	a0,$30(a6)

locret_89F508:
	rts
; -------------------------------------------------------------------------

loc_89F50A:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_89F53C
	move.w	#$71A,8(a0)
	move.w	#$780,$C(a0)
	move.w	#$240,6(a0)
	move.w	#0,$28(a0)
	move.b	#0,$2C(a0)
	move.b	#0,$2E(a0)
	move.w	a0,$30(a6)

locret_89F53C:
	rts
; -------------------------------------------------------------------------

loc_89F53E:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_89F570
	move.w	#$9D8,8(a0)
	move.w	#$B40,$C(a0)
	move.w	#$240,6(a0)
	move.w	#0,$28(a0)
	move.b	#0,$2C(a0)
	move.b	#0,$2E(a0)
	move.w	a0,$30(a6)

locret_89F570:
	rts
; -------------------------------------------------------------------------

loc_89F572:
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	locret_89F5A4
	move.w	#$520,8(a0)
	move.w	#$8C0,$C(a0)
	move.w	#$240,6(a0)
	move.w	#0,$28(a0)
	move.b	#0,$2C(a0)
	move.b	#0,$2E(a0)
	move.w	a0,$30(a6)

locret_89F5A4:
	rts
; -------------------------------------------------------------------------

