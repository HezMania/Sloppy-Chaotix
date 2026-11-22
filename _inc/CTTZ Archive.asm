; Generated Chaotix Techno Tower resident native terrain.
CTTZ_SharedArt: incbin "artnem/CTTZ Shared Terrain.bin"
        even
CTTZ_SharedArtTiles: equ 764
CTTZ1_MD_Blocks: equ 0
        even
CTTZ1_MD_Chunks: incbin "artunc/CTTZ1-MD Runtime Chunks.kos"
        even
CTTZ1_MD_Layout: incbin "artunc/CTTZ1-MD Packed Layout.kos"
        even
CTTZ1_MD_Regions: incbin "artunc/CTTZ1-MD Packed Regions.kos"
        even
CTTZ1_MD_Primary: incbin "collide/CTTZ1-MD Primary.bin"
        even
CTTZ1_MD_Secondary: equ CTTZ1_MD_Primary
CTTZ1_MD_Rows:
        dc.l CTTZ_SharedRows+0,CTTZ_SharedRows+23008,CTTZ_SharedRows+512,CTTZ_SharedRows+35552
        dc.l CTTZ_SharedRows+60896,CTTZ_SharedRows+27296,CTTZ_SharedRows+62432,CTTZ_SharedRows+34272
        dc.l CTTZ_SharedRows+1024,CTTZ_SharedRows+6240,CTTZ_SharedRows+2688,CTTZ_SharedRows+16864
        dc.l CTTZ_SharedRows+3200,CTTZ_SharedRows+3712,CTTZ_SharedRows+136800,CTTZ_SharedRows+2176
        dc.l CTTZ_SharedRows+4224,CTTZ_SharedRows+4736,CTTZ_SharedRows+5248,CTTZ_SharedRows+5760
        dc.l CTTZ_SharedRows+6752,CTTZ_SharedRows+7264,CTTZ_SharedRows+32864,CTTZ_SharedRows+34656
        dc.l CTTZ_SharedRows+142112,CTTZ_SharedRows+1408,CTTZ_SharedRows+7776,CTTZ_SharedRows+8288
        dc.l CTTZ_SharedRows+8800,CTTZ_SharedRows+34912,CTTZ_SharedRows+15904,CTTZ_SharedRows+142368
        dc.l CTTZ_SharedRows+82336,CTTZ_SharedRows+9312,CTTZ_SharedRows+9824,CTTZ_SharedRows+10336
        dc.l CTTZ_SharedRows+10848,CTTZ_SharedRows+11360,CTTZ_SharedRows+11872,CTTZ_SharedRows+12384
        dc.l CTTZ_SharedRows+12896,CTTZ_SharedRows+13408,CTTZ_SharedRows+13920,CTTZ_SharedRows+14432
        dc.l CTTZ_SharedRows+14944,CTTZ_SharedRows+33824,CTTZ_SharedRows+15456,CTTZ_SharedRows+16416
        dc.l CTTZ_SharedRows+1664,CTTZ_SharedRows+24864,CTTZ_SharedRows+25632,CTTZ_SharedRows+59232
        dc.l CTTZ_SharedRows+79136,CTTZ_SharedRows+17376,CTTZ_SharedRows+17888,CTTZ_SharedRows+18400
        dc.l CTTZ_SharedRows+18912,CTTZ_SharedRows+19424,CTTZ_SharedRows+19936,CTTZ_SharedRows+135648
        dc.l CTTZ_SharedRows+20448,CTTZ_SharedRows+20960,CTTZ_SharedRows+143008,CTTZ_SharedRows+81888
        dc.l CTTZ_SharedRows+22880,CTTZ_SharedRows+26400,CTTZ_SharedRows+26784,CTTZ_SharedRows+130848
        dc.l CTTZ_SharedRows+81440,CTTZ_SharedRows+21472,CTTZ_SharedRows+21984,CTTZ_SharedRows+22496
        dc.l CTTZ_SharedRows+23584,CTTZ_SharedRows+85152,CTTZ_SharedRows+24096,CTTZ_SharedRows+24608
        dc.l CTTZ_SharedRows+25376,CTTZ_SharedRows+90016,CTTZ_SharedRows+92832,CTTZ_SharedRows+61792
        dc.l CTTZ_SharedRows+91936,CTTZ_SharedRows+26144,CTTZ_SharedRows+125344,CTTZ_SharedRows+27808
        dc.l CTTZ_SharedRows+62816,CTTZ_SharedRows+28704,CTTZ_SharedRows+29216,CTTZ_SharedRows+29728
        dc.l CTTZ_SharedRows+128160,CTTZ_SharedRows+30240,CTTZ_SharedRows+131616,CTTZ_SharedRows+32416
        dc.l CTTZ_SharedRows+33376,CTTZ_SharedRows+141728,CTTZ_SharedRows+35424,CTTZ_SharedRows+36064
        dc.l CTTZ_SharedRows+36576,CTTZ_SharedRows+37088,CTTZ_SharedRows+37600,CTTZ_SharedRows+38112
        dc.l CTTZ_SharedRows+38624,CTTZ_SharedRows+39136,CTTZ_SharedRows+39648,CTTZ_SharedRows+40160
        dc.l CTTZ_SharedRows+40672,CTTZ_SharedRows+41184,CTTZ_SharedRows+41696,CTTZ_SharedRows+42208
        dc.l CTTZ_SharedRows+42720,CTTZ_SharedRows+43232,CTTZ_SharedRows+43744,CTTZ_SharedRows+44256
        dc.l CTTZ_SharedRows+44768,CTTZ_SharedRows+45280,CTTZ_SharedRows+45728,CTTZ_SharedRows+47008
        dc.l CTTZ_SharedRows+47520,CTTZ_SharedRows+48032,CTTZ_SharedRows+48544,CTTZ_SharedRows+46496
CTTZ1_SN_Blocks: equ 0
CTTZ1_SN_Art: equ CTTZ1_MD_Art
        even
CTTZ1_SN_Chunks: equ CTTZ1_MD_Chunks
        even
CTTZ1_SN_Layout: incbin "artunc/CTTZ1-SN Packed Layout.kos"
        even
CTTZ1_SN_Regions: equ CTTZ1_MD_Regions
CTTZ1_SN_Primary: incbin "collide/CTTZ1-SN Primary.bin"
        even
CTTZ1_SN_Secondary: equ CTTZ1_SN_Primary
CTTZ1_SN_Rows:
        dc.l CTTZ_SharedRows+0,CTTZ_SharedRows+23008,CTTZ_SharedRows+512,CTTZ_SharedRows+35552
        dc.l CTTZ_SharedRows+60896,CTTZ_SharedRows+27296,CTTZ_SharedRows+62432,CTTZ_SharedRows+34272
        dc.l CTTZ_SharedRows+1024,CTTZ_SharedRows+6240,CTTZ_SharedRows+2688,CTTZ_SharedRows+16864
        dc.l CTTZ_SharedRows+3200,CTTZ_SharedRows+3712,CTTZ_SharedRows+136800,CTTZ_SharedRows+2176
        dc.l CTTZ_SharedRows+4224,CTTZ_SharedRows+4736,CTTZ_SharedRows+5248,CTTZ_SharedRows+5760
        dc.l CTTZ_SharedRows+6752,CTTZ_SharedRows+7264,CTTZ_SharedRows+32864,CTTZ_SharedRows+34656
        dc.l CTTZ_SharedRows+142112,CTTZ_SharedRows+1408,CTTZ_SharedRows+7776,CTTZ_SharedRows+8288
        dc.l CTTZ_SharedRows+8800,CTTZ_SharedRows+34912,CTTZ_SharedRows+15904,CTTZ_SharedRows+142368
        dc.l CTTZ_SharedRows+82336,CTTZ_SharedRows+9312,CTTZ_SharedRows+9824,CTTZ_SharedRows+10336
        dc.l CTTZ_SharedRows+10848,CTTZ_SharedRows+11360,CTTZ_SharedRows+11872,CTTZ_SharedRows+12384
        dc.l CTTZ_SharedRows+12896,CTTZ_SharedRows+13408,CTTZ_SharedRows+13920,CTTZ_SharedRows+14432
        dc.l CTTZ_SharedRows+14944,CTTZ_SharedRows+33824,CTTZ_SharedRows+15456,CTTZ_SharedRows+16416
        dc.l CTTZ_SharedRows+1664,CTTZ_SharedRows+24864,CTTZ_SharedRows+25632,CTTZ_SharedRows+59232
        dc.l CTTZ_SharedRows+79136,CTTZ_SharedRows+17376,CTTZ_SharedRows+17888,CTTZ_SharedRows+18400
        dc.l CTTZ_SharedRows+18912,CTTZ_SharedRows+19424,CTTZ_SharedRows+19936,CTTZ_SharedRows+135648
        dc.l CTTZ_SharedRows+20448,CTTZ_SharedRows+20960,CTTZ_SharedRows+143008,CTTZ_SharedRows+81888
        dc.l CTTZ_SharedRows+22880,CTTZ_SharedRows+26400,CTTZ_SharedRows+26784,CTTZ_SharedRows+130848
        dc.l CTTZ_SharedRows+81440,CTTZ_SharedRows+21472,CTTZ_SharedRows+21984,CTTZ_SharedRows+22496
        dc.l CTTZ_SharedRows+23584,CTTZ_SharedRows+85152,CTTZ_SharedRows+24096,CTTZ_SharedRows+24608
        dc.l CTTZ_SharedRows+25376,CTTZ_SharedRows+90016,CTTZ_SharedRows+92832,CTTZ_SharedRows+61792
        dc.l CTTZ_SharedRows+91936,CTTZ_SharedRows+26144,CTTZ_SharedRows+125344,CTTZ_SharedRows+27808
        dc.l CTTZ_SharedRows+62816,CTTZ_SharedRows+28704,CTTZ_SharedRows+29216,CTTZ_SharedRows+29728
        dc.l CTTZ_SharedRows+128160,CTTZ_SharedRows+30240,CTTZ_SharedRows+131616,CTTZ_SharedRows+32416
        dc.l CTTZ_SharedRows+33376,CTTZ_SharedRows+141728,CTTZ_SharedRows+35424,CTTZ_SharedRows+36064
        dc.l CTTZ_SharedRows+36576,CTTZ_SharedRows+37088,CTTZ_SharedRows+37600,CTTZ_SharedRows+38112
        dc.l CTTZ_SharedRows+38624,CTTZ_SharedRows+39136,CTTZ_SharedRows+39648,CTTZ_SharedRows+40160
        dc.l CTTZ_SharedRows+40672,CTTZ_SharedRows+41184,CTTZ_SharedRows+41696,CTTZ_SharedRows+42208
        dc.l CTTZ_SharedRows+42720,CTTZ_SharedRows+43232,CTTZ_SharedRows+43744,CTTZ_SharedRows+46016
        dc.l CTTZ_SharedRows+44256,CTTZ_SharedRows+49056,CTTZ_SharedRows+49568,CTTZ_SharedRows+47008
        dc.l CTTZ_SharedRows+47520,CTTZ_SharedRows+48032,CTTZ_SharedRows+48544,CTTZ_SharedRows+46496
CTTZ2_MD_Blocks: equ 0
CTTZ2_MD_Art: incbin "artnem/CTTZ2-MD Runtime Terrain.bin"
        even
CTTZ2_MD_Chunks: incbin "artunc/CTTZ2-MD Runtime Chunks.kos"
        even
CTTZ2_MD_Layout: incbin "artunc/CTTZ2-MD Packed Layout.kos"
        even
CTTZ2_MD_Regions: equ CTTZ1_MD_Regions
CTTZ2_MD_Primary: incbin "collide/CTTZ2-MD Primary.bin"
        even
CTTZ2_MD_Secondary: equ CTTZ2_MD_Primary
CTTZ2_MD_Rows:
        dc.l CTTZ_SharedRows+0,CTTZ_SharedRows+23008,CTTZ_SharedRows+512,CTTZ_SharedRows+35552
        dc.l CTTZ_SharedRows+60896,CTTZ_SharedRows+27296,CTTZ_SharedRows+62432,CTTZ_SharedRows+50080
        dc.l CTTZ_SharedRows+1024,CTTZ_SharedRows+6240,CTTZ_SharedRows+2688,CTTZ_SharedRows+16864
        dc.l CTTZ_SharedRows+3200,CTTZ_SharedRows+3712,CTTZ_SharedRows+136800,CTTZ_SharedRows+2176
        dc.l CTTZ_SharedRows+4736,CTTZ_SharedRows+5248,CTTZ_SharedRows+5760,CTTZ_SharedRows+6752
        dc.l CTTZ_SharedRows+7264,CTTZ_SharedRows+32864,CTTZ_SharedRows+34656,CTTZ_SharedRows+142112
        dc.l CTTZ_SharedRows+1408,CTTZ_SharedRows+50592,CTTZ_SharedRows+51104,CTTZ_SharedRows+51616
        dc.l CTTZ_SharedRows+7776,CTTZ_SharedRows+8288,CTTZ_SharedRows+8800,CTTZ_SharedRows+52128
        dc.l CTTZ_SharedRows+34912,CTTZ_SharedRows+15904,CTTZ_SharedRows+142368,CTTZ_SharedRows+82336
        dc.l CTTZ_SharedRows+9312,CTTZ_SharedRows+9824,CTTZ_SharedRows+138080,CTTZ_SharedRows+138336
        dc.l CTTZ_SharedRows+139104,CTTZ_SharedRows+52640,CTTZ_SharedRows+53152,CTTZ_SharedRows+53664
        dc.l CTTZ_SharedRows+11872,CTTZ_SharedRows+54176,CTTZ_SharedRows+54688,CTTZ_SharedRows+13920
        dc.l CTTZ_SharedRows+30624,CTTZ_SharedRows+55200,CTTZ_SharedRows+55712,CTTZ_SharedRows+14432
        dc.l CTTZ_SharedRows+14944,CTTZ_SharedRows+33824,CTTZ_SharedRows+15456,CTTZ_SharedRows+16416
        dc.l CTTZ_SharedRows+1792,CTTZ_SharedRows+1664,CTTZ_SharedRows+24864,CTTZ_SharedRows+25632
        dc.l CTTZ_SharedRows+59232,CTTZ_SharedRows+79136,CTTZ_SharedRows+56224,CTTZ_SharedRows+17376
        dc.l CTTZ_SharedRows+17888,CTTZ_SharedRows+56736,CTTZ_SharedRows+18400,CTTZ_SharedRows+57248
        dc.l CTTZ_SharedRows+18912,CTTZ_SharedRows+19424,CTTZ_SharedRows+31520,CTTZ_SharedRows+19936
        dc.l CTTZ_SharedRows+135648,CTTZ_SharedRows+57760,CTTZ_SharedRows+58272,CTTZ_SharedRows+58784
        dc.l CTTZ_SharedRows+59744,CTTZ_SharedRows+143008,CTTZ_SharedRows+81888,CTTZ_SharedRows+60256
        dc.l CTTZ_SharedRows+60768,CTTZ_SharedRows+26400,CTTZ_SharedRows+26784,CTTZ_SharedRows+130848
        dc.l CTTZ_SharedRows+81440,CTTZ_SharedRows+21472,CTTZ_SharedRows+21984,CTTZ_SharedRows+22496
        dc.l CTTZ_SharedRows+23584,CTTZ_SharedRows+24096,CTTZ_SharedRows+61408,CTTZ_SharedRows+27168
        dc.l CTTZ_SharedRows+90016,CTTZ_SharedRows+92832,CTTZ_SharedRows+61792,CTTZ_SharedRows+26144
        dc.l CTTZ_SharedRows+62304,CTTZ_SharedRows+27808,CTTZ_SharedRows+62816,CTTZ_SharedRows+28704
        dc.l CTTZ_SharedRows+29216,CTTZ_SharedRows+29728,CTTZ_SharedRows+128160,CTTZ_SharedRows+30240
        dc.l CTTZ_SharedRows+131616,CTTZ_SharedRows+32416,CTTZ_SharedRows+33376,CTTZ_SharedRows+141728
        dc.l CTTZ_SharedRows+35424,CTTZ_SharedRows+36064,CTTZ_SharedRows+36576,CTTZ_SharedRows+37088
        dc.l CTTZ_SharedRows+37600,CTTZ_SharedRows+39136,CTTZ_SharedRows+39648,CTTZ_SharedRows+40160
        dc.l CTTZ_SharedRows+40672,CTTZ_SharedRows+63328,CTTZ_SharedRows+63840,CTTZ_SharedRows+31136
        dc.l CTTZ_SharedRows+64352,CTTZ_SharedRows+64864,CTTZ_SharedRows+65376,CTTZ_SharedRows+65888
        dc.l CTTZ_SharedRows+66400,CTTZ_SharedRows+66912,CTTZ_SharedRows+44256,CTTZ_SharedRows+44768
        dc.l CTTZ_SharedRows+45280,CTTZ_SharedRows+45728,CTTZ_SharedRows+67424,CTTZ_SharedRows+67936
        dc.l CTTZ_SharedRows+68448,CTTZ_SharedRows+68960,CTTZ_SharedRows+69472
CTTZ2_SN_Blocks: equ 0
CTTZ2_SN_Art: equ CTTZ2_MD_Art
        even
CTTZ2_SN_Chunks: equ CTTZ2_MD_Chunks
        even
CTTZ2_SN_Layout: incbin "artunc/CTTZ2-SN Packed Layout.kos"
        even
CTTZ2_SN_Regions: equ CTTZ1_MD_Regions
CTTZ2_SN_Primary: incbin "collide/CTTZ2-SN Primary.bin"
        even
CTTZ2_SN_Secondary: equ CTTZ2_SN_Primary
CTTZ2_SN_Rows:
        dc.l CTTZ_SharedRows+0,CTTZ_SharedRows+23008,CTTZ_SharedRows+512,CTTZ_SharedRows+35552
        dc.l CTTZ_SharedRows+60896,CTTZ_SharedRows+27296,CTTZ_SharedRows+62432,CTTZ_SharedRows+50080
        dc.l CTTZ_SharedRows+1024,CTTZ_SharedRows+6240,CTTZ_SharedRows+2688,CTTZ_SharedRows+16864
        dc.l CTTZ_SharedRows+3200,CTTZ_SharedRows+3712,CTTZ_SharedRows+136800,CTTZ_SharedRows+2176
        dc.l CTTZ_SharedRows+4736,CTTZ_SharedRows+5248,CTTZ_SharedRows+5760,CTTZ_SharedRows+6752
        dc.l CTTZ_SharedRows+7264,CTTZ_SharedRows+32864,CTTZ_SharedRows+34656,CTTZ_SharedRows+142112
        dc.l CTTZ_SharedRows+1408,CTTZ_SharedRows+50592,CTTZ_SharedRows+51104,CTTZ_SharedRows+51616
        dc.l CTTZ_SharedRows+7776,CTTZ_SharedRows+8288,CTTZ_SharedRows+8800,CTTZ_SharedRows+52128
        dc.l CTTZ_SharedRows+34912,CTTZ_SharedRows+15904,CTTZ_SharedRows+142368,CTTZ_SharedRows+82336
        dc.l CTTZ_SharedRows+9312,CTTZ_SharedRows+9824,CTTZ_SharedRows+138080,CTTZ_SharedRows+138336
        dc.l CTTZ_SharedRows+139104,CTTZ_SharedRows+52640,CTTZ_SharedRows+53152,CTTZ_SharedRows+53664
        dc.l CTTZ_SharedRows+11872,CTTZ_SharedRows+54176,CTTZ_SharedRows+54688,CTTZ_SharedRows+13920
        dc.l CTTZ_SharedRows+30624,CTTZ_SharedRows+55200,CTTZ_SharedRows+55712,CTTZ_SharedRows+14432
        dc.l CTTZ_SharedRows+14944,CTTZ_SharedRows+33824,CTTZ_SharedRows+15456,CTTZ_SharedRows+16416
        dc.l CTTZ_SharedRows+1792,CTTZ_SharedRows+1664,CTTZ_SharedRows+24864,CTTZ_SharedRows+25632
        dc.l CTTZ_SharedRows+59232,CTTZ_SharedRows+79136,CTTZ_SharedRows+56224,CTTZ_SharedRows+17376
        dc.l CTTZ_SharedRows+17888,CTTZ_SharedRows+56736,CTTZ_SharedRows+18400,CTTZ_SharedRows+57248
        dc.l CTTZ_SharedRows+18912,CTTZ_SharedRows+19424,CTTZ_SharedRows+31520,CTTZ_SharedRows+19936
        dc.l CTTZ_SharedRows+135648,CTTZ_SharedRows+57760,CTTZ_SharedRows+58272,CTTZ_SharedRows+58784
        dc.l CTTZ_SharedRows+59744,CTTZ_SharedRows+143008,CTTZ_SharedRows+81888,CTTZ_SharedRows+60256
        dc.l CTTZ_SharedRows+60768,CTTZ_SharedRows+26400,CTTZ_SharedRows+26784,CTTZ_SharedRows+130848
        dc.l CTTZ_SharedRows+81440,CTTZ_SharedRows+21472,CTTZ_SharedRows+21984,CTTZ_SharedRows+22496
        dc.l CTTZ_SharedRows+23584,CTTZ_SharedRows+24096,CTTZ_SharedRows+61408,CTTZ_SharedRows+27168
        dc.l CTTZ_SharedRows+90016,CTTZ_SharedRows+92832,CTTZ_SharedRows+61792,CTTZ_SharedRows+26144
        dc.l CTTZ_SharedRows+62304,CTTZ_SharedRows+27808,CTTZ_SharedRows+62816,CTTZ_SharedRows+28704
        dc.l CTTZ_SharedRows+29216,CTTZ_SharedRows+29728,CTTZ_SharedRows+128160,CTTZ_SharedRows+30240
        dc.l CTTZ_SharedRows+131616,CTTZ_SharedRows+32416,CTTZ_SharedRows+33376,CTTZ_SharedRows+141728
        dc.l CTTZ_SharedRows+35424,CTTZ_SharedRows+36064,CTTZ_SharedRows+36576,CTTZ_SharedRows+37088
        dc.l CTTZ_SharedRows+37600,CTTZ_SharedRows+39136,CTTZ_SharedRows+39648,CTTZ_SharedRows+40160
        dc.l CTTZ_SharedRows+40672,CTTZ_SharedRows+63328,CTTZ_SharedRows+63840,CTTZ_SharedRows+31136
        dc.l CTTZ_SharedRows+64352,CTTZ_SharedRows+64864,CTTZ_SharedRows+65376,CTTZ_SharedRows+65888
        dc.l CTTZ_SharedRows+66400,CTTZ_SharedRows+66912,CTTZ_SharedRows+46016,CTTZ_SharedRows+44256
        dc.l CTTZ_SharedRows+69984,CTTZ_SharedRows+70496,CTTZ_SharedRows+67424,CTTZ_SharedRows+67936
        dc.l CTTZ_SharedRows+68448,CTTZ_SharedRows+68960,CTTZ_SharedRows+69472
CTTZ3_MD_Blocks: equ 0
        even
CTTZ3_MD_Chunks: incbin "artunc/CTTZ3-MD Runtime Chunks.kos"
        even
CTTZ3_MD_Layout: incbin "artunc/CTTZ3-MD Packed Layout.kos"
        even
CTTZ3_MD_Regions: equ CTTZ1_MD_Regions
CTTZ3_MD_Primary: incbin "collide/CTTZ3-MD Primary.bin"
        even
CTTZ3_MD_Secondary: equ CTTZ3_MD_Primary
CTTZ3_MD_Rows:
        dc.l CTTZ_SharedRows+0,CTTZ_SharedRows+23008,CTTZ_SharedRows+512,CTTZ_SharedRows+35552
        dc.l CTTZ_SharedRows+60896,CTTZ_SharedRows+27296,CTTZ_SharedRows+62432,CTTZ_SharedRows+71008
        dc.l CTTZ_SharedRows+1024,CTTZ_SharedRows+6240,CTTZ_SharedRows+2688,CTTZ_SharedRows+16864
        dc.l CTTZ_SharedRows+3200,CTTZ_SharedRows+3712,CTTZ_SharedRows+136800,CTTZ_SharedRows+2176
        dc.l CTTZ_SharedRows+4736,CTTZ_SharedRows+5248,CTTZ_SharedRows+5760,CTTZ_SharedRows+6752
        dc.l CTTZ_SharedRows+7264,CTTZ_SharedRows+32864,CTTZ_SharedRows+34656,CTTZ_SharedRows+142112
        dc.l CTTZ_SharedRows+1408,CTTZ_SharedRows+50592,CTTZ_SharedRows+71520,CTTZ_SharedRows+7776
        dc.l CTTZ_SharedRows+8288,CTTZ_SharedRows+8800,CTTZ_SharedRows+52128,CTTZ_SharedRows+34912
        dc.l CTTZ_SharedRows+15904,CTTZ_SharedRows+142368,CTTZ_SharedRows+82336,CTTZ_SharedRows+9312
        dc.l CTTZ_SharedRows+9824,CTTZ_SharedRows+138336,CTTZ_SharedRows+139104,CTTZ_SharedRows+72032
        dc.l CTTZ_SharedRows+72544,CTTZ_SharedRows+73056,CTTZ_SharedRows+136544,CTTZ_SharedRows+117408
        dc.l CTTZ_SharedRows+12384,CTTZ_SharedRows+73568,CTTZ_SharedRows+54688,CTTZ_SharedRows+13920
        dc.l CTTZ_SharedRows+30624,CTTZ_SharedRows+30752,CTTZ_SharedRows+130592,CTTZ_SharedRows+136672
        dc.l CTTZ_SharedRows+55200,CTTZ_SharedRows+55712,CTTZ_SharedRows+14432,CTTZ_SharedRows+14944
        dc.l CTTZ_SharedRows+15456,CTTZ_SharedRows+16416,CTTZ_SharedRows+24864,CTTZ_SharedRows+25632
        dc.l CTTZ_SharedRows+59232,CTTZ_SharedRows+79136,CTTZ_SharedRows+74080,CTTZ_SharedRows+74592
        dc.l CTTZ_SharedRows+56224,CTTZ_SharedRows+17376,CTTZ_SharedRows+17888,CTTZ_SharedRows+56736
        dc.l CTTZ_SharedRows+75104,CTTZ_SharedRows+18400,CTTZ_SharedRows+18912,CTTZ_SharedRows+19424
        dc.l CTTZ_SharedRows+75616,CTTZ_SharedRows+76128,CTTZ_SharedRows+31520,CTTZ_SharedRows+19936
        dc.l CTTZ_SharedRows+135648,CTTZ_SharedRows+76640,CTTZ_SharedRows+77152,CTTZ_SharedRows+77664
        dc.l CTTZ_SharedRows+78176,CTTZ_SharedRows+143008,CTTZ_SharedRows+81888,CTTZ_SharedRows+78688
        dc.l CTTZ_SharedRows+22880,CTTZ_SharedRows+60768,CTTZ_SharedRows+79648,CTTZ_SharedRows+80160
        dc.l CTTZ_SharedRows+118432,CTTZ_SharedRows+80672,CTTZ_SharedRows+26400,CTTZ_SharedRows+26784
        dc.l CTTZ_SharedRows+81440,CTTZ_SharedRows+81184,CTTZ_SharedRows+82848,CTTZ_SharedRows+21472
        dc.l CTTZ_SharedRows+21984,CTTZ_SharedRows+22496,CTTZ_SharedRows+23584,CTTZ_SharedRows+85152
        dc.l CTTZ_SharedRows+24096,CTTZ_SharedRows+83360,CTTZ_SharedRows+83872,CTTZ_SharedRows+84384
        dc.l CTTZ_SharedRows+27168,CTTZ_SharedRows+90016,CTTZ_SharedRows+84896,CTTZ_SharedRows+92832
        dc.l CTTZ_SharedRows+85664,CTTZ_SharedRows+61792,CTTZ_SharedRows+91936,CTTZ_SharedRows+26144
        dc.l CTTZ_SharedRows+125344,CTTZ_SharedRows+86176,CTTZ_SharedRows+86688,CTTZ_SharedRows+87200
        dc.l CTTZ_SharedRows+27808,CTTZ_SharedRows+28704,CTTZ_SharedRows+29216,CTTZ_SharedRows+87712
        dc.l CTTZ_SharedRows+88224,CTTZ_SharedRows+128160,CTTZ_SharedRows+30240,CTTZ_SharedRows+131616
        dc.l CTTZ_SharedRows+33376,CTTZ_SharedRows+141728,CTTZ_SharedRows+35424,CTTZ_SharedRows+36576
        dc.l CTTZ_SharedRows+37088,CTTZ_SharedRows+37600,CTTZ_SharedRows+88736,CTTZ_SharedRows+39136
        dc.l CTTZ_SharedRows+39648,CTTZ_SharedRows+40160,CTTZ_SharedRows+40672,CTTZ_SharedRows+89248
        dc.l CTTZ_SharedRows+89760,CTTZ_SharedRows+90656,CTTZ_SharedRows+91168,CTTZ_SharedRows+91680
        dc.l CTTZ_SharedRows+92448,CTTZ_SharedRows+93344,CTTZ_SharedRows+94240,CTTZ_SharedRows+94752
        dc.l CTTZ_SharedRows+95264,CTTZ_SharedRows+31904,CTTZ_SharedRows+28192,CTTZ_SharedRows+95776
        dc.l CTTZ_SharedRows+96288,CTTZ_SharedRows+96800,CTTZ_SharedRows+44256,CTTZ_SharedRows+44768
        dc.l CTTZ_SharedRows+45280,CTTZ_SharedRows+45728,CTTZ_SharedRows+97312,CTTZ_SharedRows+97824
        dc.l CTTZ_SharedRows+98336,CTTZ_SharedRows+98848,CTTZ_SharedRows+99360
CTTZ3_SN_Blocks: equ 0
CTTZ3_SN_Art: equ CTTZ3_MD_Art
        even
CTTZ3_SN_Chunks: equ CTTZ3_MD_Chunks
        even
CTTZ3_SN_Layout: incbin "artunc/CTTZ3-SN Packed Layout.kos"
        even
CTTZ3_SN_Regions: equ CTTZ1_MD_Regions
CTTZ3_SN_Primary: incbin "collide/CTTZ3-SN Primary.bin"
        even
CTTZ3_SN_Secondary: equ CTTZ3_SN_Primary
CTTZ3_SN_Rows:
        dc.l CTTZ_SharedRows+0,CTTZ_SharedRows+23008,CTTZ_SharedRows+512,CTTZ_SharedRows+35552
        dc.l CTTZ_SharedRows+60896,CTTZ_SharedRows+27296,CTTZ_SharedRows+62432,CTTZ_SharedRows+71008
        dc.l CTTZ_SharedRows+1024,CTTZ_SharedRows+6240,CTTZ_SharedRows+2688,CTTZ_SharedRows+16864
        dc.l CTTZ_SharedRows+3200,CTTZ_SharedRows+3712,CTTZ_SharedRows+136800,CTTZ_SharedRows+2176
        dc.l CTTZ_SharedRows+4736,CTTZ_SharedRows+5248,CTTZ_SharedRows+5760,CTTZ_SharedRows+6752
        dc.l CTTZ_SharedRows+7264,CTTZ_SharedRows+32864,CTTZ_SharedRows+34656,CTTZ_SharedRows+142112
        dc.l CTTZ_SharedRows+1408,CTTZ_SharedRows+50592,CTTZ_SharedRows+71520,CTTZ_SharedRows+7776
        dc.l CTTZ_SharedRows+8288,CTTZ_SharedRows+8800,CTTZ_SharedRows+52128,CTTZ_SharedRows+34912
        dc.l CTTZ_SharedRows+15904,CTTZ_SharedRows+142368,CTTZ_SharedRows+82336,CTTZ_SharedRows+9312
        dc.l CTTZ_SharedRows+9824,CTTZ_SharedRows+138336,CTTZ_SharedRows+139104,CTTZ_SharedRows+72032
        dc.l CTTZ_SharedRows+72544,CTTZ_SharedRows+73056,CTTZ_SharedRows+136544,CTTZ_SharedRows+117408
        dc.l CTTZ_SharedRows+12384,CTTZ_SharedRows+73568,CTTZ_SharedRows+54688,CTTZ_SharedRows+13920
        dc.l CTTZ_SharedRows+30624,CTTZ_SharedRows+30752,CTTZ_SharedRows+130592,CTTZ_SharedRows+136672
        dc.l CTTZ_SharedRows+55200,CTTZ_SharedRows+55712,CTTZ_SharedRows+14432,CTTZ_SharedRows+14944
        dc.l CTTZ_SharedRows+15456,CTTZ_SharedRows+16416,CTTZ_SharedRows+24864,CTTZ_SharedRows+25632
        dc.l CTTZ_SharedRows+59232,CTTZ_SharedRows+79136,CTTZ_SharedRows+74080,CTTZ_SharedRows+74592
        dc.l CTTZ_SharedRows+56224,CTTZ_SharedRows+17376,CTTZ_SharedRows+17888,CTTZ_SharedRows+56736
        dc.l CTTZ_SharedRows+75104,CTTZ_SharedRows+18400,CTTZ_SharedRows+18912,CTTZ_SharedRows+19424
        dc.l CTTZ_SharedRows+75616,CTTZ_SharedRows+76128,CTTZ_SharedRows+31520,CTTZ_SharedRows+19936
        dc.l CTTZ_SharedRows+135648,CTTZ_SharedRows+76640,CTTZ_SharedRows+77152,CTTZ_SharedRows+77664
        dc.l CTTZ_SharedRows+78176,CTTZ_SharedRows+143008,CTTZ_SharedRows+81888,CTTZ_SharedRows+78688
        dc.l CTTZ_SharedRows+22880,CTTZ_SharedRows+60768,CTTZ_SharedRows+79648,CTTZ_SharedRows+80160
        dc.l CTTZ_SharedRows+118432,CTTZ_SharedRows+80672,CTTZ_SharedRows+26400,CTTZ_SharedRows+26784
        dc.l CTTZ_SharedRows+81440,CTTZ_SharedRows+81184,CTTZ_SharedRows+82848,CTTZ_SharedRows+21472
        dc.l CTTZ_SharedRows+21984,CTTZ_SharedRows+22496,CTTZ_SharedRows+23584,CTTZ_SharedRows+85152
        dc.l CTTZ_SharedRows+24096,CTTZ_SharedRows+83360,CTTZ_SharedRows+83872,CTTZ_SharedRows+84384
        dc.l CTTZ_SharedRows+27168,CTTZ_SharedRows+90016,CTTZ_SharedRows+84896,CTTZ_SharedRows+92832
        dc.l CTTZ_SharedRows+85664,CTTZ_SharedRows+61792,CTTZ_SharedRows+91936,CTTZ_SharedRows+26144
        dc.l CTTZ_SharedRows+125344,CTTZ_SharedRows+86176,CTTZ_SharedRows+86688,CTTZ_SharedRows+87200
        dc.l CTTZ_SharedRows+27808,CTTZ_SharedRows+28704,CTTZ_SharedRows+29216,CTTZ_SharedRows+87712
        dc.l CTTZ_SharedRows+88224,CTTZ_SharedRows+128160,CTTZ_SharedRows+30240,CTTZ_SharedRows+131616
        dc.l CTTZ_SharedRows+33376,CTTZ_SharedRows+141728,CTTZ_SharedRows+35424,CTTZ_SharedRows+36576
        dc.l CTTZ_SharedRows+37088,CTTZ_SharedRows+37600,CTTZ_SharedRows+88736,CTTZ_SharedRows+39136
        dc.l CTTZ_SharedRows+39648,CTTZ_SharedRows+40160,CTTZ_SharedRows+40672,CTTZ_SharedRows+89248
        dc.l CTTZ_SharedRows+89760,CTTZ_SharedRows+90656,CTTZ_SharedRows+91168,CTTZ_SharedRows+91680
        dc.l CTTZ_SharedRows+92448,CTTZ_SharedRows+93344,CTTZ_SharedRows+94240,CTTZ_SharedRows+94752
        dc.l CTTZ_SharedRows+95264,CTTZ_SharedRows+31904,CTTZ_SharedRows+28192,CTTZ_SharedRows+95776
        dc.l CTTZ_SharedRows+96288,CTTZ_SharedRows+96800,CTTZ_SharedRows+46016,CTTZ_SharedRows+44256
        dc.l CTTZ_SharedRows+99872,CTTZ_SharedRows+100384,CTTZ_SharedRows+97312,CTTZ_SharedRows+97824
        dc.l CTTZ_SharedRows+98336,CTTZ_SharedRows+98848,CTTZ_SharedRows+99360
CTTZ4_MD_Blocks: equ 0
        even
CTTZ4_MD_Chunks: incbin "artunc/CTTZ4-MD Runtime Chunks.kos"
        even
CTTZ4_MD_Layout: incbin "artunc/CTTZ4-MD Packed Layout.kos"
        even
CTTZ4_MD_Regions: equ CTTZ1_MD_Regions
CTTZ4_MD_Primary: incbin "collide/CTTZ4-MD Primary.bin"
        even
CTTZ4_MD_Secondary: equ CTTZ4_MD_Primary
CTTZ4_MD_Rows:
        dc.l CTTZ_SharedRows+0,CTTZ_SharedRows+23008,CTTZ_SharedRows+512,CTTZ_SharedRows+35552
        dc.l CTTZ_SharedRows+60896,CTTZ_SharedRows+27296,CTTZ_SharedRows+62432,CTTZ_SharedRows+100896
        dc.l CTTZ_SharedRows+1024,CTTZ_SharedRows+6240,CTTZ_SharedRows+2688,CTTZ_SharedRows+16864
        dc.l CTTZ_SharedRows+3200,CTTZ_SharedRows+3712,CTTZ_SharedRows+136800,CTTZ_SharedRows+2176
        dc.l CTTZ_SharedRows+101408,CTTZ_SharedRows+4736,CTTZ_SharedRows+5248,CTTZ_SharedRows+5760
        dc.l CTTZ_SharedRows+6752,CTTZ_SharedRows+7264,CTTZ_SharedRows+32864,CTTZ_SharedRows+34656
        dc.l CTTZ_SharedRows+142112,CTTZ_SharedRows+1408,CTTZ_SharedRows+7776,CTTZ_SharedRows+8288
        dc.l CTTZ_SharedRows+8800,CTTZ_SharedRows+34912,CTTZ_SharedRows+15904,CTTZ_SharedRows+142368
        dc.l CTTZ_SharedRows+82336,CTTZ_SharedRows+101920,CTTZ_SharedRows+102432,CTTZ_SharedRows+9312
        dc.l CTTZ_SharedRows+9824,CTTZ_SharedRows+102944,CTTZ_SharedRows+103456,CTTZ_SharedRows+103712
        dc.l CTTZ_SharedRows+139104,CTTZ_SharedRows+104224,CTTZ_SharedRows+104736,CTTZ_SharedRows+11872
        dc.l CTTZ_SharedRows+136544,CTTZ_SharedRows+117408,CTTZ_SharedRows+12384,CTTZ_SharedRows+105248
        dc.l CTTZ_SharedRows+13920,CTTZ_SharedRows+30624,CTTZ_SharedRows+30752,CTTZ_SharedRows+130592
        dc.l CTTZ_SharedRows+136672,CTTZ_SharedRows+2048,CTTZ_SharedRows+55200,CTTZ_SharedRows+14432
        dc.l CTTZ_SharedRows+14944,CTTZ_SharedRows+33824,CTTZ_SharedRows+15456,CTTZ_SharedRows+16416
        dc.l CTTZ_SharedRows+1920,CTTZ_SharedRows+24864,CTTZ_SharedRows+25632,CTTZ_SharedRows+59232
        dc.l CTTZ_SharedRows+79136,CTTZ_SharedRows+74080,CTTZ_SharedRows+105760,CTTZ_SharedRows+56224
        dc.l CTTZ_SharedRows+17376,CTTZ_SharedRows+17888,CTTZ_SharedRows+56736,CTTZ_SharedRows+75104
        dc.l CTTZ_SharedRows+18400,CTTZ_SharedRows+57248,CTTZ_SharedRows+18912,CTTZ_SharedRows+19424
        dc.l CTTZ_SharedRows+106272,CTTZ_SharedRows+31520,CTTZ_SharedRows+19936,CTTZ_SharedRows+135648
        dc.l CTTZ_SharedRows+106784,CTTZ_SharedRows+58784,CTTZ_SharedRows+107296,CTTZ_SharedRows+107808
        dc.l CTTZ_SharedRows+108320,CTTZ_SharedRows+108832,CTTZ_SharedRows+143008,CTTZ_SharedRows+81888
        dc.l CTTZ_SharedRows+78688,CTTZ_SharedRows+60256,CTTZ_SharedRows+22880,CTTZ_SharedRows+60768
        dc.l CTTZ_SharedRows+109344,CTTZ_SharedRows+109856,CTTZ_SharedRows+110368,CTTZ_SharedRows+110880
        dc.l CTTZ_SharedRows+111392,CTTZ_SharedRows+111904,CTTZ_SharedRows+112416,CTTZ_SharedRows+26400
        dc.l CTTZ_SharedRows+26784,CTTZ_SharedRows+112928,CTTZ_SharedRows+81440,CTTZ_SharedRows+113440
        dc.l CTTZ_SharedRows+21472,CTTZ_SharedRows+21984,CTTZ_SharedRows+22496,CTTZ_SharedRows+23584
        dc.l CTTZ_SharedRows+24096,CTTZ_SharedRows+84384,CTTZ_SharedRows+24608,CTTZ_SharedRows+113952
        dc.l CTTZ_SharedRows+27168,CTTZ_SharedRows+90016,CTTZ_SharedRows+92832,CTTZ_SharedRows+85664
        dc.l CTTZ_SharedRows+61792,CTTZ_SharedRows+91936,CTTZ_SharedRows+26144,CTTZ_SharedRows+125344
        dc.l CTTZ_SharedRows+139232,CTTZ_SharedRows+114464,CTTZ_SharedRows+114976,CTTZ_SharedRows+27808
        dc.l CTTZ_SharedRows+28704,CTTZ_SharedRows+29216,CTTZ_SharedRows+87712,CTTZ_SharedRows+29728
        dc.l CTTZ_SharedRows+128160,CTTZ_SharedRows+30240,CTTZ_SharedRows+131616,CTTZ_SharedRows+32416
        dc.l CTTZ_SharedRows+33376,CTTZ_SharedRows+35424,CTTZ_SharedRows+36576,CTTZ_SharedRows+37088
        dc.l CTTZ_SharedRows+37600,CTTZ_SharedRows+39136,CTTZ_SharedRows+39648,CTTZ_SharedRows+40160
        dc.l CTTZ_SharedRows+40672,CTTZ_SharedRows+115488,CTTZ_SharedRows+116000,CTTZ_SharedRows+116512
        dc.l CTTZ_SharedRows+90144,CTTZ_SharedRows+117024,CTTZ_SharedRows+118048,CTTZ_SharedRows+44256
        dc.l CTTZ_SharedRows+44768,CTTZ_SharedRows+45280,CTTZ_SharedRows+45728,CTTZ_SharedRows+118944
        dc.l CTTZ_SharedRows+119456,CTTZ_SharedRows+119968,CTTZ_SharedRows+120480,CTTZ_SharedRows+120992
CTTZ4_SN_Blocks: equ 0
CTTZ4_SN_Art: equ CTTZ4_MD_Art
        even
CTTZ4_SN_Chunks: equ CTTZ4_MD_Chunks
        even
CTTZ4_SN_Layout: incbin "artunc/CTTZ4-SN Packed Layout.kos"
        even
CTTZ4_SN_Regions: equ CTTZ1_MD_Regions
CTTZ4_SN_Primary: incbin "collide/CTTZ4-SN Primary.bin"
        even
CTTZ4_SN_Secondary: equ CTTZ4_SN_Primary
CTTZ4_SN_Rows:
        dc.l CTTZ_SharedRows+0,CTTZ_SharedRows+23008,CTTZ_SharedRows+512,CTTZ_SharedRows+35552
        dc.l CTTZ_SharedRows+60896,CTTZ_SharedRows+27296,CTTZ_SharedRows+62432,CTTZ_SharedRows+100896
        dc.l CTTZ_SharedRows+1024,CTTZ_SharedRows+6240,CTTZ_SharedRows+2688,CTTZ_SharedRows+16864
        dc.l CTTZ_SharedRows+3200,CTTZ_SharedRows+3712,CTTZ_SharedRows+136800,CTTZ_SharedRows+2176
        dc.l CTTZ_SharedRows+101408,CTTZ_SharedRows+4736,CTTZ_SharedRows+5248,CTTZ_SharedRows+5760
        dc.l CTTZ_SharedRows+6752,CTTZ_SharedRows+7264,CTTZ_SharedRows+32864,CTTZ_SharedRows+34656
        dc.l CTTZ_SharedRows+142112,CTTZ_SharedRows+1408,CTTZ_SharedRows+7776,CTTZ_SharedRows+8288
        dc.l CTTZ_SharedRows+8800,CTTZ_SharedRows+34912,CTTZ_SharedRows+15904,CTTZ_SharedRows+142368
        dc.l CTTZ_SharedRows+82336,CTTZ_SharedRows+101920,CTTZ_SharedRows+102432,CTTZ_SharedRows+9312
        dc.l CTTZ_SharedRows+9824,CTTZ_SharedRows+102944,CTTZ_SharedRows+103456,CTTZ_SharedRows+103712
        dc.l CTTZ_SharedRows+139104,CTTZ_SharedRows+104224,CTTZ_SharedRows+104736,CTTZ_SharedRows+11872
        dc.l CTTZ_SharedRows+136544,CTTZ_SharedRows+117408,CTTZ_SharedRows+12384,CTTZ_SharedRows+105248
        dc.l CTTZ_SharedRows+13920,CTTZ_SharedRows+30624,CTTZ_SharedRows+30752,CTTZ_SharedRows+130592
        dc.l CTTZ_SharedRows+136672,CTTZ_SharedRows+2048,CTTZ_SharedRows+55200,CTTZ_SharedRows+14432
        dc.l CTTZ_SharedRows+14944,CTTZ_SharedRows+33824,CTTZ_SharedRows+15456,CTTZ_SharedRows+16416
        dc.l CTTZ_SharedRows+1920,CTTZ_SharedRows+24864,CTTZ_SharedRows+25632,CTTZ_SharedRows+59232
        dc.l CTTZ_SharedRows+79136,CTTZ_SharedRows+74080,CTTZ_SharedRows+105760,CTTZ_SharedRows+56224
        dc.l CTTZ_SharedRows+17376,CTTZ_SharedRows+17888,CTTZ_SharedRows+56736,CTTZ_SharedRows+75104
        dc.l CTTZ_SharedRows+18400,CTTZ_SharedRows+57248,CTTZ_SharedRows+18912,CTTZ_SharedRows+19424
        dc.l CTTZ_SharedRows+106272,CTTZ_SharedRows+31520,CTTZ_SharedRows+19936,CTTZ_SharedRows+135648
        dc.l CTTZ_SharedRows+106784,CTTZ_SharedRows+58784,CTTZ_SharedRows+107296,CTTZ_SharedRows+107808
        dc.l CTTZ_SharedRows+108320,CTTZ_SharedRows+108832,CTTZ_SharedRows+143008,CTTZ_SharedRows+81888
        dc.l CTTZ_SharedRows+78688,CTTZ_SharedRows+60256,CTTZ_SharedRows+22880,CTTZ_SharedRows+60768
        dc.l CTTZ_SharedRows+109344,CTTZ_SharedRows+109856,CTTZ_SharedRows+110368,CTTZ_SharedRows+110880
        dc.l CTTZ_SharedRows+111392,CTTZ_SharedRows+111904,CTTZ_SharedRows+112416,CTTZ_SharedRows+26400
        dc.l CTTZ_SharedRows+26784,CTTZ_SharedRows+112928,CTTZ_SharedRows+81440,CTTZ_SharedRows+113440
        dc.l CTTZ_SharedRows+21472,CTTZ_SharedRows+21984,CTTZ_SharedRows+22496,CTTZ_SharedRows+23584
        dc.l CTTZ_SharedRows+24096,CTTZ_SharedRows+84384,CTTZ_SharedRows+24608,CTTZ_SharedRows+113952
        dc.l CTTZ_SharedRows+27168,CTTZ_SharedRows+90016,CTTZ_SharedRows+92832,CTTZ_SharedRows+85664
        dc.l CTTZ_SharedRows+61792,CTTZ_SharedRows+91936,CTTZ_SharedRows+26144,CTTZ_SharedRows+125344
        dc.l CTTZ_SharedRows+139232,CTTZ_SharedRows+114464,CTTZ_SharedRows+114976,CTTZ_SharedRows+27808
        dc.l CTTZ_SharedRows+28704,CTTZ_SharedRows+29216,CTTZ_SharedRows+87712,CTTZ_SharedRows+29728
        dc.l CTTZ_SharedRows+128160,CTTZ_SharedRows+30240,CTTZ_SharedRows+131616,CTTZ_SharedRows+32416
        dc.l CTTZ_SharedRows+33376,CTTZ_SharedRows+35424,CTTZ_SharedRows+36576,CTTZ_SharedRows+37088
        dc.l CTTZ_SharedRows+37600,CTTZ_SharedRows+39136,CTTZ_SharedRows+39648,CTTZ_SharedRows+40160
        dc.l CTTZ_SharedRows+40672,CTTZ_SharedRows+115488,CTTZ_SharedRows+116000,CTTZ_SharedRows+116512
        dc.l CTTZ_SharedRows+90144,CTTZ_SharedRows+117024,CTTZ_SharedRows+118048,CTTZ_SharedRows+46016
        dc.l CTTZ_SharedRows+44256,CTTZ_SharedRows+121504,CTTZ_SharedRows+122016,CTTZ_SharedRows+118944
        dc.l CTTZ_SharedRows+119456,CTTZ_SharedRows+119968,CTTZ_SharedRows+120480,CTTZ_SharedRows+120992
CTTZ5_MD_Blocks: equ 0
        even
CTTZ5_MD_Chunks: incbin "artunc/CTTZ5-MD Runtime Chunks.kos"
        even
CTTZ5_MD_Layout: incbin "artunc/CTTZ5-MD Packed Layout.kos"
        even
CTTZ5_MD_Regions: equ CTTZ1_MD_Regions
CTTZ5_MD_Primary: incbin "collide/CTTZ5-MD Primary.bin"
        even
CTTZ5_MD_Secondary: equ CTTZ5_MD_Primary
CTTZ5_MD_Rows:
        dc.l CTTZ_SharedRows+0,CTTZ_SharedRows+23008,CTTZ_SharedRows+512,CTTZ_SharedRows+35552
        dc.l CTTZ_SharedRows+60896,CTTZ_SharedRows+27296,CTTZ_SharedRows+62432,CTTZ_SharedRows+6240
        dc.l CTTZ_SharedRows+2688,CTTZ_SharedRows+16864,CTTZ_SharedRows+3712,CTTZ_SharedRows+136800
        dc.l CTTZ_SharedRows+2176,CTTZ_SharedRows+5248,CTTZ_SharedRows+5760,CTTZ_SharedRows+6752
        dc.l CTTZ_SharedRows+7264,CTTZ_SharedRows+32864,CTTZ_SharedRows+34656,CTTZ_SharedRows+142112
        dc.l CTTZ_SharedRows+1408,CTTZ_SharedRows+122528,CTTZ_SharedRows+7776,CTTZ_SharedRows+8288
        dc.l CTTZ_SharedRows+8800,CTTZ_SharedRows+34912,CTTZ_SharedRows+142368,CTTZ_SharedRows+82336
        dc.l CTTZ_SharedRows+123040,CTTZ_SharedRows+123552,CTTZ_SharedRows+9312,CTTZ_SharedRows+9824
        dc.l CTTZ_SharedRows+124064,CTTZ_SharedRows+124576,CTTZ_SharedRows+139104,CTTZ_SharedRows+104224
        dc.l CTTZ_SharedRows+125088,CTTZ_SharedRows+104736,CTTZ_SharedRows+117408,CTTZ_SharedRows+125856
        dc.l CTTZ_SharedRows+12384,CTTZ_SharedRows+13920,CTTZ_SharedRows+30624,CTTZ_SharedRows+30752
        dc.l CTTZ_SharedRows+130592,CTTZ_SharedRows+136672,CTTZ_SharedRows+2048,CTTZ_SharedRows+55200
        dc.l CTTZ_SharedRows+55712,CTTZ_SharedRows+14432,CTTZ_SharedRows+14944,CTTZ_SharedRows+33824
        dc.l CTTZ_SharedRows+15456,CTTZ_SharedRows+16416,CTTZ_SharedRows+1920,CTTZ_SharedRows+25632
        dc.l CTTZ_SharedRows+59232,CTTZ_SharedRows+79136,CTTZ_SharedRows+74080,CTTZ_SharedRows+74592
        dc.l CTTZ_SharedRows+105760,CTTZ_SharedRows+56224,CTTZ_SharedRows+17376,CTTZ_SharedRows+17888
        dc.l CTTZ_SharedRows+56736,CTTZ_SharedRows+18400,CTTZ_SharedRows+18912,CTTZ_SharedRows+19424
        dc.l CTTZ_SharedRows+31520,CTTZ_SharedRows+19936,CTTZ_SharedRows+135648,CTTZ_SharedRows+107808
        dc.l CTTZ_SharedRows+126368,CTTZ_SharedRows+143008,CTTZ_SharedRows+81888,CTTZ_SharedRows+78688
        dc.l CTTZ_SharedRows+60256,CTTZ_SharedRows+22880,CTTZ_SharedRows+60768,CTTZ_SharedRows+109856
        dc.l CTTZ_SharedRows+110368,CTTZ_SharedRows+126880,CTTZ_SharedRows+111392,CTTZ_SharedRows+111904
        dc.l CTTZ_SharedRows+127392,CTTZ_SharedRows+26400,CTTZ_SharedRows+26784,CTTZ_SharedRows+112928
        dc.l CTTZ_SharedRows+81440,CTTZ_SharedRows+81184,CTTZ_SharedRows+113440,CTTZ_SharedRows+127904
        dc.l CTTZ_SharedRows+23584,CTTZ_SharedRows+85152,CTTZ_SharedRows+24096,CTTZ_SharedRows+84384
        dc.l CTTZ_SharedRows+128672,CTTZ_SharedRows+27168,CTTZ_SharedRows+129184,CTTZ_SharedRows+90016
        dc.l CTTZ_SharedRows+92832,CTTZ_SharedRows+61792,CTTZ_SharedRows+26144,CTTZ_SharedRows+125344
        dc.l CTTZ_SharedRows+129696,CTTZ_SharedRows+130208,CTTZ_SharedRows+139232,CTTZ_SharedRows+62304
        dc.l CTTZ_SharedRows+131360,CTTZ_SharedRows+114464,CTTZ_SharedRows+114976,CTTZ_SharedRows+87200
        dc.l CTTZ_SharedRows+27808,CTTZ_SharedRows+132128,CTTZ_SharedRows+132640,CTTZ_SharedRows+28704
        dc.l CTTZ_SharedRows+29216,CTTZ_SharedRows+87712,CTTZ_SharedRows+88224,CTTZ_SharedRows+29728
        dc.l CTTZ_SharedRows+128160,CTTZ_SharedRows+30240,CTTZ_SharedRows+131616,CTTZ_SharedRows+32416
        dc.l CTTZ_SharedRows+33376,CTTZ_SharedRows+141728,CTTZ_SharedRows+35424,CTTZ_SharedRows+36064
        dc.l CTTZ_SharedRows+36576,CTTZ_SharedRows+37088,CTTZ_SharedRows+37600,CTTZ_SharedRows+39136
        dc.l CTTZ_SharedRows+39648,CTTZ_SharedRows+40160,CTTZ_SharedRows+40672,CTTZ_SharedRows+23072
        dc.l CTTZ_SharedRows+133152,CTTZ_SharedRows+133664,CTTZ_SharedRows+134176,CTTZ_SharedRows+93728
        dc.l CTTZ_SharedRows+134688,CTTZ_SharedRows+135200,CTTZ_SharedRows+136160,CTTZ_SharedRows+137312
        dc.l CTTZ_SharedRows+137824,CTTZ_SharedRows+138848,CTTZ_SharedRows+140256,CTTZ_SharedRows+140000
        dc.l CTTZ_SharedRows+139744,CTTZ_SharedRows+140768,CTTZ_SharedRows+141280,CTTZ_SharedRows+142880
        dc.l CTTZ_SharedRows+143520,CTTZ_SharedRows+144032,CTTZ_SharedRows+117536,CTTZ_SharedRows+144544
        dc.l CTTZ_SharedRows+44256,CTTZ_SharedRows+44768,CTTZ_SharedRows+45280,CTTZ_SharedRows+45728
        dc.l CTTZ_SharedRows+145056,CTTZ_SharedRows+145568,CTTZ_SharedRows+146080,CTTZ_SharedRows+146592
        dc.l CTTZ_SharedRows+147104,CTTZ_SharedRows+147616,CTTZ_SharedRows+148128,CTTZ_SharedRows+148640
CTTZ5_SN_Blocks: equ 0
CTTZ5_SN_Art: equ CTTZ5_MD_Art
        even
CTTZ5_SN_Chunks: equ CTTZ5_MD_Chunks
        even
CTTZ5_SN_Layout: incbin "artunc/CTTZ5-SN Packed Layout.kos"
        even
CTTZ5_SN_Regions: equ CTTZ1_MD_Regions
CTTZ5_SN_Primary: incbin "collide/CTTZ5-SN Primary.bin"
        even
CTTZ5_SN_Secondary: equ CTTZ5_SN_Primary
CTTZ5_SN_Rows:
        dc.l CTTZ_SharedRows+0,CTTZ_SharedRows+23008,CTTZ_SharedRows+512,CTTZ_SharedRows+35552
        dc.l CTTZ_SharedRows+60896,CTTZ_SharedRows+27296,CTTZ_SharedRows+62432,CTTZ_SharedRows+6240
        dc.l CTTZ_SharedRows+2688,CTTZ_SharedRows+16864,CTTZ_SharedRows+3712,CTTZ_SharedRows+136800
        dc.l CTTZ_SharedRows+2176,CTTZ_SharedRows+5248,CTTZ_SharedRows+5760,CTTZ_SharedRows+6752
        dc.l CTTZ_SharedRows+7264,CTTZ_SharedRows+32864,CTTZ_SharedRows+34656,CTTZ_SharedRows+142112
        dc.l CTTZ_SharedRows+1408,CTTZ_SharedRows+122528,CTTZ_SharedRows+7776,CTTZ_SharedRows+8288
        dc.l CTTZ_SharedRows+8800,CTTZ_SharedRows+34912,CTTZ_SharedRows+142368,CTTZ_SharedRows+82336
        dc.l CTTZ_SharedRows+123040,CTTZ_SharedRows+123552,CTTZ_SharedRows+9312,CTTZ_SharedRows+9824
        dc.l CTTZ_SharedRows+124064,CTTZ_SharedRows+124576,CTTZ_SharedRows+139104,CTTZ_SharedRows+104224
        dc.l CTTZ_SharedRows+125088,CTTZ_SharedRows+104736,CTTZ_SharedRows+117408,CTTZ_SharedRows+125856
        dc.l CTTZ_SharedRows+12384,CTTZ_SharedRows+13920,CTTZ_SharedRows+30624,CTTZ_SharedRows+30752
        dc.l CTTZ_SharedRows+130592,CTTZ_SharedRows+136672,CTTZ_SharedRows+2048,CTTZ_SharedRows+55200
        dc.l CTTZ_SharedRows+55712,CTTZ_SharedRows+14432,CTTZ_SharedRows+14944,CTTZ_SharedRows+33824
        dc.l CTTZ_SharedRows+15456,CTTZ_SharedRows+16416,CTTZ_SharedRows+1920,CTTZ_SharedRows+25632
        dc.l CTTZ_SharedRows+59232,CTTZ_SharedRows+79136,CTTZ_SharedRows+74080,CTTZ_SharedRows+74592
        dc.l CTTZ_SharedRows+105760,CTTZ_SharedRows+56224,CTTZ_SharedRows+17376,CTTZ_SharedRows+17888
        dc.l CTTZ_SharedRows+56736,CTTZ_SharedRows+18400,CTTZ_SharedRows+18912,CTTZ_SharedRows+19424
        dc.l CTTZ_SharedRows+31520,CTTZ_SharedRows+19936,CTTZ_SharedRows+135648,CTTZ_SharedRows+107808
        dc.l CTTZ_SharedRows+126368,CTTZ_SharedRows+143008,CTTZ_SharedRows+81888,CTTZ_SharedRows+78688
        dc.l CTTZ_SharedRows+60256,CTTZ_SharedRows+22880,CTTZ_SharedRows+60768,CTTZ_SharedRows+109856
        dc.l CTTZ_SharedRows+110368,CTTZ_SharedRows+126880,CTTZ_SharedRows+111392,CTTZ_SharedRows+111904
        dc.l CTTZ_SharedRows+127392,CTTZ_SharedRows+26400,CTTZ_SharedRows+26784,CTTZ_SharedRows+112928
        dc.l CTTZ_SharedRows+81440,CTTZ_SharedRows+81184,CTTZ_SharedRows+113440,CTTZ_SharedRows+127904
        dc.l CTTZ_SharedRows+23584,CTTZ_SharedRows+85152,CTTZ_SharedRows+24096,CTTZ_SharedRows+84384
        dc.l CTTZ_SharedRows+128672,CTTZ_SharedRows+27168,CTTZ_SharedRows+129184,CTTZ_SharedRows+90016
        dc.l CTTZ_SharedRows+92832,CTTZ_SharedRows+61792,CTTZ_SharedRows+26144,CTTZ_SharedRows+125344
        dc.l CTTZ_SharedRows+129696,CTTZ_SharedRows+130208,CTTZ_SharedRows+139232,CTTZ_SharedRows+62304
        dc.l CTTZ_SharedRows+131360,CTTZ_SharedRows+114464,CTTZ_SharedRows+114976,CTTZ_SharedRows+87200
        dc.l CTTZ_SharedRows+27808,CTTZ_SharedRows+132128,CTTZ_SharedRows+132640,CTTZ_SharedRows+28704
        dc.l CTTZ_SharedRows+29216,CTTZ_SharedRows+87712,CTTZ_SharedRows+88224,CTTZ_SharedRows+29728
        dc.l CTTZ_SharedRows+128160,CTTZ_SharedRows+30240,CTTZ_SharedRows+131616,CTTZ_SharedRows+32416
        dc.l CTTZ_SharedRows+33376,CTTZ_SharedRows+141728,CTTZ_SharedRows+35424,CTTZ_SharedRows+36064
        dc.l CTTZ_SharedRows+36576,CTTZ_SharedRows+37088,CTTZ_SharedRows+37600,CTTZ_SharedRows+39136
        dc.l CTTZ_SharedRows+39648,CTTZ_SharedRows+40160,CTTZ_SharedRows+40672,CTTZ_SharedRows+23072
        dc.l CTTZ_SharedRows+133152,CTTZ_SharedRows+133664,CTTZ_SharedRows+134176,CTTZ_SharedRows+93728
        dc.l CTTZ_SharedRows+134688,CTTZ_SharedRows+135200,CTTZ_SharedRows+136160,CTTZ_SharedRows+137312
        dc.l CTTZ_SharedRows+137824,CTTZ_SharedRows+138848,CTTZ_SharedRows+140256,CTTZ_SharedRows+140000
        dc.l CTTZ_SharedRows+139744,CTTZ_SharedRows+140768,CTTZ_SharedRows+141280,CTTZ_SharedRows+142880
        dc.l CTTZ_SharedRows+143520,CTTZ_SharedRows+144032,CTTZ_SharedRows+117536,CTTZ_SharedRows+144544
        dc.l CTTZ_SharedRows+46016,CTTZ_SharedRows+44256,CTTZ_SharedRows+149152,CTTZ_SharedRows+149664
        dc.l CTTZ_SharedRows+145056,CTTZ_SharedRows+145568,CTTZ_SharedRows+146080,CTTZ_SharedRows+146592
        dc.l CTTZ_SharedRows+147104,CTTZ_SharedRows+147616,CTTZ_SharedRows+148128,CTTZ_SharedRows+148640
CTTZ_Pal1_0: incbin "palette/Chaotix Techno Tower 1 Morning.bin"
        even
CTTZ_Pal1_1: incbin "palette/Chaotix Techno Tower 1 Day.bin"
        even
CTTZ_Pal1_2: incbin "palette/Chaotix Techno Tower 1 Evening.bin"
        even
CTTZ_Pal1_3: incbin "palette/Chaotix Techno Tower 1 Night.bin"
        even
CTTZ_Pal2_0: equ CTTZ_Pal1_0
CTTZ_Pal2_1: equ CTTZ_Pal1_1
CTTZ_Pal2_2: equ CTTZ_Pal1_2
CTTZ_Pal2_3: equ CTTZ_Pal1_3
CTTZ_Pal3_0: incbin "palette/Chaotix Techno Tower 3 Morning.bin"
        even
CTTZ_Pal3_1: incbin "palette/Chaotix Techno Tower 3 Day.bin"
        even
CTTZ_Pal3_2: equ CTTZ_Pal1_2
CTTZ_Pal3_3: incbin "palette/Chaotix Techno Tower 3 Night.bin"
        even
CTTZ_Pal4_0: equ CTTZ_Pal3_0
CTTZ_Pal4_1: equ CTTZ_Pal3_1
CTTZ_Pal4_2: equ CTTZ_Pal1_2
CTTZ_Pal4_3: equ CTTZ_Pal3_3
CTTZ_Pal5_0: incbin "palette/Chaotix Techno Tower 5 Morning.bin"
        even
CTTZ_Pal5_1: incbin "palette/Chaotix Techno Tower 5 Day.bin"
        even
CTTZ_Pal5_2: incbin "palette/Chaotix Techno Tower 5 Evening.bin"
        even
CTTZ_Pal5_3: incbin "palette/Chaotix Techno Tower 5 Night.bin"
        even
CTTZ_Objects1_0: incbin "objpos/cttz1-morning.bin"
        even
CTTZ_Objects1_1: incbin "objpos/cttz1-day.bin"
        even
CTTZ_Objects1_2: incbin "objpos/cttz1-sunset.bin"
        even
CTTZ_Objects1_3: incbin "objpos/cttz1-night.bin"
        even
CTTZ_Objects2_0: incbin "objpos/cttz2-morning.bin"
        even
CTTZ_Objects2_1: incbin "objpos/cttz2-day.bin"
        even
CTTZ_Objects2_2: incbin "objpos/cttz2-sunset.bin"
        even
CTTZ_Objects2_3: incbin "objpos/cttz2-night.bin"
        even
CTTZ_Objects3_0: incbin "objpos/cttz3-morning.bin"
        even
CTTZ_Objects3_1: incbin "objpos/cttz3-day.bin"
        even
CTTZ_Objects3_2: incbin "objpos/cttz3-sunset.bin"
        even
CTTZ_Objects3_3: incbin "objpos/cttz3-night.bin"
        even
CTTZ_Objects4_0: incbin "objpos/cttz4-morning.bin"
        even
CTTZ_Objects4_1: incbin "objpos/cttz4-day.bin"
        even
CTTZ_Objects4_2: incbin "objpos/cttz4-sunset.bin"
        even
CTTZ_Objects4_3: equ CTTZ_Objects4_2
CTTZ_Objects5_0: incbin "objpos/cttz5-morning.bin"
        even
CTTZ_Objects5_1: incbin "objpos/cttz5-day.bin"
        even
CTTZ_Objects5_2: incbin "objpos/cttz5-sunset.bin"
        even
CTTZ_Objects5_3: equ CTTZ_Objects5_2
CTTZ_SharedRows: incbin "artunc/CTTZ Shared Rows.bin"
        even
CTTZ1_NightArtPatch: incbin "artunc/CTTZ1 Night Art Patch.bin"
        even
CTTZ1_NightChunkPatch: incbin "artunc/CTTZ1 Night Chunk Patch.bin"
        even
CTTZ2_NightArtPatch: incbin "artunc/CTTZ2 Night Art Patch.bin"
        even
CTTZ2_NightChunkPatch: incbin "artunc/CTTZ2 Night Chunk Patch.bin"
        even
CTTZ3_NightArtPatch: incbin "artunc/CTTZ3 Night Art Patch.bin"
        even
CTTZ3_NightChunkPatch: incbin "artunc/CTTZ3 Night Chunk Patch.bin"
        even
CTTZ4_NightArtPatch: incbin "artunc/CTTZ4 Night Art Patch.bin"
        even
CTTZ4_NightChunkPatch: incbin "artunc/CTTZ4 Night Chunk Patch.bin"
        even
CTTZ5_NightArtPatch: incbin "artunc/CTTZ5 Night Art Patch.bin"
        even
CTTZ5_NightChunkPatch: incbin "artunc/CTTZ5 Night Chunk Patch.bin"
        even
