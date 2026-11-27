; Coalesce resident AA/SSZ chunk stripes into two complete native tile rows.
; C700..C77F holds at most 64 top tile words; C780..C7FF holds the bottom.
; Called only by VBlank terrain streaming, after native scenery uploads finish.
BBZ_StreamPackedRow:
        cmpi.b #id_WORLD,(v_zone).w
        bne.s @notWorldStream
        jmp (World_StreamPackedRow).l
@notWorldStream:
        cmpi.b #id_ISL,(v_zone).w
        bne.s @notIslandStream
        jmp (Island_StreamPackedRow).l
@notIslandStream:
        cmpi.b #id_MM,(v_zone).w
        beq.w MM_StreamPackedRow
BBZ_StreamPackedRowNative:
        movem.l d0-d7/a0-a6,-(sp)
        cmpi.b #id_AA,(v_zone).w
        bne.s @gather
        bsr.w AA_DrawFullBackgroundRow
        tst.w d0
        bne.w @restore
@gather:
        add.w 4(a3),d4
        add.w (a3),d5
        andi.w #$FFF0,d4
        andi.w #$FFF0,d5
        move.w d5,-(sp)
        addq.w #1,d6
        move.w d6,d3
        ori.w #$8000,d2
        movea.w d2,a6
        cmpi.b #id_MM,(v_zone).w
        bne.s @notMM
        jsr (MM_VariantOffset).l
        lea (MM_RowSets).l,a2
        bra.s @rowSetReady
@notMM:
        cmpi.b #id_AA,(v_zone).w
        beq.s @aaRowSet
        jsr (SSZ_VariantOffset).l
        lea (SSZ_RowSets).l,a2
        bra.s @rowSetReady
@aaRowSet:
        jsr (AA_VariantOffset).l
        lea (AA_RowSets).l,a2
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
        move.w d4,d0
        lsr.w #5,d0
        andi.w #$7C,d0
        cmpi.b #id_AA,(v_zone).w
        bne.s @layoutRowReady
        move.w d4,d0
        lsr.w #5,d0
        andi.w #$FC,d0
@layoutRowReady:
        movea.w (a4,d0.w),a3
        lea (v_ssz_dmascratch).w,a1
        lea (v_ssz_dmascratch+128).w,a5
@stripe:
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
        lsl.w #2,d1
        movea.l a2,a0
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
        movea.l (a0,d1.w),a0
        jsr (Terrain_GetRowPair).l
        move.w d5,d0
        andi.w #$70,d0
        lsr.w #2,d0
        adda.w d0,a0
        lsr.w #2,d0
        moveq #8,d7
        sub.w d0,d7
        cmp.w d6,d7
        bls.s @length
        move.w d6,d7
@length:
        move.w d7,d0
        subq.w #1,d0
@copy:
        jsr (Terrain_CopyStrip).l
        sub.w d7,d6
        lsl.w #4,d7
        add.w d7,d5
        tst.w d6
        bne.s @stripe
        move.w (sp)+,d5
        move.w d4,d2
        andi.w #$F0,d2
        lsl.w #4,d2
        move.w d5,d0
        andi.w #$1F0,d0
        lsr.w #2,d0
        or.w d0,d2
        move.w a6,d0
        or.w d0,d2
        ; Split only where the 64-tile native name-table row wraps.
        move.w d5,d0
        andi.w #$1F0,d0
        lsr.w #4,d0
        moveq #32,d7
        sub.w d0,d7
        cmp.w d3,d7
        bls.s @firstLength
        move.w d3,d7
@firstLength:
        jsr (CBMD_CheckActive).l
        beq.s @captureBusReady
        stopZ80
        waitZ80
@captureBusReady:
        move.w d7,d1
        lsl.w #2,d1
        lea (v_ssz_dmascratch).w,a0
        move.l d3,-(sp)
        movem.l d1-d2/a0,-(sp)
        jsr (BBZ_UploadArt).l
        movem.l (sp)+,d1-d2/a0
        adda.w #128,a0
        addi.w #$80,d2
        movem.l d1-d2/a0,-(sp)
        jsr (BBZ_UploadArt).l
        movem.l (sp)+,d1-d2/a0
        move.l (sp)+,d3
        sub.w d7,d3
        beq.s @done
        move.w d7,d0
        lsl.w #2,d0
        suba.w #128,a0
        adda.w d0,a0
        andi.w #$FF80,d2
        subi.w #$80,d2
        move.w d3,d1
        lsl.w #2,d1
        movem.l d1-d2/a0,-(sp)
        jsr (BBZ_UploadArt).l
        movem.l (sp)+,d1-d2/a0
        adda.w #128,a0
        addi.w #$80,d2
        jsr (BBZ_UploadArt).l
@done:
        jsr (CBMD_CheckActive).l
        beq.s @restore
        startZ80
@restore:
        movem.l (sp)+,d0-d7/a0-a6
        rts

        include "_inc/AA Full Background.asm"
        include "_inc/MM Stream Tile Row.asm"
