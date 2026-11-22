World_RuntimeArt0: incbin "artunc/World Runtime Art0.kos"
        even
World_RuntimeArt1: incbin "artunc/World Runtime Art1.kos"
        even
World_SharedArt equ World_RuntimeArt0
World_SharedChunks: incbin "artunc/World Shared Runtime Chunks.kos"
        even
World_RowPairs: incbin "artunc/World Shared Row Pairs.bin"
        even
World_Rows:
        dc.l World_RowChunk0
        dc.l World_RowChunk1
        dc.l World_RowChunk2
        dc.l World_RowChunk3
        dc.l World_RowChunk4
        dc.l World_RowChunk5
        dc.l World_RowChunk6
        dc.l World_RowChunk7
        dc.l World_RowChunk8
        dc.l World_RowChunk9
        dc.l World_RowChunk10
        dc.l World_RowChunk11
        dc.l World_RowChunk12
        dc.l World_RowChunk13
        dc.l World_RowChunk14
        dc.l World_RowChunk15
        dc.l World_RowChunk16
        dc.l World_RowChunk17
        dc.l World_RowChunk18
        dc.l World_RowChunk19
        dc.l World_RowChunk20
        dc.l World_RowChunk21
        dc.l World_RowChunk22
        dc.l World_RowChunk23
        dc.l World_RowChunk24
        dc.l World_RowChunk25
        dc.l World_RowChunk26
        dc.l World_RowChunk27
        dc.l World_RowChunk28
        dc.l World_RowChunk29
        dc.l World_RowChunk30
        dc.l World_RowChunk31
        dc.l World_RowChunk32
        dc.l World_RowChunk33
        dc.l World_RowChunk34
        dc.l World_RowChunk35
        dc.l World_RowChunk36
        dc.l World_RowChunk37
        dc.l World_RowChunk38
        dc.l World_RowChunk39
        dc.l World_RowChunk40
        dc.l World_RowChunk41
        dc.l World_RowChunk42
        dc.l World_RowChunk43
        dc.l World_RowChunk44
        dc.l World_RowChunk45
        dc.l World_RowChunk46
        dc.l World_RowChunk47
        dc.l World_RowChunk48
        dc.l World_RowChunk49
        dc.l World_RowChunk50
        dc.l World_RowChunk51
        dc.l World_RowChunk52
        dc.l World_RowChunk53
        dc.l World_RowChunk54
        dc.l World_RowChunk55
        dc.l World_RowChunk56
        dc.l World_RowChunk57
        dc.l World_RowChunk58
        dc.l World_RowChunk59
        dc.l World_RowChunk60
        dc.l World_RowChunk61
        dc.l World_RowChunk62
        dc.l World_RowChunk63
        dc.l World_RowChunk64
World_RowChunk0:
        dc.l World_RowPairs+0,World_RowPairs+0,World_RowPairs+0,World_RowPairs+0,World_RowPairs+0,World_RowPairs+0,World_RowPairs+0,World_RowPairs+0
World_RowChunk1:
        dc.l World_RowPairs+64,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64
World_RowChunk2:
        dc.l World_RowPairs+128,World_RowPairs+192,World_RowPairs+256,World_RowPairs+320,World_RowPairs+384,World_RowPairs+448,World_RowPairs+512,World_RowPairs+576
World_RowChunk3:
        dc.l World_RowPairs+64,World_RowPairs+640,World_RowPairs+704,World_RowPairs+768,World_RowPairs+832,World_RowPairs+896,World_RowPairs+960,World_RowPairs+1024
World_RowChunk4:
        dc.l World_RowPairs+1088,World_RowPairs+1152,World_RowPairs+1152,World_RowPairs+1152,World_RowPairs+1216,World_RowPairs+1280,World_RowPairs+1344,World_RowPairs+1344
World_RowChunk5:
        dc.l World_RowPairs+1408,World_RowPairs+1472,World_RowPairs+1472,World_RowPairs+1472,World_RowPairs+1472,World_RowPairs+1472,World_RowPairs+1472,World_RowPairs+1472
World_RowChunk6:
        dc.l World_RowPairs+1536,World_RowPairs+1600,World_RowPairs+1664,World_RowPairs+1728,World_RowPairs+1792,World_RowPairs+1856,World_RowPairs+1920,World_RowPairs+1984
World_RowChunk7:
        dc.l World_RowPairs+2048,World_RowPairs+2112,World_RowPairs+2176,World_RowPairs+2240,World_RowPairs+2304,World_RowPairs+2368,World_RowPairs+2432,World_RowPairs+2496
World_RowChunk8:
        dc.l World_RowPairs+2560,World_RowPairs+2624,World_RowPairs+2688,World_RowPairs+2752,World_RowPairs+2816,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64
World_RowChunk9:
        dc.l World_RowPairs+2880,World_RowPairs+2944,World_RowPairs+3008,World_RowPairs+2752,World_RowPairs+2816,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64
World_RowChunk10:
        dc.l World_RowPairs+3072,World_RowPairs+2944,World_RowPairs+3008,World_RowPairs+2752,World_RowPairs+2816,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64
World_RowChunk11:
        dc.l World_RowPairs+3136,World_RowPairs+3200,World_RowPairs+3264,World_RowPairs+2752,World_RowPairs+2816,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64
World_RowChunk12:
        dc.l World_RowPairs+3328,World_RowPairs+3392,World_RowPairs+3456,World_RowPairs+2752,World_RowPairs+2816,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64
World_RowChunk13:
        dc.l World_RowPairs+3520,World_RowPairs+3584,World_RowPairs+3648,World_RowPairs+2752,World_RowPairs+2816,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64
World_RowChunk14:
        dc.l World_RowPairs+3712,World_RowPairs+3776,World_RowPairs+3840,World_RowPairs+3904,World_RowPairs+3968,World_RowPairs+4032,World_RowPairs+64,World_RowPairs+64
World_RowChunk15:
        dc.l World_RowPairs+64,World_RowPairs+64,World_RowPairs+64,World_RowPairs+4096,World_RowPairs+4160,World_RowPairs+4224,World_RowPairs+4288,World_RowPairs+4352
World_RowChunk16:
        dc.l World_RowPairs+64,World_RowPairs+64,World_RowPairs+4416,World_RowPairs+4480,World_RowPairs+4544,World_RowPairs+4608,World_RowPairs+4672,World_RowPairs+4736
World_RowChunk17:
        dc.l World_RowPairs+4800,World_RowPairs+4864,World_RowPairs+4928,World_RowPairs+4992,World_RowPairs+5056,World_RowPairs+5120,World_RowPairs+5184,World_RowPairs+5248
World_RowChunk18:
        dc.l World_RowPairs+5312,World_RowPairs+64,World_RowPairs+64,World_RowPairs+2752,World_RowPairs+2816,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64
World_RowChunk19:
        dc.l World_RowPairs+5376,World_RowPairs+5440,World_RowPairs+5504,World_RowPairs+5568,World_RowPairs+5632,World_RowPairs+5696,World_RowPairs+5760,World_RowPairs+5824
World_RowChunk20:
        dc.l World_RowPairs+5888,World_RowPairs+5952,World_RowPairs+6016,World_RowPairs+6080,World_RowPairs+6144,World_RowPairs+6208,World_RowPairs+6272,World_RowPairs+6336
World_RowChunk21:
        dc.l World_RowPairs+6400,World_RowPairs+6464,World_RowPairs+6528,World_RowPairs+6592,World_RowPairs+6656,World_RowPairs+6464,World_RowPairs+6720,World_RowPairs+6784
World_RowChunk22:
        dc.l World_RowPairs+6848,World_RowPairs+6912,World_RowPairs+6976,World_RowPairs+7040,World_RowPairs+7104,World_RowPairs+6912,World_RowPairs+7168,World_RowPairs+7232
World_RowChunk23:
        dc.l World_RowPairs+7296,World_RowPairs+7360,World_RowPairs+7424,World_RowPairs+7488,World_RowPairs+7552,World_RowPairs+7616,World_RowPairs+7680,World_RowPairs+7744
World_RowChunk24:
        dc.l World_RowPairs+7808,World_RowPairs+7872,World_RowPairs+7936,World_RowPairs+8000,World_RowPairs+8064,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64
World_RowChunk25:
        dc.l World_RowPairs+8128,World_RowPairs+8192,World_RowPairs+8256,World_RowPairs+8320,World_RowPairs+8384,World_RowPairs+8448,World_RowPairs+8512,World_RowPairs+8576
World_RowChunk26:
        dc.l World_RowPairs+8640,World_RowPairs+8704,World_RowPairs+8768,World_RowPairs+8832,World_RowPairs+8896,World_RowPairs+8960,World_RowPairs+9024,World_RowPairs+9088
World_RowChunk27:
        dc.l World_RowPairs+9152,World_RowPairs+9216,World_RowPairs+9280,World_RowPairs+9344,World_RowPairs+9408,World_RowPairs+9472,World_RowPairs+9536,World_RowPairs+9600
World_RowChunk28:
        dc.l World_RowPairs+9664,World_RowPairs+9728,World_RowPairs+9792,World_RowPairs+9856,World_RowPairs+9920,World_RowPairs+9984,World_RowPairs+64,World_RowPairs+64
World_RowChunk29:
        dc.l World_RowPairs+10048,World_RowPairs+10112,World_RowPairs+10176,World_RowPairs+10240,World_RowPairs+10304,World_RowPairs+10368,World_RowPairs+64,World_RowPairs+64
World_RowChunk30:
        dc.l World_RowPairs+10432,World_RowPairs+10496,World_RowPairs+10560,World_RowPairs+10624,World_RowPairs+10688,World_RowPairs+10752,World_RowPairs+64,World_RowPairs+64
World_RowChunk31:
        dc.l World_RowPairs+10816,World_RowPairs+10880,World_RowPairs+10944,World_RowPairs+11008,World_RowPairs+11072,World_RowPairs+11136,World_RowPairs+7616,World_RowPairs+7680
World_RowChunk32:
        dc.l World_RowPairs+11200,World_RowPairs+11264,World_RowPairs+11264,World_RowPairs+11328,World_RowPairs+11392,World_RowPairs+11392,World_RowPairs+64,World_RowPairs+64
World_RowChunk33:
        dc.l World_RowPairs+11456,World_RowPairs+11520,World_RowPairs+11584,World_RowPairs+11648,World_RowPairs+11712,World_RowPairs+11776,World_RowPairs+8448,World_RowPairs+8512
World_RowChunk34:
        dc.l World_RowPairs+11840,World_RowPairs+11904,World_RowPairs+11968,World_RowPairs+12032,World_RowPairs+12096,World_RowPairs+11904,World_RowPairs+11968,World_RowPairs+12032
World_RowChunk35:
        dc.l World_RowPairs+12160,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64
World_RowChunk36:
        dc.l World_RowPairs+12224,World_RowPairs+12288,World_RowPairs+12352,World_RowPairs+12416,World_RowPairs+12480,World_RowPairs+12288,World_RowPairs+12352,World_RowPairs+12544
World_RowChunk37:
        dc.l World_RowPairs+12608,World_RowPairs+12672,World_RowPairs+12736,World_RowPairs+12800,World_RowPairs+12864,World_RowPairs+12672,World_RowPairs+12928,World_RowPairs+12992
World_RowChunk38:
        dc.l World_RowPairs+13056,World_RowPairs+13120,World_RowPairs+13184,World_RowPairs+13248,World_RowPairs+13312,World_RowPairs+13376,World_RowPairs+13440,World_RowPairs+13504
World_RowChunk39:
        dc.l World_RowPairs+13568,World_RowPairs+13632,World_RowPairs+13696,World_RowPairs+13760,World_RowPairs+13568,World_RowPairs+13824,World_RowPairs+13888,World_RowPairs+13952
World_RowChunk40:
        dc.l World_RowPairs+11200,World_RowPairs+11264,World_RowPairs+11264,World_RowPairs+11328,World_RowPairs+11200,World_RowPairs+11264,World_RowPairs+11264,World_RowPairs+11328
World_RowChunk41:
        dc.l World_RowPairs+14016,World_RowPairs+14080,World_RowPairs+14144,World_RowPairs+14208,World_RowPairs+14016,World_RowPairs+14080,World_RowPairs+14272,World_RowPairs+14336
World_RowChunk42:
        dc.l World_RowPairs+12096,World_RowPairs+14400,World_RowPairs+14464,World_RowPairs+14528,World_RowPairs+14592,World_RowPairs+14656,World_RowPairs+14720,World_RowPairs+13760
World_RowChunk43:
        dc.l World_RowPairs+64,World_RowPairs+64,World_RowPairs+64,World_RowPairs+14784,World_RowPairs+14848,World_RowPairs+14912,World_RowPairs+14976,World_RowPairs+11328
World_RowChunk44:
        dc.l World_RowPairs+15040,World_RowPairs+15104,World_RowPairs+15168,World_RowPairs+15232,World_RowPairs+15296,World_RowPairs+15360,World_RowPairs+15424,World_RowPairs+15488
World_RowChunk45:
        dc.l World_RowPairs+15552,World_RowPairs+15616,World_RowPairs+15680,World_RowPairs+15744,World_RowPairs+15808,World_RowPairs+10368,World_RowPairs+64,World_RowPairs+64
World_RowChunk46:
        dc.l World_RowPairs+15872,World_RowPairs+15936,World_RowPairs+16000,World_RowPairs+16064,World_RowPairs+16128,World_RowPairs+16192,World_RowPairs+16256,World_RowPairs+16320
World_RowChunk47:
        dc.l World_RowPairs+64,World_RowPairs+64,World_RowPairs+64,World_RowPairs+2752,World_RowPairs+2816,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64
World_RowChunk48:
        dc.l World_RowPairs+6400,World_RowPairs+6464,World_RowPairs+6528,World_RowPairs+6592,World_RowPairs+6656,World_RowPairs+6464,World_RowPairs+16384,World_RowPairs+16448
World_RowChunk49:
        dc.l World_RowPairs+64,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64,World_RowPairs+64
World_RowChunk50:
        dc.l World_RowPairs+16512,World_RowPairs+16576,World_RowPairs+16640,World_RowPairs+16704,World_RowPairs+16512,World_RowPairs+16576,World_RowPairs+16640,World_RowPairs+16704
World_RowChunk51:
        dc.l World_RowPairs+16768,World_RowPairs+16832,World_RowPairs+16896,World_RowPairs+16960,World_RowPairs+16768,World_RowPairs+16832,World_RowPairs+16896,World_RowPairs+16960
World_RowChunk52:
        dc.l World_RowPairs+17024,World_RowPairs+17088,World_RowPairs+17152,World_RowPairs+17216,World_RowPairs+17024,World_RowPairs+17088,World_RowPairs+17152,World_RowPairs+17216
World_RowChunk53:
        dc.l World_RowPairs+17280,World_RowPairs+17344,World_RowPairs+17408,World_RowPairs+17472,World_RowPairs+17536,World_RowPairs+17600,World_RowPairs+17664,World_RowPairs+17728
World_RowChunk54:
        dc.l World_RowPairs+17792,World_RowPairs+17856,World_RowPairs+17408,World_RowPairs+17472,World_RowPairs+17920,World_RowPairs+17984,World_RowPairs+18048,World_RowPairs+18112
World_RowChunk55:
        dc.l World_RowPairs+18176,World_RowPairs+18240,World_RowPairs+18304,World_RowPairs+18368,World_RowPairs+18432,World_RowPairs+18496,World_RowPairs+18560,World_RowPairs+18624
World_RowChunk56:
        dc.l World_RowPairs+18688,World_RowPairs+18752,World_RowPairs+18816,World_RowPairs+18880,World_RowPairs+18944,World_RowPairs+19008,World_RowPairs+19072,World_RowPairs+19136
World_RowChunk57:
        dc.l World_RowPairs+19200,World_RowPairs+19264,World_RowPairs+19328,World_RowPairs+19392,World_RowPairs+19456,World_RowPairs+19520,World_RowPairs+19584,World_RowPairs+19648
World_RowChunk58:
        dc.l World_RowPairs+19712,World_RowPairs+17408,World_RowPairs+17472,World_RowPairs+17536,World_RowPairs+17600,World_RowPairs+17664,World_RowPairs+17728,World_RowPairs+19776
World_RowChunk59:
        dc.l World_RowPairs+19712,World_RowPairs+17408,World_RowPairs+17472,World_RowPairs+17920,World_RowPairs+17984,World_RowPairs+18048,World_RowPairs+18112,World_RowPairs+19840
World_RowChunk60:
        dc.l World_RowPairs+19904,World_RowPairs+19968,World_RowPairs+20032,World_RowPairs+20096,World_RowPairs+20160,World_RowPairs+20224,World_RowPairs+20288,World_RowPairs+20352
World_RowChunk61:
        dc.l World_RowPairs+19776,World_RowPairs+20416,World_RowPairs+20480,World_RowPairs+20544,World_RowPairs+20608,World_RowPairs+20672,World_RowPairs+64,World_RowPairs+64
World_RowChunk62:
        dc.l World_RowPairs+19840,World_RowPairs+20416,World_RowPairs+20480,World_RowPairs+20544,World_RowPairs+20608,World_RowPairs+20672,World_RowPairs+64,World_RowPairs+64
World_RowChunk63:
        dc.l World_RowPairs+20736,World_RowPairs+20800,World_RowPairs+20864,World_RowPairs+20544,World_RowPairs+20608,World_RowPairs+20672,World_RowPairs+64,World_RowPairs+64
World_RowChunk64:
        dc.l World_RowPairs+20928,World_RowPairs+20800,World_RowPairs+20864,World_RowPairs+20544,World_RowPairs+20608,World_RowPairs+20672,World_RowPairs+64,World_RowPairs+64
World_Primary: incbin "collide/World Primary.bin"
        even
World_Secondary: incbin "collide/World Secondary.bin"
        even
World1_MD_Layout: incbin "artunc/World1-MD Packed Layout.kos"
        even
World1_MD_Regions: incbin "artunc/World1-MD Packed Regions.kos"
        even
World1_SN_Layout: equ World1_MD_Layout
World1_SN_Regions: equ World1_MD_Regions
World_Pal1_0: incbin "palette/World Entrance Morning.bin"
        even
World_Pal1_1: incbin "palette/World Entrance Day.bin"
        even
World_Pal1_2: incbin "palette/World Entrance Evening.bin"
        even
World_Pal1_3: incbin "palette/World Entrance Night.bin"
        even
World_Objects1_0: incbin "objpos/world-morning.bin"
        even
World_Objects1_1: equ World_Objects1_0
World_Objects1_2: equ World_Objects1_0
World_Objects1_3: equ World_Objects1_0
