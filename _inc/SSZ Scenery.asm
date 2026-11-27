; Original Speed Slider raster, palette and tile programs. Native VDP ownership:
; CRAM lines 0/1 change with height; line 2 cycle slots $4C-$56. 32X colors
; are independently owned by its resident object bank. Scroll RAM is 224 bytes.
SSZ_GetScenery:
        moveq #0,d0
        move.b (v_act).w,d0
        lsl.w #8,d0
        move.w (v_ssz_time).w,d1
        andi.w #6,d1
        lsl.w #5,d1
        add.w d1,d0
        lea (SSZ_SceneryRecords).l,a6
        adda.w d0,a6
        rts
SSZ_Deform:
        bsr.w SSZ_GetScenery
        lea (v_ssz_scrollstate).w,a3
        tst.w 200(a3)
        bne.s @initialized
        move.w (a6),196(a3)
        move.w #1,200(a3)
        move.w #$FFFF,(v_ssz_scenery+6).w
        lea (v_pal_buffer).w,a0
        moveq #11,d0
@clearPaletteCursors:
        clr.l (a0)+
        dbf d0,@clearPaletteCursors
@initialized:
        move.w 196(a3),d7
        sub.w (v_screenposx).w,d7
        move.w (v_screenposx).w,196(a3)
        tst.w d7
        beq.s @cameraDone
        bsr.w SSZ_UpdateCameraScroll
@cameraDone:
        move.w (v_framecount).w,d0
        cmp.w 198(a3),d0
        beq.s @noTick
        move.w d0,198(a3)
        bsr.w SSZ_UpdateAutoScroll
        addq.l #1,(v_ssz_scenery).w
@noTick:
        moveq #0,d0
        move.w (v_screenposy).w,d0
        cmp.w 2(a6),d0
        bhs.s @highY
        mulu.w 6(a6),d0
        divu.w 8(a6),d0
        bra.s @clamp
@highY:
        sub.w 2(a6),d0
        mulu.w 10(a6),d0
        divu.w 12(a6),d0
        add.w 4(a6),d0
@clamp:
        cmp.w 14(a6),d0
        bls.s @yOkay
        move.w 14(a6),d0
@yOkay:
        move.w (v_bgscreenposy).w,d2
        move.w d0,(v_bgscreenposy).w
        move.w d0,(v_bgscrposy_dup).w
        move.w d2,d1
        eor.w d0,d1
        btst #4,d1
        beq.s @flagsDone
        sub.w d0,d2
        bset #1,(v_bg1_scroll_flags).w
        tst.w d2
        bmi.s @flagsDone
        bclr #1,(v_bg1_scroll_flags).w
        bset #0,(v_bg1_scroll_flags).w
@flagsDone:
        clr.w (v_bgscreenposx).w
        moveq #0,d7
        move.w (v_screenposx).w,d0
        cmp.w 16(a6),d0
        bls.s @state
        moveq #1,d7
@state:
        cmp.w (v_ssz_scenery+6).w,d7
        beq.s @stateReady
        move.w d7,(v_ssz_scenery+6).w
        movem.l d7/a3/a6,-(sp)
        bsr.w SSZ_VariantOffset
        add.w d0,d0
        lsl.w #2,d7
        add.w d7,d0
        lea (SSZ_BackgroundStates).l,a0
        movea.l (a0,d0.w),a0
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
        move.w (a0)+,d6
        subq.w #1,d6
        lea (v_lvllayout+$A).w,a1
@patchRow:
        movea.l a1,a2
        movea.w (a1),a2
        move.l (a0)+,(a2)
        addq.w #4,a1
        dbf d6,@patchRow
        move.b #16,(v_ssz_scenery+$1C).w
        movem.l (sp)+,d7/a3/a6
@stateReady:
        lsl.w #2,d7
        movea.l 24(a6,d7.w),a0
        move.w (v_bgscreenposy).w,d3
        move.w d3,d2
        lsr.w #3,d2
        add.w d2,d2
        adda.w d2,a0
        andi.w #7,d3
        bsr.w SSZ_FillRaster
@rasterDone:
        move.w (v_ssz_scenery+6).w,d7
        lsl.w #2,d7
        movea.l 48(a6,d7.w),a0
        move.w (a0)+,d7
        subq.w #1,d7
        bmi.s @done
@wave:
        move.w (a0),d4
        sub.w (v_bgscreenposy).w,d4
        move.w 2(a0),d5
        sub.w (v_bgscreenposy).w,d5
        tst.w d4
        bpl.s @top
        moveq #0,d4
@top:
        cmpi.w #224,d5
        ble.s @bottom
        move.w #224,d5
@bottom:
        sub.w d4,d5
        ble.s @nextWave
        move.w 4(a0),d2
        add.w d2,d2
        lea 192(a3),a4
        move.w (a4,d2.w),d3
        move.w 10(a0),d0
        add.w d0,(a4,d2.w)
        lea (v_hscrolltablebuffer+2).w,a1
        lsl.w #2,d4
        adda.w d4,a1
        lea (SSZ_WaveSine).l,a2
        move.w 6(a0),d0
        subq.w #2,d0
        lsl.w #8,d0
        adda.w d0,a2
        subq.w #1,d5
@waveLine:
        move.w d3,d2
        andi.w #$FF,d2
        move.b (a2,d2.w),d0
        ext.w d0
        add.w d0,(a1)
        addq.w #4,a1
        sub.w 8(a0),d3
        dbf d5,@waveLine
@nextWave:
        lea 12(a0),a0
        dbf d7,@wave
@done:
        rts
; Split viewport edges once; common full bands write eight exact scanlines.
SSZ_FillRaster:
 lea (v_hscrolltablebuffer).w,a1
 move.w (v_screenposx).w,d0
 neg.w d0
 swap d0
 move.w d3,d4
 beq.s @noFirst
 moveq #8,d6
 sub.w d4,d6
 bsr.w @partial
 addq.w #2,a0
 moveq #26,d7
 bra.s @full
@noFirst:
 moveq #27,d7
@full:
 move.w (a0)+,d2
 bmi.s @fineFull
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 bra.s @next
@fineFull:
 andi.w #$7FFF,d2
 lea (SSZ_RasterFine).l,a2
 adda.w d2,a2
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
@next:
 dbf d7,@full
 tst.w d4
 beq.s @done
 moveq #0,d3
 move.w d4,d6
 bsr.s @partial
@done:
 rts
@partial:
 subq.w #1,d6
 move.w (a0),d2
 bmi.s @finePartial
 move.w (a3,d2.w),d0
@partialRow:
 move.l d0,(a1)+
 dbf d6,@partialRow
 rts
@finePartial:
 andi.w #$7FFF,d2
 add.w d3,d2
 lea (SSZ_RasterFine).l,a2
 adda.w d2,a2
@fineRow:
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 dbf d6,@fineRow
 rts

        include "_inc/SSZ Auto Scroll.asm"

SSZ_PaletteCycle:
        ; PaletteCycle has no preserved-register arguments in the level loop.
        bsr.w SSZ_GetScenery
        move.w (v_ssz_scenery+6).w,d0
        andi.w #1,d0
        lsl.w #2,d0
        movea.l 40(a6,d0.w),a0
        move.w (v_bgscreenposy).w,d2
@findRegion:
        move.w (a0)+,d0
        move.w (a0)+,d1
        tst.w d0
        bmi.s @region
        cmp.w d0,d2
        bhs.s @findRegion
@region:
        lea (SSZ_PaletteRegionPointers).l,a4
        add.w d1,d1
        adda.w d1,a4
        tst.w (v_ssz_scenery+$14).w
        beq.s @loadRegion
        cmp.w (v_ssz_scenery+$A).w,d1
        beq.s @regionReady
@loadRegion:
        move.w #1,(v_ssz_scenery+$14).w
        move.w d1,(v_ssz_scenery+$A).w
        move.l (v_ssz_scenery).w,(v_ssz_scenery+$10).w
        clr.l (v_pal_buffer+12).w
        clr.l (v_pal_buffer+16).w
        clr.l (v_pal_buffer+20).w
        clr.l (v_pal_buffer+24).w
        clr.l (v_pal_buffer+28).w
        clr.l (v_pal_buffer+36).w
        movea.l (a4),a0
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
        lea (v_pal_dry).w,a1
        moveq #15,d0
@base:
        move.l (a0)+,(a1)+
        dbf d0,@base
@regionReady:
        moveq #0,d7
        move.w (v_screenposx).w,d0
        cmp.w 18(a6),d0
        blo.s @area
        cmp.w 20(a6),d0
        bhs.s @area
        moveq #4,d7
@area:
        cmp.w (v_ssz_scenery+8).w,d7
        beq.s @areaReady
        move.w d7,(v_ssz_scenery+8).w
        move.l (v_ssz_scenery).w,(v_ssz_scenery+$C).w
        clr.l (v_pal_buffer).w
        clr.l (v_pal_buffer+4).w
        clr.l (v_pal_buffer+8).w
        clr.l (v_pal_buffer+32).w
@areaReady:
        movea.l 32(a6,d7.w),a0
        move.l (v_ssz_scenery).w,d7
        sub.l (v_ssz_scenery+$C).w,d7
        lea (v_pal_buffer).w,a3
        lea (v_pal_buffer+32).w,a5
        bsr.w SSZ_ApplyPalette
        movea.l 4(a4),a0
        move.l a0,d0
        beq.s @done
        move.l (v_ssz_scenery).w,d7
        sub.l (v_ssz_scenery+$10).w,d7
        lea (v_pal_buffer+12).w,a3
        lea (v_pal_buffer+36).w,a5
        bsr.w SSZ_ApplyPalette
@done:
        rts
SSZ_ApplyPalette:
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
        move.l d7,d5
        sub.l (a5),d5
        move.l d7,(a5)
        move.w (a0)+,d6
        subq.w #1,d6
        bmi.w @done
        lea (v_pal_dry).w,a1
        moveq #-1,d4
@color:
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
        move.w (a0)+,d3
        moveq #0,d1
        move.w (a0)+,d1
        movea.l (a0)+,a2
        if Hybrid32X
        jsr (Mars_UnmapA0).l
        jsr (Mars_MapA2).l
        endc
        cmp.w d4,d1
        beq.s @cachedCursor
        move.w d1,d4
        moveq #0,d0
        move.w (a3),d0
        add.l d5,d0
@wrap:
        cmp.l d1,d0
        blo.s @cursorReady
        sub.l d1,d0
        bra.s @wrap
@cursorReady:
        move.w d0,d2
@cachedCursor:
        move.w d2,d0
        move.w d0,(a3)+
        add.w d0,d0
        move.w (a2,d0.w),(a1,d3.w)
        dbf d6,@color
@done:
        rts
SSZ_AnimateEarly:
        cmpi.b #$C,(v_gamemode).w
        bne.w @done
        tst.w (f_pause).w
        bne.w @done
        move.w (v_framecount).w,d0
        cmp.w (v_ssz_scenery+$18).w,d0
        beq.w @done
        move.w d0,(v_ssz_scenery+$18).w
        ; VBlank already saves the interrupted register set. Its following
        ; CRAM transfer reloads a5; LoadTilesAsYouMove reloads a5/a6 as well.
        bsr.w SSZ_VariantOffset
        lea (SSZ_AnimationSets).l,a0
        movea.l (a0,d0.w),a6
        move.w (a6)+,d7
        subq.w #1,d7
        lea (v_lani0_frame).w,a5
@group:
        movea.l (a6)+,a4
        subq.b #1,1(a5)
        bpl.s @next
        move.w 2(a4),d0
        subq.w #1,d0
        move.b d0,1(a5)
        moveq #0,d0
        move.b (a5),d0
        cmp.w (a4),d0
        blo.s @pose
        moveq #0,d0
@pose:
        move.w d0,d1
        addq.w #1,d0
        move.b d0,(a5)
        lsl.w #2,d1
        movea.l 4(a4,d1.w),a4
        move.w (a4)+,d6
        subq.w #1,d6
        bmi.s @next
@tile:
        movea.l (a4)+,a0
        move.w (a4)+,d2
        move.w (a4)+,d1
        ; The DMA helper only clobbers d0-d3/a5. Preserve the timer cursor.
        move.l a5,-(sp)
        bsr.w SSZ_UploadTerrainRow
        movea.l (sp)+,a5
        dbf d6,@tile
@next:
        addq.w #2,a5
        dbf d7,@group
@done:
        rts
