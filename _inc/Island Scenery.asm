; Original opening background and water-color programs. Registry9FE0..FFFF is separate.
Island_StageFlagsD equ v_island_scrollstate+188
Island_GetScenery:
 moveq #0,d0
 move.b (v_act).w,d0
 lsl.w #5,d0
 lea (Island_SceneryRecords).l,a6
 adda.w d0,a6
 rts
Island_LoadAnimationAtlas:
 ; Original opening has no native animated-tile atlas. Initialize once after layout.
 movem.l d0/a0,-(sp)
 clr.b (v_island_atlas_ready).w
 bclr #0,(v_island_scenery+6).w
 lea ($FFFF9FE0).w,a0
 moveq #7,d0
@registry:
 clr.l (a0)+
 dbf d0,@registry
 move.b #1,(v_island_atlas_ready).w
 movem.l (sp)+,d0/a0
 rts
Island_AnimateEarly:
 rts
Island_Deform:
 bsr.w Island_GetScenery
 lea (v_island_scrollstate).w,a3
 btst #0,(v_island_scenery+6).w
 bne.s @initialized
 bset #0,(v_island_scenery+6).w
 movea.l a3,a0
 moveq #47,d0
@clear:
 clr.l (a0)+
 dbf d0,@clear
 move.w (v_screenposx).w,88(a3)
 lea (v_pal_buffer).w,a0
 moveq #11,d0
@pal:
 clr.l (a0)+
 dbf d0,@pal
 tst.b (v_lastlamp).w
 bne.s @initialized
 move.w (a6),(v_bgscreenposx).w
 move.w 2(a6),(v_bgscreenposy).w
@initialized:
 moveq #0,d0
 move.w 88(a3),d0
 sub.w (v_screenposx).w,d0
 move.w (v_screenposx).w,88(a3)
 tst.w d0
 beq.s @vertical
 swap d0
 asr.l #5,d0
 move.l d0,d1
 movea.l a3,a0
 moveq #17,d7
@camera:
 add.l d0,(a0)+
 add.l d1,d0
 dbf d7,@camera
 sub.l d1,d0
 add.l d0,(a0)+
 add.l d1,d0
 add.l d0,(a0)+
 add.l d1,d0
 add.l d0,(a0)+
 add.l d1,d0
 add.l d1,d0
 add.l d0,(a0)+
@vertical:
 moveq #0,d0
 move.w (v_screenposy).w,d0
 divu.w 4(a6),d0
 move.w (v_bgscreenposy).w,d2
 sub.w d2,d0
 cmpi.w #16,d0
 ble.s @lower
 moveq #16,d0
@lower:
 cmpi.w #-16,d0
 bge.s @move
 moveq #-16,d0
@move:
 add.w d2,d0
 move.w d0,(v_bgscreenposy).w
 move.w d0,(v_bgscrposy_dup).w
 move.w d2,d1
 eor.w d0,d1
 btst #4,d1
 beq.s @raster
 sub.w d0,d2
 bset #1,(v_bg1_scroll_flags).w
 tst.w d2
 bmi.s @raster
 bclr #1,(v_bg1_scroll_flags).w
 bset #0,(v_bg1_scroll_flags).w
@raster:
 movea.l 8(a6),a0
 move.w (v_bgscreenposy).w,d3
 move.w d3,d2
 lsr.w #3,d2
 add.w d2,d2
 adda.w d2,a0
 andi.w #7,d3
 bra.w Island_FillRaster
Island_FillRaster:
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
 lea (Island_RasterFine).l,a2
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
 lea (Island_RasterFine).l,a2
 adda.w d2,a2
@fineRow:
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 dbf d6,@fineRow
 rts



Island_PaletteCycle:
 cmpi.b #4,(v_act).w
 blo.s @active
 btst #3,(Island_StageFlagsD).w
 bne.s @done
@active:
 bsr.w Island_GetScenery
 movea.l 12(a6),a0
 bra.w Island_ApplyPalette
@done:rts
Island_ApplyPalette:
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
        move.w (a0)+,d6
        subq.w #1,d6
        bmi.w @done
        lea (v_pal_dry).w,a1
        lea (v_pal_buffer).w,a3
@color:
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
        move.w (a0)+,d3
        movea.l (a0)+,a2
        if Hybrid32X
        jsr (Mars_UnmapA0).l
        jsr (Mars_MapA2).l
        endc
        moveq #0,d0
        moveq #0,d1
        move.b 1(a3),d0
        move.b (a3),d1
        lsl.w #2,d1
        subq.b #1,d0
        bgt.s @write
        beq.s @advance
        moveq #0,d1
        move.w 2(a2),d0
        move.b #4,2(a3)
        bra.s @write
@advance:
        moveq #0,d2
        move.b 2(a3),d2
        ext.w d2
        add.w d2,d1
        bge.s @read
        move.b #4,2(a3)
        addq.w #8,d1
@read:
        move.w 2(a2,d1.w),d0
        move.w (a2,d1.w),d2
        cmpi.w #$FFFF,d2
        bne.s @pingpong
        moveq #0,d1
        move.w 2(a2),d0
        bra.s @write
@pingpong:
        cmpi.w #$FFFE,d2
        bne.s @write
        move.b #$FC,2(a3)
        subq.w #8,d1
        move.w 2(a2,d1.w),d0
@write:
        move.w (a2,d1.w),(a1,d3.w)
        move.b d0,1(a3)
        asr.w #2,d1
        move.b d1,(a3)
        addq.w #3,a3
        dbf d6,@color
@done:
        rts
