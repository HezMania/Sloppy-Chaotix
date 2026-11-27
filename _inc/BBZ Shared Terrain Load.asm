; Stage-entry-only Nemesis filtering. Common art lives once in ROM; unused
; canonical tiles are decoded but never uploaded. The final VRAM tile layout
; is exactly the compact layout used by blocks, animation and live streaming.
BBZ_LoadSharedTerrain:
        movem.l d0-d7/a0-a6,-(sp)
        moveq #0,d0
        move.b (v_act).w,d0
        lsl.w #2,d0
        lea (BBZ_TileDestinationSets).l,a1
        movea.l (a1,d0.w),a2
        if Hybrid32X
        ; Art entry precedes LevelDataLoad/Level_ClrRam. The chunk buffer is
        ; transition scratch here, so keep the tile destinations independent
        ; of the source-art bank selected by each filtered Nemesis stream.
        move.w d0,d1
        lsr.w #1,d1
        lea (BBZ_TileDestinationSizes).l,a3
        move.w (a3,d1.w),d1
        lsr.w #1,d1
        subq.w #1,d1
        movea.l a2,a0
        jsr (Mars_MapA0).l
        lea (v_128x128).l,a1
@stageDestinations:
        move.w (a0)+,(a1)+
        dbf d1,@stageDestinations
        lea (v_128x128).l,a2
        endc
        lsl.w #2,d0
        lea (BBZ_SharedArtSets).l,a6
        adda.w d0,a6
        moveq #3,d7
@file:
        movea.l (a6)+,a0
        move.w d7,-(sp)
        bsr.w BBZ_DecodeSharedTiles
        move.w (sp)+,d7
        dbf d7,@file
        movem.l (sp)+,d0-d7/a0-a6
        rts

BBZ_DecodeSharedTiles:
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
        lea (v_ngfx_buffer).w,a1
        lea (BBZ_SharedNemRow).l,a3
        suba.l a4,a4
        move.w (a0)+,d2
        lsl.w #1,d2
        bcc.s @plain
        lea (BBZ_SharedNemRowXOR).l,a3
@plain:
        lsl.w #2,d2
        movea.w d2,a5
        moveq #8,d3
        moveq #0,d2
        moveq #0,d4
        jsr (NemDec_BuildCodeTable).l
        move.b (a0)+,d5
        asl.w #8,d5
        move.b (a0)+,d5
        move.w #16,d6
        jmp (NemDec_ProcessCompressedData).l

BBZ_SharedNemRowXOR:
        eor.l d4,d2
        move.l d2,d4
BBZ_SharedNemRow:
        cmpa.w #0,a4
        bne.s @row
        moveq #0,d7
        move.w (a2)+,d7
        cmpi.w #$FFFF,d7
        beq.s @skipTile
        lsl.l #2,d7
        lsr.w #2,d7
        ori.w #$4000,d7
        swap d7
        move.l d7,(vdp_control_port).l
        movea.w #8,a4
        bra.s @row
@skipTile:
        movea.l #$8008,a4
@row:
        move.w a4,d7
        bmi.s @skipRow
        move.l d4,(vdp_data_port).l
@skipRow:
        subq.l #1,a4
        move.w a4,d7
        andi.w #7,d7
        bne.s @remaining
        suba.l a4,a4
@remaining:
        subq.w #1,a5
        move.w a5,d4
        beq.s @done
        jmp (NemPCD_NewRow).l
@done:
        rts
