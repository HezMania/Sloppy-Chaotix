; Marina Madness original moving native backdrop and resident animated art.
MM_ScriptState: equ v_mm_motion+16
MM_ScriptIndex: equ v_mm_motion+18
MM_ScriptX: equ v_mm_motion+20
MM_ScriptY: equ v_mm_motion+24
MM_GetScenery:
        moveq #0,d0
        move.b (v_act).w,d0
        lsl.w #7,d0
        move.w (v_mm_time).w,d1
        andi.w #6,d1
        lsl.w #4,d1
        add.w d1,d0
        lea (MM_SceneryRecords).l,a6
        adda.w d0,a6
        rts
MM_InitScenery:
        btst #0,(v_mm_scenery+6).w
        bne.s @done
        bset #0,(v_mm_scenery+6).w
        ; The pre-layout deformation pass must not interpret the prior zone's
        ; region padding as a ship-script index. Post-atlas state is already
        ; freshly initialized or restored by the checkpoint hook.
        tst.b (v_mm_atlas_ready).w
        bne.s @motionReady
        lea (v_mm_motion).w,a0
        moveq #11,d0
@clearMotion:
        clr.l (a0)+
        dbf d0,@clearMotion
@motionReady:
        tst.b (v_lastlamp).w
        bne.s @backgroundReady
        move.w 8(a6),(v_bgscreenposx).w
        move.w 10(a6),(v_bgscreenposy).w
@backgroundReady:
        tst.b (v_egg_encounter).w
        beq.s @ordinaryBackground
        bsr.w MM_SeedBossBackground
@ordinaryBackground:
        move.w #$FFFF,(v_mm_scenery+$1A).w
        lea (v_pal_buffer).w,a0
        moveq #11,d0
@clear:
        clr.l (a0)+
        dbf d0,@clear
@done:
        rts
MM_LoadAnimationAtlas:
        movem.l d0-d7/a0-a6,-(sp)
        clr.b (v_mm_atlas_ready).w
        lea (MM_AtlasInfo).l,a2
        movea.l (a2)+,a0
        lea (v_mm_animation_atlas).w,a1
        move.w 4(a2),d0
        lsr.w #2,d0
        subq.w #1,d0
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
@low:
        move.l (a0)+,(a1)+
        dbf d0,@low
        movea.l (a2),a0
        lea (v_16x16).w,a1
        move.w 6(a2),d0
        lsr.w #2,d0
        subq.w #1,d0
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
@high:
        move.l (a0)+,(a1)+
        dbf d0,@high
        lea (AA_ROMDMAStub).l,a0
        lea (v_aa_romdma_stub).w,a1
        move.w #(AA_ROMDMAStubEnd-AA_ROMDMAStub)/2-1,d0
@stub:
        move.w (a0)+,(a1)+
        dbf d0,@stub
        ; Layout/region decoding replaces the source's pre-load ship state.
        ; Re-initialize from the new stage before the first gameplay update.
        lea (v_mm_scenery).w,a1
        moveq #7,d0
@clearScenery:
        clr.l (a1)+
        dbf d0,@clearScenery
        clr.l (v_mm_motion).w
        clr.l (v_mm_motion+4).w
        clr.l (MM_ScriptState).w
        clr.l (MM_ScriptX).w
        clr.l (MM_ScriptY).w
        clr.l (v_lani0_frame).w
        clr.l (v_lani2_frame).w
        clr.l (v_lani4_frame).w
        jsr (MM_RestoreCheckpointState).l
        move.b #1,(v_mm_atlas_ready).w
        movem.l (sp)+,d0-d7/a0-a6
        rts
MM_Deform:
        bsr.w MM_GetScenery
        bsr.w MM_InitScenery
        btst #0,(v_mm_motion+9).w
        bne.w @publish
        bsr.w MM_UpdateShip
        tst.b (MM_TripCameraActive).w
        beq.s @normalTripCamera
        move.w (v_mm_effects+8).w,d0
        bne.s @tripOwner
        move.w (v_mm_effects+10).w,d0
        beq.s @invalidTripCamera
@tripOwner:
        movea.w d0,a0
        cmpi.l #MM_Obj234,(a0)
        bne.s @invalidTripCamera
        move.w (v_screenposx).w,d1
        sub.w obX(a0),d1
        add.w (MM_RenderX).w,d1
        bra.s @targetX
@invalidTripCamera:
        clr.b (MM_TripCameraActive).w
@normalTripCamera:
        move.w (v_screenposx).w,d1
        btst #1,(v_mm_motion+9).w
        beq.s @worldX
        move.w (v_mm_scenery+8).w,d1
@worldX:
        sub.w d4,d1
        move.w 12(a6),d0
        move.w d1,d2
        sub.w d0,d2
        bgt.s @clampX
        move.w 14(a6),d0
        move.w d1,d2
        sub.w d0,d2
        bgt.s @targetX
@clampX:
        add.w d2,(v_mm_motion).w
        move.w d0,d1
@targetX:
        move.w (v_bgscreenposx).w,d2
        move.w d2,(v_bgscreenposx+2).w
        move.w d1,d0
        sub.w d2,d0
        jsr (AA_LimitDelta).l
        add.w d2,d0
        move.w d0,(v_bgscreenposx).w
        eor.w d0,d2
        andi.w #$FFF0,d2
        beq.s @noXEdge
        bset #3,(v_bg1_scroll_flags).w
        cmp.w (v_bgscreenposx+2).w,d0
        bhs.s @noXEdge
        bclr #3,(v_bg1_scroll_flags).w
        bset #2,(v_bg1_scroll_flags).w
@noXEdge:
        move.w (v_screenposy).w,d1
        tst.b (MM_TripCameraActive).w
        beq.s @normalTripY
        sub.w obY(a0),d1
        add.w (MM_RenderY).w,d1
        bra.s @targetY
@normalTripY:
        btst #2,(v_mm_motion+9).w
        beq.s @worldY
        move.w (v_mm_scenery+10).w,d1
@worldY:
        sub.w d5,d1
        move.w 16(a6),d0
        move.w d1,d2
        sub.w d0,d2
        bgt.s @clampY
        move.w 18(a6),d0
        move.w d1,d2
        sub.w d0,d2
        bgt.s @targetY
@clampY:
        add.w d2,(v_mm_motion+2).w
        move.w d0,d1
@targetY:
        move.w (v_bgscreenposy).w,d2
        move.w d2,(v_bgscreenposy+2).w
        move.w d1,d0
        sub.w d2,d0
        jsr (AA_LimitDelta).l
        add.w d2,d0
        move.w d0,(v_bgscreenposy).w
        eor.w d0,d2
        andi.w #$FFF0,d2
        beq.s @publish
        bset #1,(v_bg1_scroll_flags).w
        cmp.w (v_bgscreenposy+2).w,d0
        bhs.s @publish
        bclr #1,(v_bg1_scroll_flags).w
        bset #0,(v_bg1_scroll_flags).w
@publish:
        move.w (v_screenposx).w,d0
        neg.w d0
        swap d0
        move.w (v_bgscreenposx).w,d0
        neg.w d0
        move.l d0,(v_hscrolltablebuffer).w
        move.w (v_screenposy).w,d0
        move.w d0,(v_scrposy_dup).w
        move.w (v_bgscreenposy).w,(v_bgscrposy_dup).w
        rts
MM_UpdateShip:
        move.w (v_mm_motion).w,(v_mm_motion+4).w
        move.w (v_mm_motion+2).w,(v_mm_motion+6).w
        btst #4,(v_mm_motion+9).w
        bne.s @position
        movea.l (a6),a0
        subq.w #1,(MM_ScriptState).w
        beq.s @next
        bhi.s @velocity
        move.w (a0),(MM_ScriptState).w
        moveq #0,d4
        moveq #0,d5
        rts
@next:
        addq.w #1,(MM_ScriptIndex).w
        move.w (MM_ScriptIndex).w,d0
        mulu.w #10,d0
        move.w (a0,d0.w),(MM_ScriptState).w
        cmpi.w #$FFFF,(MM_ScriptState).w
        bne.s @add
        moveq #0,d0
        move.w d0,(MM_ScriptIndex).w
        move.w (a0),(MM_ScriptState).w
        bra.s @add
@velocity:
        move.w (MM_ScriptIndex).w,d0
        mulu.w #10,d0
@add:
        move.l 2(a0,d0.w),d1
        move.l 6(a0,d0.w),d2
        add.l d1,(MM_ScriptX).w
        add.l d2,(MM_ScriptY).w
@position:
        move.w (MM_ScriptX).w,d4
        move.w (MM_ScriptY).w,d5
        move.w d4,(v_mm_motion).w
        move.w d5,(v_mm_motion+2).w
        rts
MM_PaletteCycle:
        move.w (v_framecount).w,d0
        cmp.w (v_mm_scenery+4).w,d0
        beq.s @done
        move.w d0,(v_mm_scenery+4).w
        addq.l #1,(v_mm_scenery).w
        bsr.w MM_GetScenery
        bsr.w MM_InitScenery
        btst #3,(v_mm_motion+9).w
        bne.s @done
        ; Normal subtype8 palette controller survives room bit4. Only the
        ; temporary subtype14 global transition controller is deleted by it.
        movea.l 24(a6),a0
        jsr (AA_ApplyPalette).l
        btst #1,(v_mm_scenery+6).w
        beq.s @done
        btst #4,(v_mm_motion+9).w
        beq.s @transfer
        bclr #1,(v_mm_scenery+6).w
        rts
@transfer:
        ; Original normal/transfer objects own independent 3-byte cursors.
        ; Swap only the interpreter's first long for the single-color effect.
        move.l (v_pal_buffer).w,-(sp)
        move.l (v_pal_buffer+12).w,(v_pal_buffer).w
        movea.l (MM_TransferPaletteProgram).l,a0
        jsr (AA_ApplyPalette).l
        move.l (v_pal_buffer).w,(v_pal_buffer+12).w
        move.l (sp)+,(v_pal_buffer).w
@done:
        rts
MM_StartTransferPalette:
        clr.l (v_pal_buffer+12).w
        bset #1,(v_mm_scenery+6).w
        rts
MM_AnimateEarly:
        tst.b (v_mm_atlas_ready).w
        beq.w @done
        move.b (v_gamemode).w,d0
        andi.b #$7F,d0
        cmpi.b #id_Level,d0
        bne.w @done
        tst.w (v_mm_motion+$1E).w
        beq.s @noPendingRow
        jsr (MM_DrawPendingRow).l
        ; Row streaming owns/releases its own bus window. Restore the caller's
        ; VBlank ownership before animated-art and following palette DMA.
        jsr (CBMD_CheckActive).l
        beq.s @noPendingRow
        stopZ80
        waitZ80
@noPendingRow:
        tst.w (f_pause).w
        bne.w @done
        btst #0,(v_mm_scenery+6).w
        beq.w @done
        move.w (v_framecount).w,d0
        cmp.w (v_mm_scenery+$1A).w,d0
        beq.w @done
        move.w d0,(v_mm_scenery+$1A).w
        ; Source animation lists depend only on act1 versus acts2..5;
        ; every time-of-day record uses the same respective list.
        lea (MM_AnimationSet0).l,a6
        tst.b (v_act).w
        beq.s @setReady
        lea (MM_AnimationSet1).l,a6
@setReady:
        move.w (a6)+,d7
        subq.w #1,d7
        lea (v_lani0_frame).w,a5
        lea (vdp_control_port).l,a3
@group:
        movea.l (a6)+,a4
        moveq #0,d0
        move.b (a5),d0
        beq.s @initial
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
        jsr (CBMD_MMCommand).l
        bne.s @directUpload
        lea 14(a4),a4
        bra.s @uploaded
@directUpload:
        ; Build-time commands describe the same resident RAM DMA as
        ; BBZ_UploadArt. Keep its final control word buffered in RAM.
        move.l (a4)+,(a3)
        move.l (a4)+,(a3)
        move.l (a4)+,(a3)
        move.w (a4)+,(v_vdp_buffer2).w
        move.w (v_vdp_buffer2).w,(a3)
@uploaded:
        dbf d6,@upload
@next:
        addq.w #2,a5
        dbf d7,@group
@done:
        rts

; Direct boss entry has no preceding ship ride to establish the camera offset.
; Seed its final clamped room position before any visible plane is uploaded.
MM_SeedBossBackground:
        bset #4,(v_mm_motion+9).w ; boss room has no moving ship controller
        move.w (v_screenposx).w,d0
        cmp.w 14(a6),d0
        bge.s @leftReady
        move.w 14(a6),d0
@leftReady:
        cmp.w 12(a6),d0
        ble.s @rightReady
        move.w 12(a6),d0
@rightReady:
        move.w d0,(v_bgscreenposx).w
        clr.w (v_bgscreenposx+2).w
        move.w (v_screenposy).w,d0
        cmp.w 18(a6),d0
        bge.s @topReady
        move.w 18(a6),d0
@topReady:
        cmp.w 16(a6),d0
        ble.s @bottomReady
        move.w 16(a6),d0
@bottomReady:
        move.w d0,(v_bgscreenposy).w
        clr.w (v_bgscreenposy+2).w
        rts
