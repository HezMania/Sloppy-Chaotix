; BBZ exact64-byte row pairs. Native rows retain the original direct ROM DMA
; path; columns use the established scratch buffers. Stage1 offsets are bytes.
BBZ_StreamDictionaryRow:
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
        movea.l (a2,d0.w),a2
        move.w d4,d0
        lsr.w #5,d0
        andi.w #$7C,d0
        movea.w (a4,d0.w),a3
        stopZ80
        waitZ80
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
        move.w d4,d0
        andi.w #$70,d0
        lsr.w #3,d0
        moveq #0,d1
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
        move.w (a0,d0.w),d1
        tst.b (v_act).w
        beq.s @byteOffset
        lsl.l #6,d1
@byteOffset:
        lea (BBZ_SharedRowPairs).l,a0
        adda.l d1,a0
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
        movem.l d1-d2/a0,-(sp)
        jsr (SSZ_UploadTerrainRow).l
        movem.l (sp)+,d1-d2/a0
        adda.w #32,a0
        addi.w #$80,d2
        jsr (SSZ_UploadTerrainRow).l
        sub.w d7,d6
        lsl.w #4,d7
        add.w d7,d5
        tst.w d6
        bne.w @stripe
        startZ80
        movem.l (sp)+,d0-d7/a0-a6
        rts


BBZ_StreamDictionaryColumn:
 tst.b (v_act).w
 bne.w BBZ_StreamDictionaryColumnCompact
 movem.l d0-d7/a0-a6,-(sp)
 add.w 4(a3),d4
 add.w (a3),d5
 andi.w #$FFF0,d4
 andi.w #$FFF0,d5
 move.w d4,-(sp)
 addq.w #1,d6
 move.w d6,d3
 ori.w #$8000,d2
 movea.w d2,a6
 lea (BBZ_TileRows1).l,a2
 move.l #BBZ_SharedRowPairs,d2
 lea (v_ssz_dmascratch).w,a1
 lea (v_ssz_dmascratch+128).w,a5
 subq.w #1,d6
@block:
 move.w d4,d0
 lsr.w #5,d0
 andi.w #$7C,d0
 movea.w (a4,d0.w),a0
 move.w d5,d0
 lsr.w #7,d0
 andi.w #$FF,d0
 cmp.w -8(a4),d0
 blo.s @cell
 cmpi.w #4,-8(a4)
 bne.s @blank
 andi.w #3,d0
 bra.s @cell
@blank:
 moveq #0,d1
 bra.s @source
@cell:
 moveq #0,d1
 move.b (a0,d0.w),d1
@source:
 lsl.w #2,d1
 movea.l a2,a0
 if Hybrid32X
 jsr (Mars_MapA0).l
 endc
 movea.l (a0,d1.w),a0
 move.w d4,d0
 andi.w #$70,d0
 lsr.w #3,d0

 if Hybrid32X

 jsr (Mars_MapA0).l

 endc

 move.w (a0,d0.w),d1
 movea.l d2,a0
 adda.w d1,a0
 move.w d5,d0
 andi.w #$70,d0
 lsr.w #2,d0
 adda.w d0,a0
 if Hybrid32X
 jsr (Mars_MapA0).l
 endc
 move.w (a0),(a1)+
 move.w 32(a0),(a1)+
 move.w 2(a0),(a5)+
 move.w 34(a0),(a5)+
 addi.w #16,d4
 dbf d6,@block
        move.w (sp)+,d4
        move.w d4,d2
        andi.w #$F0,d2
        lsl.w #4,d2
        move.w d5,d0
        andi.w #$1F0,d0
        lsr.w #2,d0
        or.w d0,d2
        move.w a6,d0
        or.w d0,d2
        move.w d4,d0
        andi.w #$F0,d0
        lsr.w #4,d0
        moveq #16,d7
        sub.w d0,d7
        cmp.w d3,d7
        bls.s @firstLength
        move.w d3,d7
@firstLength:
        stopZ80
        waitZ80
        lea (vdp_control_port).l,a5
        jsr (CBMD_Stride80).l
        jsr (CBMD_CheckActive).l
        beq.s @sourceRegsReady
        move.l #$9400977F,(a5)
        move.w #$96E3,(a5)
@sourceRegsReady:
        move.w d7,d1
        lsl.w #2,d1
        lea (v_ssz_dmascratch).w,a0
        jsr (MM_UploadStagedStrip).l
        adda.w #128,a0
        addq.w #2,d2
        jsr (MM_UploadStagedStrip).l
        sub.w d7,d3
        beq.s @done
        move.w d7,d0
        lsl.w #2,d0
        suba.w #128,a0
        adda.w d0,a0
        andi.w #$F0FF,d2
        subq.w #2,d2
        move.w d3,d1
        lsl.w #2,d1
        jsr (MM_UploadStagedStrip).l
        adda.w #128,a0
        addq.w #2,d2
        jsr (MM_UploadStagedStrip).l
@done:
        jsr (CBMD_Stride02).l
        startZ80
        movem.l (sp)+,d0-d7/a0-a6
        rts


BBZ_StreamDictionaryColumnCompact:
 movem.l d0-d7/a0-a6,-(sp)
 add.w 4(a3),d4
 add.w (a3),d5
 andi.w #$FFF0,d4
 andi.w #$FFF0,d5
 move.w d4,-(sp)
 addq.w #1,d6
 move.w d6,d3
 ori.w #$8000,d2
 movea.w d2,a6
 move.l #BBZ_SharedRowPairs,d2
 moveq #0,d0
 move.b (v_act).w,d0
 lsl.w #2,d0
 lea (BBZ_TileRows).l,a2
 movea.l (a2,d0.w),a2
 lea (v_ssz_dmascratch).w,a1
 lea (v_ssz_dmascratch+128).w,a5
 subq.w #1,d6
@block:
 move.w d4,d0
 lsr.w #5,d0
 andi.w #$7C,d0
 movea.w (a4,d0.w),a0
 move.w d5,d0
 lsr.w #7,d0
 andi.w #$FF,d0
 cmp.w -8(a4),d0
 blo.s @cell
 cmpi.w #4,-8(a4)
 bne.s @blank
 andi.w #3,d0
 bra.s @cell
@blank:
 moveq #0,d1
 bra.s @source
@cell:
 moveq #0,d1
 move.b (a0,d0.w),d1
@source:
 lsl.w #2,d1
 movea.l a2,a0
 if Hybrid32X
 jsr (Mars_MapA0).l
 endc
 movea.l (a0,d1.w),a0
 move.w d4,d0
 andi.w #$70,d0
 lsr.w #3,d0
 moveq #0,d1
 if Hybrid32X
 jsr (Mars_MapA0).l
 endc
 move.w (a0,d0.w),d1
 lsl.l #6,d1
 movea.l d2,a0
 adda.l d1,a0
 move.w d5,d0
 andi.w #$70,d0
 lsr.w #2,d0
 adda.w d0,a0
 if Hybrid32X
 jsr (Mars_MapA0).l
 endc
 move.w (a0),(a1)+
 move.w 32(a0),(a1)+
 move.w 2(a0),(a5)+
 move.w 34(a0),(a5)+
 addi.w #16,d4
 dbf d6,@block
        move.w (sp)+,d4
        move.w d4,d2
        andi.w #$F0,d2
        lsl.w #4,d2
        move.w d5,d0
        andi.w #$1F0,d0
        lsr.w #2,d0
        or.w d0,d2
        move.w a6,d0
        or.w d0,d2
        move.w d4,d0
        andi.w #$F0,d0
        lsr.w #4,d0
        moveq #16,d7
        sub.w d0,d7
        cmp.w d3,d7
        bls.s @firstLength
        move.w d3,d7
@firstLength:
        stopZ80
        waitZ80
        lea (vdp_control_port).l,a5
        jsr (CBMD_Stride80).l
        jsr (CBMD_CheckActive).l
        beq.s @sourceRegsReady
        move.l #$9400977F,(a5)
        move.w #$96E3,(a5)
@sourceRegsReady:
        move.w d7,d1
        lsl.w #2,d1
        lea (v_ssz_dmascratch).w,a0
        jsr (MM_UploadStagedStrip).l
        adda.w #128,a0
        addq.w #2,d2
        jsr (MM_UploadStagedStrip).l
        sub.w d7,d3
        beq.s @done
        move.w d7,d0
        lsl.w #2,d0
        suba.w #128,a0
        adda.w d0,a0
        andi.w #$F0FF,d2
        subq.w #2,d2
        move.w d3,d1
        lsl.w #2,d1
        jsr (MM_UploadStagedStrip).l
        adda.w #128,a0
        addq.w #2,d2
        jsr (MM_UploadStagedStrip).l
@done:
        jsr (CBMD_Stride02).l
        startZ80
        movem.l (sp)+,d0-d7/a0-a6
        rts

