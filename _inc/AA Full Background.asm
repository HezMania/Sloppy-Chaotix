; AA's four-chunk-wide backdrop repeats at the native plane's 512-pixel width.
; A complete top/bottom strip needs one 256-byte DMA, independent of camera X.
AA_DrawFullBackgroundRow:
        cmpa.w #v_lvllayout+$A,a4
        bne.w @unsupported
        cmpi.w #4,-8(a4)
        bne.w @unsupported
        cmpi.w #16,-4(a4)
        bne.w @unsupported
        tst.b (v_aa_atlas_ready).w
        beq.w @unsupported
        moveq #0,d0
        move.b (v_act).w,d0
        lsl.w #2,d0
        lea (AA_FullBackgroundSets).l,a0
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
        movea.l (a0,d0.w),a0
        move.l a0,d0
        beq.w @unsupported
        add.w 4(a3),d4
        move.w d4,d0
        andi.w #$7F0,d0
        lsr.w #2,d0
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
        movea.l (a0,d0.w),a0
        jsr (CBMD_CheckActive).l
        beq.w AA_CaptureFullBackgroundRow
        stopZ80
        waitZ80
        lea (vdp_control_port).l,a5
        move.l #$93809400,(a5) ; 128 native tile words.
        move.l a0,d0
        if Hybrid32X
        jsr (Mars_DMAPhysicalD0).l
        endc
        lsr.l #1,d0
        move.w #$9500,d1
        move.b d0,d1
        move.w d1,(a5)
        lsr.l #8,d0
        move.w #$9600,d1
        move.b d0,d1
        move.w d1,(a5)
        lsr.l #8,d0
        andi.w #$7F,d0
        ori.w #$9700,d0
        move.w d0,(a5)
        andi.w #$F0,d4
        lsl.w #4,d4
        move.w #$6000,d0 ; VRAM E000's first command word, plus row.
        or.w d4,d0
        move.w #$83,d1
        jsr (v_aa_romdma_stub).w
        startZ80
        moveq #1,d0
        rts
@unsupported:
        moveq #0,d0
        rts

; The row's exact ROM bytes become owned RAM before any physical DMA setup.
; Retain the original helper's register/latch side effects without taking
; the Z80 bus or changing live VDP source registers during active display.
AA_CaptureFullBackgroundRow:
        move.l d2,-(sp)
        andi.w #$F0,d4
        lsl.w #4,d4
        move.w d4,d2
        ori.w #$E000,d2
        move.w #$100,d1
        jsr (BBZ_UploadArt).l
        move.l (sp)+,d2
        lea (vdp_control_port).l,a5
        if Hybrid32X
        move.b ($A15107).l,d2
        move.b d2,d3
        ori.b #1,d3
        endc
        move.w #$83,d1
        moveq #1,d0
        rts

; Original Chaotix StartDmaFromRom runs from RAM while RV changes cartridge
; visibility. Preserve DREQ enable/control instead of cancelling a live FIFO.
; Native-only builds need no 32X register access.
AA_ROMDMAStub:
        move.w sr,-(sp)
        ori.w #$700,sr
        if Hybrid32X
        move.b ($A15107).l,d2
        move.b d2,d3
        ori.b #1,d3
        move.b d3,($A15107).l
        endc
        move.w d0,(a5)
        move.w d1,(v_vdp_buffer2).w
        move.w (v_vdp_buffer2).w,(a5)
        if Hybrid32X
        move.b d2,($A15107).l
        endc
        move.w (sp)+,sr
        rts
AA_ROMDMAStubEnd:
        if AA_ROMDMAStubEnd-AA_ROMDMAStub>128
        inform 3,"AA ROM DMA stub exceeds its reserved 9C00..9C7F RAM"
        endc
        include "_inc/AA Full Background Tables.asm"
