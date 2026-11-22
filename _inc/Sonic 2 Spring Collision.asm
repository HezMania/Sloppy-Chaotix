; Sonic2 SolidObject_Always_SingleCharacter and SlopedSolid_SingleCharacter.
; Explicit A1; independent standing bits3/4 and pushing bits5/6.
; Source: s2.asm 32214..32760. Only engine field/ride/reset interfaces adapted.
Spring2_SolidObject_Always_SingleCharacter:
	btst	d6,obStatus(a0)
	beq.w	Spring2_SolidObject_cont
	bsr.w Spring2_OwnerValid
	bne.w Spring2_SolidObject_cont
	move.w	d1,d2
	add.w	d2,d2
	btst	#1,obStatus(a1)
	bne.w	Spring2_loc_197B2
	move.w	obX(a1),d0
	sub.w	obX(a0),d0
	add.w	d1,d0
	bmi.w	Spring2_loc_197B2
	cmp.w	d2,d0
	blo.w	Spring2_loc_197C6

Spring2_loc_197B2:
	bclr	#3,obStatus(a1)
	bset	#1,obStatus(a1)
	bclr	d6,obStatus(a0)
	moveq	#0,d4
	rts
; ---------------------------------------------------------------------------
Spring2_loc_197C6:
	move.w	d4,d2
	bsr.w	Spring2_MvSonicOnPtfm
	moveq	#0,d4
	rts

; ===========================================================================
; ---------------------------------------------------------------------------
; Subroutine to collide Sonic/Tails with the top of a sloped solid like diagonal springs
; ---------------------------------------------------------------------------
;
; input variables:
; d1 = object width
; d2 = object height / 2 (when jumping)
; d3 = object height / 2 (when walking)
; d4 = object x-axis position
;
; address registers:
; a0 = the object to check collision with
; a1 = sonic or tails (set inside these subroutines)
; a2 = height data for slope
; loc_197D0: SolidObject86_30:
Spring2_SlopedSolid_SingleCharacter:
	btst	d6,obStatus(a0)
	beq.w	Spring2_SlopedSolid_cont
	bsr.w Spring2_OwnerValid
	bne.w Spring2_SlopedSolid_cont
	move.w	d1,d2
	add.w	d2,d2
	btst	#1,obStatus(a1)
	bne.w	Spring2_loc_1980A
	move.w	obX(a1),d0
	sub.w	obX(a0),d0
	add.w	d1,d0
	bmi.w	Spring2_loc_1980A
	cmp.w	d2,d0
	blo.w	Spring2_loc_1981E

Spring2_loc_1980A:
	bclr	#3,obStatus(a1)
	bset	#1,obStatus(a1)
	bclr	d6,obStatus(a0)
	moveq	#0,d4
	rts
; ---------------------------------------------------------------------------
Spring2_loc_1981E:
	move.w	d4,d2
	bsr.w	Spring2_MvSonicOnSlope
	moveq	#0,d4
	rts

; ===========================================================================

Spring2_SlopedSolid_cont:
	move.w	obX(a1),d0
	sub.w	obX(a0),d0
	add.w	d1,d0
	bmi.w	Spring2_SolidObject_TestClearPush
	move.w	d1,d3
	add.w	d3,d3
	cmp.w	d3,d0
	bhi.w	Spring2_SolidObject_TestClearPush
	move.w	d0,d5
	btst	#0,obRender(a0)
	beq.w	Spring2_Forward1
	not.w	d5
	add.w	d3,d5
Spring2_Forward1:
	lsr.w	#1,d5
	move.b	(a2,d5.w),d3
	sub.b	(a2),d3
	ext.w	d3
	move.w	obY(a0),d5
	sub.w	d3,d5
	move.b	obHeight(a1),d3
	ext.w	d3
	add.w	d3,d2
	move.w	obY(a1),d3
	sub.w	d5,d3
	addq.w	#4,d3
	add.w	d2,d3
	bmi.w	Spring2_SolidObject_TestClearPush
	move.w	d2,d4
	add.w	d4,d4
	cmp.w	d4,d3
	bhs.w	Spring2_SolidObject_TestClearPush
	bra.w	Spring2_SolidObject_ChkBounds
; ===========================================================================

Spring2_SolidObject_OnScreenTest:
	tst.b	obRender(a0)
	bpl.w	Spring2_SolidObject_TestClearPush
;loc_199F0:
Spring2_SolidObject_cont:
	; We now perform the x portion of a bounding box check.  To do this, we assume a
	; coordinate system where the x origin is at the object's left edge.
	move.w	obX(a1),d0		; load Sonic's x position...
	sub.w	obX(a0),d0		; ... and calculate his x position relative to the object
	add.w	d1,d0			; assume object's left edge is at (0,0).  This is also Sonic's distance to the object's left edge.
	bmi.w	Spring2_SolidObject_TestClearPush	; branch, if Sonic is outside the object's left edge
	move.w	d1,d3
	add.w	d3,d3			; calculate object's width
	cmp.w	d3,d0
	bhi.w	Spring2_SolidObject_TestClearPush	; branch, if Sonic is outside the object's right edge
	; We now perform the y portion of a bounding box check.  To do this, we assume a
	; coordinate system where the y origin is at the highest y position relative to the object
	; at which Sonic would still collide with it.  This point is
	;   obY(object) - width(object)/2 - obHeight(Sonic) - 4,
	; where object is stored in (a0), Sonic in (a1), and height(object)/2 in d2.  This way
	; of doing it causes the object's hitbox to be vertically off-center by -4 pixels.
	move.b	obHeight(a1),d3		; load Sonic's y radius
	ext.w	d3
	add.w	d3,d2			; calculate maximum distance for a top collision
	move.w	obY(a1),d3		; load Sonic's y position...
	sub.w	obY(a0),d3		; ... and calculate his y position relative to the object
	addq.w	#4,d3			; assume a slightly lower position for Sonic
	add.w	d2,d3			; assume the highest position where Sonic would still be colliding with the object to be (0,0)
	bmi.w	Spring2_SolidObject_TestClearPush	; branch, if Sonic is above this point
	; The engine uses tall nonwrapping world coordinates. Sonic2's $7FF
	; vertical-wrap mask would create false contacts 2048 pixels away.
	move.w	d2,d4
	add.w	d4,d4			; calculate minimum distance for a bottom collision
	cmp.w	d4,d3
	bhs.w	Spring2_SolidObject_TestClearPush	; branch, if Sonic is below this point
;loc_19A2E:
Spring2_SolidObject_ChkBounds:
	tst.b	$33(a1)
	bmi.w	Spring2_SolidObject_TestClearPush	; branch, if object collisions are disabled for Sonic
	cmpi.b	#6,obRoutine(a1)		; is Sonic dead?
	bhs.w	Spring2_loc_19AEA		; if yes, branch
	tst.w	(v_debuguse).w
	bne.w	Spring2_loc_19AEA		; branch, if in debug mode

	move.w	d0,d5
	cmp.w	d0,d1
	bhs.w	Spring2_Forward2			; branch, if Sonic is to the object's left
	add.w	d1,d1
	sub.w	d1,d0
	move.w	d0,d5			; calculate Sonic's distance to the object's right edge...
	neg.w	d5			; ... and calculate the absolute value
Spring2_Forward2:
	move.w	d3,d1
	cmp.w	d3,d2
	bhs.w	Spring2_Forward3
	subq.w	#4,d3
	sub.w	d4,d3
	move.w	d3,d1
	neg.w	d1
Spring2_Forward3:
	cmp.w	d1,d5
	bhi.w	Spring2_loc_19AEE		; branch, if horizontal distance is greater than vertical distance

Spring2_loc_19A6A:
	cmpi.w	#4,d1
	bls.w	Spring2_loc_19AB6
	tst.w	d0
	beq.w	Spring2_loc_19A90
	bmi.w	Spring2_loc_19A7E
	tst.w	obVelX(a1)
	bmi.w	Spring2_loc_19A90
	bra.w	Spring2_loc_19A84
; ===========================================================================

Spring2_loc_19A7E:
	tst.w	obVelX(a1)
	bpl.w	Spring2_loc_19A90

Spring2_loc_19A84:
	move.w	#0,obInertia(a1)
	move.w	#0,obVelX(a1)

Spring2_loc_19A90:
	sub.w	d0,obX(a1)
	btst	#1,obStatus(a1)
	bne.w	Spring2_loc_19AB6
	move.l	d6,d4
	addq.b	#2,d4	; Character is pushing, not standing
	bset	d4,obStatus(a0)
	bset	#5,obStatus(a1)
	move.w	d6,d4
	addi.b	#($10-3+0),d4
	bset	d4,d6	; This sets bits 0 (Sonic) or 1 (Tails) of high word of d6
	moveq	#1,d4
	rts
; ===========================================================================

Spring2_loc_19AB6:
	bsr.w	Spring2_loc_19ADC
	move.w	d6,d4
	addi.b	#($10-3+0),d4
	bset	d4,d6	; This sets bits 0 (Sonic) or 1 (Tails) of high word of d6
	moveq	#1,d4
	rts
; ===========================================================================
;loc_19AC4:
Spring2_SolidObject_TestClearPush:
	move.l	d6,d4
	addq.b	#2,d4
	btst	d4,obStatus(a0)
	beq.w	Spring2_loc_19AEA
	cmpi.b	#id_Roll,obAnim(a1)
	beq.w	Spring2_loc_19ADC
	move.w	#id_Run,obAnim(a1)

Spring2_loc_19ADC:
	move.l	d6,d4
	addq.b	#2,d4
	bclr	d4,obStatus(a0)
	bclr	#5,obStatus(a1)

Spring2_loc_19AEA:
	moveq	#0,d4
	rts
; ===========================================================================

Spring2_loc_19AEE:
	tst.w	d3
	bmi.w	Spring2_loc_19B06
	cmpi.w	#$10,d3
	blo.w	Spring2_loc_19B56
	bra.w	Spring2_SolidObject_TestClearPush
; ===========================================================================

Spring2_loc_19B06:
	tst.w	obVelY(a1)
	beq.w	Spring2_loc_19B28
	bpl.w	Spring2_loc_19B1C
	tst.w	d3
	bpl.w	Spring2_loc_19B1C
	sub.w	d3,obY(a1)
	move.w	#0,obVelY(a1)

Spring2_loc_19B1C:
	move.w	d6,d4
	addi.b	#($10-3+2),d4
	bset	d4,d6	; This sets bits 2 (Sonic) or 3 (Tails) of high word of d6
	moveq	#-2,d4
	rts
; ===========================================================================

Spring2_loc_19B28:
	btst	#1,obStatus(a1)
	bne.w	Spring2_loc_19B1C
	move.w d0,d4
	bpl.w Spring2_AbsDone
	neg.w d4
Spring2_AbsDone:
	cmpi.w	#$10,d4
	blo.w	Spring2_loc_19A6A
	move.l	a0,-(sp)
	movea.l	a1,a0
	jsr	(KillSonic).l
	movea.l	(sp)+,a0 ; load 0bj address
	move.w	d6,d4
	addi.b	#($10-3+2),d4
	bset	d4,d6	; This sets bits 2 (Sonic) or 3 (Tails) of high word of d6
	moveq	#-2,d4
	rts
; ===========================================================================

Spring2_loc_19B56:
	subq.w	#4,d3
	moveq	#0,d1
	move.b	obActWid(a0),d1
	move.w	d1,d2
	add.w	d2,d2
	add.w	obX(a1),d1
	sub.w	obX(a0),d1
	bmi.w	Spring2_loc_19B8E
	cmp.w	d2,d1
	bhs.w	Spring2_loc_19B8E
	tst.w	obVelY(a1)
	bmi.w	Spring2_loc_19B8E
	sub.w	d3,obY(a1)
	subq.w	#1,obY(a1)
	bsr.w	Spring2_SetRide
	move.w	d6,d4
	addi.b	#($10-3+4),d4
	bset	d4,d6	; This sets bits 4 (Sonic) or 5 (Tails) of high word of d6
	moveq	#-1,d4
	rts
; ===========================================================================

Spring2_loc_19B8E:
	moveq	#0,d4
	rts
; ===========================================================================

; Subroutine to change Sonic's position with a platform
; ---------------------------------------------------------------------------

; ||||||||||||||| S U B R O U T I N E |||||||||||||||||||||||||||||||||||||||
; loc_19B92:

Spring2_MvSonicOnPtfm:
	move.w	obY(a0),d0
	sub.w	d3,d0
	bra.w	Spring2_loc_19BA2
; ===========================================================================
	; a couple lines of unused/leftover/dead code from Sonic 1 ; a0=object
	move.w	obY(a0),d0
	subi.w	#9,d0

Spring2_loc_19BA2:
	tst.b	$33(a1)
	bmi.w	Spring2_return_19BCA
	cmpi.b	#6,obRoutine(a1)
	bhs.w	Spring2_return_19BCA
	tst.w	(v_debuguse).w
	bne.w	Spring2_return_19BCA
	moveq	#0,d1
	move.b	obHeight(a1),d1
	sub.w	d1,d0
	move.w	d0,obY(a1)
	sub.w	obX(a0),d2
	sub.w	d2,obX(a1)

Spring2_return_19BCA:
	rts
; ===========================================================================
;loc_19BCC:
Spring2_MvSonicOnSlope:
	btst	#3,obStatus(a1)
	beq.w	Spring2_return_19C0C
	move.w	obX(a1),d0
	sub.w	obX(a0),d0
	add.w	d1,d0
	lsr.w	#1,d0
	btst	#0,obRender(a0)
	beq.w	Spring2_loc_19BEC
	not.w	d0
	add.w	d1,d0

Spring2_loc_19BEC:
	move.b	(a2,d0.w),d1
	ext.w	d1
	move.w	obY(a0),d0
	sub.w	d1,d0
	moveq	#0,d1
	move.b	obHeight(a1),d1
	sub.w	d1,d0
	move.w	d0,obY(a1)
	sub.w	obX(a0),d2
	sub.w	d2,obX(a1)

Spring2_return_19C0C:
	rts
; ===========================================================================

; Legacy partner solidity keeps standing ownership on the actor rather than
; retaining S2's per-object follower bit. A transfer can therefore leave our
; prior standing bit set. Validate it only on the existing-rider path; fresh
; contact/launch pays no additional work. Never detach the new platform owner.
; D0 scratch; Z=valid owner, NZ=stale bit cleared. Slot IDs are RAM word offsets.
Spring2_OwnerValid:
 moveq #0,d0
 move.b $41(a1),d0
 mulu.w #object_size,d0
 addi.w #v_objspace&$FFFF,d0
 cmp.w a0,d0
 beq.w @done
 bclr d6,obStatus(a0)
 moveq #1,d0
@done:rts
