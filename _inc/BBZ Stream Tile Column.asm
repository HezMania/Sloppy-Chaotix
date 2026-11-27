; Gather two tile columns from the resident native chunk-row archive, then use
; the VDP's row stride to upload them without per-block address calculations.
BBZ_StreamTileColumn:
        cmpi.b #id_BBZ,(v_zone).w
        bne.s @notBBZDictionary
        jmp (BBZ_StreamDictionaryColumn).l
@notBBZDictionary:
        cmpi.b #id_WORLD,(v_zone).w
        bne.s @notWorldStream
        jmp (World_StreamPackedColumn).l
@notWorldStream:
        cmpi.b #id_ISL,(v_zone).w
        bne.s @notIslandStream
        jmp (Island_StreamPackedColumn).l
@notIslandStream:
        cmpi.b #id_MM,(v_zone).w
        beq.w MM_StreamPackedColumn
BBZ_StreamTileColumnNative:
        movem.l d0-d7/a0-a6,-(sp)
        add.w 4(a3),d4
        add.w (a3),d5
        andi.w #$FFF0,d4
        andi.w #$FFF0,d5
        addq.w #1,d6
        ori.w #$8000,d2
        movea.w d2,a6
        moveq #0,d0
        move.b (v_act).w,d0
        lsl.w #2,d0
        lea (BBZ_TileRows).l,a2
        cmpi.b #id_MM,(v_zone).w
        bne.s @notMM
        jsr (MM_VariantOffset).l
        lea (MM_RowSets).l,a2
        bra.s @rowSetReady
@notMM:
        cmpi.b #id_AA,(v_zone).w
        bne.s @notAA
        jsr (AA_VariantOffset).l
        lea (AA_RowSets).l,a2
        bra.s @rowSetReady
@notAA:
        cmpi.b #id_SSZ,(v_zone).w
        bne.s @rowSetReady
        jsr (SSZ_VariantOffset).l
        lea (SSZ_RowSets).l,a2
@rowSetReady:
        cmpi.b #id_CTZ,(v_zone).w
        bne.s @cttzRowSetReady
        jsr (CTTZ_VariantOffset).l
        lea (CTTZ_RowSets).l,a2
@cttzRowSetReady:
        cmpi.b #id_ISL,(v_zone).w
        bne.s @islandRowSetReady
        jsr (Island_VariantOffset).l
        lea (Island_RowSets).l,a2
@islandRowSetReady:
        movea.l (a2,d0.w),a2
        jsr (CB_OverrideRowSet).l
        jsr (CBMD_CheckActive).l
        beq.s @captureBusReady
        stopZ80
        waitZ80
@captureBusReady:
        jsr (CBMD_Stride80).l
@stripe:
        move.w d4,d0
        lsr.w #5,d0
        andi.w #$7C,d0
        cmpi.b #id_AA,(v_zone).w
        bne.s @aaYReady
        move.w d4,d0
        lsr.w #5,d0
        andi.w #$FC,d0
@aaYReady:
        movea.w (a4,d0.w),a3
        move.w d5,d0
        lsr.w #7,d0
        andi.w #$FF,d0
        cmp.w -8(a4),d0
        blo.s @chunk
        cmpi.w #4,-8(a4)
        bne.s @blank
        andi.w #3,d0
        bra.s @chunk
@blank:
        moveq #0,d1
        bra.s @source
@chunk:
        moveq #0,d1
        move.b (a3,d0.w),d1
@source:
        cmpi.b #id_SSZ,(v_zone).w
        blo.s @contiguous
        lsl.w #2,d1
        movea.l a2,a0
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
        movea.l (a0,d1.w),a0
        bra.s @chunkRowsReady
@contiguous:
        lsl.l #8,d1
        add.l d1,d1
        movea.l a2,a0
        adda.l d1,a0
@chunkRowsReady:
        move.w d4,d0
        andi.w #$70,d0
        lsr.w #4,d0
        moveq #8,d7
        sub.w d0,d7
        cmp.w d6,d7
        bls.s @length
        move.w d6,d7
@length:
        lea (v_bbz_tilecolumn).w,a1
        lea 32(a1),a3
        lea (v_bbz_tilecolumn).w,a1
        lea 32(a1),a3
        jsr (Terrain_GatherColumn).l
        move.w d7,d1
        lsl.w #2,d1
        move.w d4,d2
        andi.w #$F0,d2
        lsl.w #4,d2
        move.w d5,d0
        andi.w #$1F0,d0
        lsr.w #2,d0
        or.w d0,d2
        move.w a6,d0
        or.w d0,d2
        lea (v_bbz_tilecolumn).w,a0
        movem.l d1-d2,-(sp)
        jsr (BBZ_UploadArt).l
        movem.l (sp)+,d1-d2
        lea (v_bbz_tilecolumn+32).w,a0
        addq.w #2,d2
        jsr (BBZ_UploadArt).l
        sub.w d7,d6
        lsl.w #4,d7
        add.w d7,d4
        tst.w d6
        bne.w @stripe
        jsr (CBMD_Stride02).l
        jsr (CBMD_CheckActive).l
        beq.s @captureRestore
        startZ80
@captureRestore:
        movem.l (sp)+,d0-d7/a0-a6
        rts

        include "_inc/MM Stream Tile Column.asm"

        include "_inc/Chaotix Terrain Dictionary.asm"
