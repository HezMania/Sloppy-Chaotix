; Original World Entrance native background. 9F20..9F9F belongs to scenery.
World_Weather equ v_world_scrollstate+56
World_StageFlagsD equ v_world_scrollstate+130
World_StageFlagsC equ v_world_scrollstate+131
World_PaletteZone equ v_world_scrollstate+51
; Remaining scenery bytes own the native plane-B cache, not object RAM.
World_BGLastX equ v_world_scrollstate+66
World_BGValid equ v_world_scrollstate+68
World_BGRestoreRows equ v_world_scrollstate+70
World_BGNoShadow equ v_world_scrollstate+72
; Native raster reuse keys live in the existing scenery-owned 128-byte block.
World_RasterValid equ v_world_scrollstate+74
World_RasterCamera equ v_world_scrollstate+76
World_RasterAuto equ v_world_scrollstate+78
World_RasterSource equ v_world_scrollstate+80
World_RasterPartial equ v_world_scrollstate+84
World_GetMusic:
 jmp (World_MusicChoice).l
World_GetScenery:
 move.w (v_world_time).w,d0
 andi.w #6,d0
 add.w d0,d0
 lea (World_SceneryRecords).l,a6
 movea.l (a6,d0.w),a6
 rts
World_LoadAnimationAtlas:
 movem.l d0-d7/a0-a6,-(sp)
 bclr #0,(v_world_scenery+6).w
 lea ($FFFF9FA0).w,a0
 moveq #23,d0
@clear:
 clr.l (a0)+
 dbf d0,@clear
 move.b #1,(v_world_atlas_ready).w
 jsr (World_InitObjects).l
 bsr.w World_LoadStartPalette
 movem.l (sp)+,d0-d7/a0-a6
 rts
World_LoadStartPalette:
 ; The original enters atcamera0. A direct return must fade into the native
 ; palette of its actual camera region, without advancing any palette clock.
 bsr.w World_GetScenery
 move.w (v_screenposx).w,d0
 lea (@thresholds).l,a0
 moveq #0,d2
@region:
 move.w (a0)+,d1
 bmi.s @selected
 cmp.w d1,d0
 blo.s @selected
 addq.w #1,d2
 bra.s @region
@selected:
 lsl.w #6,d2
 movea.l 28(a6),a0
 adda.w d2,a0
 lea (v_pal_dry_dup).w,a1
 moveq #15,d7
@copy:
 move.l (a0)+,(a1)+
 dbf d7,@copy
 rts
@thresholds: dc.w $180,$4C0,$900,$1010,$FFFF
World_AnimateEarly:
 rts
World_Deform:
 bsr.w World_GetScenery
 lea (v_world_scrollstate).w,a3
 btst #0,(v_world_scenery+6).w
 bne.s @initialized
 bset #0,(v_world_scenery+6).w
 movea.l a3,a0
 moveq #31,d0
@clear:
 clr.l (a0)+
 dbf d0,@clear
 lea (World_InitialAccumulators).l,a1
 movea.l a3,a0
 moveq #10,d0
@seed:
 move.l (a1)+,(a0)+
 dbf d0,@seed
 ; The original hub always initializes its camera at0. A direct engine return
 ; applies the first camera displacement through the ordinary source update.
 clr.w 48(a3)
 move.b #$FF,51(a3)
 move.b #$FF,56(a3)
 move.b #$FF,58(a3)
 tst.b (v_world_atlas_ready).w
 bne.s @flagsReady
 clr.b (World_StageFlagsD).w
 clr.b (World_StageFlagsC).w
@flagsReady:
 lea (v_pal_buffer).w,a0
 moveq #11,d0
@palclear:
 clr.l (a0)+
 dbf d0,@palclear
@initialized:
 move.w #$8C81,d0
 tst.b (World_BGNoShadow).w
 bne.s @mode
 cmpi.w #6,(v_world_time).w
 bhs.s @shadow
 cmpi.w #$130,(v_screenposx).w
 blo.s @mode
@shadow:
 move.w #$8C89,d0
@mode:
 jsr (CBMD_WorldMode).l
 moveq #0,d0
 move.w (v_screenposx).w,d0
 lea (@thresholds).l,a0
 moveq #0,d2
@segment:
 move.w (a0)+,d1
 bmi.s @selected
 cmp.w d1,d0
 bls.s @selected
 addq.w #1,d2
 bra.s @segment
@selected:
 move.b d2,50(a3)
 move.w d2,d1
 andi.w #1,d1
 bne.s @movingBG
 lsr.w #1,d2
 lsl.w #8,d2
 add.w d2,d2
 bra.s @BG
@movingBG:
 lsr.w #1,d2
 add.w d2,d2
 lea (@origins).l,a0
 sub.w (a0,d2.w),d0
 move.w d0,d2
@BG:
 move.w (v_bgscreenposx).w,d1
 move.w d2,(v_bgscreenposx).w
 move.w d2,(v_bgscreenposx_dup).w
 move.w d2,64(a3)
 neg.w 64(a3)
 eor.w d2,d1
 btst #4,d1
 beq.s @parallax
 bset #3,(v_bg1_scroll_flags).w
 cmp.w 60(a3),d2
 bhi.s @parallax
 bclr #3,(v_bg1_scroll_flags).w
 bset #2,(v_bg1_scroll_flags).w
@parallax:
 move.w d2,60(a3)
 ; Source camera positions keep advancing while a roulette/controller freezes
 ; the scroll output. Bits5/7 override that freeze in the original program.
 btst #4,(World_StageFlagsD).w
 beq.s @update
 btst #5,(World_StageFlagsD).w
 bne.s @update
 btst #7,(World_StageFlagsD).w
 bne.s @update
 ; A manually started launch must redraw even when this hub visit began
 ; solo (the retail partner-present override bit5 is then still clear).
 jsr (World_LaunchCameraStep).l
 cmpi.w #16,d3
 beq.s @update
 move.w (v_screenposx).w,48(a3)
 rts
@update:
 moveq #0,d0
 move.w 48(a3),d0
 sub.w (v_screenposx).w,d0
 move.w (v_screenposx).w,48(a3)
 tst.w d0
 beq.s @auto
 swap d0
 asr.l #4,d0
 move.l d0,d1
 add.l d1,d0
 move.l d0,d2
 add.l d0,(a3)
 add.l d1,d0
 move.l d0,d3
 add.l d0,4(a3)
 add.l d2,d0
 add.l d2,d0
 add.l d0,8(a3)
 add.l d1,d0
 add.l d0,12(a3)
 add.l d2,d0
 add.l d0,16(a3)
 add.l d1,d0
 add.l d0,20(a3)
 add.l d2,d0
 add.l d0,24(a3)
 add.l d3,d0
 add.l d0,28(a3)
 cmpi.w #$4C0,(v_screenposx).w
 blo.s @before
 add.l d0,32(a3)
 add.l d3,d0
 bra.s @last
@before:
 add.l d3,d0
 add.l d0,32(a3)
@last:
 add.l d3,d0
 add.l d0,36(a3)
@auto:
 subi.l #$4000,40(a3)
 moveq #0,d0
 move.b 50(a3),d0
 lsl.w #2,d0
 movea.l (a6,d0.w),a0
 moveq #0,d3
 bra.w World_FillRaster
@thresholds: dc.w $185,$385,$740,$940,$C50,$E50,$FFFF
@origins: dc.w $185,$540,$850
World_PaletteCycle:
 bsr.w World_GetScenery
 lea (v_world_scrollstate).w,a3
 btst #3,(World_StageFlagsD).w
 bne.w @done
 move.w (v_screenposx).w,d0
 lea (@zones).l,a0
 moveq #0,d2
@zone:
 move.w (a0)+,d1
 bmi.s @haveZone
 cmp.w d1,d0
 blo.s @haveZone
 addq.w #1,d2
 bra.s @zone
@haveZone:
 cmp.b 51(a3),d2
 beq.s @lights
 move.b d2,51(a3)
 move.w d2,d1
 lsl.w #6,d1
 movea.l 28(a6),a0
 adda.w d1,a0
 lea (v_pal_dry).w,a1
 moveq #15,d7
@copy:
 move.l (a0)+,(a1)+
 dbf d7,@copy
@lights:
 move.w 54(a3),d2
 cmpi.w #$130,d0
 blo.s @fadeOut
 cmpi.w #$E00,d0
 bhs.s @fadeOut
 cmpi.w #64,d2
 bhs.s @program
 move.w d2,d1
 addq.w #2,54(a3)
 movea.l 32(a6),a2
 adda.w #64,a2
 bra.s @light
@fadeOut:
 tst.w d2
 beq.s @program
 subq.w #2,d2
 move.w d2,54(a3)
 move.w d2,d1
 movea.l 32(a6),a2
@light:
 lea (World_LightDestinations).l,a0
 move.w (a0,d1.w),d3
 move.w (a2,d1.w),d4
 lea (v_pal_dry).w,a0
 move.w d4,(a0,d3.w)
@program:
 moveq #0,d0
 cmpi.b #6,56(a3)
 bne.s @normal
 moveq #1,d0
 btst #7,(World_StageFlagsD).w
 beq.s @kind
 moveq #2,d0
@normal:
@kind:
 cmp.b 58(a3),d0
 beq.s @apply
 move.b d0,58(a3)
 clr.w 54(a3)
 lea (v_pal_buffer).w,a0
 moveq #11,d7
@reset:
 clr.l (a0)+
 dbf d7,@reset
@apply:
 lsl.w #2,d0
 movea.l 36(a6,d0.w),a0
 bra.w World_ApplyPalette
@done:
 rts
@zones: dc.w $180,$4C0,$900,$1010,$FFFF
World_FillRaster:
 ; Camera motion advances the parallax accumulators; only accumulator40
 ; advances independently, at quarter-pixel speed. Only retail Raster13
 ; references40: Raster14/15/16 need no refresh for that unused clock.
 ; Reuse the exact previous table
 ; while all integer inputs match. Fractional clocks continue above, and
 ; palette animation is independent. Initialization clears these keys.
 tst.b (World_RasterValid).w
 beq.s @rebuild
 cmpa.l (World_RasterSource).w,a0
 bne.s @rebuild
 move.w (v_screenposx).w,d0
 cmp.w (World_RasterCamera).w,d0
 bne.s @rebuild
 cmpa.l #World_Raster13,a0
 bne.s @sameAuto
 move.w 40(a3),d0
 cmp.w (World_RasterAuto).w,d0
 bne.s @rebuild
@sameAuto:
 cmp.w (World_RasterPartial).w,d3
 beq.w @done
@rebuild:
 st (World_RasterValid).w
 move.l a0,(World_RasterSource).w
 move.w (v_screenposx).w,(World_RasterCamera).w
 move.w 40(a3),(World_RasterAuto).w
 move.w d3,(World_RasterPartial).w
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
 lea (World_RasterFine).l,a2
 adda.w d2,a2
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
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
 lea (World_RasterFine).l,a2
 adda.w d2,a2
 moveq #0,d2
@fineRow:
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 dbf d6,@fineRow
 rts



World_ApplyPalette:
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

; Complete 512px cache: raster deformation can sample beyond the visible
; 320px window. A single rectangular-background vertical updater cannot
; advance these source sections. Repairs are bounded to one row per blank.
; A2 scroll flags, A3 committed BG camera, A4 background layout.
World_DrawBackground:
 jsr (BBZ_DrawBackground).l
 move.w (a3),d0
 tst.b (World_BGValid).w
 beq.s @first
 move.w d0,d1
 sub.w (World_BGLastX).w,d1
 cmpi.w #16,d1
 bgt.s @repair
 cmpi.w #-16,d1
 bge.s @remember
@repair:
 move.w #16,(World_BGRestoreRows).w
 bra.s @remember
@first:
 st (World_BGValid).w
@remember:
 move.w d0,(World_BGLastX).w
 tst.w (World_BGRestoreRows).w
 beq.s @left
 movem.l d0-d7/a0-a6,-(sp)
 moveq #0,d7
@row:
 moveq #16,d4
 sub.w (World_BGRestoreRows).w,d4
 lsl.w #4,d4
 moveq #0,d5
 moveq #31,d6
 move.w #$6000,d2
 jsr (World_StreamPackedRow).l
 subq.w #1,(World_BGRestoreRows).w
 beq.s @repaired
 dbf d7,@row
@repaired:
 movem.l (sp)+,d0-d7/a0-a6
 ; Keep frontier columns coherent if the camera moves during a repair.
@left:
 bclr #2,(a2)
 beq.s @right
 moveq #0,d4
 moveq #0,d5
 moveq #15,d6
 jsr (World_StreamPackedColumn).l
@right:
 bclr #3,(a2)
 beq.s @done
 moveq #0,d4
 move.w #496,d5
 moveq #15,d6
 jsr (World_StreamPackedColumn).l
@done:rts


