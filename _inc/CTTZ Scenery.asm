; Original Chaotix Techno Tower native raster and palette controllers.
; Scrollstate: 49 longs, previous X196, tick198, initialized200,
; direction202, flags203/204, deleted animation205, zero raster word208.
CTTZ_Atlas equ $FFFF9000
CTTZ_Direction equ v_cttz_scrollstate+202
CTTZ_StageFlagsC equ v_cttz_scrollstate+203
CTTZ_StageFlagsD equ v_cttz_scrollstate+204
CTTZ_GetScenery:
 moveq #0,d0
 move.b (v_act).w,d0
 lsl.w #8,d0
 move.w (v_cttz_time).w,d1
 andi.w #6,d1
 lsl.w #5,d1
 add.w d1,d0
 lea (CTTZ_SceneryRecords).l,a6
 adda.w d0,a6
 rts
CTTZ_Deform:
 bsr.w CTTZ_GetScenery
 lea (v_cttz_scrollstate).w,a3
 btst #0,(v_cttz_scenery+6).w
 bne.w @initialized
 bset #0,(v_cttz_scenery+6).w
 movea.l a3,a0
 moveq #55,d0
@clear:
 clr.l (a0)+
 dbf d0,@clear
 move.b #1,(CTTZ_Direction).w
 move.w (v_screenposx).w,196(a3)
 move.w (v_framecount).w,198(a3)
 subq.w #1,198(a3)
 move.w #1,200(a3)
 lea (v_pal_buffer).w,a0
 moveq #11,d0
@clearPal:
 clr.l (a0)+
 dbf d0,@clearPal
 tst.b (v_lastlamp).w
 bne.s @seed
 move.w (a6),(v_bgscreenposx).w
 move.w 2(a6),(v_bgscreenposy).w
@seed:
 moveq #0,d0
 move.w (v_screenposx).w,d0
 subi.w #$790,d0
 ext.l d0
 muls.w #3,d0
 divs.w #$3B,d0
 neg.w d0
 swap d0
 move.l d0,d1
 asr.l #6,d1
 lea 128(a3),a0
 moveq #31,d7
@seedLoop:
 move.l d0,-(a0)
 sub.l d1,d0
 dbf d7,@seedLoop
@initialized:
 move.w 196(a3),d7
 sub.w (v_screenposx).w,d7
 move.w (v_screenposx).w,196(a3)
 move.w d7,d2
 ext.l d2
 swap d2
 clr.w d2
 tst.w d7
 beq.s @cameraDone
 move.l d2,d0
 asr.l #8,d0
 asr.l #2,d0
 move.l d0,d1
 asl.l #6,d0
 lea 4(a3),a0
 moveq #31,d7
@camera32:
 add.l d0,(a0)+
 add.l d1,d0
 dbf d7,@camera32
 add.l d0,(a3)
 asl.l #7,d1
 add.l d1,d0
 add.l d0,192(a3)
 add.l d1,d0
 lea 132(a3),a0
 moveq #9,d7
@camera10:
 add.l d0,(a0)+
 add.l d1,d0
 dbf d7,@camera10
 asr.l #4,d2
 add.l d2,172(a3)
 add.l d2,176(a3)
 add.l d2,180(a3)
 cmpi.w #6,(v_cttz_time).w
 bne.s @cameraDone
 add.l d2,184(a3)
 add.l d2,188(a3)
@cameraDone:
 move.w (v_framecount).w,d0
 cmp.w 198(a3),d0
 beq.s @autoDone
 move.w d0,198(a3)
 cmpi.w #6,(v_cttz_time).w
 beq.s @night
 subi.l #$4000,172(a3)
 subi.l #$C000,176(a3)
 subi.l #$14000,180(a3)
 bra.s @autoDone
@night:
 subi.l #$2000,172(a3)
 subi.l #$6000,176(a3)
 subi.l #$C000,180(a3)
 subi.l #$4000,184(a3)
 subi.l #$8000,188(a3)
@autoDone:
 btst #3,(CTTZ_StageFlagsC).w
 bne.s @yDone
 moveq #0,d0
 move.w (v_screenposy).w,d0
 divu.w #5,d0
 move.w (v_bgscreenposy).w,d2
 sub.w d2,d0
 cmpi.w #16,d0
 ble.s @lower
 moveq #16,d0
@lower:
 cmpi.w #-16,d0
 bge.s @moveY
 moveq #-16,d0
@moveY:
 add.w d2,d0
 move.w d0,(v_bgscreenposy).w
 move.w d2,d1
 eor.w d0,d1
 btst #4,d1
 beq.s @yDone
 sub.w d0,d2
 bset #1,(v_bg1_scroll_flags).w
 tst.w d2
 bmi.s @yDone
 bclr #1,(v_bg1_scroll_flags).w
 bset #0,(v_bg1_scroll_flags).w
@yDone:
 move.w (v_bgscreenposy).w,d3
 move.w d3,(v_bgscrposy_dup).w
 movea.l 16(a6),a0
 move.w d3,d2
 lsr.w #3,d2
 add.w d2,d2
 adda.w d2,a0
 andi.w #7,d3
 bra.w CTTZ_FillRaster
CTTZ_FillRaster:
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
 lea (CTTZ_RasterFine).l,a2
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
 lea (CTTZ_RasterFine).l,a2
 adda.w d2,a2
@fineRow:
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 dbf d6,@fineRow
 rts


CTTZ_PaletteCycle:
 btst #3,(CTTZ_StageFlagsD).w
 bne.s @done
 bsr.w CTTZ_GetScenery
 lea (v_pal_buffer).w,a3
 movea.l 20(a6),a0
 bsr.w CTTZ_ApplyPalette
 tst.b (CTTZ_Direction).w
 beq.s @done
 movea.l 24(a6),a0
 bpl.s @direction
 movea.l 28(a6),a0
@direction:
 lea (v_pal_buffer+6).w,a3
 bra.w CTTZ_ApplyPalette
@done:
 rts
CTTZ_ApplyPalette:
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
        move.w (a0)+,d6
        subq.w #1,d6
        bmi.w @done
        lea (v_pal_dry).w,a1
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

CTTZ_LoadAnimationAtlas:
 movem.l d0/a0-a1,-(sp)
 clr.b (v_cttz_atlas_ready).w
 movea.l (CTTZ_AtlasSource).l,a0
 if Hybrid32X
 jsr (Mars_MapA0).l
 endc
 lea (CTTZ_Atlas).w,a1
 move.w #511,d0
@copy:
 move.l (a0)+,(a1)+
 dbf d0,@copy
 bclr #0,(v_cttz_scenery+6).w
 clr.w (v_lani0_frame).w
 clr.b (v_cttz_scrollstate+205).w
 move.w #$FFFF,(v_cttz_scenery+$1A).w
 move.b #1,(v_cttz_atlas_ready).w
 movem.l (sp)+,d0/a0-a1
 rts
CTTZ_AnimateEarly:
 tst.b (v_cttz_atlas_ready).w
 beq.w @done
 move.b (v_gamemode).w,d0
 andi.b #$7F,d0
 cmpi.b #id_Level,d0
 bne.w @done
 tst.w (f_pause).w
 bne.w @done
 btst #3,(CTTZ_StageFlagsC).w
 beq.s @checkDeleted
 move.b #1,(v_cttz_scrollstate+205).w
@checkDeleted:
 tst.b (v_cttz_scrollstate+205).w
 bne.w @done
 move.w (v_framecount).w,d0
 cmp.w (v_cttz_scenery+$1A).w,d0
 beq.w @done
 move.w d0,(v_cttz_scenery+$1A).w
 bsr.w CTTZ_GetScenery
 movea.l 32(a6),a6
 moveq #0,d0
 move.b (v_lani0_frame).w,d0
 beq.s @initial
 subq.b #1,(v_lani0_frame+1).w
 bne.s @done
 cmpi.w #4,d0
 blo.s @pose
@initial:
 moveq #0,d0
@pose:
 move.w d0,d1
 addq.w #1,d0
 move.b d0,(v_lani0_frame).w
 lsl.w #2,d1
 movea.l (a6,d1.w),a4
 move.w (a4)+,d0
 move.b d0,(v_lani0_frame+1).w
 move.w (a4)+,d6
 subq.w #1,d6
 lea (vdp_control_port).l,a3
@upload:
 move.l (a4)+,(a3)
 move.l (a4)+,(a3)
 move.l (a4)+,(a3)
 move.w (a4)+,(v_vdp_buffer2).w
 move.w (v_vdp_buffer2).w,(a3)
 dbf d6,@upload
@done:
 rts
CTTZ_GetMusic:
 move.w #bgm_CTTZ,d0
 rts
