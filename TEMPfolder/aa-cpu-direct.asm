 org $7FC00
id_AA:equ 4
id_SSZ:equ 3
v_zone:equ $FFFFFE10
v_act:equ $FFFFFE11
BBZ_TileRows:equ $1BFBA
SSZ_RowSets:equ $24244
AA_RowSets:equ $26422
AA_VariantOffset:equ $26260
SSZ_VariantOffset:equ $2406E
vdp_control_port:equ $C00004
v_vdp_buffer2:equ $FFFFF640
stopZ80:macro
 move.w #$100,($A11100).l
 endm
waitZ80:macro
.w:
 btst #0,($A11100).l
 bne.s .w
 endm
startZ80:macro
 move.w #0,($A11100).l
 endm
 tst.b ($FFFFF5DF).w
 beq.s fallback
 cmpa.w #$8008,a4
 bne.s fallback
 cmpi.b #4,($FFFFFE10).w
 beq.w PrototypeCPUFG
fallback:
 dc.b $48,$E7,$FF,$FE,$0C,$38,$00,$04,$FE,$10
 jmp ($1C114).l
PrototypeCPUFG:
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
        movea.l (a2,d0.w),a2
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
        cmpi.b #id_SSZ,(v_zone).w
        blo.s @contiguous
        lsl.w #2,d1
        movea.l (a2,d1.w),a0
        bra.s @chunkRowsReady
@contiguous:
        lsl.l #8,d1
        add.l d1,d1
        movea.l a2,a0
        adda.l d1,a0
@chunkRowsReady:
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
        bsr.w CPUCopy
        movem.l (sp)+,d1-d2/a0
        adda.w #32,a0
        addi.w #$80,d2
        bsr.w CPUCopy
        sub.w d7,d6
        lsl.w #4,d7
        add.w d7,d5
        tst.w d6
        bne.w @stripe
        startZ80
        movem.l (sp)+,d0-d7/a0-a6
        rts

CPUCopy:
 move.w d2,d0
 andi.w #$3FFF,d0
 ori.w #$4000,d0
 swap d0
 rol.w #2,d2
 andi.w #3,d2
 move.w d2,d0
 ori.w #$80,d2
 move.w d2,(v_vdp_buffer2).w
 move.l d0,($C00004).l
 lea ($C00000).l,a5
 lsr.w #2,d1
 subq.w #1,d1
.copy:
 move.l (a0)+,(a5)
 dbf d1,.copy
 rts
