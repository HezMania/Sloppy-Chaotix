; ---------------------------------------------------------------------------
; Palette cycling routine loading subroutine
; ---------------------------------------------------------------------------

; ||||||||||||||| S U B	R O U T	I N E |||||||||||||||||||||||||||||||||||||||


PaletteCycle:
        cmpi.b #3,(v_egg_encounter).w
        beq.s @customArena
        cmpi.b #5,(v_egg_encounter).w
        beq.s @customArena
        cmpi.b #7,(v_egg_encounter).w
        beq.s @customArena
		moveq	#0,d2
		moveq	#0,d0
		move.b	(v_zone).w,d0	; get level number
		add.w	d0,d0
		move.w	PCycle_Index(pc,d0.w),d0
		jmp	PCycle_Index(pc,d0.w) ; jump to relevant palette routine
@customArena:
        rts ; dedicated arenas use their own imported/source boss palettes
; End of function PaletteCycle

; ===========================================================================
; ---------------------------------------------------------------------------
; Palette cycling routines
; ---------------------------------------------------------------------------
PCycle_Index:	dc.w PCycle_TTZ-PCycle_Index
		dc.w PCycle_GHZ-PCycle_Index
		dc.w PCycle_BBZ-PCycle_Index
        dc.w PCycle_SSZ-PCycle_Index
        dc.w PCycle_AA-PCycle_Index
        dc.w PCycle_MM-PCycle_Index
        dc.w PCycle_CTTZ-PCycle_Index
        dc.w PCycle_Island-PCycle_Index
        dc.w PCycle_World-PCycle_Index
		zonewarning PCycle_Index,2

PCycle_CTTZ:
        jmp (CTTZ_PaletteCycle).l
PCycle_Island:
        jmp (Island_PaletteCycle).l
PCycle_World:
        jmp (World_PaletteCycle).l
PCycle_MM:
        jsr (MM_PaletteCycle).l
        jmp (Water_UpdateDisplay).l
PCycle_AA:
        jmp (AA_PaletteCycle).l
PCycle_SSZ:
        jmp (SSZ_PaletteCycle).l

PCycle_TTZ:
		rts

PCycle_GHZ:
		lea	(Pal_GHZCyc).l,a0

PCycGHZ_Go:
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
		subq.w	#1,(v_pcyc_time).w ; decrement timer
		bpl.s	PCycGHZ_Skip	; if time remains, branch

		move.w	#5,(v_pcyc_time).w ; reset timer to 5 frames
		move.w	(v_pcyc_num).w,d0 ; get cycle number
		addq.w	#1,(v_pcyc_num).w ; increment cycle number
		andi.w	#3,d0		; if cycle > 3, reset to 0
		lsl.w	#3,d0
		lea	(v_pal_dry+$50).w,a1
		move.l	(a0,d0.w),(a1)+
		move.l	4(a0,d0.w),(a1)	; copy palette data to RAM

PCycGHZ_Skip:
		rts	
; End of function PCycle_GHZ


; ||||||||||||||| S U B	R O U T	I N E |||||||||||||||||||||||||||||||||||||||




; Terrain is rendered by the Mega Drive VDP, including the waterfalls.
; Only its three waterfall colors are cycled; 32X player/object colors are separate.
PCycle_BBZ:
        move.w (v_bbz_time).w,d0
        andi.w #6,d0
        lea BBZ_WaterfallTimes(pc),a0
        adda.w (a0,d0.w),a0
        lea (v_pal_buffer).w,a2
        moveq #2,d3
@color:
        move.w (a0)+,d0
        move.w (a0)+,d1
        move.w (a2),d2
        cmp.w d1,d2
        blo.s @phase
        moveq #0,d2
@phase:
        add.w d2,d2
        lea (v_pal_dry).w,a1
        move.w (a0,d2.w),(a1,d0.w)
        lsr.w #1,d2
        addq.w #1,d2
        move.w d2,(a2)+
        add.w d1,d1
        adda.w d1,a0
        dbf d3,@color
        rts
        include "_inc/BBZ Waterfall Data.asm"
