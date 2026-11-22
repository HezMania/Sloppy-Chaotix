; ---------------------------------------------------------------------------
; Object 25 - rings
; ---------------------------------------------------------------------------

Rings:
		moveq	#0,d0
		move.b	obRoutine(a0),d0
		move.w	Ring_Index(pc,d0.w),d1
		jmp	Ring_Index(pc,d1.w)
; ===========================================================================
Ring_Index:
ptr_Ring_Main:		dc.w Ring_Main-Ring_Index
ptr_Ring_Animate:	dc.w Ring_Animate-Ring_Index
ptr_Ring_Collect:	dc.w Ring_Collect-Ring_Index
ptr_Ring_Sparkle:	dc.w Ring_Sparkle-Ring_Index
ptr_Ring_Delete:	dc.w Ring_Delete-Ring_Index

id_Ring_Main:		equ ptr_Ring_Main-Ring_Index	; 0
id_Ring_Animate:		equ ptr_Ring_Animate-Ring_Index	; 2
id_Ring_Collect:		equ ptr_Ring_Collect-Ring_Index	; 4
id_Ring_Sparkle:		equ ptr_Ring_Sparkle-Ring_Index	; 6
id_Ring_Delete:		equ ptr_Ring_Delete-Ring_Index	; 8
; ---------------------------------------------------------------------------
; Distances between rings (format: horizontal, vertical)
; ---------------------------------------------------------------------------
Ring_PosData:	dc.b $10, 0		; horizontal tight
		dc.b $18, 0		; horizontal normal
		dc.b $20, 0		; horizontal wide
		dc.b 0,	$10		; vertical tight
		dc.b 0,	$18		; vertical normal
		dc.b 0,	$20		; vertical wide
		dc.b $10, $10		; diagonal
		dc.b $18, $18
		dc.b $20, $20
		dc.b $F0, $10
		dc.b $E8, $18
		dc.b $E0, $20
		dc.b $10, 8
		dc.b $18, $10
		dc.b $F0, 8
		dc.b $E8, $10
; ===========================================================================

Ring_Main:	; Routine 0
		lea	(v_objstate).w,a2
        lea (v_lvlobjspace).w,a3 ; one free-slot scan per placed ring group
		moveq	#0,d0
		move.b	obRespawnNo(a0),d0
		lea	2(a2,d0.w),a2
		move.b	(a2),d4
		move.b	obSubtype(a0),d1
		move.b	d1,d0
		andi.w	#7,d1
		cmpi.w	#7,d1
		bne.s	loc_9B80
		moveq	#6,d1

	loc_9B80:
		swap	d1
		move.w	#0,d1
		lsr.b	#4,d0
		add.w	d0,d0
		move.b	Ring_PosData(pc,d0.w),d5 ; load ring spacing data
		ext.w	d5
		move.b	Ring_PosData+1(pc,d0.w),d6
		ext.w	d6
		movea.l	a0,a1
		move.w	obX(a0),d2
		move.w	obY(a0),d3
		lsr.b	#1,d4
		bcs.w	loc_9C02
		bclr	#7,(a2)
		bra.s	loc_9BBA
; ===========================================================================

Ring_MakeRings:
		swap	d1
		lsr.b	#1,d4
		bcs.w	loc_9C02
		bclr	#7,(a2)
        movea.l a3,a1
@scan:
        cmpa.w #v_objspace_end&$FFFF,a1
        bhs.s loc_9C0E
        tst.l (a1)
        beq.s @free
        lea object_size(a1),a1
        bra.s @scan
@free:
        lea object_size(a1),a3

loc_9BBA:
		move.l	#RingsRegular,0(a1)	; load ring object
		addq.b	#2,obRoutine(a1)
		move.w	d2,obX(a1)	; set x-axis position based on d2
		move.w	obX(a0),$36(a1)
        cmpi.b #id_BBZ,(v_zone).w
        bne.s @anchorReady
        move.w obY(a0),$3A(a1)
        move.b #1,$3C(a1)
@anchorReady:
		move.w	d3,obY(a1)	; set y-axis position based on d3
		move.l	#Map_Ring,obMap(a1)
		move.w	#$27B2,obGfx(a1)
		if Hybrid32X
        move.b	#$44,obRender(a1)
        else
        move.b	#4,obRender(a1)
        endc
		move.w	#(2)*$80,obPriority(a1)
		move.b	#$47,obColType(a1)
		move.b	#8,obActWid(a1)
		move.b	obRespawnNo(a0),obRespawnNo(a1)
		move.w respawn_addr(a0),respawn_addr(a1)
		move.b	d1,$38(a1)

loc_9C02:
		addq.w	#1,d1
		add.w	d5,d2		; add ring spacing value to d2
		add.w	d6,d3		; add ring spacing value to d3
		swap	d1
		dbf	d1,Ring_MakeRings ; repeat for	number of rings

loc_9C0E:
		btst	#0,(a2)
		bne.w	DeleteObject

RingsRegular:
        cmpi.b #2,obRoutine(a0)
        bne.w Rings
Ring_Animate:	; Routine 2
		move.b	(v_ani1_frame).w,obFrame(a0) ; set frame
        if Hybrid32X
        jsr (Mars_QueueRing).l
        else
		bsr.w	DisplaySprite
        endc
		out_of_range.s	Ring_Delete,$36(a0)
		rts	
; ===========================================================================

Ring_Collect:	; Routine 4
        move.l #Rings,(a0)
		addq.b	#2,obRoutine(a0)
		move.b	#0,obColType(a0)
		move.w	#(1)*$80,obPriority(a0)
		bsr.w	CollectRing
		lea	(v_objstate).w,a2
		moveq	#0,d0
		move.b	obRespawnNo(a0),d0
		move.b	$38(a0),d1
		bset	d1,2(a2,d0.w)

Ring_Sparkle:	; Routine 6
		lea	(Ani_Ring).l,a1
		bsr.w	AnimateSprite
		bra.w	DisplaySprite
; ===========================================================================

Ring_Delete:	; Routine 8
		bra.w	DeleteObject

; ||||||||||||||| S U B	R O U T	I N E |||||||||||||||||||||||||||||||||||||||


CollectRing:
		addq.w	#1,(v_rings).w	; add 1 to rings
		ori.b	#1,(f_ringcount).w ; update the rings counter
		move.w	#sfx_Ring,d0	; play ring sound
		cmpi.w	#100,(v_rings).w ; do you have < 100 rings?
		bcs.s	@playsnd	; if yes, branch
		bset	#1,(v_lifecount).w ; update lives counter
		beq.s	@got100
		cmpi.w	#200,(v_rings).w ; do you have < 200 rings?
		bcs.s	@playsnd	; if yes, branch
		bset	#2,(v_lifecount).w ; update lives counter
		bne.s	@playsnd

	@got100:
		addq.b	#1,(v_lives).w	; add 1 to the number of lives you have
		addq.b	#1,(f_lifecount).w ; update the lives counter
		move.w	#bgm_ExtraLife,d0 ; play extra life music

	@playsnd:
		jmp	(PlaySound_Special).l
; End of function CollectRing

; ===========================================================================
; ---------------------------------------------------------------------------
; Object 37 - rings flying out of Sonic	when he's hit
; ---------------------------------------------------------------------------

RingLoss:
        ; The collision claim is cleared before collection advances routine.
        ; Active lost rings can fall through directly to their hot bounce path.
        tst.b obColType(a0)
        beq.s RLoss_Dispatch
RLoss_Bounce:	; Routine 2
		move.b	(v_ani3_frame).w,obFrame(a0)
        ; Same 16.16 integration as SpeedToPos, without one call per ring.
        move.l $30(a0),d0
        add.l d0,obX(a0)
        move.w obVelY(a0),d0
        ext.l d0
        asl.l #8,d0
        add.l d0,obY(a0)
		addi.w	#$18,obVelY(a0)
		bmi.s	@chkdel
		move.b	(v_vbla_byte).w,d0
		add.b	d7,d0
		andi.b	#3,d0
		bne.s	@chkdel
        jsr (RLoss_FloorDist).l
		tst.w	d1
		bpl.s	@chkdel
		add.w	d1,obY(a0)
		move.w	obVelY(a0),d0
		asr.w	#2,d0
		sub.w	d0,obVelY(a0)
		neg.w	obVelY(a0)

	@chkdel:
		tst.b	(v_ani3_time).w
		beq.w	RLoss_Delete
		move.w	(v_limitbtm2).w,d0
		addi.w	#$E0,d0
		cmp.w	obY(a0),d0	; has object moved below level boundary?
		bcs.w	RLoss_Delete	; if yes, branch
		if Hybrid32X
		jmp	(Mars_QueueLostRing).l
		else
		bra.w	DisplaySprite
		endc
; ===========================================================================

RLoss_Dispatch:
		moveq	#0,d0
		move.b	obRoutine(a0),d0
		move.w	RLoss_Index(pc,d0.w),d1
		jmp	RLoss_Index(pc,d1.w)
; ===========================================================================
RLoss_Index:	dc.w RLoss_Count-RLoss_Index
		dc.w RLoss_Bounce-RLoss_Index
		dc.w RLoss_Collect-RLoss_Index
		dc.w RLoss_Sparkle-RLoss_Index
		dc.w RLoss_Delete-RLoss_Index
; ===========================================================================

RLoss_Count:	; Routine 0
        tst.b (v_blue_ring).w
        beq.s @ordinaryBurst
        jmp (BlueRing_Spawn).l
@ordinaryBurst:
		movea.l	a0,a1
		moveq	#0,d5
		move.w	(v_rings).w,d5	; check number of rings you have
		moveq	#32,d0
		cmp.w	d0,d5		; do you have 32 or more?
		bcs.s	@belowmax	; if not, branch
		move.w	d0,d5		; if yes, set d5 to 32

	@belowmax:
		subq.w	#1,d5
		lea	(v_lvlobjspace).w,a2 ; monotonic allocation cursor for the burst
		move.b	#-1,(v_ani3_time).w
        lea RLoss_LaunchVelocities(pc),a3
        lea RLoss_LaunchXVelocities(pc),a4
        ; One shared four-long header, copied without touching fractional
        ; positions. Allocation preserves the original ascending slot order.
        move.l #RingLoss,d0
        if Hybrid32X
        move.l #$44020008,d1
        else
        move.l #$04020008,d1
        endc
        move.l #$018027B2,d2
        move.l #Map_Ring,d3
        move.w obX(a0),d4
        move.w obY(a0),d6
        bra.w @makefirst
; ===========================================================================

 ; Only occupied slots can consume the final32-slot safety margin.
 ; Keep one scan pointer and enter the bounded path before that margin.
@makefirst:
        movem.l d0-d3,(a1)
        move.w #$0808,obHeight(a1)
        move.w d4,obX(a1)
        move.w d6,obY(a1)
		move.b	#$47,obColType(a1)
        ; Precomputed from the original sine/shift/mirror sequence.
        move.l (a3)+,obVelX(a1)
        ; Lost-ring horizontal velocity is immutable after construction.
        ; Keep its exact signed16.16 integration value in private scratch.
        move.l (a4)+,$30(a1)
        lea (v_lvlobjspace).w,a1
        tst.w d5
        bmi.s @zeroRing
        dbf d5,@scan
        bra.w @resetcounter
@zeroRing:
        subq.w #1,d5
        bra.w @slowscan
@scan:
        tst.l (a1)
        bne.s @occupied
@makerings:
        movem.l d0-d3,(a1)
        move.w #$0808,obHeight(a1)
        move.w d4,obX(a1)
        move.w d6,obY(a1)
		move.b	#$47,obColType(a1)
        ; Precomputed from the original sine/shift/mirror sequence.
        move.l (a3)+,obVelX(a1)
        ; Lost-ring horizontal velocity is immutable after construction.
        ; Keep its exact signed16.16 integration value in private scratch.
        move.l (a4)+,$30(a1)
        lea object_size(a1),a1
        dbf d5,@scan
        bra.w @resetcounter
@occupied:
        lea object_size(a1),a1
        cmpa.w #(v_objspace_end-32*object_size)&$FFFF,a1
        bcs.s @scan
@slowscan:
        cmpa.w #v_objspace_end&$FFFF,a1
        bhs.w @resetcounter
        tst.l (a1)
        bne.s @slowOccupied
@makeslow:
        movem.l d0-d3,(a1)
        move.w #$0808,obHeight(a1)
        move.w d4,obX(a1)
        move.w d6,obY(a1)
		move.b	#$47,obColType(a1)
        ; Precomputed from the original sine/shift/mirror sequence.
        move.l (a3)+,obVelX(a1)
        ; Lost-ring horizontal velocity is immutable after construction.
        ; Keep its exact signed16.16 integration value in private scratch.
        move.l (a4)+,$30(a1)
        lea object_size(a1),a1
        dbf d5,@slowscan
        bra.s @resetcounter
@slowOccupied:
        lea object_size(a1),a1
        bra.s @slowscan

@resetcounter:
		move.w	#0,(v_rings).w	; reset number of rings to zero
		move.b	#$80,(f_ringcount).w ; update ring counter
		move.b	#0,(v_lifecount).w
		sfx	sfx_RingLoss,0,0,0	; play ring loss sound

        bra.w RLoss_Bounce

RLoss_Collect:	; Routine 4
		addq.b	#2,obRoutine(a0)
		move.b	#0,obColType(a0)
		move.w	#(1)*$80,obPriority(a0)
		bsr.w	CollectRing

RLoss_Sparkle:	; Routine 6
		lea	(Ani_Ring).l,a1
		bsr.w	AnimateSprite
		bra.w	DisplaySprite
; ===========================================================================

RLoss_Delete:	; Routine 8
		bra.w	DeleteObject

        include "_inc/Generated Ring Loss Velocities.asm"


; Lost rings have a fixed eight-pixel radius and consume only d1. Use the
; ordinary floor solver unchanged, avoiding the unused angle return postlude.
RLoss_FloorDist:
        cmpi.b #2,(v_egg_encounter).w
        blo.s @ordinary
        jmp (CB_RingFloorDist).l
@ordinary:
        cmpi.b #id_MM,(v_zone).w
        bne.s @native
        jmp (MM_RingFloorDist).l
@native:
        move.w obX(a0),d3
        move.w obY(a0),d2
        addq.w #8,d2
        lea (v_anglebuffer).w,a4
        clr.b (a4)
        movea.w #$10,a3
        moveq #0,d6
        moveq #$D,d5
        jmp (FindFloorNative).l
