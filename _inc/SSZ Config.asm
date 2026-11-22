SSZ_VariantOffset:
        cmpi.b #id_WORLD,(v_zone).w
        bne.s @notWorld
        jmp (World_VariantOffset).l
@notWorld:
        cmpi.b #id_ISL,(v_zone).w
        bne.s @notIsland
        jmp (Island_VariantOffset).l
@notIsland:
        cmpi.b #id_CTZ,(v_zone).w
        beq.w CTTZ_VariantOffset
        cmpi.b #id_MM,(v_zone).w
        beq.w MM_VariantOffset
        cmpi.b #id_AA,(v_zone).w
        beq.w AA_VariantOffset
        moveq #0,d0
        move.b (v_act).w,d0
        lsl.w #3,d0
        move.w (v_ssz_time).w,d1
        andi.w #4,d1
        add.w d1,d0
        rts
        include "_inc/SSZ Tables.asm"
SSZ_GetHeader:
        cmpi.b #id_WORLD,(v_zone).w
        bne.s @notWorld
        jmp (World_GetHeader).l
@notWorld:
        cmpi.b #id_ISL,(v_zone).w
        bne.s @notIsland
        jmp (Island_GetHeader).l
@notIsland:
        cmpi.b #id_CTZ,(v_zone).w
        beq.w CTTZ_GetHeader
        cmpi.b #id_MM,(v_zone).w
        beq.w MM_GetHeader
        cmpi.b #id_AA,(v_zone).w
        beq.w AA_GetHeader
        bsr.w SSZ_VariantOffset
        lsl.w #2,d0
        lea (SSZ_Headers).l,a2
        adda.w d0,a2
        rts
SSZ_LoadArt:
        cmpi.b #id_WORLD,(v_zone).w
        bne.s @notWorld
        jmp (World_LoadArt).l
@notWorld:
        cmpi.b #id_ISL,(v_zone).w
        bne.s @notIsland
        jmp (Island_LoadArt).l
@notIsland:
        cmpi.b #id_CTZ,(v_zone).w
        beq.w CTTZ_LoadArt
        cmpi.b #id_MM,(v_zone).w
        beq.w MM_LoadArt
        cmpi.b #id_AA,(v_zone).w
        beq.w AA_LoadArt
        movem.l d0-d7/a0-a6,-(sp)
        bsr.w SSZ_VariantOffset
        lea (SSZ_Art).l,a0
        movea.l (a0,d0.w),a0
        locVRAM 0
        jsr (NemDec).l
        movem.l (sp)+,d0-d7/a0-a6
        rts
SSZ_GetObjectList:
        cmpi.b #id_WORLD,(v_zone).w
        bne.s @notWorld
        jmp (World_GetObjectList).l
@notWorld:
        cmpi.b #id_ISL,(v_zone).w
        bne.s @notIsland
        jmp (Island_GetObjectList).l
@notIsland:
        cmpi.b #id_CTZ,(v_zone).w
        beq.w CTTZ_GetObjectList
        cmpi.b #id_MM,(v_zone).w
        beq.w MM_GetObjectList
        cmpi.b #id_AA,(v_zone).w
        beq.w AA_GetObjectList
        moveq #0,d0
        move.b (v_act).w,d0
        lsl.w #4,d0
        move.w (v_ssz_time).w,d1
        andi.w #6,d1
        add.w d1,d1
        add.w d1,d0
        lea (SSZ_ObjectLists).l,a0
        movea.l (a0,d0.w),a0
        rts
        include "_inc/SSZ Scenery.asm"
; SSZ's extended archive rows are staged through the SSZ-only 128-byte VBlank
; scratch buffer. No SH-2 asset reads are introduced during gameplay.
SSZ_UploadTerrainRow:
        cmpi.b #id_SSZ,(v_zone).w
        bhs.s @ssz
        jmp (BBZ_UploadArt).l
@ssz:
        movem.l d0/a0-a1,-(sp)
        lea (v_ssz_dmascratch).w,a1
        ; Each MOVE.L is two code bytes. Enter the unrolled copy at the
        ; exact 4-byte-aligned run length (at most 128 bytes), avoiding a
        ; DBF per longword during the busiest original animation ticks.
        move.w #128,d0
        sub.w d1,d0
        lsr.w #1,d0
        jmp @copy(pc,d0.w)
@copy:
        rept 32
        move.l (a0)+,(a1)+
        endr
        lea (v_ssz_dmascratch).w,a0
        jsr (BBZ_UploadArt).l
        movem.l (sp)+,d0/a0-a1
        rts

SSZ_RemapPLC:
        cmpi.b #id_SSZ,(v_zone).w
        blo.s @done
        cmpi.w #plcid_Main2,d0
        bne.s @explode
        move.w #plcid_SSZMain2,d0
        rts
@explode:
        cmpi.w #plcid_Explode,d0
        bne.s @over
        move.w #plcid_SSZExplode,d0
        rts
@over:
        cmpi.w #plcid_GameOver,d0
        bne.s @sign
        move.w #plcid_SSZGameOver,d0
        rts
@sign:
        cmpi.w #plcid_Signpost,d0
        bne.s @done
        move.w #plcid_SSZSignpost,d0
@done:
        rts

; Fill at most four complete background rows per blank after a source section
; exchange. Ordinary camera edge updates continue alongside the bounded redraw.
SSZ_DrawBackground:
        tst.b (v_ssz_scenery+$1C).w
        bne.s @pending
        jmp (BBZ_DrawBackground).l
@pending:
        movem.l d0-d7/a0-a6,-(sp)
        moveq #3,d7
@redraw:
        moveq #16,d4
        sub.b (v_ssz_scenery+$1C).w,d4
        lsl.w #4,d4
        subi.w #16,d4
        move.w d7,-(sp)
        jsr (BBZ_DrawBackgroundRow).l
        move.w (sp)+,d7
        subq.b #1,(v_ssz_scenery+$1C).w
        beq.s @ready
        dbf d7,@redraw
@ready:
        movem.l (sp)+,d0-d7/a0-a6
        jmp (BBZ_DrawBackground).l

CTTZ_VariantOffset:
        jmp (CTTZ_VariantOffsetImpl).l
CTTZ_GetHeader:
        jmp (CTTZ_GetHeaderImpl).l
CTTZ_LoadArt:
        jmp (CTTZ_LoadArtImpl).l
CTTZ_GetObjectList:
        jmp (CTTZ_GetObjectListImpl).l

Island_VariantOffset:
        jmp (Island_VariantOffsetImpl).l
Island_GetHeader:
        jmp (Island_GetHeaderImpl).l
Island_LoadArt:
        jmp (Island_LoadArtImpl).l
Island_GetObjectList:
        jmp (Island_GetObjectListImpl).l

World_VariantOffset:
        jmp (World_VariantOffsetImpl).l

World_GetHeader:
        jmp (World_GetHeaderImpl).l

World_LoadArt:
        jmp (World_LoadArtImpl).l

World_GetObjectList:
        jmp (World_GetObjectListImpl).l
