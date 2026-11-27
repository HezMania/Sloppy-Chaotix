; ---------------------------------------------------------------------------
; Subroutine to	load level boundaries and start	locations
; ---------------------------------------------------------------------------

; ||||||||||||||| S U B	R O U T	I N E |||||||||||||||||||||||||||||||||||||||


LevelSizeLoad:
		moveq	#0,d0
		move.b	d0,($FFFFF740).w
		move.b	d0,($FFFFF741).w
		move.b	d0,($FFFFF746).w
		move.b	d0,($FFFFF748).w
		move.b	d0,(v_dle_routine).w
        moveq #0,d0
        move.b (v_zone).w,d0
        lsl.w #2,d0
        add.b (v_act).w,d0
        lsl.w #2,d0
		move.w	d0,d1
		add.w	d0,d0
		add.w	d1,d0
		lea (LevelSizeArray).l,a0
        adda.w d0,a0 ; load level	boundaries
        cmpi.b #id_SSZ,(v_zone).w
        blo.w @boundsReady
        moveq #0,d0
        move.b (v_act).w,d0
        lsl.w #2,d0
        lea (SSZ_Bounds).l,a0
        cmpi.b #id_AA,(v_zone).w
        bne.s @selectMMa0
        lea (AA_Bounds).l,a0
@selectMMa0:
        cmpi.b #id_MM,(v_zone).w
        bne.s @mma0Ready
        lea (MM_Bounds).l,a0
@mma0Ready:
        cmpi.b #id_CTZ,(v_zone).w
        bne.s @cttzBoundsReady
        lea (CTTZ_Bounds).l,a0
@cttzBoundsReady:
        cmpi.b #id_ISL,(v_zone).w
        bne.s @islandBoundsReady
        lea (Island_Bounds).l,a0
@islandBoundsReady:
        cmpi.b #id_WORLD,(v_zone).w
        bne.s @worldBoundsReady
        lea (World_Bounds).l,a0
@worldBoundsReady:
@aaBoundsReady:
        movea.l (a0,d0.w),a0
@boundsReady:
        cmpi.w #$0204,(v_zone).w
        bne.s @boundsSelected
        lea (BBZ_FifthBounds).l,a0
@boundsSelected:
        tst.b (v_egg_encounter).w
        beq.s @encounterBoundsReady
        cmpi.b #1,(v_egg_encounter).w
        bne.s @otherBossBounds
        lea (EB_Bounds).l,a0
        bra.s @encounterBoundsReady
@otherBossBounds:
        jsr (CB_GetBounds).l
@encounterBoundsReady:
		move.w	(a0)+,d0
		move.w	d0,($FFFFF730).w
		move.l	(a0)+,d0
		move.l	d0,(v_limitleft2).w
		move.l	d0,(v_limitleft1).w
		move.l	(a0)+,d0
		move.l	d0,(v_limittop2).w
		move.l	d0,(v_limittop1).w
		move.w	(v_limitleft2).w,d0
		addi.w	#$240,d0
		move.w	d0,(v_limitleft3).w
		move.w	#$1010,($FFFFF74A).w
		move.w	(a0)+,d0
		move.w	d0,(v_lookshift).w
		bra.w	LevSz_ChkLamp
; ===========================================================================
; ---------------------------------------------------------------------------
; Level size array
; ---------------------------------------------------------------------------
LevelSizeArray:
		dc.w $0004,$0000,$06C0,$0000,$0F20,$0060
		dc.w $0004,$0000,$06C0,$0000,$0F20,$0060
		dc.w $0004,$0000,$06C0,$0000,$0F20,$0060
		dc.w $0004,$0000,$06C0,$0000,$0F20,$0060
		; GHZ
		dc.w $0004, $0000, $24BF, $0000, $0300, $0060
		dc.w $0004, $0000, $1EBF, $0000, $0300, $0060
		dc.w $0004, $0000, $2960, $0000, $0300, $0060
		dc.w $0004, $0000, $2ABF, $0000, $0300, $0060
        dc.w $0004,$0000,$0FC0,$0000,$0800,$0060
        dc.w $0004,$0000,$0FC0,$0000,$0A00,$0060
        dc.w $0004,$0000,$0FC0,$0000,$0C80,$0060
        dc.w $0004,$0000,$0FC0,$0000,$0C80,$0060
        rept 4
        dc.w 4,0,$1BC0,0,$A20,$60
        endr
        rept 4
        dc.w 4,0,$1BC0,0,$1020,$60
        endr
        rept 4
        dc.w 4,0,$EC0,0,$F00,$60
        endr
		rept 4
        dc.w 4,0,$FC0,0,$1000,$60
        endr
        rept 4
        dc.w 4,0,$FC0,0,$1000,$60
        endr
        rept 4
        dc.w 4,0,$1EC0,0,0,$60
        endr
        zonewarning LevelSizeArray,$30
BBZ_FifthBounds: dc.w $0004,$0000,$0FC0,$0000,$0C80,$0060

LevSz_ChkLamp:
		tst.b	(v_lastlamp).w	; have any lampposts been hit?
		beq.s	LevSz_StartLoc	; if not, branch

		jsr	(Lamp_LoadInfo).l
		move.w	(v_player+obX).w,d1
		move.w	(v_player+obY).w,d0
		bra.w	LevSz_SkipStartPos
; ===========================================================================

LevSz_StartLoc:
        moveq #0,d0
        move.b (v_zone).w,d0
        lsl.w #2,d0
        add.b (v_act).w,d0
        lsl.w #2,d0
		lea (StartLocArray).l,a1
        adda.w d0,a1 ; load Sonic's start location
        cmpi.b #id_SSZ,(v_zone).w
        blo.s LevSz_SonicPos
        moveq #0,d0
        move.b (v_act).w,d0
        lsl.w #2,d0
        lea (SSZ_Starts).l,a1
        cmpi.b #id_AA,(v_zone).w
        bne.s @selectMMa1
        lea (AA_Starts).l,a1
@selectMMa1:
        cmpi.b #id_MM,(v_zone).w
        bne.s @mma1Ready
        lea (MM_Starts).l,a1
@mma1Ready:
        cmpi.b #id_CTZ,(v_zone).w
        bne.s @cttzStartsReady
        lea (CTTZ_Starts).l,a1
@cttzStartsReady:
        cmpi.b #id_ISL,(v_zone).w
        bne.s @islandStartsReady
        lea (Island_Starts).l,a1
@islandStartsReady:
        cmpi.b #id_WORLD,(v_zone).w
        bne.s @worldStartsReady
        lea (World_Starts).l,a1
@worldStartsReady:
@aaStartsReady:
        movea.l (a1,d0.w),a1
LevSz_SonicPos:
        cmpi.w #$0204,(v_zone).w
        bne.s @startSelected
        lea (StartLocArray+ZoneCount*$10).l,a1
@startSelected:
        tst.b (v_egg_encounter).w
        beq.s @encounterStartReady
        cmpi.b #1,(v_egg_encounter).w
        bne.s @otherBossStart
        lea (EB_Start).l,a1
        bra.s @encounterStartReady
@otherBossStart:
        jsr (CB_GetStart).l
@encounterStartReady:
		moveq	#0,d1
		move.w	(a1)+,d1
		move.w	d1,(v_player+obX).w ; set Sonic's position on x-axis
		moveq	#0,d0
		move.w	(a1),d0
		move.w	d0,(v_player+obY).w ; set Sonic's position on y-axis

        jsr (World_ApplyReturnSpawn).l
SetScreen:
	LevSz_SkipStartPos:
		subi.w	#160,d1		; is Sonic more than 160px from left edge?
		bcc.s	SetScr_WithinLeft ; if yes, branch
		moveq	#0,d1

	SetScr_WithinLeft:
		move.w	(v_limitright2).w,d2
		cmp.w	d2,d1		; is Sonic inside the right edge?
		bcs.s	SetScr_WithinRight ; if yes, branch
		move.w	d2,d1

	SetScr_WithinRight:
        ; Frame Selector's fixed room before uploading the first terrain.
        ; Its left-hand player start otherwise sits inside the camera dead zone.
        cmpi.b #6,(v_egg_encounter).w
        bne.s @selectorLeftReady
        cmp.w (v_limitleft2).w,d1
        bge.s @selectorLeftReady
        move.w (v_limitleft2).w,d1
@selectorLeftReady:
		move.w	d1,(v_screenposx).w ; set horizontal screen position

		subi.w	#96,d0		; is Sonic within 96px of upper edge?
		bcc.s	SetScr_WithinTop ; if yes, branch
		moveq	#0,d0

	SetScr_WithinTop:
		cmp.w	(v_limitbtm2).w,d0 ; is Sonic above the bottom edge?
		blt.s	SetScr_WithinBottom ; if yes, branch
		move.w	(v_limitbtm2).w,d0

	SetScr_WithinBottom:
		move.w	d0,(v_screenposy).w ; set vertical screen position
		bsr.w	BgScrollSpeed
		moveq	#0,d0
		move.b	(v_zone).w,d0
		lsl.b	#2,d0
        lea (LoopTileNums).l,a1
        move.l (a1,d0.w),(v_256loop1).w
		rts
; ===========================================================================
; ---------------------------------------------------------------------------
; Sonic start location array
; ---------------------------------------------------------------------------
StartLocArray:	include	"_inc\Start Location Array - Levels.asm"

; ---------------------------------------------------------------------------
; Which	256x256	tiles contain loops or roll-tunnels
; ---------------------------------------------------------------------------

LoopTileNums:
		dc.b 0,0,0,0

; 		loop	loop	tunnel	tunnel

	dc.b	$B5,	$7F,	$1F,	$20	; Green Hill
	dc.b 0,0,0,0
        dc.b 0,0,0,0
        dc.b 0,0,0,0
        dc.w 0,0
	dc.b 0,0,0,0
        dc.l 0
        dc.l 0
        zonewarning LoopTileNums,4
		even

; ---------------------------------------------------------------------------
; Subroutine to	set scroll speed of some backgrounds
; ---------------------------------------------------------------------------

; ||||||||||||||| S U B	R O U T	I N E |||||||||||||||||||||||||||||||||||||||


BgScrollSpeed:
		tst.b	(v_lastlamp).w
		bne.s	loc_6206
		move.w	d0,(v_bgscreenposy).w
		move.w	d0,(v_bg2screenposy).w
		move.w	d1,(v_bgscreenposx).w
		move.w	d1,(v_bg2screenposx).w
		move.w	d1,(v_bg3screenposx).w

loc_6206:
		moveq	#0,d2
		move.b	(v_zone).w,d2
		add.w	d2,d2
		move.w	BgScroll_Index(pc,d2.w),d2
		jmp	BgScroll_Index(pc,d2.w)
; End of function BgScrollSpeed

; ===========================================================================
BgScroll_Index:	dc.w BgScroll_TTZ-BgScroll_Index
		dc.w BgScroll_GHZ-BgScroll_Index
		dc.w BBZ_Deform-BgScroll_Index
        dc.w SSZ_BgScrollEntry-BgScroll_Index
        dc.w AA_BgScrollEntry-BgScroll_Index
        dc.w MM_BgScrollEntry-BgScroll_Index
		dc.w CTTZ_BgScrollEntry-BgScroll_Index
        dc.w Island_BgScrollEntry-BgScroll_Index
        dc.w World_BgScrollEntry-BgScroll_Index
        zonewarning BgScroll_Index,2

MM_BgScrollEntry:
        jmp (MM_Deform).l
AA_BgScrollEntry:
        jmp (AA_Deform).l
SSZ_BgScrollEntry:
        jmp (SSZ_Deform).l

BgScroll_GHZ:
		clr.l	(v_bgscreenposx).w
		clr.l	(v_bgscreenposy).w
		clr.l	(v_bg2screenposy).w
		clr.l	(v_bg3screenposy).w
		lea	($FFFFA800).w,a2
		clr.l	(a2)+
		clr.l	(a2)+
		clr.l	(a2)+
		rts
; ===========================================================================


BgScroll_TTZ:
		bra.w TTZ_Deform

CTTZ_BgScrollEntry:
        jmp (CTTZ_Deform).l
Island_BgScrollEntry:
        jmp (Island_Deform).l
World_BgScrollEntry:
        jmp (World_Deform).l
