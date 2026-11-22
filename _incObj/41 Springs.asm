; Standard Sonic1 art with Sonic2 independent-player collision and launch.
spring_pow: equ $34
Spring_Powers: dc.w -$1000,-$A00
Springs:
 tst.b obRoutine(a0)
 bne.w @update
 jsr (Spring_Main).l
@update:
 tst.w $32(a0)
 beq.w @contact
 subq.w #1,$32(a0)
@contact:
 move.b #2,obRoutine(a0)
 btst #4,obSubtype(a0)
 bne.w @horizontal
 btst #5,obSubtype(a0)
 bne.w @down
 jsr (Spring_Up).l
 bra.w @frame
@down:
 move.b #$E,obRoutine(a0)
 jsr (Spring_Dwn).l
 bra.w @frame
@horizontal:
 move.b #8,obRoutine(a0)
 jsr (Spring_LR).l
@frame:
 clr.b obFrame(a0)
 tst.w $32(a0)
 beq.w @direction
 move.b #1,obFrame(a0)
 cmpi.w #4,$32(a0)
 bhi.w @direction
 move.b #2,obFrame(a0)
@direction:
 btst #4,obSubtype(a0)
 beq.w @draw
 addq.b #3,obFrame(a0)
@draw:
 jsr (DisplaySprite).l
 out_of_range DeleteObject
 rts
Spring_Main:	; Routine 0
		addq.b	#2,obRoutine(a0)
		move.l	#Map_Spring,obMap(a0)
		move.w	#$523,obGfx(a0)
		ori.b	#4,obRender(a0)
		move.b	#$10,obActWid(a0)
		move.w	#(4)*$80,obPriority(a0)
		move.b	obSubtype(a0),d0
		btst	#4,d0		; does the spring face left/right?
		beq.s	Spring_NotLR	; if not, branch

		move.b	#8,obRoutine(a0) ; use "Spring_LR" routine
		move.b	#1,obAnim(a0)
		move.b	#3,obFrame(a0)
		move.w	#$533,obGfx(a0)
		move.b	#8,obActWid(a0)

	Spring_NotLR:
		btst	#5,d0		; does the spring face downwards?
		beq.s	Spring_NotDwn	; if not, branch

		move.b	#$E,obRoutine(a0) ; use "Spring_Dwn" routine
		bset	#1,obStatus(a0)

	Spring_NotDwn:
		btst	#1,d0
		beq.s	loc_DB72
		bset	#5,obGfx(a0)

loc_DB72:
		andi.w	#2,d0
		lea (Spring_Powers).l,a1
		move.w (a1,d0.w),spring_pow(a0)
		rts	
; ===========================================================================


Spring_Up: jmp (Spring2_Up).l
Spring_LR: jmp (Spring2_Horizontal).l
Spring_Dwn: jmp (Spring2_Down).l
