; Sonic 2 Tails animation interpreter, adapted to native slot fields.
Tails_Animate:
	lea	(TailsAniData).l,a1
; loc_1CDCA:
Tails_Animate_Part2:
	moveq	#0,d0
	move.b	obAnim(a0),d0
	cmp.b	obNextAni(a0),d0	; has animation changed?
	beq.s	TAnim_Do		; if not, branch
	move.b	d0,obNextAni(a0)	; set to next animation
	move.b	#0,obAniFrame(a0)	; reset animation frame
	move.b	#0,obTimeFrame(a0)	; reset frame duration
	bclr	#5,obStatus(a0)
; loc_1CDEC:
TAnim_Do:
	add.w	d0,d0
	adda.w	(a1,d0.w),a1	; calculate address of appropriate animation script
	move.b	(a1),d0
	bmi.s	TAnim_WalkRunZoom	; if animation is walk/run/roll/jump, branch
	move.b	obStatus(a0),d1
	andi.b	#1,d1
	andi.b	#$FC,obRender(a0)
	or.b	d1,obRender(a0)
	subq.b	#1,obTimeFrame(a0)	; subtract 1 from frame duration
	bpl.s	TAnim_Delay			; if time remains, branch
	move.b	d0,obTimeFrame(a0)	; load frame duration
; loc_1CE12:
TAnim_Do2:
	moveq	#0,d1
	move.b	obAniFrame(a0),d1	; load current frame number
	move.b	1(a1,d1.w),d0		; read sprite number from script
	cmpi.b	#$F0,d0
	bhs.s	TAnim_End_FF		; if animation is complete, branch
; loc_1CE22:
TAnim_Next:
	move.b	d0,obFrame(a0)	; load sprite number
	addq.b	#1,obAniFrame(a0)	; go to next frame
; return_1CE2A:
TAnim_Delay:
	rts
; ===========================================================================
; loc_1CE2C:
TAnim_End_FF:
	addq.b	#1,d0		; is the end flag = $FF ?
	bne.s	TAnim_End_FE	; if not, branch
	move.b	#0,obAniFrame(a0)	; restart the animation
	move.b	1(a1),d0	; read sprite number
	bra.s	TAnim_Next
; ===========================================================================
; loc_1CE3C:
TAnim_End_FE:
	addq.b	#1,d0		; is the end flag = $FE ?
	bne.s	TAnim_End_FD	; if not, branch
	move.b	2(a1,d1.w),d0	; read the next byte in the script
	sub.b	d0,obAniFrame(a0)	; jump back d0 bytes in the script
	sub.b	d0,d1
	move.b	1(a1,d1.w),d0	; read sprite number
	bra.s	TAnim_Next
; ===========================================================================
; loc_1CE50:
TAnim_End_FD:
	addq.b	#1,d0			; is the end flag = $FD ?
	bne.s	TAnim_End		; if not, branch
	move.b	2(a1,d1.w),obAnim(a0)	; read next byte, run that animation
; return_1CE5A:
TAnim_End:
	rts
; ===========================================================================
; loc_1CE5C:
TAnim_WalkRunZoom: ; a0=character
	; note: for some reason SAnim_WalkRun doesn't need to do this here...
	subq.b	#1,obTimeFrame(a0)	; subtract 1 from Tails' frame duration
	bpl.s	TAnim_Delay			; if time remains, branch

	addq.b	#1,d0		; is the end flag = $FF ?
	bne.w	TAnim_Roll	; if not, branch
	moveq	#0,d0		; is animation walking/running?
	move.b	$32(a0),d0	; if not, branch
	bne.w	TAnim_Tumble
        if Hybrid32X
        move.b obStatus(a0),d2
        andi.b #1,d2
        andi.b #$FC,obRender(a0)
        or.b d2,obRender(a0)
        btst #5,obStatus(a0)
        bne.w TAnim_Push
        moveq #0,d0 ; upright gait frames, with rotation supplied by the SH-2
        else
	moveq	#0,d1
	move.b	obAngle(a0),d0	; get Tails' obAngle
	bmi.s	TA_Local0
	beq.s	TA_Local0
	subq.b	#1,d0
TA_Local0:
	move.b	obStatus(a0),d2
	andi.b	#1,d2		; is Tails mirrored horizontally?
	bne.s	TA_Local1		; if yes, branch
	not.b	d0		; reverse obAngle
TA_Local1:
	addi.b	#$10,d0		; add $10 to obAngle
	bpl.s	TA_Local2		; if obAngle is $0-$7F, branch
	moveq	#3,d1
TA_Local2:
	andi.b	#$FC,obRender(a0)
	eor.b	d1,d2
	or.b	d2,obRender(a0)
	btst	#5,obStatus(a0)
	bne.w	TAnim_Push
	lsr.b	#4,d0		; divide obAngle by 16
	andi.b	#6,d0		; obAngle must be 0, 2, 4 or 6
        endc
	move.w obInertia(a0),d2
	bpl.s TA_Local3
	neg.w d2
TA_Local3:	; get Tails' "speed" for animation purposes

	move.b	d0,d3
	add.b	d3,d3
	add.b	d3,d3
	lea	(TailsAni_Walk).l,a1

	cmpi.w	#$600,d2		; is Tails going pretty fast?
	blo.s	TAnim_SpeedSelected	; if not, branch
	lea	(TailsAni_Run).l,a1
	move.b	d0,d1
	lsr.b	#1,d1
	add.b	d1,d0
	add.b	d0,d0
	move.b	d0,d3

	cmpi.w	#$700,d2		; is Tails going really fast?
	blo.s	TAnim_SpeedSelected	; if not, branch
	lea	(TailsAni_HaulAss).l,a1

; loc_1CEEE:
TAnim_SpeedSelected:
	neg.w	d2
	addi.w	#$800,d2
	bpl.s	TA_Local4
	moveq	#0,d2
TA_Local4:
	lsr.w	#8,d2
	move.b	d2,obTimeFrame(a0)	; modify frame duration
	bsr.w	TAnim_Do2
	add.b	d3,obFrame(a0)
	rts
; ===========================================================================
; loc_1CF08
TAnim_Tumble:
	move.b	$32(a0),d0
	moveq	#0,d1
	move.b	obStatus(a0),d2
	andi.b	#1,d2
	bne.s	TAnim_Tumble_Left
	andi.b	#$FC,obRender(a0)
	addi.b	#$B,d0
	divu.w	#$16,d0
	addi.b	#$75,d0
	move.b	d0,obFrame(a0)
	move.b	#0,obTimeFrame(a0)
	rts
; ===========================================================================
; loc_1CF36
TAnim_Tumble_Left:
	andi.b	#$FC,obRender(a0)
	tst.b	$32(a0)
	beq.s	TA_Local5
	ori.b	#1,obRender(a0)
	addi.b	#$B,d0
	bra.s	TA_Local6
; ===========================================================================
TA_Local5:
	ori.b	#3,obRender(a0)
	neg.b	d0
	addi.b	#$8F,d0
TA_Local6:
	divu.w	#$16,d0
	addi.b	#$75,d0
	move.b	d0,obFrame(a0)
	move.b	#0,obTimeFrame(a0)
	rts

; ===========================================================================
; loc_1CF6E:
TAnim_Roll:
	addq.b	#1,d0		; is the end flag = $FE ?
	bne.s	TAnim_GetTailFrame	; if not, branch
	move.w obInertia(a0),d2
	bpl.s TA_Local7
	neg.w d2
TA_Local7:
	lea	(TailsAni_Roll2).l,a1
	cmpi.w	#$600,d2
	bhs.s	TA_Local8
	lea	(TailsAni_Roll).l,a1
TA_Local8:
	neg.w	d2
	addi.w	#$400,d2
	bpl.s	TA_Local9
	moveq	#0,d2
TA_Local9:
	lsr.w	#8,d2
	move.b	d2,obTimeFrame(a0)
	move.b	obStatus(a0),d1
	andi.b	#1,d1
	andi.b	#$FC,obRender(a0)
	or.b	d1,obRender(a0)
	bra.w	TAnim_Do2
; ===========================================================================
; loc_1CFB2
TAnim_Push:
	move.w	obInertia(a0),d2
	bmi.s	TA_Local10
	neg.w	d2
TA_Local10:
	addi.w	#$800,d2
	bpl.s	TA_Local11
	moveq	#0,d2
TA_Local11:
	lsr.w	#6,d2
	move.b	d2,obTimeFrame(a0)
	lea	(TailsAni_Push).l,a1
	move.b	obStatus(a0),d1
	andi.b	#1,d1
	andi.b	#$FC,obRender(a0)
	or.b	d1,obRender(a0)
	bra.w	TAnim_Do2

; ===========================================================================
; loc_1CFE4:
TAnim_GetTailFrame:
	move.w	obVelX(a2),d1
	move.w	obVelY(a2),d2
	jsr	(CalcAngle).l
	moveq	#0,d1
	move.b	obStatus(a0),d2
	andi.b	#1,d2
	bne.s	loc_1D002
	not.b	d0
	bra.s	loc_1D006
; ===========================================================================

loc_1D002:
	addi.b	#$80,d0

loc_1D006:
	addi.b	#$10,d0
	bpl.s	TA_Local12
	moveq	#3,d1
TA_Local12:
	andi.b	#$FC,obRender(a0)
	eor.b	d1,d2
	or.b	d2,obRender(a0)
	lsr.b	#3,d0
	andi.b	#$C,d0
	move.b	d0,d3
	lea	(Obj05Ani_Directional).l,a1
	move.b	#3,obTimeFrame(a0)
	bsr.w	TAnim_Do2
	add.b	d3,obFrame(a0)
	rts
; ===========================================================================

; ---------------------------------------------------------------------------
