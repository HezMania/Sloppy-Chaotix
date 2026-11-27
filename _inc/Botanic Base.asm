        include "_inc/BBZ Art Frames.asm"
; Botanic Base Level 1. Terrain remains native; players and HUD use the 32X.
BBZ_Deform:
        clr.w (v_bgscreenposx).w
        clr.w (v_bgscreenposx_dup).w
        moveq #0,d0
        move.b (v_act).w,d0
        cmpi.w #4,d0
        bls.s @actReady
        moveq #0,d0
@actReady:
        lsl.w #3,d0
        lea (BBZ_BackgroundRatios).l,a0
        adda.w d0,a0
        moveq #0,d1
        move.w (v_screenposy).w,d1
        sub.w (a0)+,d1
        bcc.s @positiveY
        moveq #0,d1
@positiveY:
        mulu.w (a0)+,d1
        divu.w (a0)+,d1
        cmp.w (a0),d1
        bls.s @setY
        move.w (a0),d1
@setY:
        move.w (v_bgscreenposy).w,d2
        move.w d1,(v_bgscreenposy).w
        move.w d1,(v_bgscrposy_dup).w
        eor.w d1,d2
        btst #4,d2
        beq.s @scroll
        moveq #1,d3
        tst.w (v_scrshifty).w
        bpl.s @verticalFlag
        moveq #0,d3
@verticalFlag:
        bset d3,(v_bg1_scroll_flags).w
@scroll:
        jsr (CB_BBZCheckHScrollKey).l
        bne.s @generateScroll
        jmp (CB_BBZReuseHScroll).l
@generateScroll:
        move.w (v_screenposx).w,d0
        neg.w d0
        swap d0
        move.w (v_bgscreenposx).w,d0
        neg.w d0
        lea (v_bgscroll_buffer).w,a0
        clr.w (a0)
        ; Chaotix initializes its fractional scroll accumulators to zero at
        ; the stage's starting foreground camera X, not at world X=0.
        moveq #0,d2
        move.b (v_act).w,d2
        add.w d2,d2
        lea BBZ_ParallaxOrigins(pc),a2
        move.w (a2,d2.w),d2
        sub.w (v_screenposx).w,d2
        asr.w #1,d2
        move.w d2,12(a0)
        asr.w #1,d2
        move.w d2,10(a0)
        asr.w #1,d2
        move.w d2,8(a0)
        asr.w #1,d2
        move.w d2,6(a0)
        asr.w #1,d2
        move.w d2,4(a0)
        asr.w #1,d2
        move.w d2,2(a0)
        move.w (v_screenposx).w,d5
        move.w d5,d0
        neg.w d0
        swap d0
        lea (v_hscrolltablebuffer).w,a1
        move.w (v_bgscreenposy).w,d2
        move.w d2,d3
        andi.w #7,d3
        neg.w d3
        addq.w #8,d3
        lsr.w #3,d2
        lea (BBZ_Parallax).l,a2
        adda.w d2,a2
        ; One partial band, 27 whole bands, then the remaining edge lines.
        ; Keeping the common eight-line path branch-free saves native CPU time.
        move.w d3,d6
        subq.w #1,d3
        moveq #0,d2
        move.b (a2)+,d2
        move.w (a0,d2.w),d0
@firstLine:
        move.l d0,(a1)+
        dbf d3,@firstLine
        moveq #26,d7
@wholeBand:
        moveq #0,d2
        move.b (a2)+,d2
        move.w (a0,d2.w),d0
        rept 8
        move.l d0,(a1)+
        endr
        dbf d7,@wholeBand
        moveq #8,d3
        sub.w d6,d3
        beq.s @scrollDone
        subq.w #1,d3
        moveq #0,d2
        move.b (a2)+,d2
        move.w (a0,d2.w),d0
@lastLine:
        move.l d0,(a1)+
        dbf d3,@lastLine
@scrollDone:
        jmp (CB_BBZPublishHScrollKey).l
BBZ_ParallaxOrigins: dc.w 80,80,48,128,48
BBZ_BackgroundRatios:
        dc.w $A0,3,32,384
        dc.w $A0,12,75,384
        dc.w $160,12,89,384
        dc.w $160,12,89,384
        dc.w $160,12,89,384

; Native scenery uses Chaotix's source scripts and the imported tile remap.
; Run during the existing VBlank bus window, before terrain row uploads.
BBZ_AnimateEarly:
        cmpi.b #3,(v_egg_encounter).w
        beq.w @customArena
        cmpi.b #5,(v_egg_encounter).w
        beq.w @customArena
        cmpi.b #7,(v_egg_encounter).w
        beq.w @customArena
        cmpi.b #id_BBZ,(v_zone).w
        beq.w BBZ_AnimateTerrainEarly
        cmpi.b #id_WORLD,(v_zone).w
        bne.s @notWorld
        jmp (World_AnimateEarly).l
@notWorld:
        cmpi.b #id_ISL,(v_zone).w
        bne.s @notIsland
        jmp (Island_AnimateEarly).l
@notIsland:
        cmpi.b #id_CTZ,(v_zone).w
        bne.s @notCTTZ
        jmp (CTTZ_AnimateEarly).l
@notCTTZ:
        cmpi.b #id_MM,(v_zone).w
        bne.s @notMarina
        jmp (MM_AnimateEarly).l
@notMarina:
        cmpi.b #id_AA,(v_zone).w
        bne.s @notArena
        jmp (AA_AnimateEarly).l
@notArena:
        cmpi.b #id_SSZ,(v_zone).w
        bne.s @notSpeedSlider
        jmp (SSZ_AnimateEarly).l
@notSpeedSlider:
@customArena:
        rts
BBZ_AnimateTerrainEarly:
        tst.w (f_pause).w
        bne.s @done
        move.l a5,-(sp)
        jsr (BBZZ_Redraw).l
        moveq #1,d4
        moveq #1,d5
        bsr.s BBZ_AnimateGroups
        movea.l (sp)+,a5
@done:
        rts
BBZ_Animate:
        moveq #0,d4
        moveq #0,d5
BBZ_AnimateGroups:
        moveq #0,d0
        move.b (v_act).w,d0
        cmpi.w #4,d0
        bls.s @levelReady
        moveq #0,d0
@levelReady:
        lsl.w #2,d0
        lea BBZ_AnimationLevels(pc),a3
        movea.l (a3,d0.w),a3
        lea (v_lani0_frame).w,a2
        moveq #3,d7
@group:
        movea.l (a3)+,a4
        subq.b #1,1(a2)
        bgt.s @nextGroup
        moveq #0,d2
        move.b (a2),d2
        move.w (a4)+,d3
        cmp.w d3,d2
        blo.s @stepReady
        moveq #0,d2
        clr.b (a2)
@stepReady:
        move.b (a4,d2.w),1(a2)
        addq.b #1,(a2)
        addq.w #1,d3
        andi.w #$FFFE,d3
        adda.w d3,a4
        lsl.w #2,d2
        movea.l (a4,d2.w),a5
        move.w (a5)+,d6
        bmi.s @nextGroup
@run:
        tst.w d5
        bne.s @busOwned
        stopZ80
        waitZ80
        moveq #1,d5
@busOwned:
        movea.l (a5)+,a0
        move.w (a5)+,d2
        move.w (a5)+,d1
        addq.w #1,d1
        lsl.w #5,d1
        move.l a5,-(sp)
        jsr (BBZ_UploadArt).l
        movea.l (sp)+,a5
        dbf d6,@run
@nextGroup:
        addq.w #2,a2
        dbf d7,@group
        tst.w d4
        bne.s @animationDone
        tst.w d5
        beq.s @animationDone
        startZ80
@animationDone:
        rts
BBZ_AnimationLevels:
        dc.l BBZ_AnimationLevel1,BBZ_AnimationLevel2,BBZ_AnimationLevel3,BBZ_AnimationLevel4,BBZ_AnimationLevel5

 ; Keep the complete repeating width valid when a new background row enters.
BBZ_DrawBackground:
        bclr #0,(a2)
        beq.s @bottom
        moveq #-16,d4
        bsr.s BBZ_DrawBackgroundRow
@bottom:
        bclr #1,(a2)
        beq.s @done
        move.w #224,d4
        bsr.s BBZ_DrawBackgroundRow
@done:
        rts
BBZ_DrawBackgroundRow:
        move.w d4,-(sp)
        moveq #0,d5
        jsr (Calc_VRAM_Pos).l
        move.w (sp)+,d4
        moveq #0,d5
        moveq #31,d6
        jmp (BBZ_StreamTileRow).l

; The source placements use cardinal springs. Retain the source launch
; strengths, then execute the shared S1 spring and partner handling.
; Canonical placement Object $04. Each zone retains its existing art/subtypes.
BBZSpring:
        cmpi.b #id_TTZ,(v_zone).w
        bne.s @notLegacyTower
        move.l #TTZSpring,(a0)
        jmp (TTZSpring).l
@notLegacyTower:
        cmpi.b #id_GHZ,(v_zone).w
        bne.s @notGreenHill
        move.l #Springs,(a0)
        jmp (Springs).l
@notGreenHill:
        cmpi.b #id_ISL,(v_zone).w
        bne.s @notIsland
        jmp (IslandSpring).l
@notIsland:
        cmpi.b #id_CTZ,(v_zone).w
        bne.s @notCTTZSpring
        jmp (CTTZSpring).l
@notCTTZSpring:
        cmpi.b #id_MM,(v_zone).w
        bne.s @notMarinaSpring
        jmp (MMSpring).l
@notMarinaSpring:
        cmpi.b #id_AA,(v_zone).w
        bne.s @notArenaSpring
        jmp (AASpring).l
@notArenaSpring:
        cmpi.b #id_SSZ,(v_zone).w
        bne.s @botanicSpring
        jmp (SSZSpring).l
@botanicSpring:
        moveq #0,d0
        move.b obSubtype(a0),d0
        move.w #-$C00,d2
        cmpi.b #8,d0
        bne.s @strong
        move.w #-$A00,d2
        move.b #2,obSubtype(a0)
        bra.s @init
@strong:
        cmpi.b #$10,d0
        bne.s @direction
        move.w #-$F00,d2
@direction:
        clr.b obSubtype(a0)
        cmpi.b #3,d0
        bne.s @init
        move.b #$10,obSubtype(a0)
@init:
        move.w d2,-(sp)
        jsr (Spring_Main).l
        move.w (sp)+,spring_pow(a0)
        move.l #Springs,(a0)
        jmp (Springs).l

BBZ_InitObject:
        move.b #2,obRoutine(a0)
        if Hybrid32X
        move.b #$44,obRender(a0)
        else
        move.b #4,obRender(a0)
        endc
        move.l #Map_BBZObjects,obMap(a0)
        clr.w obGfx(a0)
        move.w #3*$80,obPriority(a0)
        move.w obY(a0),$30(a0)
        rts

; Source day gates open when subtype bit 0 matches time-of-day bit 1.
; This alternates morning/evening and day/night permissions.
BBZGate:
        tst.b obRoutine(a0)
        bne.s @update
        bsr.w BBZ_InitObject
        move.b #32,obActWid(a0)
@update:
        move.w (v_bbz_time).w,d0
        lsr.w #1,d0
        move.b obSubtype(a0),d1
        eor.b d1,d0
        btst #0,d0
        bne.s @solid
        lea (v_player).w,a1
        bsr.w BBZ_GateRange
        bne.s @open
        btst #0,(v_playermode+1).w
        beq.s @close
        lea (v_tails).w,a1
        bsr.w BBZ_GateRange
        bne.s @open
@close:
        tst.w $34(a0)
        beq.s @frame
        subq.w #1,$34(a0)
        bra.s @frame
@open:
        cmpi.w #7,$34(a0)
        bhs.s @frame
        addq.w #1,$34(a0)
        bra.s @frame
@solid:
        addi.w #32,obY(a0)
        moveq #27,d1
        moveq #32,d2
        moveq #33,d3
        move.w obX(a0),d4
        jsr (SolidObject).l
        subi.w #32,obY(a0)
@frame:
        move.b $35(a0),obFrame(a0)
        jmp BBZ_Display
BBZ_GateRange:
        move.w obX(a1),d0
        sub.w obX(a0),d0
        addi.w #48,d0
        cmpi.w #96,d0
        bhs.s @outside
        move.w obY(a1),d0
        sub.w $30(a0),d0
        addi.w #32,d0
        cmpi.w #160,d0
        bhs.s @outside
        moveq #1,d0
        rts
@outside:
        moveq #0,d0
        rts

BBZPlatform:
        tst.b obRoutine(a0)
        bne.s @update
        bsr.w BBZ_InitObject
        move.b #BBZ_Frame_Platform,obFrame(a0)
        move.b #64,obActWid(a0)
@update:
        cmpi.b #4,obRoutine(a0)
        beq.w BBZ_Unload
        moveq #75,d1
        moveq #16,d2
        moveq #17,d3
        move.w obX(a0),d4
        jsr (SolidObject).l
        tst.w $34(a0)
        bne.s @count
        bsr.w BBZ_Standing
        beq.s @draw
        move.w #60,$34(a0)
@count:
        subq.w #1,$34(a0)
        bne.s @draw
        move.b #4,obRoutine(a0)
        lea (v_player).w,a1
        bsr.w BBZ_Detach
        lea (v_tails).w,a1
        bsr.w BBZ_Detach
        clr.b obSolid(a0)
        bclr #3,obStatus(a0)
        if Hybrid32X
        bsr.w BBZ_PlatformBreak
        endc
        sfx sfx_WallSmash,0,0,0
        bra.w BBZ_Unload
@draw:
        bra.w BBZ_Display

        if Hybrid32X
; The parent retains its placement identity until it leaves the activation
; area. Debris has no collision/respawn ownership and uses resident 32X art.
BBZ_PlatformBreak:
        moveq #0,d6
        lea (v_lvlobjspace).w,a1
@piece:
        ; Keep scanning forward through the pool for the whole breakup.
        ; Dense BBZ scenes must not rescan occupied slots sixteen times.
        cmpa.w #v_objspace_end&$FFFF,a1
        bhs.w @done
        tst.l (a1)
        beq.s @free
        lea object_size(a1),a1
        bra.s @piece
@free:
        move.l #Map_BBZZoneObjects,obMap(a1)
        move.b #$44,obRender(a1)
        move.w #3*$80,obPriority(a1)
        move.b #8,obActWid(a1)
        move.b obStatus(a0),obStatus(a1)
        andi.b #3,obStatus(a1)
        move.w d6,d0
        addi.w #BBZZ_PlatformPiece0,d0
        move.b d0,obFrame(a1)
        move.w d6,d2
        andi.w #7,d2
        lsl.w #4,d2
        subi.w #56,d2
        moveq #-9,d3
        btst #3,d6
        beq.s @top
        moveq #9,d3
@top:
        btst #0,obStatus(a0)
        beq.s @xReady
        neg.w d2
@xReady:
        btst #1,obStatus(a0)
        beq.s @yReady
        neg.w d3
@yReady:
        move.w d2,d0
        add.w obX(a0),d0
        move.w d0,obX(a1)
        move.w d3,d0
        add.w obY(a0),d0
        move.w d0,obY(a1)
        asl.w #2,d2
        move.w d2,obVelX(a1)
        asl.w #3,d3
        subi.w #$180,d3
        move.w d3,obVelY(a1)
        move.w #96,$34(a1)
        move.l #BBZ_PlatformPiece,(a1)
        lea object_size(a1),a1
        addq.w #1,d6
        cmpi.w #16,d6
        blo.w @piece
@done:
        rts

BBZ_PlatformPiece:
        subq.w #1,$34(a0)
        beq.w DeleteObject
        jsr (SpeedToPos).l
        addi.w #$18,obVelY(a0)
        move.w obY(a0),d0
        sub.w (v_screenposy).w,d0
        cmpi.w #240,d0
        bge.w DeleteObject
        jmp (Mars_QueueBBZPiece).l
        endc

 ; Source 0118 is a walk-through foreground wall, not a solid switch.
BBZSwitch:
BBZFadeWall:
        tst.b obRoutine(a0)
        bne.s @update
        bsr.w BBZ_InitObject
        move.b #64,obActWid(a0)
@update:
        move.b #BBZ_Frame_Wall,obFrame(a0)
        lea (v_player).w,a1
        bsr.s BBZ_WallRange
        bne.s @fade
        btst #0,(v_playermode+1).w
        beq.s @draw
        lea (v_tails).w,a1
        bsr.s BBZ_WallRange
        beq.s @draw
@fade:
        move.b #BBZ_Frame_WallFade,obFrame(a0)
        moveq #0,d0
        cmpi.w #$800,obX(a0)
        blo.s @flag
        moveq #1,d0
        cmpi.w #$8C0,obX(a0)
        beq.s @flag
        moveq #2,d0
@flag:
        bset d0,(v_bbz_effects+6).w
@draw:
        bra.w BBZ_Display
BBZ_WallRange:
        moveq #0,d1
        move.b obWidth(a1),d1
        addi.w #40,d1
        move.w obX(a1),d0
        sub.w obX(a0),d0
        add.w d1,d0
        add.w d1,d1
        cmp.w d1,d0
        bhs.s @outside
        moveq #0,d1
        move.b obHeight(a1),d1
        addi.w #32,d1
        move.w obY(a1),d0
        sub.w obY(a0),d0
        add.w d1,d0
        add.w d1,d1
        cmp.w d1,d0
        bhs.s @outside
        moveq #1,d0
        rts
@outside:
        moveq #0,d0
        rts

BBZ_Standing:
        lea (v_player).w,a1
        bsr.s BBZ_OnObject
        bne.s @done
        btst #0,(v_playermode+1).w
        beq.s @none
        lea (v_tails).w,a1
        bra.s BBZ_OnObject
@none:
        moveq #0,d0
@done:
        rts
BBZ_OnObject:
        btst #3,obStatus(a1)
        beq.s @none
        move.w a0,d0
        subi.w #v_objspace&$FFFF,d0
        andi.l #$FFFF,d0
        divu.w #object_size,d0
        cmp.b $41(a1),d0
        bne.s @none
        moveq #1,d0
        rts
@none:
        moveq #0,d0
        rts
BBZ_Detach:
        bsr.s BBZ_OnObject
        beq.s @done
        bclr #3,obStatus(a1)
        bset #1,obStatus(a1)
@done:
        rts
BBZ_Display:
        bsr.w BBZ_QueueArt
        jsr (DisplaySprite).l
BBZ_Unload:
        out_of_range.s @delete
        rts
@delete:
        jmp (DeleteObject).l


; Per-type art banks are shared only by placements that cannot be on screen
; together in BBZ1. Static wall/ball/icon art remains resident throughout.
BBZ_LevelInit:
        lea (v_bbz_gfx).w,a1
        moveq #7,d0
@clear:
        move.l #-1,(a1)+
        dbf d0,@clear
        lea (v_bbz_effects).w,a1
        moveq #7,d0
@effects:
        clr.l (a1)+
        dbf d0,@effects
        clr.w (v_bbz_redraw).w
        rts

BBZ_QueueArt:
        if Hybrid32X
        rts ; original-color artwork is resident in the SH-2 stage bank
        endc
        moveq #0,d0
        move.b obFrame(a0),d0
        cmpi.w #BBZ_FrameCount,d0
        bhs.w @done
        lea (BBZ_FrameCache).l,a1
        move.b (a1,d0.w),d1
        bmi.w @done
        andi.w #$FF,d1
        lsl.w #3,d1
        lea (v_bbz_gfx).w,a2
        adda.w d1,a2
        cmp.w (a2),d0
        beq.s @done
        lsl.w #3,d0
        lea (BBZ_FrameBounds).l,a1
        adda.w d0,a1
        move.w obX(a0),d2
        sub.w (v_screenposx).w,d2
        move.w d2,d3
        add.w 4(a1),d3
        ble.s @done
        add.w (a1),d2
        cmpi.w #320,d2
        bge.s @done
        move.w obY(a0),d2
        sub.w (v_screenposy).w,d2
        move.w d2,d3
        add.w 6(a1),d3
        ble.s @done
        add.w 2(a1),d2
        cmpi.w #224,d2
        bge.s @done
        lsr.w #3,d0
        move.w d0,2(a2)
@done:
        rts

BBZ_VBlankObjects:
        if Hybrid32X
        rts ; original-color artwork is resident in the SH-2 stage bank
        endc
        cmpi.b #id_BBZ,(v_zone).w
        bne.w @done
        move.b (v_gamemode).w,d0
        andi.b #$7F,d0
        cmpi.b #id_Level,d0
        bne.w @done
        lea (v_bbz_gfx).w,a2
        moveq #3,d7
@cache:
        move.w 2(a2),d4
        bmi.s @next
        cmp.w (a2),d4
        beq.s @clear
        move.w d4,d0
        lsl.w #3,d0
        lea (BBZ_FrameDMA).l,a1
        adda.w d0,a1
        movea.l (a1)+,a0
        move.w (a1)+,d1
        move.w (a1)+,d2
        bsr.s BBZ_UploadArt
        move.w d4,(a2)
@clear:
        move.w #-1,2(a2)
@next:
        lea 8(a2),a2
        dbf d7,@cache
@done:
        rts

; Variable-length ROM -> VRAM DMA, used only inside the existing VBlank/Z80
; bus-owned upload window. a0 source, d1 byte count, d2 VRAM destination.
BBZ_UploadArt:
        jsr (CBMD_TryVRAM).l
        beq.s @captured
        lea (vdp_control_port).l,a5
        lsr.w #1,d1
        move.w d1,d0
        andi.w #$FF,d0
        ori.w #$9300,d0
        move.w d0,(a5)
        lsr.w #8,d1
        ori.w #$9400,d1
        move.w d1,(a5)
        if Hybrid32X
        move.l a0,d0
        jsr (Mars_DMAPhysicalD0).l
        move.l d0,d3
        else
        move.l a0,d3
        endc
        lsr.l #1,d3
        moveq #0,d0
        move.b d3,d0
        ori.w #$9500,d0
        move.w d0,(a5)
        lsr.l #8,d3
        moveq #0,d0
        move.b d3,d0
        ori.w #$9600,d0
        move.w d0,(a5)
        lsr.l #8,d3
        andi.w #$7F,d3
        ori.w #$9700,d3
        move.w d3,(a5)
        move.w d2,d0
        andi.w #$3FFF,d0
        ori.w #$4000,d0
        move.w d0,(a5)
        rol.w #2,d2
        andi.w #3,d2
        ori.w #$80,d2
        move.w d2,(v_vdp_buffer2).w
        if Hybrid32X
        cmpi.w #$9770,d3 ; E00000..FFFFFF are the native RAM mirrors
        bhs.s @ramTrigger
        jsr (Mars_ROMDMATrigger).l
        rts
@ramTrigger:
        endc
        move.w (v_vdp_buffer2).w,(a5)
@captured:
        rts

; Spiked botanical ball: continuous +/-128 patrol, alternating sixty-update
; vulnerable/armoured phases, with the source five-leaf burst every other attack.
BBZSpikeBall:
        tst.b obRoutine(a0)
        bne.s @update
        bsr.w BBZ_InitObject
        move.w obX(a0),$30(a0)
        move.b #24,obActWid(a0)
        move.b #16,obHeight(a0)
        move.b #16,obWidth(a0)
        move.b #6,obColType(a0)
        move.w #60,$34(a0)
        move.w #$100,obVelX(a0)
        move.w (v_player+obX).w,d0
        cmp.w obX(a0),d0
        bge.s @update
        neg.w obVelX(a0)
@update:
        jsr (SpeedToPos).l
        move.w obX(a0),d0
        sub.w $30(a0),d0
        cmpi.w #128,d0
        bge.s @turn
        cmpi.w #-128,d0
        bgt.s @phase
@turn:
        neg.w obVelX(a0)
        bchg #0,obStatus(a0)
@phase:
        subq.w #1,$34(a0)
        bne.s @frame
        move.w #60,$34(a0)
        eori.b #1,$36(a0)
        tst.b $36(a0)
        beq.s @frame
        addq.b #1,$37(a0)
        btst #0,$37(a0)
        bne.s @frame
        bsr.w BBZ_LeafBurst
@frame:
        move.b #BBZ_Frame_Ball0,obFrame(a0)
        move.b #6,obColType(a0)
        tst.b $36(a0)
        beq.s @draw
        move.b #BBZ_Frame_Ball1,obFrame(a0)
        move.b #$86,obColType(a0)
@draw:
        bra.w BBZ_Display

BBZ_LeafBurst:
        move.l d7,-(sp)
        moveq #4,d7
@leaf:
        movem.l d7/a0,-(sp)
        jsr (FindFreeObj).l
        movem.l (sp)+,d7/a0
        bne.s @next
        move.l #BBZLeaf,(a1)
        move.w obX(a0),obX(a1)
        move.w obY(a0),obY(a1)
        lea @speeds(pc),a3
        move.w d7,d0
        lsl.w #2,d0
        move.w (a3,d0.w),obVelX(a1)
        move.w 2(a3,d0.w),obVelY(a1)
@next:
        dbf d7,@leaf
        move.l (sp)+,d7
        rts
@speeds: dc.w $80,-$80,$80,-$C0,-$80,-$F0,-$C0,-$100,-$E0,-$40
BBZLeaf:
        tst.b obRoutine(a0)
        bne.s @update
        bsr.w BBZ_InitObject
        move.b #4,obActWid(a0)
        move.w #90,$34(a0)
@update:
        jsr (SpeedToPos).l
        move.b #BBZ_Frame_Ball2,obFrame(a0)
        btst #2,$35(a0)
        beq.s @life
        move.b #BBZ_Frame_Ball3,obFrame(a0)
@life:
        subq.w #1,$34(a0)
        beq.s @delete
        bra.w BBZ_Display
@delete:
        jmp (DeleteObject).l

; Flower machine: wakes when approached, traverses its original +/-128 range
; at one pixel/update, and pauses for thirty updates at either end.
BBZFlower:
        tst.b obRoutine(a0)
        bne.s @update
        bsr.w BBZ_InitObject
        move.w obX(a0),$30(a0)
        move.b #32,obActWid(a0)
        move.b #6,obColType(a0)
        move.b #2,$3A(a0)
@update:
        moveq #0,d0
        move.b $36(a0),d0
        add.w d0,d0
        move.w @states(pc,d0.w),d0
        jsr @states(pc,d0.w)
        addq.w #1,$38(a0)
        moveq #0,d0
        move.w $38(a0),d0
        lsr.w #2,d0
        divu.w #3,d0
        swap d0
        moveq #0,d1
        move.b $3A(a0),d1
        mulu.w #3,d1
        add.w d1,d0
        addi.w #BBZ_Frame_Fly0,d0
        move.b d0,obFrame(a0)
        bra.w BBZ_Display
@states: dc.w @wait-@states,@right-@states,@pauseRight-@states,@left-@states,@pauseLeft-@states
@wait:
        move.w (v_player+obX).w,d0
        sub.w $30(a0),d0
        addi.w #128,d0
        cmpi.w #256,d0
        bhs.s @return
        move.b #1,$36(a0)
        move.w #$100,obVelX(a0)
@return:
        rts
@right:
        jsr (SpeedToPos).l
        move.w obX(a0),d0
        sub.w $30(a0),d0
        cmpi.w #128,d0
        blt.s @return
        move.b #2,$36(a0)
        move.b #1,$3A(a0)
        move.w #30,$34(a0)
        clr.w obVelX(a0)
        rts
@pauseRight:
        subq.w #1,$34(a0)
        bne.s @return
        move.b #3,$36(a0)
        move.w #-$100,obVelX(a0)
        rts
@left:
        jsr (SpeedToPos).l
        move.w obX(a0),d0
        sub.w $30(a0),d0
        cmpi.w #-128,d0
        bgt.s @return
        move.b #4,$36(a0)
        move.b #2,$3A(a0)
        move.w #30,$34(a0)
        clr.w obVelX(a0)
        rts
@pauseLeft:
        subq.w #1,$34(a0)
        bne.s @return
        move.b #1,$36(a0)
        move.w #$100,obVelX(a0)
        rts

; Boxing robot: four extend/retract cycles, one-pixel motion during retraction,
; then the original three-frame turn before reversing direction.
BBZPunchBot:
        tst.b obRoutine(a0)
        bne.s @update
        bsr.w BBZ_InitObject
        move.b #6,obColType(a0)
        move.b #64,obActWid(a0)
        move.w #-1,$3A(a0)
        move.w #2,$36(a0)
        jsr (FindFreeObj).l
        bne.s @update
        move.l #BBZPunchFist,(a1)
        move.l a0,$40(a1)
        move.l a1,$40(a0)
@update:
        move.l $40(a0),d0
        beq.s @animation
        movea.l d0,a1
        cmpi.l #ExplosionItem,(a1)
        beq.w @delete
@animation:
        subq.w #1,$36(a0)
        bne.w @frame
        cmpi.b #4,$38(a0)
        bhs.s @turn
        move.w #2,$36(a0)
        addq.w #1,$34(a0)
        cmpi.w #22,$34(a0)
        blo.s @frame
        clr.w $34(a0)
        addq.b #1,$38(a0)
        cmpi.b #4,$38(a0)
        blo.s @frame
        move.w #8,$36(a0)
        move.w #22,$34(a0)
        bra.s @frame
@turn:
        move.w #8,$36(a0)
        addq.w #1,$34(a0)
        cmpi.w #25,$34(a0)
        blo.s @frame
        clr.w $34(a0)
        clr.b $38(a0)
        neg.w $3A(a0)
        bchg #0,obStatus(a0)
        move.w #2,$36(a0)
@frame:
        move.w $34(a0),d0
        cmpi.b #4,$38(a0)
        bhs.s @pose
        cmpi.w #11,d0
        blo.s @pose
        moveq #21,d1
        sub.w d0,d1
        move.w d1,d0
        move.w $3A(a0),d1
        add.w d1,obX(a0)
@pose:
        addi.w #BBZ_Frame_Punch0,d0
        move.b d0,obFrame(a0)
        bra.w BBZ_Display
@delete:
        jmp (DeleteObject).l
BBZPunchFist:
        movea.l $40(a0),a1
        cmpi.l #BBZPunchBot,(a1)
        bne.s @delete
        move.w obX(a1),d0
        tst.w $3A(a1)
        bmi.s @left
        addi.w #50,d0
        bra.s @position
@left:
        subi.w #50,d0
@position:
        move.w d0,obX(a0)
        move.w obY(a1),obY(a0)
        move.l #Map_BBZEmpty,obMap(a0)
        move.b #4,obRender(a0)
        move.b #6,obColType(a0)
        move.b #16,obActWid(a0)
        move.w #3*$80,obPriority(a0)
        jsr (DisplaySprite).l
        bra.w BBZ_Unload
@delete:
        jmp (DeleteObject).l
Map_BBZEmpty: dc.w @empty-Map_BBZEmpty
@empty: dc.b 0
        even

; The common S1 monitor and rising contents object are reused. Only the
; Chaotix-specific effects (10-13) are handled here.
BBZ_MonitorEffect:
        cmpi.b #10,obAnim(a0) ; actual Chaotix blue-ring monitor subtype
        bne.s @otherMonitor
        jmp (BlueRing_Activate).l
@otherMonitor:
        cmpi.b #id_BBZ,(v_zone).w
        blo.w @done
        move.b obAnim(a0),d0
        cmpi.b #11,d0
        beq.w BBZ_ChangeCharacter
        cmpi.b #12,d0
        beq.s @grow
        cmpi.b #13,d0
        beq.w BBZ_SwapPositions
        cmpi.b #14,d0
        beq.w @shrink
@done:
        rts
@shrink:
        jmp (AA_ShrinkEffect).l
@grow:
        cmpi.b #id_AA,(v_zone).w
        blo.w @growReady
        jmp (AA_GrowEffect).l
@growReady:
        addi.w #1200,(v_bbz_effects).w
        sfx sfx_Shield,0,0,0
        rts

BBZ_RecallTails:
        btst #0,(v_playermode+1).w
        beq.s @done
        lea (v_tails).w,a1
        move.w (v_player+obX).w,obX(a1)
        subi.w #24,obX(a1)
        move.w (v_player+obY).w,obY(a1)
        subi.w #32,obY(a1)
        clr.w obVelX(a1)
        clr.w obVelY(a1)
        clr.w obInertia(a1)
        move.b #2,obRoutine(a1)
        move.b #2,obStatus(a1)
        clr.b $33(a1)
        clr.b obAnim(a1)
        move.b #-1,obNextAni(a1)
        move.w #90,flashtime(a1)
        lea (v_tailscpu).w,a1
        moveq #3,d0
@clear:
        clr.l (a1)+
        dbf d0,@clear
@done:
        sfx sfx_Shield,0,0,0
        rts
BBZ_SwapPositions:
        btst #0,(v_playermode+1).w
        beq.s @done
        move.l (v_player+obX).w,d0
        move.l (v_tails+obX).w,(v_player+obX).w
        move.l d0,(v_tails+obX).w
        move.l (v_player+obY).w,d0
        move.l (v_tails+obY).w,(v_player+obY).w
        move.l d0,(v_tails+obY).w
        bset #1,(v_player+obStatus).w
        bset #1,(v_tails+obStatus).w
        bclr #3,(v_player+obStatus).w
        bclr #3,(v_tails+obStatus).w
@done:
        sfx sfx_Shield,0,0,0
        rts

; Only Sonic and Tails are available in this framework. The character-changing
; monitor switches control to Tails, or restores the Sonic & Tails pairing.
BBZ_ChangeCharacter:
        movem.l d0-d7/a0-a6,-(sp)
        lea (v_tails).w,a1
        jsr (DeleteChild).l
        lea (v_tails_tail).w,a1
        jsr (DeleteChild).l
        lea (v_objspace+19*object_size).w,a1
        jsr (DeleteChild).l
        lea (v_player).w,a0
        tst.b obSubtype(a0)
        bne.s @sonic
        move.w #2,(v_playermode).w
        move.b #1,obSubtype(a0)
        move.b #15,obHeight(a0)
        addq.w #4,obY(a0)
        bra.s @map
@sonic:
        move.w #1,(v_playermode).w
        clr.b obSubtype(a0)
        move.b #19,obHeight(a0)
        subq.w #4,obY(a0)
        move.l #TailsFollower,(v_tails).w
        move.w obX(a0),(v_tails+obX).w
        subi.w #32,(v_tails+obX).w
        move.w obY(a0),(v_tails+obY).w
        move.l #SpinDust,(v_objspace+19*object_size).w
        move.b #1,(v_objspace+19*object_size+obSubtype).w
@map:
        clr.b (v_bbz_effects+2).w
        move.l #TailsTail,(v_tails_tail).w
        move.b #9,obWidth(a0)
        clr.b obAnim(a0)
        move.b #-1,obNextAni(a0)
        bclr #2,obStatus(a0)
        bclr #3,obStatus(a0)
        bset #1,obStatus(a0)
        jsr (Player_RestoreMap).l
        lea (v_tailscpu).w,a1
        moveq #15,d0
@cpu:
        clr.l (a1)+
        dbf d0,@cpu
        movem.l (sp)+,d0-d7/a0-a6
        sfx sfx_Shield,0,0,0
        rts

; Grow lasts the source 1200 updates. Physics radii and rendering use the same
; active flag. Grounded transitions retain the feet position.
BBZ_PlayerEffects:
        cmpi.b #id_AA,(v_zone).w
        blo.w @legacyEffects
        tst.w (v_aa_effects+14).w
        bne.w @aaEffects
        tst.b (v_aa_effects+16).w
        beq.w @legacyEffects
@aaEffects:
        jmp (AA_PlayerEffects).l
@legacyEffects:
        tst.w (v_debuguse).w
        bne.w @done
        cmpi.b #6,obRoutine(a0)
        blo.s @timer
        clr.w (v_bbz_effects).w
@timer:
        tst.w (v_bbz_effects).w
        beq.s @expire
        subq.w #1,(v_bbz_effects).w
        beq.s @expire
        tst.b (v_bbz_effects+2).w
        bne.s @done
        movem.l d0-d1,-(sp)
        moveq #0,d0
        move.b obHeight(a0),d0
        move.b d0,(v_bbz_effects+3).w
        add.b d0,obHeight(a0)
        move.b obWidth(a0),d1
        add.b d1,obWidth(a0)
        btst #1,obStatus(a0)
        bne.s @grown
        sub.w d0,obY(a0)
@grown:
        move.b #1,(v_bbz_effects+2).w
        movem.l (sp)+,d0-d1
        rts
@expire:
        tst.b (v_bbz_effects+2).w
        beq.s @done
        movem.l d0-d1,-(sp)
        moveq #0,d0
        move.b obHeight(a0),d0
        lsr.w #1,d0
        move.b d0,obHeight(a0)
        move.b obWidth(a0),d1
        lsr.b #1,d1
        move.b d1,obWidth(a0)
        btst #1,obStatus(a0)
        bne.s @normal
        add.w d0,obY(a0)
@normal:
        clr.b (v_bbz_effects+2).w
        movem.l (sp)+,d0-d1
@done:
        rts

; Called after the shared roll/stand transition applied its normal Y offset.
; Add the second half of that offset and double the new radii for a grown actor.
BBZ_ScaleNewRadius:
        cmpi.b #id_AA,(v_zone).w
        blo.w @legacyRadius
        tst.b (v_aa_effects+16).w
        beq.w @legacyRadius
        jmp (AA_ScaleNewRadius).l
@legacyRadius:
        cmpi.b #id_BBZ,(v_zone).w
        blo.s @done
        cmpa.w #v_player,a0
        bne.s @done
        tst.b (v_bbz_effects+2).w
        beq.s @done
        movem.l d0-d1,-(sp)
        moveq #0,d0
        move.b obHeight(a0),d0
        cmpi.w #19,d0
        bhi.s @restore
        moveq #0,d1
        move.b (v_bbz_effects+3).w,d1
        sub.w d0,d1
        add.w d1,obY(a0)
        move.b d0,(v_bbz_effects+3).w
        add.b d0,obHeight(a0)
        move.b obWidth(a0),d1
        add.b d1,obWidth(a0)
@restore:
        movem.l (sp)+,d0-d1
@done:
        rts

; Source ring groups share a persistent state byte, while each child executes
; the existing S1 Rings handler. This avoids overflowing the 255-state list.
BBZRingGroup:
        moveq #0,d0
        bra.s BBZ_MakeRingGroup
BBZRingGroup16:
        moveq #16,d0
BBZ_MakeRingGroup:
        movem.l d2-d7/a2-a4,-(sp)
        moveq #0,d3
        move.b obSubtype(a0),d3
        andi.w #15,d3
        add.w d0,d3
        lsl.w #4,d3
        lea (BBZ_RingOffsets).l,a4
        adda.w d3,a4
        moveq #0,d0
        move.b obRespawnNo(a0),d0
        lea (v_objstate+2).w,a2
        adda.w d0,a2
        move.b (a2),d4
        bclr #7,(a2)
        moveq #0,d5
        move.b obSubtype(a0),d5
        lsr.w #4,d5
        moveq #1,d6
        moveq #3,d7
@ring:
        move.w (a4)+,d2
        move.w (a4)+,d3
        lsr.w #1,d5
        bcc.s @next
        btst d6,d4
        bne.s @next
        jsr (FindFreeObj).l
        bne.s @next
        move.l #RingsRegular,(a1)
        move.b #2,obRoutine(a1)
        add.w obX(a0),d2
        add.w obY(a0),d3
        move.w d2,obX(a1)
        move.w d3,obY(a1)
        move.w obX(a0),$36(a1)
        move.w obY(a0),$3A(a1)
        move.b #1,$3C(a1)
        move.l #Map_Ring,obMap(a1)
        move.w #$27B2,obGfx(a1)
        if Hybrid32X
        move.b #$44,obRender(a1)
        else
        move.b #4,obRender(a1)
        endc
        move.w #2*$80,obPriority(a1)
        move.b #$47,obColType(a1)
        move.b #8,obActWid(a1)
        move.b obRespawnNo(a0),obRespawnNo(a1)
        move.w respawn_addr(a0),respawn_addr(a1)
        move.b d6,$38(a1)
@next:
        addq.w #1,d6
        dbf d7,@ring
        movem.l (sp)+,d2-d7/a2-a4
        jmp (DeleteObject).l

        include "_inc/BBZ Tile Rows.asm"
        include "_inc/BBZ Stream Tile Row.asm"

        include "_inc/BBZ Stream Tile Column.asm"


        include "_inc/BBZ Object Loading.asm"
