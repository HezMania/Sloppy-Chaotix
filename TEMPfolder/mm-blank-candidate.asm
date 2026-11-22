 org $7F000
MM_RowSets equ $291AA
MM_VariantOffset equ $28FE8
v_ssz_dmascratch equ $FFFFC700
v_vdp_buffer2 equ $FFFFF640
vdp_control_port equ $C00004
; MM gathers the complete sixteen-block column before DMA. This preserves
; every source word while removing chunk-stripe DMA setup from the hot path.
; C700..C77F left / C780..C7FF right are shared VBlank-only staging.
MM_StreamPackedColumn:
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
        jsr (MM_VariantOffset).l
        lea (MM_RowSets).l,a2
        movea.l (a2,d0.w),a2
        lea (v_ssz_dmascratch).w,a1
        lea (v_ssz_dmascratch+128).w,a5
@stripe:
        move.w d4,d0
        lsr.w #5,d0
        andi.w #$7C,d0
        movea.w (a4,d0.w),a3
        move.w d5,d0
        lsr.w #7,d0
        andi.w #$FF,d0
        cmp.w -8(a4),d0
        blo.s @chunk
        moveq #0,d1
        bra.s @source
@chunk:
        moveq #0,d1
        move.b (a3,d0.w),d1
@source:
        move.w d1,d2
        lsl.w #2,d1
        movea.l (a2,d1.w),a0
        move.w d4,d0
        andi.w #$78,d0
        lsl.w #2,d0
        adda.w d0,a0
        move.w d5,d0
        andi.w #$70,d0
        lsr.w #2,d0
        adda.w d0,a0
        move.w d4,d0
        andi.w #$70,d0
        lsr.w #4,d0
        moveq #8,d7
        sub.w d0,d7
        cmp.w d6,d7
        bls.s @length
        move.w d6,d7
@length:
        tst.w d2
        bne.s @nonblank
        moveq #0,d0
        move.w d7,d1
        subq.w #1,d1
@fillBlank:
        move.l d0,(a1)+
        move.l d0,(a5)+
        dbf d1,@fillBlank
        bra.s @gathered
@nonblank:
        move.w d7,d0
        add.w d0,d0
        subq.w #1,d0
@gather:
        move.w (a0),(a1)+
        move.w 2(a0),(a5)+
        adda.w #32,a0
        dbf d0,@gather
@gathered:
        sub.w d7,d6
        lsl.w #4,d7
        add.w d7,d4
        tst.w d6
        bne.w @stripe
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
        move.w #$100,($A11100).l
@wait:
        btst #0,($A11100).l
        bne.s @wait
        lea (vdp_control_port).l,a5
        move.w #$8F80,(a5)
        move.l #$9400977F,(a5)
        move.w #$96E3,(a5)
        move.w d7,d1
        lsl.w #2,d1
        lea (v_ssz_dmascratch).w,a0
        bsr.w MM_UploadStagedStrip
        adda.w #128,a0
        addq.w #2,d2
        bsr.w MM_UploadStagedStrip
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
        bsr.w MM_UploadStagedStrip
        adda.w #128,a0
        addq.w #2,d2
        bsr.w MM_UploadStagedStrip
@done:
        move.w #$8F02,(vdp_control_port).l
        move.w #0,($A11100).l
        movem.l (sp)+,d0-d7/a0-a6
        rts

; Source staging is always FF:C700..C7FF: DMA high source E3/7F and
; length high zero were set once by the caller. Preserve all but D0.
MM_UploadStagedStrip:
        move.w d1,d0
        lsr.w #1,d0
        ori.w #$9300,d0
        move.w d0,(a5)
        move.w a0,d0
        lsr.w #1,d0
        andi.w #$FF,d0
        ori.w #$9500,d0
        move.w d0,(a5)
        move.w d2,d0
        andi.w #$3FFF,d0
        ori.w #$4000,d0
        move.w d0,(a5)
        move.w #$83,(v_vdp_buffer2).w
        move.w (v_vdp_buffer2).w,(a5)
        rts

 org $7F800
; Coalesce resident AA/SSZ chunk stripes into two complete native tile rows.
; C700..C77F holds at most 64 top tile words; C780..C7FF holds the bottom.
; Called only by VBlank terrain streaming, after native scenery uploads finish.
MM_StreamPackedRow:
        movem.l d0-d7/a0-a6,-(sp)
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
        jsr (MM_VariantOffset).l
        lea (MM_RowSets).l,a2
        movea.l (a2,d0.w),a2
        move.w d4,d0
        lsr.w #5,d0
        andi.w #$7C,d0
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
        move.w d1,d2
        lsl.w #2,d1
        movea.l (a2,d1.w),a0
        move.w d4,d0
        andi.w #$78,d0
        lsl.w #2,d0
        adda.w d0,a0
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
        tst.w d2
        bne.s @nonblank
        moveq #0,d0
        move.w d7,d1
        subq.w #1,d1
@fillBlank:
        move.l d0,(a1)+
        move.l d0,(a5)+
        dbf d1,@fillBlank
        bra.s @gathered
@nonblank:
        move.w d7,d0
        subq.w #1,d0
@copy:
        move.l (a0)+,(a1)+
        move.l 28(a0),(a5)+
        dbf d0,@copy
@gathered:
        sub.w d7,d6
        lsl.w #4,d7
        add.w d7,d5
        tst.w d6
        bne.w @stripe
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
        move.w #$100,($A11100).l
@wait:
        btst #0,($A11100).l
        bne.s @wait
        lea (vdp_control_port).l,a5
        move.l #$9400977F,(a5)
        move.w #$96E3,(a5)
        move.w d7,d1
        lsl.w #2,d1
        lea (v_ssz_dmascratch).w,a0
        bsr.w MM_UploadStagedStrip
        adda.w #128,a0
        addi.w #$80,d2
        bsr.w MM_UploadStagedStrip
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
        bsr.w MM_UploadStagedStrip
        adda.w #128,a0
        addi.w #$80,d2
        bsr.w MM_UploadStagedStrip
@done:
        move.w #0,($A11100).l
@restore:
        movem.l (sp)+,d0-d7/a0-a6
        rts

