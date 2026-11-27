        include "_inc/MM Collision Flags.asm"
; MM graphics are streamed from pre-expanded ROM rows. Collision block IDs
; remain ten-bit and use the common collision tables; no block RAM copy.
MM_VariantOffset:
        moveq #0,d0
        move.b (v_act).w,d0
        lsl.w #3,d0
        rts
        include "_inc/MM Tables.asm"
MM_GetHeader:
        bsr.w MM_VariantOffset
        lsl.w #2,d0
        lea (MM_Headers).l,a2
        adda.w d0,a2
        rts
MM_LoadArt:
        movem.l d0-d7/a0-a6,-(sp)
        lea (MM_SharedArt).l,a0
        locVRAM 0
        jsr (NemDec).l
        bsr.w MM_VariantOffset
        lea (MM_Art).l,a0
        movea.l (a0,d0.w),a0
        ; Group the expression before locVRAM applies its address-bit masks.
        locVRAM (MM_SharedArtTiles*32)
        jsr (NemDec).l
        movem.l (sp)+,d0-d7/a0-a6
        rts
MM_GetObjectList:
        tst.b (v_egg_encounter).w
        beq.s @ordinary
        lea (EB_ObjectList).l,a0
        rts
@ordinary:
        moveq #0,d0
        move.b (v_act).w,d0
        lsl.w #4,d0
        move.w (v_mm_time).w,d1
        andi.w #6,d1
        add.w d1,d1
        add.w d1,d0
        lea (MM_ObjectLists).l,a0
        movea.l (a0,d0.w),a0
        rts
; Stage-transition-only word-RLE decoding. The destination was cleared by
; LoadLevelChunks128. Positive counts are literals; negative counts repeat.
MM_UnpackChunks:
        if MM_RingHeightOffsetsCached
        movem.l a0-a1,-(sp)
        bsr.w MM_VariantOffset
        add.w d0,d0
        lea (MM_Collisions).l,a0
        movea.l (a0,d0.w),a0
        lea ($FF6400).l,a1
        move.w #1023,d1
@cacheRingOffsets:
        moveq #0,d0
        move.b (a0)+,d0
        lsl.w #4,d0
        move.w d0,(a1)+
        dbf d1,@cacheRingOffsets
        movem.l (sp)+,a0-a1
        endc
        clr.b (v_mm_candidate_valid).w
        lea (v_128x128).l,a1
        bsr.w MM_UnpackWords
        bra.w MM_EggCompactCollision
; The classified MM5 solid IDs128..195 would overlap Mode2 slots120..191.
; Copy their exact collision words to unused low IDs40..107 before gameplay.
; Visible layout IDs and compiled artwork rows remain unchanged.
MM_EggCompactCollision:
        if MM_ChunkTopClassified
        move.w sr,-(sp)
        cmpi.b #1,(v_egg_encounter).w
        bne.s @done
        cmpi.w #$504,(v_zone).w
        bne.s @done
        movem.l d0/a0-a1,-(sp)
        lea (v_128x128+128*128).l,a0
        lea (v_128x128+MM_EggCollisionFirst*128).l,a1
        move.w #MM_EggCollisionCount*32-1,d0
@copy: move.l (a0)+,(a1)+
        dbf d0,@copy
        movem.l (sp)+,d0/a0-a1
@done: move.w (sp)+,sr
        endc
        rts
; D1 is a classified layout ID. Callers gate encounter1; unknown IDs retain
; their old address. Floor/wall/ring math and the original source shapes stay.
MM_EggCollisionChunk:
        if MM_ChunkTopClassified
        cmpi.b #4,(v_act).w
        bne.s @done
        cmpi.w #128,d1
        blo.s @done
        cmpi.w #128+MM_EggCollisionCount,d1
        bhs.s @done
        subi.w #MM_EggCollisionOffset,d1
@done:
        endc
        rts
MM_UnpackWords:
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
@next:
        move.w (a0)+,d0
        beq.s @done
        bmi.s @repeat
        subq.w #1,d0
@literal:
        move.w (a0)+,(a1)+
        dbf d0,@literal
        bra.s @next
@repeat:
        neg.w d0
        subq.w #1,d0
        move.w (a0)+,d1
@fill:
        move.w d1,(a1)+
        dbf d0,@fill
        bra.s @next
@done:
        rts
; Full initial plane load also uses compiled rows: the MM block RAM region
; is deliberately owned by the native animation atlas during gameplay.
MM_LoadLayouts:
        movea.l (a3)+,a0
        lea (v_lvllayout).w,a1
        bsr.w MM_UnpackWords
        movea.l (a3),a0
        lea (v_loopregions).w,a1
        bra.w MM_UnpackWords
MM_DrawChunks:
        moveq #-16,d4
        moveq #15,d7
@row:
        moveq #0,d5
        moveq #31,d6
        move.w #$4000,d2
        cmpa.w #(v_lvllayout+8)&$FFFF,a4
        beq.s @planeReady
        move.w #$6000,d2
@planeReady:
        jsr (BBZ_StreamTileRow).l
        addi.w #16,d4
        dbf d7,@row
        rts
MM_OnLayoutCommit:
        move.w #16,(v_mm_motion+$1E).w
        move.l (v_bgscreenposx).w,(v_bbz_redraw_camera).w
        move.l (v_bgscreenposy).w,(v_bbz_redraw_camera+4).w
        rts
; Refresh one complete visible foreground row per blank, alongside gameplay.
; The compiled row archive supplies art, independent of native block RAM.
MM_DrawPendingRow:
        tst.w (v_mm_motion+$1E).w
        beq.s @done
        movem.l d0-d7/a0-a6,-(sp)
        moveq #16,d4
        sub.w (v_mm_motion+$1E).w,d4
        lsl.w #4,d4
        subi.w #16,d4
        moveq #-16,d5
        moveq #21,d6
        move.w #$6000,d2
        lea (v_bbz_redraw_camera).w,a3
        lea (v_lvllayout+10).w,a4
        jsr (BBZ_StreamTileRow).l
        subq.w #1,(v_mm_motion+$1E).w
        movem.l (sp)+,d0-d7/a0-a6
@done:
        rts
MM_FindFloorDual:
        movem.l d2-d3/d5-d7/a5-a6,-(sp)
        movea.l (v_collindex).w,a5
        subq.w #1,d5
        lsr.w #1,d6
        btst #6,obRender(a0)
        beq.s @primary
        cmpa.w #v_player,a0
        beq.s @secondary
        cmpa.w #v_tails,a0
        bne.s @primary
@secondary:
        movea.l (v_collindex2).w,a5
        addq.w #2,d5
@primary:
        lea (v_lvllayout+8).w,a6
        move.w (a4),-(sp)
        moveq #0,d7
        bsr.w MM_FastFindFloor
        tst.b (v_egg_encounter).w
        beq.s @bothPlanes
        ; The isolated boss room has no moving ship collision plane.
        addq.l #2,sp
        movem.l (sp)+,d2-d3/d5-d7/a5-a6
        tst.w d1
        rts
@bothPlanes:
        move.w (a4),-(sp)
        movem.l d0-d1/d4/a1-a2,-(sp)
        move.b 22(sp),(a4)
        sub.w (v_mm_motion+2).w,d2
        sub.w (v_mm_motion).w,d3
        lea (v_lvllayout+10).w,a6
        moveq #-1,d7
        bsr.w MM_FastFindFloor
        cmp.w 6(sp),d1
        blt.s @background
        movem.l (sp)+,d0-d1/d4/a1-a2
        move.w (sp)+,(a4)
        bra.s @restore
@background:
        lea 22(sp),sp
@restore:
        addq.l #2,sp
        movem.l (sp)+,d2-d3/d5-d7/a5-a6
        tst.w d1
        rts
MM_FindWallDual:
        movem.l d2-d3/d5-d7/a5-a6,-(sp)
        movea.l (v_collindex).w,a5
        subq.w #1,d5
        lsr.w #1,d6
        btst #6,obRender(a0)
        beq.s @primary
        cmpa.w #v_player,a0
        beq.s @secondary
        cmpa.w #v_tails,a0
        bne.s @primary
@secondary:
        movea.l (v_collindex2).w,a5
        addq.w #2,d5
@primary:
        lea (v_lvllayout+8).w,a6
        move.w (a4),-(sp)
        moveq #0,d7
        bsr.w MM_FastFindWall
        tst.b (v_egg_encounter).w
        beq.s @bothPlanes
        ; The isolated boss room has no moving ship collision plane.
        addq.l #2,sp
        movem.l (sp)+,d2-d3/d5-d7/a5-a6
        tst.w d1
        rts
@bothPlanes:
        move.w (a4),-(sp)
        movem.l d0-d1/d4/a1-a2,-(sp)
        move.b 22(sp),(a4)
        sub.w (v_mm_motion+2).w,d2
        sub.w (v_mm_motion).w,d3
        lea (v_lvllayout+10).w,a6
        moveq #-1,d7
        bsr.w MM_FastFindWall
        cmp.w 6(sp),d1
        blt.s @background
        movem.l (sp)+,d0-d1/d4/a1-a2
        move.w (sp)+,(a4)
        bra.s @restore
@background:
        lea 22(sp),sp
@restore:
        addq.l #2,sp
        movem.l (sp)+,d2-d3/d5-d7/a5-a6
        tst.w d1
        rts
MM_FindFloorDualReference:
        movem.l d2-d3/d7/a5-a6,-(sp)
        lea (FindFloorNative).l,a5
        lea (MM_BGFindFloor).l,a6
        bra.s MM_FindCollisionDualReference
MM_FindWallDualReference:
        movem.l d2-d3/d7/a5-a6,-(sp)
        lea (FindWallNative).l,a5
        lea (MM_BGFindWall).l,a6
MM_FindCollisionDualReference:
        moveq #0,d7
        move.b (a4),d7
        move.w d7,-(sp)
        jsr (a5)
        moveq #0,d7
        move.b (a4),d7
        move.w d7,-(sp)
        movem.l d0-d1/d4/a1-a2,-(sp)
        move.b 23(sp),(a4)
        sub.w (v_mm_motion+2).w,d2
        sub.w (v_mm_motion).w,d3
        jsr (a6)
        cmp.w 6(sp),d1
        blt.s @background
        movem.l (sp)+,d0-d1/d4/a1-a2
        move.w (sp)+,d7
        move.b d7,(a4)
        bra.s @restore
@background:
        lea 22(sp),sp
@restore:
        addq.l #2,sp
        movem.l (sp)+,d2-d3/d7/a5-a6
        tst.w d1
        rts
MM_BGFindNearestTile:
        ; A finite ship cannot wrap its solid terrain into the empty world.
        move.w (v_lvllayout+6).w,d0
        lsl.w #7,d0
        cmp.w d0,d2
        bhs.s @blank
        move.w (v_lvllayout+2).w,d0
        lsl.w #7,d0
        cmp.w d0,d3
        bhs.s @blank
        lea (v_lvllayout+10).w,a1
        jsr (LevelLayoutByteAt128).l
        cmpi.b #1,(v_egg_encounter).w
        bne.s @normalChunk
        bsr.w MM_EggCollisionChunk
@normalChunk:
        lsl.w #7,d1
        move.w d2,d0
        andi.w #$70,d0
        add.w d0,d1
        move.w d3,d0
        lsr.w #3,d0
        andi.w #$E,d0
        add.w d0,d1
        lea (v_128x128).l,a1
        adda.w d1,a1
        rts
@blank:
        lea (v_128x128).l,a1
        rts
        include "_inc/MM Background Sensors.asm"
        include "_inc/MM Fast Sensors.asm"
        include "_inc/MM Ring Floor.asm"
        include "_inc/MM Collision Candidates.asm"
        include "_inc/MM Scenery.asm"
        include "_inc/MM Placement Scan.asm"
