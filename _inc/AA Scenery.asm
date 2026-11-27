; Original Amazing Arena background, lighting, palette clocks and animated tiles.
; Native CRAM/VRAM only; 32X object RGB555 palettes remain in the resident bank.
AA_GetScenery:
        moveq #0,d0
        move.b (v_act).w,d0
        lsl.w #7,d0
        move.w (v_aa_time).w,d1
        andi.w #6,d1
        lsl.w #4,d1
        add.w d1,d0
        lea (AA_SceneryRecords).l,a6
        adda.w d0,a6
        rts
AA_InitScenery:
        btst #0,(v_aa_scenery+6).w
        bne.s @done
        bset #0,(v_aa_scenery+6).w
        move.w 28(a6),(v_bgscreenposx).w
        move.w 30(a6),(v_bgscreenposy).w
        move.w #$FFFF,(v_aa_scenery+$1A).w
        lea (v_pal_buffer).w,a0
        moveq #11,d0
@clear:
        clr.l (a0)+
        dbf d0,@clear
        tst.b (v_lastlamp).w
        beq.s @done
        btst #0,($FFFFFE55).w
        beq.s @done
        ; S1 checkpoint retries restore the powered palette/song immediately.
        bset #1,(v_aa_scenery+6).w
@done:
        rts
AA_LoadAnimationAtlas:
        ; AA never reads GHZ loop metadata. Keep only its placement activation
        ; bits at 9F00; original native animation pixels reside at 9000..9BFF.
        movem.l d0-d7/a0-a6,-(sp)
        clr.b (v_aa_atlas_ready).w
        jsr (AA_VariantOffset).l
        lea (AA_AnimationAtlasSets).l,a0
        movea.l (a0,d0.w),a0
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
        move.w (a0)+,d0
        lsr.w #2,d0
        subq.w #1,d0
        movea.l (a0),a0
        lea (v_aa_animation_atlas).w,a1
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
@copy:
        move.l (a0)+,(a1)+
        dbf d0,@copy
        lea (AA_ROMDMAStub).l,a0
        lea (v_aa_romdma_stub).w,a1
        move.w #(AA_ROMDMAStubEnd-AA_ROMDMAStub)/2-1,d0
@copyDMAStub:
        move.w (a0)+,(a1)+
        dbf d0,@copyDMAStub
        ; Restart source first poses after replacing the resident atlas.
        ; Title/loading VBlanks may otherwise retain the previous atlas pose.
        clr.l (v_lani0_frame).w
        clr.w (v_lani2_frame).w
        move.b #1,(v_aa_atlas_ready).w
        movem.l (sp)+,d0-d7/a0-a6
        rts
AA_Deform:
        bsr.w AA_GetScenery
        bsr.w AA_InitScenery
        move.w (v_screenposx).w,d0
        lsr.w #1,d0
        move.w (v_bgscreenposx).w,d2
        sub.w d2,d0
        bsr.w AA_LimitDelta
        add.w d2,d0
        move.w d0,(v_bgscreenposx).w
        move.w d2,d1
        eor.w d0,d1
        andi.w #$FFF0,d1
        beq.s @xDone
        bset #3,(v_bg1_scroll_flags).w
        cmp.w d2,d0
        bhs.s @xDone
        bclr #3,(v_bg1_scroll_flags).w
        bset #2,(v_bg1_scroll_flags).w
@xDone:
        move.w (v_screenposy).w,d0
        lsr.w #1,d0
        move.w (v_bgscreenposy).w,d2
        sub.w d2,d0
        bsr.w AA_LimitDelta
        add.w d2,d0
        move.w d0,(v_bgscreenposy).w
        move.w d0,(v_bgscrposy_dup).w
        move.w d2,d1
        eor.w d0,d1
        andi.w #$FFF0,d1
        beq.s @yDone
        bset #1,(v_bg1_scroll_flags).w
        cmp.w d2,d0
        bhs.s @yDone
        bclr #1,(v_bg1_scroll_flags).w
        bset #0,(v_bg1_scroll_flags).w
@yDone:
        lea (v_hscrolltablebuffer).w,a1
        move.w (v_screenposx).w,d0
        neg.w d0
        swap d0
        move.w (v_bgscreenposx).w,d0
        neg.w d0
        move.l d0,(a1)+
        ; Original AA uses full-plane VDP mode: one foreground/background pair.
        rts
AA_LimitDelta:
        cmpi.w #16,d0
        ble.s @negative
        moveq #16,d0
@negative:
        cmpi.w #-16,d0
        bge.s @done
        moveq #-16,d0
@done:
        rts
AA_OnPaletteSwitch:
        ; Source time-wheel increments the time word by one; its masked value
        ; selects the cycle programs and any active fade target automatically.
        rts
AA_GetMusic:
        move.w #bgm_AAOff,d0
        tst.b (v_gamemode).w
        bmi.s @initial
        btst #0,(v_aa_effects+12).w
        beq.s @done
        move.w #bgm_AAOn,d0
@done:
        rts
@initial:
        tst.b (v_lastlamp).w
        beq.s @done
        btst #0,($FFFFFE55).w
        beq.s @done
        move.w #bgm_AAOn,d0
        rts
AA_LoadCheckpointPalette:
        tst.b (v_lastlamp).w
        beq.s @done
        movem.l d0-d7/a0-a6,-(sp)
        moveq #0,d0
        move.b ($FFFFFE56).w,d0
        andi.w #7,d0
        move.w d0,(v_aa_time).w
        bsr.w AA_GetScenery
        movea.l 24(a6),a0
        btst #0,($FFFFFE55).w
        beq.s @selected
        movea.l (a6),a0
@selected:
        lea (v_pal_dry_dup).w,a1
        moveq #31,d0
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
@copy:
        move.l (a0)+,(a1)+
        dbf d0,@copy
        movem.l (sp)+,d0-d7/a0-a6
@done:
        rts
AA_PaletteCycle:
        move.w (v_framecount).w,d0
        cmp.w (v_aa_scenery+4).w,d0
        beq.w @done
        move.w d0,(v_aa_scenery+4).w
        addq.l #1,(v_aa_scenery).w
        bsr.w AA_GetScenery
        bsr.w AA_InitScenery
        btst #1,(v_aa_scenery+6).w
        bne.s @powerSeen
        btst #0,(v_aa_effects+12).w
        beq.s @off
        bset #1,(v_aa_scenery+6).w
        bset #2,(v_aa_scenery+6).w
        move.b #8,(v_aa_scenery+7).w
        move.w #bgm_AAOn,d0
        movem.l a6,-(sp)
        jsr (PlaySound).l
        movem.l (sp)+,a6
@powerSeen:
        btst #2,(v_aa_scenery+6).w
        beq.w @on
        subq.b #1,(v_aa_scenery+7).w
        bne.w @done
        move.b #8,(v_aa_scenery+7).w
        movea.l (a6),a0
        bsr.w AA_FadePalette
        tst.w d7
        bne.w @done
        bclr #2,(v_aa_scenery+6).w
        clr.w (v_aa_scenery+8).w
        lea (v_pal_buffer).w,a0
        moveq #11,d0
@resetCycles:
        clr.l (a0)+
        dbf d0,@resetCycles
        rts
@off:
        movea.l 4(a6),a0
        bra.w AA_ApplyPalette
@on:
        movea.l 16(a6),a0
        move.w (a0)+,d7
        subq.w #1,d7
        bmi.s @outside
        move.w (v_screenposx).w,d0
        move.w (v_screenposy).w,d1
@area:
        cmp.w (a0),d0
        bhi.s @nextArea
        cmp.w 2(a0),d0
        bls.s @nextArea
        cmp.w 4(a0),d1
        bhi.s @nextArea
        cmp.w 6(a0),d1
        bhi.s @inside
@nextArea:
        addq.w #8,a0
        dbf d7,@area
@outside:
        tst.b (v_aa_scenery+8).w
        beq.s @normalReady
        clr.b (v_aa_scenery+8).w
        bsr.w AA_ResetAreaClocks
@normalReady:
        movea.l 8(a6),a0
        bra.w AA_ApplyPalette
@inside:
        tst.b (v_aa_scenery+8).w
        bne.s @electricReady
        move.b #1,(v_aa_scenery+8).w
        move.b #10,(v_aa_scenery+9).w
        bsr.w AA_ResetAreaClocks
@electricReady:
        subq.b #1,(v_aa_scenery+9).w
        bne.s @electricPalette
        move.b #10,(v_aa_scenery+9).w
        move.w #sfx_Electric,d0
        move.l a6,-(sp)
        jsr (PlaySound_Special).l
        movea.l (sp)+,a6
@electricPalette:
        movea.l 12(a6),a0
        bra.w AA_ApplyPalette
@done:
        rts
AA_ResetAreaClocks:
        ; Original sub_8B1150 clears five words, including one partial clock.
        clr.l (v_pal_buffer).w
        clr.l (v_pal_buffer+4).w
        clr.w (v_pal_buffer+8).w
        rts
AA_ApplyPalette:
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
AA_FadePalette:
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
        lea (v_pal_dry).w,a1
        moveq #63,d6
        moveq #0,d7
@color:
        move.w (a0)+,d0
        move.w (a1),d1
        cmp.w d0,d1
        beq.s @same
        ; AA source colors are canonical 0EEE. Shift the three channels into
        ; separate 0..7 nibbles, using bit 3 of each nibble as a borrow guard.
        ; The two comparisons yield 1 per lane; equal lanes cancel exactly.
        moveq #1,d7
        lsr.w #1,d0
        lsr.w #1,d1
        move.w d0,d2
        ori.w #$888,d2
        sub.w d1,d2
        andi.w #$888,d2
        lsr.w #3,d2
        move.w d1,d3
        ori.w #$888,d3
        sub.w d0,d3
        andi.w #$888,d3
        lsr.w #3,d3
        add.w d2,d1
        sub.w d3,d1
        add.w d1,d1
        move.w d1,(a1)
@same:
        addq.w #2,a1
        dbf d6,@color
        rts
AA_AnimateEarly:
        tst.b (v_aa_atlas_ready).w
        beq.w @done
        move.b (v_gamemode).w,d0
        andi.b #$7F,d0
        cmpi.b #id_Level,d0
        bne.w @done
        tst.w (f_pause).w
        bne.w @done
        btst #0,(v_aa_scenery+6).w
        beq.w @done
        move.w (v_framecount).w,d0
        cmp.w (v_aa_scenery+$1A).w,d0
        beq.w @done
        move.w d0,(v_aa_scenery+$1A).w
        bsr.w AA_GetScenery
        movea.l 20(a6),a6
        lea (v_lani0_frame).w,a5
        moveq #2,d7
@group:
        movea.l (a6)+,a4
        moveq #0,d0
        move.b (a5),d0
        beq.s @initial
        btst #0,(v_aa_effects+12).w
        beq.s @next
        subq.b #1,1(a5)
        bne.s @next
        cmp.w (a4),d0
        blo.s @pose
@initial:
        moveq #0,d0
@pose:
        move.w d0,d1
        addq.w #1,d0
        move.b d0,(a5)
        lsl.w #2,d1
        movea.l 2(a4,d1.w),a4
        move.w (a4)+,d0
        move.b d0,1(a5)
        move.w (a4)+,d6
        subq.w #1,d6
        bmi.s @next
@upload:
        movea.l (a4)+,a0
        move.w (a4)+,d2
        move.w (a4)+,d1
        move.l a5,-(sp)
        ; The complete source pose atlas is already resident in native RAM.
        ; No cartridge fetch or second scratch copy is needed during gameplay.
        jsr (BBZ_UploadArt).l
        movea.l (sp)+,a5
        dbf d6,@upload
@next:
        addq.w #2,a5
        dbf d7,@group
@done:
        rts
