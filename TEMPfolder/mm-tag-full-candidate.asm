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
        moveq #0,d3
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
        lsl.w #2,d1
        movea.l (a2,d1.w),a0
        move.l a0,d2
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
        bsr.w MM_CacheColumn
        move.w d7,d0
        add.w d0,d0
        subq.w #1,d0
@gather:
        move.w (a0),(a1)+
        move.w 2(a0),(a5)+
        adda.w #32,a0
        dbf d0,@gather
        sub.w d7,d6
        lsl.w #4,d7
        add.w d7,d4
        tst.w d6
        bne.w @stripe
        move.w (sp)+,d4
        tst.l d3
        bpl.w @restore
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
@restore:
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
        moveq #0,d3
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
@layoutRowReady:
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
        lsl.w #2,d1
        movea.l (a2,d1.w),a0
        move.l a0,d2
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
        bsr.w MM_CacheRow
        move.w d7,d0
        subq.w #1,d0
@copy:
        move.l (a0)+,(a1)+
        move.l 28(a0),(a5)+
        dbf d0,@copy
        sub.w d7,d6
        lsl.w #4,d7
        add.w d7,d5
        tst.w d6
        bne.w @stripe
        move.w (sp)+,d5
        tst.l d3
        bpl.w @restore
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


MM_CacheEntry:
 move.w d4,d0
 andi.w #$80,d0
 lsr.w #5,d0
 move.w d5,d1
 lsr.w #7,d1
 andi.w #3,d1
 or.w d1,d0
 move.w d0,d1
 add.w d0,d0
 add.w d1,d0
 lsl.w #2,d0
 move.w a6,d1
 andi.w #$2000,d1
 beq.s @fg
 addi.w #96,d0
@fg:
 lea ($FF6400).l,a3
 adda.w d0,a3
 cmp.l (a3),d2
 beq.s @same
 move.l d2,(a3)
 clr.l 4(a3)
 clr.l 8(a3)
@same:rts
MM_CacheRow:
        bsr.w MM_CacheEntry
        move.l 4(a3),d0
        and.l 8(a3),d0
        not.l d0
        bne.s @notFull
        rts
@notFull:
        move.l a2,-(sp)
        lea (MM_RowCoverageMasks).l,a2
        move.w d5,d0
        andi.w #$70,d0
        lsr.w #1,d0
        add.w d7,d0
        subq.w #1,d0
        move.b (a2,d0.w),d0
        move.w d4,d1
        andi.w #$70,d1
        lsr.w #4,d1
        lea 4(a3,d1.w),a3
        moveq #0,d1
        move.b (a3),d1
        and.b d0,d1
        cmp.b d0,d1
        beq.s @covered
        or.b d0,(a3)
        bset #31,d3
@covered:
        movea.l (sp)+,a2
        rts
MM_CacheColumn:
 bsr.w MM_CacheEntry
 move.l a2,-(sp)
 lea (MM_ColumnCoverageMasks).l,a2
 move.w d5,d0
 andi.w #$70,d0
 lsr.w #2,d0
 move.l (a2,d0.w),d2
 lea (MM_YCoverageMasks).l,a2
 move.w d4,d0
 andi.w #$70,d0
 lsr.w #1,d0
 add.w d7,d0
 subq.w #1,d0
 lsl.w #3,d0
 adda.w d0,a2
 move.l (a2),d1
 and.l d2,d1
 move.l 4(a3),d0
 and.l d1,d0
 cmp.l d1,d0
 bne.s @miss
 move.l 4(a2),d1
 and.l d2,d1
 move.l 8(a3),d0
 and.l d1,d0
 cmp.l d1,d0
 beq.s @covered
@miss:
 move.l (a2),d1
 and.l d2,d1
 or.l d1,4(a3)
 move.l 4(a2),d1
 and.l d2,d1
 or.l d1,8(a3)
 bset #31,d3
@covered:
 movea.l (sp)+,a2
 rts
MM_RowCoverageMasks: dc.b 1,3,7,15,31,63,127,255,2,6,14,30,62,126,254,254,4,12,28,60,124,252,252,252,8,24,56,120,248,248,248,248,16,48,112,240,240,240,240,240,32,96,224,224,224,224,224,224,64,192,192,192,192,192,192,192,128,128,128,128,128,128,128,128
        even
MM_ColumnCoverageMasks: dc.l $01010101,$02020202,$04040404,$08080808,$10101010,$20202020,$40404040,$80808080
MM_YCoverageMasks:
 dc.b 255,0,0,0,0,0,0,0
 dc.b 255,255,0,0,0,0,0,0
 dc.b 255,255,255,0,0,0,0,0
 dc.b 255,255,255,255,0,0,0,0
 dc.b 255,255,255,255,255,0,0,0
 dc.b 255,255,255,255,255,255,0,0
 dc.b 255,255,255,255,255,255,255,0
 dc.b 255,255,255,255,255,255,255,255
 dc.b 0,255,0,0,0,0,0,0
 dc.b 0,255,255,0,0,0,0,0
 dc.b 0,255,255,255,0,0,0,0
 dc.b 0,255,255,255,255,0,0,0
 dc.b 0,255,255,255,255,255,0,0
 dc.b 0,255,255,255,255,255,255,0
 dc.b 0,255,255,255,255,255,255,255
 dc.b 0,255,255,255,255,255,255,255
 dc.b 0,0,255,0,0,0,0,0
 dc.b 0,0,255,255,0,0,0,0
 dc.b 0,0,255,255,255,0,0,0
 dc.b 0,0,255,255,255,255,0,0
 dc.b 0,0,255,255,255,255,255,0
 dc.b 0,0,255,255,255,255,255,255
 dc.b 0,0,255,255,255,255,255,255
 dc.b 0,0,255,255,255,255,255,255
 dc.b 0,0,0,255,0,0,0,0
 dc.b 0,0,0,255,255,0,0,0
 dc.b 0,0,0,255,255,255,0,0
 dc.b 0,0,0,255,255,255,255,0
 dc.b 0,0,0,255,255,255,255,255
 dc.b 0,0,0,255,255,255,255,255
 dc.b 0,0,0,255,255,255,255,255
 dc.b 0,0,0,255,255,255,255,255
 dc.b 0,0,0,0,255,0,0,0
 dc.b 0,0,0,0,255,255,0,0
 dc.b 0,0,0,0,255,255,255,0
 dc.b 0,0,0,0,255,255,255,255
 dc.b 0,0,0,0,255,255,255,255
 dc.b 0,0,0,0,255,255,255,255
 dc.b 0,0,0,0,255,255,255,255
 dc.b 0,0,0,0,255,255,255,255
 dc.b 0,0,0,0,0,255,0,0
 dc.b 0,0,0,0,0,255,255,0
 dc.b 0,0,0,0,0,255,255,255
 dc.b 0,0,0,0,0,255,255,255
 dc.b 0,0,0,0,0,255,255,255
 dc.b 0,0,0,0,0,255,255,255
 dc.b 0,0,0,0,0,255,255,255
 dc.b 0,0,0,0,0,255,255,255
 dc.b 0,0,0,0,0,0,255,0
 dc.b 0,0,0,0,0,0,255,255
 dc.b 0,0,0,0,0,0,255,255
 dc.b 0,0,0,0,0,0,255,255
 dc.b 0,0,0,0,0,0,255,255
 dc.b 0,0,0,0,0,0,255,255
 dc.b 0,0,0,0,0,0,255,255
 dc.b 0,0,0,0,0,0,255,255
 dc.b 0,0,0,0,0,0,0,255
 dc.b 0,0,0,0,0,0,0,255
 dc.b 0,0,0,0,0,0,0,255
 dc.b 0,0,0,0,0,0,0,255
 dc.b 0,0,0,0,0,0,0,255
 dc.b 0,0,0,0,0,0,0,255
 dc.b 0,0,0,0,0,0,0,255
 dc.b 0,0,0,0,0,0,0,255
