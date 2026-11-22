; Local MM terrain/placements; no reference reads in normal builds.
MM_SharedArt: incbin "artnem/MM Shared Terrain.bin"
        even
MM_SharedArtTiles: equ 547
MM1_MD_Art: incbin "artnem/MM1-MD Runtime Terrain.bin"
        even
MM1_MD_Blocks: equ 0 ; row archive supplies native terrain art
MM1_MD_Chunks: incbin "artunc/MM1-MD Runtime Chunks.bin"
        even
MM1_MD_Layout: incbin "artunc/MM1-MD Packed Layout.bin"
        even
MM1_MD_Regions: incbin "artunc/MM1-MD Packed Regions.bin"
        even
MM1_MD_Primary: incbin "collide/MM1-MD Primary.bin"
        even
MM1_MD_Secondary: incbin "collide/MM1-MD Secondary.bin"
        even
MM1_MD_Rows:
        dc.l MM_SharedRows+0,MM_SharedRows+512,MM_SharedRows+1024,MM_SharedRows+1536,MM_SharedRows+2048,MM_SharedRows+2560,MM_SharedRows+3072,MM_SharedRows+3584
        dc.l MM_SharedRows+4096,MM_SharedRows+4608,MM_SharedRows+5120,MM_SharedRows+5632,MM_SharedRows+6144,MM_SharedRows+6656,MM_SharedRows+7168,MM_SharedRows+7680
        dc.l MM_SharedRows+8192,MM_SharedRows+8704,MM_SharedRows+9216,MM_SharedRows+9728,MM_SharedRows+10240,MM_SharedRows+10752,MM_SharedRows+11264,MM_SharedRows+11776
        dc.l MM_SharedRows+12288,MM_SharedRows+12800,MM_SharedRows+13312,MM_SharedRows+13824,MM_SharedRows+14336,MM_SharedRows+14848,MM_SharedRows+15360,MM_SharedRows+15872
        dc.l MM_SharedRows+16384,MM_SharedRows+16896,MM_SharedRows+17408,MM_SharedRows+17920,MM_SharedRows+18432,MM_SharedRows+18944,MM_SharedRows+19456,MM_SharedRows+19968
        dc.l MM_SharedRows+20480,MM_SharedRows+20992,MM_SharedRows+21504,MM_SharedRows+22016,MM_SharedRows+22528,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+23040,MM_SharedRows+23552,MM_SharedRows+24064,MM_SharedRows+24576,MM_SharedRows+25088,MM_SharedRows+25600,MM_SharedRows+26112,MM_SharedRows+26624
        dc.l MM_SharedRows+27136,MM_SharedRows+27648,MM_SharedRows+28160,MM_SharedRows+28672,MM_SharedRows+29184,MM_SharedRows+29696,MM_SharedRows+30208,MM_SharedRows+30720
        dc.l MM_SharedRows+31232,MM_SharedRows+31744,MM_SharedRows+32256,MM_SharedRows+32768,MM_SharedRows+33280,MM_SharedRows+33792,MM_SharedRows+34304,MM_SharedRows+34816
        dc.l MM_SharedRows+35328,MM_SharedRows+35840,MM_SharedRows+36352,MM_SharedRows+36864,MM_SharedRows+37376,MM_SharedRows+37888,MM_SharedRows+38400,MM_SharedRows+38912
        dc.l MM_SharedRows+39424,MM_SharedRows+39936,MM_SharedRows+40448,MM_SharedRows+40960,MM_SharedRows+41472,MM_SharedRows+41984,MM_SharedRows+42496,MM_SharedRows+43008
        dc.l MM_SharedRows+43520,MM_SharedRows+44032,MM_SharedRows+44544,MM_SharedRows+45056,MM_SharedRows+45568,MM_SharedRows+46080,MM_SharedRows+46592,MM_SharedRows+47104
        dc.l MM_SharedRows+47616,MM_SharedRows+48128,MM_SharedRows+48640,MM_SharedRows+49152,MM_SharedRows+49664,MM_SharedRows+50176,MM_SharedRows+50688,MM_SharedRows+51200
        dc.l MM_SharedRows+51712,MM_SharedRows+52224,MM_SharedRows+52736,MM_SharedRows+53248,MM_SharedRows+53760,MM_SharedRows+54272,MM_SharedRows+54784,MM_SharedRows+55296
        dc.l MM_SharedRows+55808,MM_SharedRows+56320,MM_SharedRows+56832,MM_SharedRows+57344
MM1_MD_Background0: dc.w 17
        incbin "artunc/MM1-MD Runtime Background 0.bin"
        even
MM1_MD_Background1: equ MM1_MD_Background0
MM1_SN_Art: equ MM1_MD_Art
MM1_SN_Blocks: equ 0 ; row archive supplies native terrain art
MM1_SN_Chunks: equ MM1_MD_Chunks
MM1_SN_Layout: equ MM1_MD_Layout
MM1_SN_Regions: equ MM1_MD_Regions
MM1_SN_Primary: equ MM1_MD_Primary
MM1_SN_Secondary: equ MM1_MD_Secondary
MM1_SN_Rows:
        dc.l MM_SharedRows+0,MM_SharedRows+512,MM_SharedRows+1024,MM_SharedRows+1536,MM_SharedRows+2048,MM_SharedRows+2560,MM_SharedRows+3072,MM_SharedRows+3584
        dc.l MM_SharedRows+4096,MM_SharedRows+4608,MM_SharedRows+5120,MM_SharedRows+5632,MM_SharedRows+6144,MM_SharedRows+6656,MM_SharedRows+7168,MM_SharedRows+7680
        dc.l MM_SharedRows+8192,MM_SharedRows+8704,MM_SharedRows+9216,MM_SharedRows+9728,MM_SharedRows+10240,MM_SharedRows+10752,MM_SharedRows+11264,MM_SharedRows+11776
        dc.l MM_SharedRows+12288,MM_SharedRows+12800,MM_SharedRows+13312,MM_SharedRows+13824,MM_SharedRows+14336,MM_SharedRows+14848,MM_SharedRows+15360,MM_SharedRows+15872
        dc.l MM_SharedRows+16384,MM_SharedRows+16896,MM_SharedRows+17408,MM_SharedRows+17920,MM_SharedRows+18432,MM_SharedRows+18944,MM_SharedRows+19456,MM_SharedRows+19968
        dc.l MM_SharedRows+20480,MM_SharedRows+20992,MM_SharedRows+21504,MM_SharedRows+22016,MM_SharedRows+22528,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+23040,MM_SharedRows+23552,MM_SharedRows+24064,MM_SharedRows+24576,MM_SharedRows+25088,MM_SharedRows+25600,MM_SharedRows+26112,MM_SharedRows+26624
        dc.l MM_SharedRows+27136,MM_SharedRows+27648,MM_SharedRows+28160,MM_SharedRows+28672,MM_SharedRows+29184,MM_SharedRows+29696,MM_SharedRows+30208,MM_SharedRows+30720
        dc.l MM_SharedRows+31232,MM_SharedRows+31744,MM_SharedRows+32256,MM_SharedRows+32768,MM_SharedRows+33280,MM_SharedRows+33792,MM_SharedRows+34304,MM_SharedRows+34816
        dc.l MM_SharedRows+35328,MM_SharedRows+35840,MM_SharedRows+36352,MM_SharedRows+36864,MM_SharedRows+37376,MM_SharedRows+37888,MM_SharedRows+38400,MM_SharedRows+38912
        dc.l MM_SharedRows+39424,MM_SharedRows+39936,MM_SharedRows+40448,MM_SharedRows+40960,MM_SharedRows+41472,MM_SharedRows+41984,MM_SharedRows+42496,MM_SharedRows+43008
        dc.l MM_SharedRows+43520,MM_SharedRows+44032,MM_SharedRows+44544,MM_SharedRows+45056,MM_SharedRows+45568,MM_SharedRows+46080,MM_SharedRows+46592,MM_SharedRows+47104
        dc.l MM_SharedRows+47616,MM_SharedRows+48128,MM_SharedRows+48640,MM_SharedRows+49152,MM_SharedRows+49664,MM_SharedRows+50176,MM_SharedRows+50688,MM_SharedRows+51200
        dc.l MM_SharedRows+51712,MM_SharedRows+52224,MM_SharedRows+52736,MM_SharedRows+53248,MM_SharedRows+53760,MM_SharedRows+54272,MM_SharedRows+54784,MM_SharedRows+55296
        dc.l MM_SharedRows+55808,MM_SharedRows+56320,MM_SharedRows+56832,MM_SharedRows+57344
MM1_SN_Background0: equ MM1_MD_Background0
MM1_SN_Background1: equ MM1_MD_Background0
MM2_MD_Art: incbin "artnem/MM2-MD Runtime Terrain.bin"
        even
MM2_MD_Blocks: equ 0 ; row archive supplies native terrain art
MM2_MD_Chunks: incbin "artunc/MM2-MD Runtime Chunks.bin"
        even
MM2_MD_Layout: incbin "artunc/MM2-MD Packed Layout.bin"
        even
MM2_MD_Regions: incbin "artunc/MM2-MD Packed Regions.bin"
        even
MM2_MD_Primary: incbin "collide/MM2-MD Primary.bin"
        even
MM2_MD_Secondary: incbin "collide/MM2-MD Secondary.bin"
        even
MM2_MD_Rows:
        dc.l MM_SharedRows+0,MM_SharedRows+512,MM_SharedRows+57856,MM_SharedRows+1024,MM_SharedRows+8704,MM_SharedRows+1536,MM_SharedRows+2560,MM_SharedRows+3072
        dc.l MM_SharedRows+3584,MM_SharedRows+4096,MM_SharedRows+4608,MM_SharedRows+5120,MM_SharedRows+5632,MM_SharedRows+58368,MM_SharedRows+58880,MM_SharedRows+59392
        dc.l MM_SharedRows+59904,MM_SharedRows+60416,MM_SharedRows+60928,MM_SharedRows+61440,MM_SharedRows+61952,MM_SharedRows+62464,MM_SharedRows+62976,MM_SharedRows+63488
        dc.l MM_SharedRows+64000,MM_SharedRows+64512,MM_SharedRows+65024,MM_SharedRows+65536,MM_SharedRows+66048,MM_SharedRows+66560,MM_SharedRows+67072,MM_SharedRows+67584
        dc.l MM_SharedRows+68096,MM_SharedRows+68608,MM_SharedRows+69120,MM_SharedRows+18432,MM_SharedRows+18944,MM_SharedRows+69632,MM_SharedRows+19968,MM_SharedRows+20480
        dc.l MM_SharedRows+70144,MM_SharedRows+70656,MM_SharedRows+71168,MM_SharedRows+71680,MM_SharedRows+22528,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+23040,MM_SharedRows+23552,MM_SharedRows+24064,MM_SharedRows+24576,MM_SharedRows+72192,MM_SharedRows+25088,MM_SharedRows+72704,MM_SharedRows+73216
        dc.l MM_SharedRows+26624,MM_SharedRows+73728,MM_SharedRows+27136,MM_SharedRows+27648,MM_SharedRows+74240,MM_SharedRows+28160,MM_SharedRows+28672,MM_SharedRows+74752
        dc.l MM_SharedRows+75264,MM_SharedRows+75776,MM_SharedRows+30720,MM_SharedRows+31232,MM_SharedRows+31744,MM_SharedRows+76288,MM_SharedRows+76800,MM_SharedRows+77312
        dc.l MM_SharedRows+34304,MM_SharedRows+34816,MM_SharedRows+77824,MM_SharedRows+35328,MM_SharedRows+78336,MM_SharedRows+35840,MM_SharedRows+78848,MM_SharedRows+37376
        dc.l MM_SharedRows+37888,MM_SharedRows+38400,MM_SharedRows+79360,MM_SharedRows+38912,MM_SharedRows+39424,MM_SharedRows+79872,MM_SharedRows+39936,MM_SharedRows+40448
        dc.l MM_SharedRows+41472,MM_SharedRows+80384,MM_SharedRows+80896,MM_SharedRows+41984,MM_SharedRows+42496,MM_SharedRows+43008,MM_SharedRows+43520,MM_SharedRows+44544
        dc.l MM_SharedRows+45056,MM_SharedRows+81408,MM_SharedRows+81920,MM_SharedRows+82432,MM_SharedRows+82944,MM_SharedRows+47104,MM_SharedRows+47616,MM_SharedRows+83456
        dc.l MM_SharedRows+83968,MM_SharedRows+84480,MM_SharedRows+84992,MM_SharedRows+85504,MM_SharedRows+86016,MM_SharedRows+86528,MM_SharedRows+87040,MM_SharedRows+87552
        dc.l MM_SharedRows+88064,MM_SharedRows+88576,MM_SharedRows+89088,MM_SharedRows+89600,MM_SharedRows+90112,MM_SharedRows+90624
MM2_MD_Background0: dc.w 16
        incbin "artunc/MM2-MD Runtime Background 0.bin"
        even
MM2_MD_Background1: equ MM2_MD_Background0
MM2_SN_Art: equ MM2_MD_Art
MM2_SN_Blocks: equ 0 ; row archive supplies native terrain art
MM2_SN_Chunks: equ MM2_MD_Chunks
MM2_SN_Layout: equ MM2_MD_Layout
MM2_SN_Regions: equ MM2_MD_Regions
MM2_SN_Primary: equ MM2_MD_Primary
MM2_SN_Secondary: equ MM2_MD_Secondary
MM2_SN_Rows:
        dc.l MM_SharedRows+0,MM_SharedRows+512,MM_SharedRows+57856,MM_SharedRows+1024,MM_SharedRows+8704,MM_SharedRows+1536,MM_SharedRows+2560,MM_SharedRows+3072
        dc.l MM_SharedRows+3584,MM_SharedRows+4096,MM_SharedRows+4608,MM_SharedRows+5120,MM_SharedRows+5632,MM_SharedRows+58368,MM_SharedRows+58880,MM_SharedRows+59392
        dc.l MM_SharedRows+59904,MM_SharedRows+60416,MM_SharedRows+60928,MM_SharedRows+61440,MM_SharedRows+61952,MM_SharedRows+62464,MM_SharedRows+62976,MM_SharedRows+63488
        dc.l MM_SharedRows+64000,MM_SharedRows+64512,MM_SharedRows+65024,MM_SharedRows+65536,MM_SharedRows+66048,MM_SharedRows+66560,MM_SharedRows+67072,MM_SharedRows+67584
        dc.l MM_SharedRows+68096,MM_SharedRows+68608,MM_SharedRows+69120,MM_SharedRows+18432,MM_SharedRows+18944,MM_SharedRows+69632,MM_SharedRows+19968,MM_SharedRows+20480
        dc.l MM_SharedRows+70144,MM_SharedRows+70656,MM_SharedRows+71168,MM_SharedRows+71680,MM_SharedRows+22528,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+23040,MM_SharedRows+23552,MM_SharedRows+24064,MM_SharedRows+24576,MM_SharedRows+72192,MM_SharedRows+25088,MM_SharedRows+72704,MM_SharedRows+73216
        dc.l MM_SharedRows+26624,MM_SharedRows+73728,MM_SharedRows+27136,MM_SharedRows+27648,MM_SharedRows+74240,MM_SharedRows+28160,MM_SharedRows+28672,MM_SharedRows+74752
        dc.l MM_SharedRows+75264,MM_SharedRows+75776,MM_SharedRows+30720,MM_SharedRows+31232,MM_SharedRows+31744,MM_SharedRows+76288,MM_SharedRows+76800,MM_SharedRows+77312
        dc.l MM_SharedRows+34304,MM_SharedRows+34816,MM_SharedRows+77824,MM_SharedRows+35328,MM_SharedRows+78336,MM_SharedRows+35840,MM_SharedRows+78848,MM_SharedRows+37376
        dc.l MM_SharedRows+37888,MM_SharedRows+38400,MM_SharedRows+79360,MM_SharedRows+38912,MM_SharedRows+39424,MM_SharedRows+79872,MM_SharedRows+39936,MM_SharedRows+40448
        dc.l MM_SharedRows+41472,MM_SharedRows+80384,MM_SharedRows+80896,MM_SharedRows+41984,MM_SharedRows+42496,MM_SharedRows+43008,MM_SharedRows+43520,MM_SharedRows+44544
        dc.l MM_SharedRows+45056,MM_SharedRows+81408,MM_SharedRows+81920,MM_SharedRows+82432,MM_SharedRows+82944,MM_SharedRows+47104,MM_SharedRows+47616,MM_SharedRows+83456
        dc.l MM_SharedRows+83968,MM_SharedRows+84480,MM_SharedRows+84992,MM_SharedRows+85504,MM_SharedRows+86016,MM_SharedRows+86528,MM_SharedRows+87040,MM_SharedRows+87552
        dc.l MM_SharedRows+88064,MM_SharedRows+88576,MM_SharedRows+89088,MM_SharedRows+89600,MM_SharedRows+90112,MM_SharedRows+90624
MM2_SN_Background0: equ MM2_MD_Background0
MM2_SN_Background1: equ MM2_MD_Background0
MM3_MD_Art: incbin "artnem/MM3-MD Runtime Terrain.bin"
        even
MM3_MD_Blocks: equ 0 ; row archive supplies native terrain art
MM3_MD_Chunks: incbin "artunc/MM3-MD Runtime Chunks.bin"
        even
MM3_MD_Layout: incbin "artunc/MM3-MD Packed Layout.bin"
        even
MM3_MD_Regions: equ MM2_MD_Regions
MM3_MD_Primary: incbin "collide/MM3-MD Primary.bin"
        even
MM3_MD_Secondary: incbin "collide/MM3-MD Secondary.bin"
        even
MM3_MD_Rows:
        dc.l MM_SharedRows+0,MM_SharedRows+512,MM_SharedRows+91136,MM_SharedRows+1024,MM_SharedRows+8704,MM_SharedRows+1536,MM_SharedRows+91648,MM_SharedRows+92160
        dc.l MM_SharedRows+2560,MM_SharedRows+3072,MM_SharedRows+3584,MM_SharedRows+4096,MM_SharedRows+4608,MM_SharedRows+92672,MM_SharedRows+5120,MM_SharedRows+93184
        dc.l MM_SharedRows+93696,MM_SharedRows+94208,MM_SharedRows+94720,MM_SharedRows+95232,MM_SharedRows+95744,MM_SharedRows+96256,MM_SharedRows+96768,MM_SharedRows+97280
        dc.l MM_SharedRows+97792,MM_SharedRows+98304,MM_SharedRows+98816,MM_SharedRows+99328,MM_SharedRows+99840,MM_SharedRows+100352,MM_SharedRows+100864,MM_SharedRows+101376
        dc.l MM_SharedRows+101888,MM_SharedRows+102400,MM_SharedRows+102912,MM_SharedRows+18432,MM_SharedRows+103424,MM_SharedRows+103936,MM_SharedRows+19968,MM_SharedRows+104448
        dc.l MM_SharedRows+104960,MM_SharedRows+105472,MM_SharedRows+105984,MM_SharedRows+106496,MM_SharedRows+107008,MM_SharedRows+107520,MM_SharedRows+108032,MM_SharedRows+108544
        dc.l MM_SharedRows+109056,MM_SharedRows+109568,MM_SharedRows+110080,MM_SharedRows+110592,MM_SharedRows+111104,MM_SharedRows+111616,MM_SharedRows+112128,MM_SharedRows+112640
        dc.l MM_SharedRows+113152,MM_SharedRows+113664,MM_SharedRows+114176,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+23040,MM_SharedRows+23552,MM_SharedRows+24064,MM_SharedRows+24576,MM_SharedRows+72192,MM_SharedRows+25088,MM_SharedRows+26624,MM_SharedRows+73728
        dc.l MM_SharedRows+27136,MM_SharedRows+27648,MM_SharedRows+74240,MM_SharedRows+28160,MM_SharedRows+28672,MM_SharedRows+30720,MM_SharedRows+31232,MM_SharedRows+31744
        dc.l MM_SharedRows+32768,MM_SharedRows+33280,MM_SharedRows+34304,MM_SharedRows+34816,MM_SharedRows+77824,MM_SharedRows+35328,MM_SharedRows+35840,MM_SharedRows+36352
        dc.l MM_SharedRows+37376,MM_SharedRows+37888,MM_SharedRows+38400,MM_SharedRows+38912,MM_SharedRows+39424,MM_SharedRows+79872,MM_SharedRows+39936,MM_SharedRows+40448
        dc.l MM_SharedRows+41472,MM_SharedRows+80384,MM_SharedRows+80896,MM_SharedRows+41984,MM_SharedRows+42496,MM_SharedRows+43008,MM_SharedRows+43520,MM_SharedRows+44032
        dc.l MM_SharedRows+44544,MM_SharedRows+45056,MM_SharedRows+114688,MM_SharedRows+115200,MM_SharedRows+115712,MM_SharedRows+116224,MM_SharedRows+116736,MM_SharedRows+117248
        dc.l MM_SharedRows+117760,MM_SharedRows+118272,MM_SharedRows+118784,MM_SharedRows+119296,MM_SharedRows+119808,MM_SharedRows+120320,MM_SharedRows+120832,MM_SharedRows+121344
        dc.l MM_SharedRows+121856,MM_SharedRows+122368,MM_SharedRows+122880,MM_SharedRows+123392,MM_SharedRows+123904,MM_SharedRows+124416,MM_SharedRows+124928,MM_SharedRows+125440
        dc.l MM_SharedRows+125952,MM_SharedRows+126464,MM_SharedRows+126976
MM3_MD_Background0: dc.w 16
        incbin "artunc/MM3-MD Runtime Background 0.bin"
        even
MM3_MD_Background1: equ MM3_MD_Background0
MM3_SN_Art: equ MM3_MD_Art
MM3_SN_Blocks: equ 0 ; row archive supplies native terrain art
MM3_SN_Chunks: equ MM3_MD_Chunks
MM3_SN_Layout: equ MM3_MD_Layout
MM3_SN_Regions: equ MM2_MD_Regions
MM3_SN_Primary: equ MM3_MD_Primary
MM3_SN_Secondary: equ MM3_MD_Secondary
MM3_SN_Rows:
        dc.l MM_SharedRows+0,MM_SharedRows+512,MM_SharedRows+91136,MM_SharedRows+1024,MM_SharedRows+8704,MM_SharedRows+1536,MM_SharedRows+91648,MM_SharedRows+92160
        dc.l MM_SharedRows+2560,MM_SharedRows+3072,MM_SharedRows+3584,MM_SharedRows+4096,MM_SharedRows+4608,MM_SharedRows+92672,MM_SharedRows+5120,MM_SharedRows+93184
        dc.l MM_SharedRows+93696,MM_SharedRows+94208,MM_SharedRows+94720,MM_SharedRows+95232,MM_SharedRows+95744,MM_SharedRows+96256,MM_SharedRows+96768,MM_SharedRows+97280
        dc.l MM_SharedRows+97792,MM_SharedRows+98304,MM_SharedRows+98816,MM_SharedRows+99328,MM_SharedRows+99840,MM_SharedRows+100352,MM_SharedRows+100864,MM_SharedRows+101376
        dc.l MM_SharedRows+101888,MM_SharedRows+102400,MM_SharedRows+102912,MM_SharedRows+18432,MM_SharedRows+103424,MM_SharedRows+103936,MM_SharedRows+19968,MM_SharedRows+104448
        dc.l MM_SharedRows+104960,MM_SharedRows+105472,MM_SharedRows+105984,MM_SharedRows+106496,MM_SharedRows+107008,MM_SharedRows+107520,MM_SharedRows+108032,MM_SharedRows+108544
        dc.l MM_SharedRows+109056,MM_SharedRows+109568,MM_SharedRows+110080,MM_SharedRows+110592,MM_SharedRows+111104,MM_SharedRows+111616,MM_SharedRows+112128,MM_SharedRows+112640
        dc.l MM_SharedRows+113152,MM_SharedRows+113664,MM_SharedRows+114176,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+23040,MM_SharedRows+23552,MM_SharedRows+24064,MM_SharedRows+24576,MM_SharedRows+72192,MM_SharedRows+25088,MM_SharedRows+26624,MM_SharedRows+73728
        dc.l MM_SharedRows+27136,MM_SharedRows+27648,MM_SharedRows+74240,MM_SharedRows+28160,MM_SharedRows+28672,MM_SharedRows+30720,MM_SharedRows+31232,MM_SharedRows+31744
        dc.l MM_SharedRows+32768,MM_SharedRows+33280,MM_SharedRows+34304,MM_SharedRows+34816,MM_SharedRows+77824,MM_SharedRows+35328,MM_SharedRows+35840,MM_SharedRows+36352
        dc.l MM_SharedRows+37376,MM_SharedRows+37888,MM_SharedRows+38400,MM_SharedRows+38912,MM_SharedRows+39424,MM_SharedRows+79872,MM_SharedRows+39936,MM_SharedRows+40448
        dc.l MM_SharedRows+41472,MM_SharedRows+80384,MM_SharedRows+80896,MM_SharedRows+41984,MM_SharedRows+42496,MM_SharedRows+43008,MM_SharedRows+43520,MM_SharedRows+44032
        dc.l MM_SharedRows+44544,MM_SharedRows+45056,MM_SharedRows+114688,MM_SharedRows+115200,MM_SharedRows+115712,MM_SharedRows+116224,MM_SharedRows+116736,MM_SharedRows+117248
        dc.l MM_SharedRows+117760,MM_SharedRows+118272,MM_SharedRows+118784,MM_SharedRows+119296,MM_SharedRows+119808,MM_SharedRows+120320,MM_SharedRows+120832,MM_SharedRows+121344
        dc.l MM_SharedRows+121856,MM_SharedRows+122368,MM_SharedRows+122880,MM_SharedRows+123392,MM_SharedRows+123904,MM_SharedRows+124416,MM_SharedRows+124928,MM_SharedRows+125440
        dc.l MM_SharedRows+125952,MM_SharedRows+126464,MM_SharedRows+126976
MM3_SN_Background0: equ MM3_MD_Background0
MM3_SN_Background1: equ MM3_MD_Background0
MM4_MD_Art: incbin "artnem/MM4-MD Runtime Terrain.bin"
        even
MM4_MD_Blocks: equ 0 ; row archive supplies native terrain art
MM4_MD_Chunks: incbin "artunc/MM4-MD Runtime Chunks.bin"
        even
MM4_MD_Layout: incbin "artunc/MM4-MD Packed Layout.bin"
        even
MM4_MD_Regions: equ MM2_MD_Regions
MM4_MD_Primary: incbin "collide/MM4-MD Primary.bin"
        even
MM4_MD_Secondary: incbin "collide/MM4-MD Secondary.bin"
        even
MM4_MD_Rows:
        dc.l MM_SharedRows+0,MM_SharedRows+512,MM_SharedRows+127488,MM_SharedRows+128000,MM_SharedRows+1024,MM_SharedRows+8704,MM_SharedRows+1536,MM_SharedRows+128512
        dc.l MM_SharedRows+129024,MM_SharedRows+2560,MM_SharedRows+3072,MM_SharedRows+3584,MM_SharedRows+4096,MM_SharedRows+4608,MM_SharedRows+92672,MM_SharedRows+5120
        dc.l MM_SharedRows+129536,MM_SharedRows+130048,MM_SharedRows+130560,MM_SharedRows+131072,MM_SharedRows+131584,MM_SharedRows+132096,MM_SharedRows+132608,MM_SharedRows+133120
        dc.l MM_SharedRows+19968,MM_SharedRows+133632,MM_SharedRows+134144,MM_SharedRows+134656,MM_SharedRows+135168,MM_SharedRows+135680,MM_SharedRows+136192,MM_SharedRows+136704
        dc.l MM_SharedRows+137216,MM_SharedRows+137728,MM_SharedRows+138240,MM_SharedRows+138752,MM_SharedRows+139264,MM_SharedRows+139776,MM_SharedRows+140288,MM_SharedRows+140800
        dc.l MM_SharedRows+141312,MM_SharedRows+141824,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+23040,MM_SharedRows+23552,MM_SharedRows+24064,MM_SharedRows+24576,MM_SharedRows+72192,MM_SharedRows+25088,MM_SharedRows+142336,MM_SharedRows+142848
        dc.l MM_SharedRows+26624,MM_SharedRows+27136,MM_SharedRows+27648,MM_SharedRows+74240,MM_SharedRows+28160,MM_SharedRows+28672,MM_SharedRows+143360,MM_SharedRows+143872
        dc.l MM_SharedRows+30720,MM_SharedRows+31232,MM_SharedRows+31744,MM_SharedRows+144384,MM_SharedRows+33280,MM_SharedRows+76800,MM_SharedRows+144896,MM_SharedRows+34304
        dc.l MM_SharedRows+34816,MM_SharedRows+77824,MM_SharedRows+35328,MM_SharedRows+145408,MM_SharedRows+35840,MM_SharedRows+36352,MM_SharedRows+37376,MM_SharedRows+37888
        dc.l MM_SharedRows+38400,MM_SharedRows+38912,MM_SharedRows+39424,MM_SharedRows+39936,MM_SharedRows+40448,MM_SharedRows+145920,MM_SharedRows+146432,MM_SharedRows+146944
        dc.l MM_SharedRows+41472,MM_SharedRows+80384,MM_SharedRows+80896,MM_SharedRows+41984,MM_SharedRows+42496,MM_SharedRows+43008,MM_SharedRows+43520,MM_SharedRows+44544
        dc.l MM_SharedRows+45056,MM_SharedRows+114688,MM_SharedRows+147456,MM_SharedRows+147968,MM_SharedRows+148480,MM_SharedRows+148992,MM_SharedRows+149504,MM_SharedRows+150016
        dc.l MM_SharedRows+150528,MM_SharedRows+151040,MM_SharedRows+151552,MM_SharedRows+152064,MM_SharedRows+152576,MM_SharedRows+153088,MM_SharedRows+153600,MM_SharedRows+154112
        dc.l MM_SharedRows+154624,MM_SharedRows+155136,MM_SharedRows+155648,MM_SharedRows+156160,MM_SharedRows+156672,MM_SharedRows+157184,MM_SharedRows+157696,MM_SharedRows+158208
MM4_MD_Background0: dc.w 16
        incbin "artunc/MM4-MD Runtime Background 0.bin"
        even
MM4_MD_Background1: equ MM4_MD_Background0
MM4_SN_Art: equ MM4_MD_Art
MM4_SN_Blocks: equ 0 ; row archive supplies native terrain art
MM4_SN_Chunks: equ MM4_MD_Chunks
MM4_SN_Layout: equ MM4_MD_Layout
MM4_SN_Regions: equ MM2_MD_Regions
MM4_SN_Primary: equ MM4_MD_Primary
MM4_SN_Secondary: equ MM4_MD_Secondary
MM4_SN_Rows:
        dc.l MM_SharedRows+0,MM_SharedRows+512,MM_SharedRows+127488,MM_SharedRows+128000,MM_SharedRows+1024,MM_SharedRows+8704,MM_SharedRows+1536,MM_SharedRows+128512
        dc.l MM_SharedRows+129024,MM_SharedRows+2560,MM_SharedRows+3072,MM_SharedRows+3584,MM_SharedRows+4096,MM_SharedRows+4608,MM_SharedRows+92672,MM_SharedRows+5120
        dc.l MM_SharedRows+129536,MM_SharedRows+130048,MM_SharedRows+130560,MM_SharedRows+131072,MM_SharedRows+131584,MM_SharedRows+132096,MM_SharedRows+132608,MM_SharedRows+133120
        dc.l MM_SharedRows+19968,MM_SharedRows+133632,MM_SharedRows+134144,MM_SharedRows+134656,MM_SharedRows+135168,MM_SharedRows+135680,MM_SharedRows+136192,MM_SharedRows+136704
        dc.l MM_SharedRows+137216,MM_SharedRows+137728,MM_SharedRows+138240,MM_SharedRows+138752,MM_SharedRows+139264,MM_SharedRows+139776,MM_SharedRows+140288,MM_SharedRows+140800
        dc.l MM_SharedRows+141312,MM_SharedRows+141824,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+23040,MM_SharedRows+23552,MM_SharedRows+24064,MM_SharedRows+24576,MM_SharedRows+72192,MM_SharedRows+25088,MM_SharedRows+142336,MM_SharedRows+142848
        dc.l MM_SharedRows+26624,MM_SharedRows+27136,MM_SharedRows+27648,MM_SharedRows+74240,MM_SharedRows+28160,MM_SharedRows+28672,MM_SharedRows+143360,MM_SharedRows+143872
        dc.l MM_SharedRows+30720,MM_SharedRows+31232,MM_SharedRows+31744,MM_SharedRows+144384,MM_SharedRows+33280,MM_SharedRows+76800,MM_SharedRows+144896,MM_SharedRows+34304
        dc.l MM_SharedRows+34816,MM_SharedRows+77824,MM_SharedRows+35328,MM_SharedRows+145408,MM_SharedRows+35840,MM_SharedRows+36352,MM_SharedRows+37376,MM_SharedRows+37888
        dc.l MM_SharedRows+38400,MM_SharedRows+38912,MM_SharedRows+39424,MM_SharedRows+39936,MM_SharedRows+40448,MM_SharedRows+145920,MM_SharedRows+146432,MM_SharedRows+146944
        dc.l MM_SharedRows+41472,MM_SharedRows+80384,MM_SharedRows+80896,MM_SharedRows+41984,MM_SharedRows+42496,MM_SharedRows+43008,MM_SharedRows+43520,MM_SharedRows+44544
        dc.l MM_SharedRows+45056,MM_SharedRows+114688,MM_SharedRows+147456,MM_SharedRows+147968,MM_SharedRows+148480,MM_SharedRows+148992,MM_SharedRows+149504,MM_SharedRows+150016
        dc.l MM_SharedRows+150528,MM_SharedRows+151040,MM_SharedRows+151552,MM_SharedRows+152064,MM_SharedRows+152576,MM_SharedRows+153088,MM_SharedRows+153600,MM_SharedRows+154112
        dc.l MM_SharedRows+154624,MM_SharedRows+155136,MM_SharedRows+155648,MM_SharedRows+156160,MM_SharedRows+156672,MM_SharedRows+157184,MM_SharedRows+157696,MM_SharedRows+158208
MM4_SN_Background0: equ MM4_MD_Background0
MM4_SN_Background1: equ MM4_MD_Background0
MM5_MD_Art: incbin "artnem/MM5-MD Runtime Terrain.bin"
        even
MM5_MD_Blocks: equ 0 ; row archive supplies native terrain art
MM5_MD_Chunks: incbin "artunc/MM5-MD Runtime Chunks.bin"
        even
MM5_MD_Layout: incbin "artunc/MM5-MD Packed Layout.bin"
        even
MM5_MD_Regions: equ MM2_MD_Regions
MM5_MD_Primary: incbin "collide/MM5-MD Primary.bin"
        even
MM5_MD_Secondary: incbin "collide/MM5-MD Secondary.bin"
        even
MM5_MD_Rows:
        dc.l MM_SharedRows+0,MM_SharedRows+512,MM_SharedRows+158720,MM_SharedRows+159232,MM_SharedRows+1024,MM_SharedRows+8704,MM_SharedRows+1536,MM_SharedRows+159744
        dc.l MM_SharedRows+160256,MM_SharedRows+2560,MM_SharedRows+3584,MM_SharedRows+4096,MM_SharedRows+4608,MM_SharedRows+92672,MM_SharedRows+5120,MM_SharedRows+160768
        dc.l MM_SharedRows+161280,MM_SharedRows+161792,MM_SharedRows+162304,MM_SharedRows+162816,MM_SharedRows+163328,MM_SharedRows+163840,MM_SharedRows+164352,MM_SharedRows+164864
        dc.l MM_SharedRows+165376,MM_SharedRows+165888,MM_SharedRows+166400,MM_SharedRows+166912,MM_SharedRows+167424,MM_SharedRows+167936,MM_SharedRows+168448,MM_SharedRows+168960
        dc.l MM_SharedRows+169472,MM_SharedRows+169984,MM_SharedRows+170496,MM_SharedRows+171008,MM_SharedRows+171520,MM_SharedRows+172032,MM_SharedRows+172544,MM_SharedRows+173056
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+23040,MM_SharedRows+23552,MM_SharedRows+24576,MM_SharedRows+72192,MM_SharedRows+25088,MM_SharedRows+173568,MM_SharedRows+174080,MM_SharedRows+26624
        dc.l MM_SharedRows+73728,MM_SharedRows+27136,MM_SharedRows+27648,MM_SharedRows+74240,MM_SharedRows+28160,MM_SharedRows+28672,MM_SharedRows+174592,MM_SharedRows+175104
        dc.l MM_SharedRows+175616,MM_SharedRows+176128,MM_SharedRows+176640,MM_SharedRows+30720,MM_SharedRows+31232,MM_SharedRows+31744,MM_SharedRows+177152,MM_SharedRows+76800
        dc.l MM_SharedRows+177664,MM_SharedRows+34304,MM_SharedRows+34816,MM_SharedRows+77824,MM_SharedRows+35328,MM_SharedRows+178176,MM_SharedRows+35840,MM_SharedRows+36352
        dc.l MM_SharedRows+178688,MM_SharedRows+37376,MM_SharedRows+38400,MM_SharedRows+79360,MM_SharedRows+38912,MM_SharedRows+39424,MM_SharedRows+79872,MM_SharedRows+39936
        dc.l MM_SharedRows+40448,MM_SharedRows+179200,MM_SharedRows+179712,MM_SharedRows+180224,MM_SharedRows+41472,MM_SharedRows+80384,MM_SharedRows+80896,MM_SharedRows+43008
        dc.l MM_SharedRows+43520,MM_SharedRows+44032,MM_SharedRows+44544,MM_SharedRows+45056,MM_SharedRows+180736,MM_SharedRows+181248,MM_SharedRows+181760,MM_SharedRows+182272
        dc.l MM_SharedRows+182784,MM_SharedRows+183296,MM_SharedRows+183808,MM_SharedRows+184320,MM_SharedRows+184832,MM_SharedRows+185344,MM_SharedRows+185856,MM_SharedRows+186368
        dc.l MM_SharedRows+186880,MM_SharedRows+187392,MM_SharedRows+187904,MM_SharedRows+188416
MM5_MD_Background0: dc.w 16
        incbin "artunc/MM5-MD Runtime Background 0.bin"
        even
MM5_MD_Background1: equ MM5_MD_Background0
MM5_SN_Art: equ MM5_MD_Art
MM5_SN_Blocks: equ 0 ; row archive supplies native terrain art
MM5_SN_Chunks: equ MM5_MD_Chunks
MM5_SN_Layout: equ MM5_MD_Layout
MM5_SN_Regions: equ MM2_MD_Regions
MM5_SN_Primary: equ MM5_MD_Primary
MM5_SN_Secondary: equ MM5_MD_Secondary
MM5_SN_Rows:
        dc.l MM_SharedRows+0,MM_SharedRows+512,MM_SharedRows+158720,MM_SharedRows+159232,MM_SharedRows+1024,MM_SharedRows+8704,MM_SharedRows+1536,MM_SharedRows+159744
        dc.l MM_SharedRows+160256,MM_SharedRows+2560,MM_SharedRows+3584,MM_SharedRows+4096,MM_SharedRows+4608,MM_SharedRows+92672,MM_SharedRows+5120,MM_SharedRows+160768
        dc.l MM_SharedRows+161280,MM_SharedRows+161792,MM_SharedRows+162304,MM_SharedRows+162816,MM_SharedRows+163328,MM_SharedRows+163840,MM_SharedRows+164352,MM_SharedRows+164864
        dc.l MM_SharedRows+165376,MM_SharedRows+165888,MM_SharedRows+166400,MM_SharedRows+166912,MM_SharedRows+167424,MM_SharedRows+167936,MM_SharedRows+168448,MM_SharedRows+168960
        dc.l MM_SharedRows+169472,MM_SharedRows+169984,MM_SharedRows+170496,MM_SharedRows+171008,MM_SharedRows+171520,MM_SharedRows+172032,MM_SharedRows+172544,MM_SharedRows+173056
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0,MM_SharedRows+0
        dc.l MM_SharedRows+23040,MM_SharedRows+23552,MM_SharedRows+24576,MM_SharedRows+72192,MM_SharedRows+25088,MM_SharedRows+173568,MM_SharedRows+174080,MM_SharedRows+26624
        dc.l MM_SharedRows+73728,MM_SharedRows+27136,MM_SharedRows+27648,MM_SharedRows+74240,MM_SharedRows+28160,MM_SharedRows+28672,MM_SharedRows+174592,MM_SharedRows+175104
        dc.l MM_SharedRows+175616,MM_SharedRows+176128,MM_SharedRows+176640,MM_SharedRows+30720,MM_SharedRows+31232,MM_SharedRows+31744,MM_SharedRows+177152,MM_SharedRows+76800
        dc.l MM_SharedRows+177664,MM_SharedRows+34304,MM_SharedRows+34816,MM_SharedRows+77824,MM_SharedRows+35328,MM_SharedRows+178176,MM_SharedRows+35840,MM_SharedRows+36352
        dc.l MM_SharedRows+178688,MM_SharedRows+37376,MM_SharedRows+38400,MM_SharedRows+79360,MM_SharedRows+38912,MM_SharedRows+39424,MM_SharedRows+79872,MM_SharedRows+39936
        dc.l MM_SharedRows+40448,MM_SharedRows+179200,MM_SharedRows+179712,MM_SharedRows+180224,MM_SharedRows+41472,MM_SharedRows+80384,MM_SharedRows+80896,MM_SharedRows+43008
        dc.l MM_SharedRows+43520,MM_SharedRows+44032,MM_SharedRows+44544,MM_SharedRows+45056,MM_SharedRows+180736,MM_SharedRows+181248,MM_SharedRows+181760,MM_SharedRows+182272
        dc.l MM_SharedRows+182784,MM_SharedRows+183296,MM_SharedRows+183808,MM_SharedRows+184320,MM_SharedRows+184832,MM_SharedRows+185344,MM_SharedRows+185856,MM_SharedRows+186368
        dc.l MM_SharedRows+186880,MM_SharedRows+187392,MM_SharedRows+187904,MM_SharedRows+188416
MM5_SN_Background0: equ MM5_MD_Background0
MM5_SN_Background1: equ MM5_MD_Background0
MM_Pal1_0: incbin "palette/Marina Madness 1 Morning.bin"
        even
MM_Pal1_1: incbin "palette/Marina Madness 1 Day.bin"
        even
MM_Pal1_2: incbin "palette/Marina Madness 1 Evening.bin"
        even
MM_Pal1_3: incbin "palette/Marina Madness 1 Night.bin"
        even
MM_Pal2_0: incbin "palette/Marina Madness 2 Morning.bin"
        even
MM_Pal2_1: incbin "palette/Marina Madness 2 Day.bin"
        even
MM_Pal2_2: incbin "palette/Marina Madness 2 Evening.bin"
        even
MM_Pal2_3: incbin "palette/Marina Madness 2 Night.bin"
        even
MM_Pal3_0: incbin "palette/Marina Madness 3 Morning.bin"
        even
MM_Pal3_1: incbin "palette/Marina Madness 3 Day.bin"
        even
MM_Pal3_2: incbin "palette/Marina Madness 3 Evening.bin"
        even
MM_Pal3_3: incbin "palette/Marina Madness 3 Night.bin"
        even
MM_Pal4_0: incbin "palette/Marina Madness 4 Morning.bin"
        even
MM_Pal4_1: incbin "palette/Marina Madness 4 Day.bin"
        even
MM_Pal4_2: incbin "palette/Marina Madness 4 Evening.bin"
        even
MM_Pal4_3: incbin "palette/Marina Madness 4 Night.bin"
        even
MM_Pal5_0: incbin "palette/Marina Madness 5 Morning.bin"
        even
MM_Pal5_1: incbin "palette/Marina Madness 5 Day.bin"
        even
MM_Pal5_2: incbin "palette/Marina Madness 5 Evening.bin"
        even
MM_Pal5_3: incbin "palette/Marina Madness 5 Night.bin"
        even
MM_Objects1_0: incbin "objpos/mm1-morning.bin"
        even
MM_Objects1_1: incbin "objpos/mm1-day.bin"
        even
MM_Objects1_2: incbin "objpos/mm1-sunset.bin"
        even
MM_Objects1_3: incbin "objpos/mm1-night.bin"
        even
MM_Objects2_0: incbin "objpos/mm2-morning.bin"
        even
MM_Objects2_1: incbin "objpos/mm2-day.bin"
        even
MM_Objects2_2: incbin "objpos/mm2-sunset.bin"
        even
MM_Objects2_3: incbin "objpos/mm2-night.bin"
        even
MM_Objects3_0: incbin "objpos/mm3-morning.bin"
        even
MM_Objects3_1: incbin "objpos/mm3-day.bin"
        even
MM_Objects3_2: incbin "objpos/mm3-sunset.bin"
        even
MM_Objects3_3: incbin "objpos/mm3-night.bin"
        even
MM_Objects4_0: incbin "objpos/mm4-morning.bin"
        even
MM_Objects4_1: incbin "objpos/mm4-day.bin"
        even
MM_Objects4_2: incbin "objpos/mm4-sunset.bin"
        even
MM_Objects4_3: incbin "objpos/mm4-night.bin"
        even
MM_Objects5_0: incbin "objpos/mm5-morning.bin"
        even
MM_Objects5_1: incbin "objpos/mm5-day.bin"
        even
MM_Objects5_2: incbin "objpos/mm5-sunset.bin"
        even
MM_Objects5_3: incbin "objpos/mm5-night.bin"
        even
MM_SharedRows: incbin "artunc/MM Shared Rows.bin"
        even
