 include "Constants.asm"
 include "Variables.asm"
 include "Macros.asm"
BBZ_StreamDictionaryColumnCompact equ $1CF1D2
MM_UploadStagedStrip equ $1D2D8
BBZ_SharedRowPairs equ $1A0870
 org $158000
BBZ_AbsoluteColumn:
 tst.b (v_act).w
 beq.s @act0
 jmp (BBZ_StreamDictionaryColumnCompact).l
@act0:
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
 lea (BBZ_AbsoluteHeaders).l,a2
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
 movea.l (a2,d1.w),a0
 move.w d4,d0
 andi.w #$70,d0
 lsr.w #2,d0

 movea.l (a0,d0.w),a0
 move.w d5,d0
 andi.w #$70,d0
 lsr.w #2,d0
 adda.w d0,a0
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
        move.w #$8F80,(a5)
        move.l #$9400977F,(a5)
        move.w #$96E3,(a5)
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
        move.w #$8F02,(vdp_control_port).l
        startZ80
        movem.l (sp)+,d0-d7/a0-a6
        rts


BBZ_AbsoluteHeaders:
 dc.l BBZ_AbsoluteHeader0,BBZ_AbsoluteHeader1,BBZ_AbsoluteHeader2,BBZ_AbsoluteHeader3
 dc.l BBZ_AbsoluteHeader4,BBZ_AbsoluteHeader5,BBZ_AbsoluteHeader6,BBZ_AbsoluteHeader7
 dc.l BBZ_AbsoluteHeader8,BBZ_AbsoluteHeader9,BBZ_AbsoluteHeader10,BBZ_AbsoluteHeader11
 dc.l BBZ_AbsoluteHeader12,BBZ_AbsoluteHeader13,BBZ_AbsoluteHeader14,BBZ_AbsoluteHeader15
 dc.l BBZ_AbsoluteHeader16,BBZ_AbsoluteHeader17,BBZ_AbsoluteHeader18,BBZ_AbsoluteHeader19
 dc.l BBZ_AbsoluteHeader20,BBZ_AbsoluteHeader21,BBZ_AbsoluteHeader22,BBZ_AbsoluteHeader23
 dc.l BBZ_AbsoluteHeader24,BBZ_AbsoluteHeader25,BBZ_AbsoluteHeader26,BBZ_AbsoluteHeader27
 dc.l BBZ_AbsoluteHeader28,BBZ_AbsoluteHeader29,BBZ_AbsoluteHeader30,BBZ_AbsoluteHeader31
 dc.l BBZ_AbsoluteHeader32,BBZ_AbsoluteHeader33,BBZ_AbsoluteHeader34,BBZ_AbsoluteHeader35
 dc.l BBZ_AbsoluteHeader36,BBZ_AbsoluteHeader37,BBZ_AbsoluteHeader38,BBZ_AbsoluteHeader39
 dc.l BBZ_AbsoluteHeader40,BBZ_AbsoluteHeader41,BBZ_AbsoluteHeader42,BBZ_AbsoluteHeader43
 dc.l BBZ_AbsoluteHeader44,BBZ_AbsoluteHeader45,BBZ_AbsoluteHeader46,BBZ_AbsoluteHeader47
 dc.l BBZ_AbsoluteHeader48,BBZ_AbsoluteHeader49,BBZ_AbsoluteHeader50,BBZ_AbsoluteHeader51
 dc.l BBZ_AbsoluteHeader52,BBZ_AbsoluteHeader53,BBZ_AbsoluteHeader54,BBZ_AbsoluteHeader55
 dc.l BBZ_AbsoluteHeader56,BBZ_AbsoluteHeader57,BBZ_AbsoluteHeader58,BBZ_AbsoluteHeader59
 dc.l BBZ_AbsoluteHeader60,BBZ_AbsoluteHeader61,BBZ_AbsoluteHeader62,BBZ_AbsoluteHeader63
 dc.l BBZ_AbsoluteHeader64,BBZ_AbsoluteHeader65,BBZ_AbsoluteHeader66,BBZ_AbsoluteHeader67
 dc.l BBZ_AbsoluteHeader68,BBZ_AbsoluteHeader69,BBZ_AbsoluteHeader70,BBZ_AbsoluteHeader71
 dc.l BBZ_AbsoluteHeader72,BBZ_AbsoluteHeader73,BBZ_AbsoluteHeader74,BBZ_AbsoluteHeader75
 dc.l BBZ_AbsoluteHeader76,BBZ_AbsoluteHeader77,BBZ_AbsoluteHeader78,BBZ_AbsoluteHeader79
 dc.l BBZ_AbsoluteHeader80,BBZ_AbsoluteHeader81,BBZ_AbsoluteHeader82,BBZ_AbsoluteHeader83
 dc.l BBZ_AbsoluteHeader84,BBZ_AbsoluteHeader85,BBZ_AbsoluteHeader86,BBZ_AbsoluteHeader87
 dc.l BBZ_AbsoluteHeader88,BBZ_AbsoluteHeader89,BBZ_AbsoluteHeader90,BBZ_AbsoluteHeader91
 dc.l BBZ_AbsoluteHeader92,BBZ_AbsoluteHeader93
BBZ_AbsoluteHeader0: dc.l BBZ_SharedRowPairs+0,BBZ_SharedRowPairs+0,BBZ_SharedRowPairs+0,BBZ_SharedRowPairs+0,BBZ_SharedRowPairs+0,BBZ_SharedRowPairs+0,BBZ_SharedRowPairs+0,BBZ_SharedRowPairs+0
BBZ_AbsoluteHeader1: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64
BBZ_AbsoluteHeader2: dc.l BBZ_SharedRowPairs+128,BBZ_SharedRowPairs+192,BBZ_SharedRowPairs+256,BBZ_SharedRowPairs+320,BBZ_SharedRowPairs+384,BBZ_SharedRowPairs+448,BBZ_SharedRowPairs+512,BBZ_SharedRowPairs+576
BBZ_AbsoluteHeader3: dc.l BBZ_SharedRowPairs+640,BBZ_SharedRowPairs+704,BBZ_SharedRowPairs+768,BBZ_SharedRowPairs+832,BBZ_SharedRowPairs+896,BBZ_SharedRowPairs+960,BBZ_SharedRowPairs+1024,BBZ_SharedRowPairs+1088
BBZ_AbsoluteHeader4: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+1152,BBZ_SharedRowPairs+1216,BBZ_SharedRowPairs+1280
BBZ_AbsoluteHeader5: dc.l BBZ_SharedRowPairs+1344,BBZ_SharedRowPairs+1408,BBZ_SharedRowPairs+1472,BBZ_SharedRowPairs+1536,BBZ_SharedRowPairs+1600,BBZ_SharedRowPairs+1664,BBZ_SharedRowPairs+1728,BBZ_SharedRowPairs+1792
BBZ_AbsoluteHeader6: dc.l BBZ_SharedRowPairs+1856,BBZ_SharedRowPairs+1920,BBZ_SharedRowPairs+1984,BBZ_SharedRowPairs+2048,BBZ_SharedRowPairs+2112,BBZ_SharedRowPairs+2176,BBZ_SharedRowPairs+2240,BBZ_SharedRowPairs+2304
BBZ_AbsoluteHeader7: dc.l BBZ_SharedRowPairs+2368,BBZ_SharedRowPairs+2432,BBZ_SharedRowPairs+2496,BBZ_SharedRowPairs+2560,BBZ_SharedRowPairs+2624,BBZ_SharedRowPairs+2688,BBZ_SharedRowPairs+2752,BBZ_SharedRowPairs+2816
BBZ_AbsoluteHeader8: dc.l BBZ_SharedRowPairs+1856,BBZ_SharedRowPairs+1920,BBZ_SharedRowPairs+2240,BBZ_SharedRowPairs+2304,BBZ_SharedRowPairs+2112,BBZ_SharedRowPairs+2176,BBZ_SharedRowPairs+1984,BBZ_SharedRowPairs+2048
BBZ_AbsoluteHeader9: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+2880,BBZ_SharedRowPairs+2944,BBZ_SharedRowPairs+3008,BBZ_SharedRowPairs+3072,BBZ_SharedRowPairs+3136,BBZ_SharedRowPairs+3200,BBZ_SharedRowPairs+3264
BBZ_AbsoluteHeader10: dc.l BBZ_SharedRowPairs+3328,BBZ_SharedRowPairs+3392,BBZ_SharedRowPairs+3456,BBZ_SharedRowPairs+3520,BBZ_SharedRowPairs+3584,BBZ_SharedRowPairs+3648,BBZ_SharedRowPairs+3712,BBZ_SharedRowPairs+3776
BBZ_AbsoluteHeader11: dc.l BBZ_SharedRowPairs+3840,BBZ_SharedRowPairs+3904,BBZ_SharedRowPairs+3968,BBZ_SharedRowPairs+4032,BBZ_SharedRowPairs+4096,BBZ_SharedRowPairs+4160,BBZ_SharedRowPairs+4224,BBZ_SharedRowPairs+4288
BBZ_AbsoluteHeader12: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+4352,BBZ_SharedRowPairs+4416,BBZ_SharedRowPairs+4480,BBZ_SharedRowPairs+4544
BBZ_AbsoluteHeader13: dc.l BBZ_SharedRowPairs+4608,BBZ_SharedRowPairs+4672,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64
BBZ_AbsoluteHeader14: dc.l BBZ_SharedRowPairs+4736,BBZ_SharedRowPairs+4800,BBZ_SharedRowPairs+4864,BBZ_SharedRowPairs+4928,BBZ_SharedRowPairs+4992,BBZ_SharedRowPairs+5056,BBZ_SharedRowPairs+5120,BBZ_SharedRowPairs+5184
BBZ_AbsoluteHeader15: dc.l BBZ_SharedRowPairs+5248,BBZ_SharedRowPairs+5312,BBZ_SharedRowPairs+5376,BBZ_SharedRowPairs+5440,BBZ_SharedRowPairs+5504,BBZ_SharedRowPairs+5568,BBZ_SharedRowPairs+5632,BBZ_SharedRowPairs+5696
BBZ_AbsoluteHeader16: dc.l BBZ_SharedRowPairs+5760,BBZ_SharedRowPairs+5824,BBZ_SharedRowPairs+5888,BBZ_SharedRowPairs+5952,BBZ_SharedRowPairs+6016,BBZ_SharedRowPairs+5248,BBZ_SharedRowPairs+5312,BBZ_SharedRowPairs+6080
BBZ_AbsoluteHeader17: dc.l BBZ_SharedRowPairs+6144,BBZ_SharedRowPairs+6208,BBZ_SharedRowPairs+6272,BBZ_SharedRowPairs+6336,BBZ_SharedRowPairs+6400,BBZ_SharedRowPairs+6464,BBZ_SharedRowPairs+6528,BBZ_SharedRowPairs+6592
BBZ_AbsoluteHeader18: dc.l BBZ_SharedRowPairs+6656,BBZ_SharedRowPairs+6720,BBZ_SharedRowPairs+6784,BBZ_SharedRowPairs+6848,BBZ_SharedRowPairs+6912,BBZ_SharedRowPairs+6976,BBZ_SharedRowPairs+7040,BBZ_SharedRowPairs+7104
BBZ_AbsoluteHeader19: dc.l BBZ_SharedRowPairs+7168,BBZ_SharedRowPairs+7232,BBZ_SharedRowPairs+7296,BBZ_SharedRowPairs+7360,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64
BBZ_AbsoluteHeader20: dc.l BBZ_SharedRowPairs+7424,BBZ_SharedRowPairs+7488,BBZ_SharedRowPairs+7424,BBZ_SharedRowPairs+7488,BBZ_SharedRowPairs+7552,BBZ_SharedRowPairs+7616,BBZ_SharedRowPairs+2752,BBZ_SharedRowPairs+2816
BBZ_AbsoluteHeader21: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+7680,BBZ_SharedRowPairs+4416,BBZ_SharedRowPairs+4480,BBZ_SharedRowPairs+7744,BBZ_SharedRowPairs+7808,BBZ_SharedRowPairs+7872,BBZ_SharedRowPairs+7936
BBZ_AbsoluteHeader22: dc.l BBZ_SharedRowPairs+8000,BBZ_SharedRowPairs+8064,BBZ_SharedRowPairs+8128,BBZ_SharedRowPairs+8192,BBZ_SharedRowPairs+8256,BBZ_SharedRowPairs+8320,BBZ_SharedRowPairs+8384,BBZ_SharedRowPairs+8448
BBZ_AbsoluteHeader23: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+7168,BBZ_SharedRowPairs+8512,BBZ_SharedRowPairs+8576
BBZ_AbsoluteHeader24: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+8640,BBZ_SharedRowPairs+8704,BBZ_SharedRowPairs+8768,BBZ_SharedRowPairs+5248,BBZ_SharedRowPairs+8832,BBZ_SharedRowPairs+8896,BBZ_SharedRowPairs+8960
BBZ_AbsoluteHeader25: dc.l BBZ_SharedRowPairs+9024,BBZ_SharedRowPairs+9088,BBZ_SharedRowPairs+9152,BBZ_SharedRowPairs+9216,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64
BBZ_AbsoluteHeader26: dc.l BBZ_SharedRowPairs+5248,BBZ_SharedRowPairs+5312,BBZ_SharedRowPairs+9280,BBZ_SharedRowPairs+9344,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64
BBZ_AbsoluteHeader27: dc.l BBZ_SharedRowPairs+9408,BBZ_SharedRowPairs+9472,BBZ_SharedRowPairs+9536,BBZ_SharedRowPairs+9600,BBZ_SharedRowPairs+9664,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64
BBZ_AbsoluteHeader28: dc.l BBZ_SharedRowPairs+9728,BBZ_SharedRowPairs+9792,BBZ_SharedRowPairs+9856,BBZ_SharedRowPairs+9920,BBZ_SharedRowPairs+9984,BBZ_SharedRowPairs+10048,BBZ_SharedRowPairs+10112,BBZ_SharedRowPairs+10176
BBZ_AbsoluteHeader29: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+7168,BBZ_SharedRowPairs+10240
BBZ_AbsoluteHeader30: dc.l BBZ_SharedRowPairs+10304,BBZ_SharedRowPairs+10368,BBZ_SharedRowPairs+7424,BBZ_SharedRowPairs+7488,BBZ_SharedRowPairs+7424,BBZ_SharedRowPairs+7488,BBZ_SharedRowPairs+7424,BBZ_SharedRowPairs+7488
BBZ_AbsoluteHeader31: dc.l BBZ_SharedRowPairs+7424,BBZ_SharedRowPairs+7488,BBZ_SharedRowPairs+7424,BBZ_SharedRowPairs+7488,BBZ_SharedRowPairs+10432,BBZ_SharedRowPairs+5248,BBZ_SharedRowPairs+5312,BBZ_SharedRowPairs+10496
BBZ_AbsoluteHeader32: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+10560,BBZ_SharedRowPairs+10624,BBZ_SharedRowPairs+10688,BBZ_SharedRowPairs+10752,BBZ_SharedRowPairs+10816,BBZ_SharedRowPairs+10880
BBZ_AbsoluteHeader33: dc.l BBZ_SharedRowPairs+10944,BBZ_SharedRowPairs+11008,BBZ_SharedRowPairs+11072,BBZ_SharedRowPairs+11136,BBZ_SharedRowPairs+11200,BBZ_SharedRowPairs+11264,BBZ_SharedRowPairs+11328,BBZ_SharedRowPairs+11392
BBZ_AbsoluteHeader34: dc.l BBZ_SharedRowPairs+11456,BBZ_SharedRowPairs+11520,BBZ_SharedRowPairs+11584,BBZ_SharedRowPairs+11648,BBZ_SharedRowPairs+11712,BBZ_SharedRowPairs+11776,BBZ_SharedRowPairs+11840,BBZ_SharedRowPairs+11904
BBZ_AbsoluteHeader35: dc.l BBZ_SharedRowPairs+11968,BBZ_SharedRowPairs+12032,BBZ_SharedRowPairs+12096,BBZ_SharedRowPairs+12160,BBZ_SharedRowPairs+12224,BBZ_SharedRowPairs+12288,BBZ_SharedRowPairs+12352,BBZ_SharedRowPairs+12416
BBZ_AbsoluteHeader36: dc.l BBZ_SharedRowPairs+12480,BBZ_SharedRowPairs+12544,BBZ_SharedRowPairs+12608,BBZ_SharedRowPairs+12672,BBZ_SharedRowPairs+12736,BBZ_SharedRowPairs+12800,BBZ_SharedRowPairs+12864,BBZ_SharedRowPairs+12928
BBZ_AbsoluteHeader37: dc.l BBZ_SharedRowPairs+12992,BBZ_SharedRowPairs+13056,BBZ_SharedRowPairs+13120,BBZ_SharedRowPairs+13184,BBZ_SharedRowPairs+13248,BBZ_SharedRowPairs+13312,BBZ_SharedRowPairs+13376,BBZ_SharedRowPairs+13440
BBZ_AbsoluteHeader38: dc.l BBZ_SharedRowPairs+13504,BBZ_SharedRowPairs+13568,BBZ_SharedRowPairs+13632,BBZ_SharedRowPairs+13696,BBZ_SharedRowPairs+13760,BBZ_SharedRowPairs+13824,BBZ_SharedRowPairs+13888,BBZ_SharedRowPairs+13952
BBZ_AbsoluteHeader39: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+14016,BBZ_SharedRowPairs+14080,BBZ_SharedRowPairs+14144,BBZ_SharedRowPairs+14208,BBZ_SharedRowPairs+14272
BBZ_AbsoluteHeader40: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+14336,BBZ_SharedRowPairs+14400,BBZ_SharedRowPairs+14464,BBZ_SharedRowPairs+14528,BBZ_SharedRowPairs+14592,BBZ_SharedRowPairs+2752,BBZ_SharedRowPairs+2816
BBZ_AbsoluteHeader41: dc.l BBZ_SharedRowPairs+14656,BBZ_SharedRowPairs+14720,BBZ_SharedRowPairs+14784,BBZ_SharedRowPairs+14848,BBZ_SharedRowPairs+14912,BBZ_SharedRowPairs+14976,BBZ_SharedRowPairs+15040,BBZ_SharedRowPairs+15104
BBZ_AbsoluteHeader42: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+15168,BBZ_SharedRowPairs+14720,BBZ_SharedRowPairs+14784,BBZ_SharedRowPairs+15232
BBZ_AbsoluteHeader43: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+15296,BBZ_SharedRowPairs+15360,BBZ_SharedRowPairs+15424,BBZ_SharedRowPairs+15488,BBZ_SharedRowPairs+15552,BBZ_SharedRowPairs+15616,BBZ_SharedRowPairs+15680
BBZ_AbsoluteHeader44: dc.l BBZ_SharedRowPairs+2752,BBZ_SharedRowPairs+15744,BBZ_SharedRowPairs+15808,BBZ_SharedRowPairs+15872,BBZ_SharedRowPairs+15936,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64
BBZ_AbsoluteHeader45: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+7168,BBZ_SharedRowPairs+8512,BBZ_SharedRowPairs+16000,BBZ_SharedRowPairs+16064
BBZ_AbsoluteHeader46: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+16128,BBZ_SharedRowPairs+16192,BBZ_SharedRowPairs+16256,BBZ_SharedRowPairs+16320,BBZ_SharedRowPairs+16384,BBZ_SharedRowPairs+16448,BBZ_SharedRowPairs+16512
BBZ_AbsoluteHeader47: dc.l BBZ_SharedRowPairs+16576,BBZ_SharedRowPairs+16640,BBZ_SharedRowPairs+3456,BBZ_SharedRowPairs+3520,BBZ_SharedRowPairs+16704,BBZ_SharedRowPairs+16768,BBZ_SharedRowPairs+16832,BBZ_SharedRowPairs+3776
BBZ_AbsoluteHeader48: dc.l BBZ_SharedRowPairs+16896,BBZ_SharedRowPairs+16960,BBZ_SharedRowPairs+17024,BBZ_SharedRowPairs+17088,BBZ_SharedRowPairs+17152,BBZ_SharedRowPairs+17216,BBZ_SharedRowPairs+17280,BBZ_SharedRowPairs+17344
BBZ_AbsoluteHeader49: dc.l BBZ_SharedRowPairs+17408,BBZ_SharedRowPairs+17472,BBZ_SharedRowPairs+17536,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64
BBZ_AbsoluteHeader50: dc.l BBZ_SharedRowPairs+17600,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64
BBZ_AbsoluteHeader51: dc.l BBZ_SharedRowPairs+17664,BBZ_SharedRowPairs+17728,BBZ_SharedRowPairs+17792,BBZ_SharedRowPairs+17856,BBZ_SharedRowPairs+17920,BBZ_SharedRowPairs+17984,BBZ_SharedRowPairs+18048,BBZ_SharedRowPairs+18112
BBZ_AbsoluteHeader52: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+18176,BBZ_SharedRowPairs+18240,BBZ_SharedRowPairs+18304,BBZ_SharedRowPairs+15360,BBZ_SharedRowPairs+15424
BBZ_AbsoluteHeader53: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+18368,BBZ_SharedRowPairs+18432,BBZ_SharedRowPairs+18496
BBZ_AbsoluteHeader54: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+10944,BBZ_SharedRowPairs+11008,BBZ_SharedRowPairs+18560,BBZ_SharedRowPairs+18624
BBZ_AbsoluteHeader55: dc.l BBZ_SharedRowPairs+18688,BBZ_SharedRowPairs+18752,BBZ_SharedRowPairs+18816,BBZ_SharedRowPairs+18880,BBZ_SharedRowPairs+18944,BBZ_SharedRowPairs+19008,BBZ_SharedRowPairs+19072,BBZ_SharedRowPairs+19136
BBZ_AbsoluteHeader56: dc.l BBZ_SharedRowPairs+19200,BBZ_SharedRowPairs+19264,BBZ_SharedRowPairs+19328,BBZ_SharedRowPairs+19392,BBZ_SharedRowPairs+19456,BBZ_SharedRowPairs+19520,BBZ_SharedRowPairs+19584,BBZ_SharedRowPairs+19648
BBZ_AbsoluteHeader57: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+7168,BBZ_SharedRowPairs+19712,BBZ_SharedRowPairs+19776,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64
BBZ_AbsoluteHeader58: dc.l BBZ_SharedRowPairs+2752,BBZ_SharedRowPairs+2816,BBZ_SharedRowPairs+19840,BBZ_SharedRowPairs+19904,BBZ_SharedRowPairs+19968,BBZ_SharedRowPairs+20032,BBZ_SharedRowPairs+12544,BBZ_SharedRowPairs+64
BBZ_AbsoluteHeader59: dc.l BBZ_SharedRowPairs+20096,BBZ_SharedRowPairs+20160,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64
BBZ_AbsoluteHeader60: dc.l BBZ_SharedRowPairs+20224,BBZ_SharedRowPairs+20288,BBZ_SharedRowPairs+20352,BBZ_SharedRowPairs+20416,BBZ_SharedRowPairs+7424,BBZ_SharedRowPairs+7488,BBZ_SharedRowPairs+7424,BBZ_SharedRowPairs+7488
BBZ_AbsoluteHeader61: dc.l BBZ_SharedRowPairs+20480,BBZ_SharedRowPairs+20544,BBZ_SharedRowPairs+9920,BBZ_SharedRowPairs+20608,BBZ_SharedRowPairs+20672,BBZ_SharedRowPairs+20736,BBZ_SharedRowPairs+20800,BBZ_SharedRowPairs+20864
BBZ_AbsoluteHeader62: dc.l BBZ_SharedRowPairs+20928,BBZ_SharedRowPairs+20992,BBZ_SharedRowPairs+21056,BBZ_SharedRowPairs+21120,BBZ_SharedRowPairs+21184,BBZ_SharedRowPairs+21248,BBZ_SharedRowPairs+21312,BBZ_SharedRowPairs+21376
BBZ_AbsoluteHeader63: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+21440,BBZ_SharedRowPairs+21504,BBZ_SharedRowPairs+21568,BBZ_SharedRowPairs+21632,BBZ_SharedRowPairs+21696,BBZ_SharedRowPairs+2752,BBZ_SharedRowPairs+2816
BBZ_AbsoluteHeader64: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+21760,BBZ_SharedRowPairs+21824,BBZ_SharedRowPairs+21888,BBZ_SharedRowPairs+21952,BBZ_SharedRowPairs+2752,BBZ_SharedRowPairs+2816
BBZ_AbsoluteHeader65: dc.l BBZ_SharedRowPairs+7424,BBZ_SharedRowPairs+7488,BBZ_SharedRowPairs+7424,BBZ_SharedRowPairs+7488,BBZ_SharedRowPairs+7424,BBZ_SharedRowPairs+7488,BBZ_SharedRowPairs+7424,BBZ_SharedRowPairs+7488
BBZ_AbsoluteHeader66: dc.l BBZ_SharedRowPairs+22016,BBZ_SharedRowPairs+22080,BBZ_SharedRowPairs+22144,BBZ_SharedRowPairs+22208,BBZ_SharedRowPairs+22272,BBZ_SharedRowPairs+22336,BBZ_SharedRowPairs+22400,BBZ_SharedRowPairs+22464
BBZ_AbsoluteHeader67: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+22528,BBZ_SharedRowPairs+22592,BBZ_SharedRowPairs+22656,BBZ_SharedRowPairs+5248,BBZ_SharedRowPairs+8832,BBZ_SharedRowPairs+22720,BBZ_SharedRowPairs+22784
BBZ_AbsoluteHeader68: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+8640,BBZ_SharedRowPairs+22848,BBZ_SharedRowPairs+22912,BBZ_SharedRowPairs+5248,BBZ_SharedRowPairs+5312,BBZ_SharedRowPairs+10496
BBZ_AbsoluteHeader69: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+22976,BBZ_SharedRowPairs+23040,BBZ_SharedRowPairs+23104,BBZ_SharedRowPairs+23168
BBZ_AbsoluteHeader70: dc.l BBZ_SharedRowPairs+23232,BBZ_SharedRowPairs+23296,BBZ_SharedRowPairs+12608,BBZ_SharedRowPairs+12672,BBZ_SharedRowPairs+12736,BBZ_SharedRowPairs+12800,BBZ_SharedRowPairs+23360,BBZ_SharedRowPairs+23424
BBZ_AbsoluteHeader71: dc.l BBZ_SharedRowPairs+23488,BBZ_SharedRowPairs+23552,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64
BBZ_AbsoluteHeader72: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+23616,BBZ_SharedRowPairs+23680,BBZ_SharedRowPairs+23744,BBZ_SharedRowPairs+23808,BBZ_SharedRowPairs+23872
BBZ_AbsoluteHeader73: dc.l BBZ_SharedRowPairs+23936,BBZ_SharedRowPairs+24000,BBZ_SharedRowPairs+24064,BBZ_SharedRowPairs+24128,BBZ_SharedRowPairs+24192,BBZ_SharedRowPairs+5248,BBZ_SharedRowPairs+5312,BBZ_SharedRowPairs+10496
BBZ_AbsoluteHeader74: dc.l BBZ_SharedRowPairs+24256,BBZ_SharedRowPairs+24320,BBZ_SharedRowPairs+24384,BBZ_SharedRowPairs+24448,BBZ_SharedRowPairs+24512,BBZ_SharedRowPairs+5248,BBZ_SharedRowPairs+5312,BBZ_SharedRowPairs+24576
BBZ_AbsoluteHeader75: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+24640,BBZ_SharedRowPairs+24704,BBZ_SharedRowPairs+24768
BBZ_AbsoluteHeader76: dc.l BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+20928,BBZ_SharedRowPairs+24832,BBZ_SharedRowPairs+20544,BBZ_SharedRowPairs+9920,BBZ_SharedRowPairs+20608,BBZ_SharedRowPairs+24896,BBZ_SharedRowPairs+24960
BBZ_AbsoluteHeader77: dc.l BBZ_SharedRowPairs+25024,BBZ_SharedRowPairs+25088,BBZ_SharedRowPairs+25152,BBZ_SharedRowPairs+25216,BBZ_SharedRowPairs+25280,BBZ_SharedRowPairs+5248,BBZ_SharedRowPairs+5312,BBZ_SharedRowPairs+25344
BBZ_AbsoluteHeader78: dc.l BBZ_SharedRowPairs+25408,BBZ_SharedRowPairs+25472,BBZ_SharedRowPairs+25536,BBZ_SharedRowPairs+25600,BBZ_SharedRowPairs+25664,BBZ_SharedRowPairs+25728,BBZ_SharedRowPairs+25792,BBZ_SharedRowPairs+25856
BBZ_AbsoluteHeader79: dc.l BBZ_SharedRowPairs+25920,BBZ_SharedRowPairs+25984,BBZ_SharedRowPairs+26048,BBZ_SharedRowPairs+26112,BBZ_SharedRowPairs+26176,BBZ_SharedRowPairs+26240,BBZ_SharedRowPairs+26304,BBZ_SharedRowPairs+26368
BBZ_AbsoluteHeader80: dc.l BBZ_SharedRowPairs+26432,BBZ_SharedRowPairs+26496,BBZ_SharedRowPairs+26560,BBZ_SharedRowPairs+26624,BBZ_SharedRowPairs+26688,BBZ_SharedRowPairs+448,BBZ_SharedRowPairs+26752,BBZ_SharedRowPairs+26816
BBZ_AbsoluteHeader81: dc.l BBZ_SharedRowPairs+17600,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+64,BBZ_SharedRowPairs+7168,BBZ_SharedRowPairs+10240
BBZ_AbsoluteHeader82: dc.l BBZ_SharedRowPairs+26880,BBZ_SharedRowPairs+26944,BBZ_SharedRowPairs+17024,BBZ_SharedRowPairs+17088,BBZ_SharedRowPairs+17152,BBZ_SharedRowPairs+17216,BBZ_SharedRowPairs+17280,BBZ_SharedRowPairs+17344
BBZ_AbsoluteHeader83: dc.l BBZ_SharedRowPairs+27008,BBZ_SharedRowPairs+27072,BBZ_SharedRowPairs+27136,BBZ_SharedRowPairs+27200,BBZ_SharedRowPairs+27264,BBZ_SharedRowPairs+27328,BBZ_SharedRowPairs+27392,BBZ_SharedRowPairs+1792
BBZ_AbsoluteHeader84: dc.l BBZ_SharedRowPairs+27456,BBZ_SharedRowPairs+27520,BBZ_SharedRowPairs+27584,BBZ_SharedRowPairs+27648,BBZ_SharedRowPairs+27456,BBZ_SharedRowPairs+27520,BBZ_SharedRowPairs+27584,BBZ_SharedRowPairs+27648
BBZ_AbsoluteHeader85: dc.l BBZ_SharedRowPairs+27712,BBZ_SharedRowPairs+27776,BBZ_SharedRowPairs+27840,BBZ_SharedRowPairs+27904,BBZ_SharedRowPairs+27712,BBZ_SharedRowPairs+27776,BBZ_SharedRowPairs+27840,BBZ_SharedRowPairs+27904
BBZ_AbsoluteHeader86: dc.l BBZ_SharedRowPairs+27456,BBZ_SharedRowPairs+27520,BBZ_SharedRowPairs+27584,BBZ_SharedRowPairs+27648,BBZ_SharedRowPairs+27456,BBZ_SharedRowPairs+27968,BBZ_SharedRowPairs+28032,BBZ_SharedRowPairs+28096
BBZ_AbsoluteHeader87: dc.l BBZ_SharedRowPairs+27712,BBZ_SharedRowPairs+27776,BBZ_SharedRowPairs+27840,BBZ_SharedRowPairs+27904,BBZ_SharedRowPairs+27712,BBZ_SharedRowPairs+28160,BBZ_SharedRowPairs+28224,BBZ_SharedRowPairs+28288
BBZ_AbsoluteHeader88: dc.l BBZ_SharedRowPairs+28352,BBZ_SharedRowPairs+28416,BBZ_SharedRowPairs+28480,BBZ_SharedRowPairs+28544,BBZ_SharedRowPairs+28608,BBZ_SharedRowPairs+28672,BBZ_SharedRowPairs+28736,BBZ_SharedRowPairs+28800
BBZ_AbsoluteHeader89: dc.l BBZ_SharedRowPairs+28864,BBZ_SharedRowPairs+28928,BBZ_SharedRowPairs+28992,BBZ_SharedRowPairs+29056,BBZ_SharedRowPairs+29120,BBZ_SharedRowPairs+29184,BBZ_SharedRowPairs+29248,BBZ_SharedRowPairs+29312
BBZ_AbsoluteHeader90: dc.l BBZ_SharedRowPairs+29376,BBZ_SharedRowPairs+29440,BBZ_SharedRowPairs+29504,BBZ_SharedRowPairs+29568,BBZ_SharedRowPairs+29632,BBZ_SharedRowPairs+29696,BBZ_SharedRowPairs+29760,BBZ_SharedRowPairs+27648
BBZ_AbsoluteHeader91: dc.l BBZ_SharedRowPairs+29824,BBZ_SharedRowPairs+29888,BBZ_SharedRowPairs+29952,BBZ_SharedRowPairs+30016,BBZ_SharedRowPairs+29632,BBZ_SharedRowPairs+30080,BBZ_SharedRowPairs+30144,BBZ_SharedRowPairs+27904
BBZ_AbsoluteHeader92: dc.l BBZ_SharedRowPairs+30208,BBZ_SharedRowPairs+30272,BBZ_SharedRowPairs+30336,BBZ_SharedRowPairs+30400,BBZ_SharedRowPairs+30464,BBZ_SharedRowPairs+30528,BBZ_SharedRowPairs+30592,BBZ_SharedRowPairs+30656
BBZ_AbsoluteHeader93: dc.l BBZ_SharedRowPairs+30208,BBZ_SharedRowPairs+30272,BBZ_SharedRowPairs+30336,BBZ_SharedRowPairs+30400,BBZ_SharedRowPairs+30720,BBZ_SharedRowPairs+30784,BBZ_SharedRowPairs+30848,BBZ_SharedRowPairs+30912
