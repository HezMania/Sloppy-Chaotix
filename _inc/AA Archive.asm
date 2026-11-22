; Local AA terrain/placements; no reference reads in normal builds.
AA1_MD_Art: incbin "artnem/AA1-MD Terrain.bin"
        even
AA1_MD_Blocks: incbin "map16/AA1-MD.bin"
        even
AA1_MD_Chunks: incbin "artunc/AA1-MD Runtime Chunks.bin"
        even
AA1_MD_Layout: incbin "artunc/AA1-MD Runtime Layout.bin"
        even
AA1_MD_Regions: incbin "artunc/AA1-MD Runtime Regions.bin"
        even
AA1_MD_Primary: incbin "collide/AA1-MD Primary.bin"
        even
AA1_MD_Secondary: equ AA1_MD_Primary
AA1_MD_Rows:
        dc.l AA_SharedRows+0,AA_SharedRows+512,AA_SharedRows+1024,AA_SharedRows+1536,AA_SharedRows+2048,AA_SharedRows+2560,AA_SharedRows+3072,AA_SharedRows+3584
        dc.l AA_SharedRows+4096,AA_SharedRows+4608,AA_SharedRows+5120,AA_SharedRows+5632,AA_SharedRows+6144,AA_SharedRows+6656,AA_SharedRows+7168,AA_SharedRows+7680
        dc.l AA_SharedRows+8192,AA_SharedRows+8704,AA_SharedRows+9216,AA_SharedRows+9728,AA_SharedRows+10240,AA_SharedRows+10752,AA_SharedRows+11264,AA_SharedRows+11776
        dc.l AA_SharedRows+12288,AA_SharedRows+12800,AA_SharedRows+13312,AA_SharedRows+13824,AA_SharedRows+14336,AA_SharedRows+14848,AA_SharedRows+15360,AA_SharedRows+15872
        dc.l AA_SharedRows+16384,AA_SharedRows+16896,AA_SharedRows+17408,AA_SharedRows+17920,AA_SharedRows+18432,AA_SharedRows+18944,AA_SharedRows+19456,AA_SharedRows+19968
        dc.l AA_SharedRows+20480,AA_SharedRows+20992,AA_SharedRows+21504,AA_SharedRows+22016,AA_SharedRows+22528,AA_SharedRows+23040,AA_SharedRows+23552,AA_SharedRows+24064
        dc.l AA_SharedRows+24576,AA_SharedRows+25088,AA_SharedRows+25600,AA_SharedRows+26112,AA_SharedRows+26624,AA_SharedRows+27136,AA_SharedRows+27648,AA_SharedRows+28160
        dc.l AA_SharedRows+28672,AA_SharedRows+29184,AA_SharedRows+29696,AA_SharedRows+30208,AA_SharedRows+30720,AA_SharedRows+31232,AA_SharedRows+31744,AA_SharedRows+32256
        dc.l AA_SharedRows+32768,AA_SharedRows+33280,AA_SharedRows+33792,AA_SharedRows+34304,AA_SharedRows+34816,AA_SharedRows+35328,AA_SharedRows+35840,AA_SharedRows+36352
        dc.l AA_SharedRows+36864,AA_SharedRows+37376,AA_SharedRows+37888,AA_SharedRows+38400,AA_SharedRows+38912,AA_SharedRows+39424,AA_SharedRows+39936,AA_SharedRows+40448
        dc.l AA_SharedRows+40960,AA_SharedRows+41472,AA_SharedRows+41984,AA_SharedRows+42496,AA_SharedRows+43008,AA_SharedRows+43520,AA_SharedRows+44032,AA_SharedRows+44544
        dc.l AA_SharedRows+45056,AA_SharedRows+45568,AA_SharedRows+46080,AA_SharedRows+46592,AA_SharedRows+47104,AA_SharedRows+47616,AA_SharedRows+48128,AA_SharedRows+48640
        dc.l AA_SharedRows+49152,AA_SharedRows+49664,AA_SharedRows+50176,AA_SharedRows+50688,AA_SharedRows+51200,AA_SharedRows+51712,AA_SharedRows+52224,AA_SharedRows+52736
AA1_MD_Background0: dc.w 16
        incbin "levels/aa1-md Background 0.bin"
        even
AA1_MD_Background1: dc.w 16
        incbin "levels/aa1-md Background 1.bin"
        even
AA1_SN_Art: equ AA1_MD_Art
AA1_SN_Blocks: equ AA1_MD_Blocks
AA1_SN_Chunks: equ AA1_MD_Chunks
AA1_SN_Layout: equ AA1_MD_Layout
AA1_SN_Regions: equ AA1_MD_Regions
AA1_SN_Primary: equ AA1_MD_Primary
AA1_SN_Secondary: equ AA1_MD_Primary
AA1_SN_Rows:
        dc.l AA_SharedRows+0,AA_SharedRows+512,AA_SharedRows+1024,AA_SharedRows+1536,AA_SharedRows+2048,AA_SharedRows+2560,AA_SharedRows+3072,AA_SharedRows+3584
        dc.l AA_SharedRows+4096,AA_SharedRows+4608,AA_SharedRows+5120,AA_SharedRows+5632,AA_SharedRows+6144,AA_SharedRows+6656,AA_SharedRows+7168,AA_SharedRows+7680
        dc.l AA_SharedRows+8192,AA_SharedRows+8704,AA_SharedRows+9216,AA_SharedRows+9728,AA_SharedRows+10240,AA_SharedRows+10752,AA_SharedRows+11264,AA_SharedRows+11776
        dc.l AA_SharedRows+12288,AA_SharedRows+12800,AA_SharedRows+13312,AA_SharedRows+13824,AA_SharedRows+14336,AA_SharedRows+14848,AA_SharedRows+15360,AA_SharedRows+15872
        dc.l AA_SharedRows+16384,AA_SharedRows+16896,AA_SharedRows+17408,AA_SharedRows+17920,AA_SharedRows+18432,AA_SharedRows+18944,AA_SharedRows+19456,AA_SharedRows+19968
        dc.l AA_SharedRows+20480,AA_SharedRows+20992,AA_SharedRows+21504,AA_SharedRows+22016,AA_SharedRows+22528,AA_SharedRows+23040,AA_SharedRows+23552,AA_SharedRows+24064
        dc.l AA_SharedRows+24576,AA_SharedRows+25088,AA_SharedRows+25600,AA_SharedRows+26112,AA_SharedRows+26624,AA_SharedRows+27136,AA_SharedRows+27648,AA_SharedRows+28160
        dc.l AA_SharedRows+28672,AA_SharedRows+29184,AA_SharedRows+29696,AA_SharedRows+30208,AA_SharedRows+30720,AA_SharedRows+31232,AA_SharedRows+31744,AA_SharedRows+32256
        dc.l AA_SharedRows+32768,AA_SharedRows+33280,AA_SharedRows+33792,AA_SharedRows+34304,AA_SharedRows+34816,AA_SharedRows+35328,AA_SharedRows+35840,AA_SharedRows+36352
        dc.l AA_SharedRows+36864,AA_SharedRows+37376,AA_SharedRows+37888,AA_SharedRows+38400,AA_SharedRows+38912,AA_SharedRows+39424,AA_SharedRows+39936,AA_SharedRows+40448
        dc.l AA_SharedRows+40960,AA_SharedRows+41472,AA_SharedRows+41984,AA_SharedRows+42496,AA_SharedRows+43008,AA_SharedRows+43520,AA_SharedRows+44032,AA_SharedRows+44544
        dc.l AA_SharedRows+45056,AA_SharedRows+45568,AA_SharedRows+46080,AA_SharedRows+46592,AA_SharedRows+47104,AA_SharedRows+47616,AA_SharedRows+48128,AA_SharedRows+48640
        dc.l AA_SharedRows+49152,AA_SharedRows+49664,AA_SharedRows+50176,AA_SharedRows+50688,AA_SharedRows+51200,AA_SharedRows+51712,AA_SharedRows+52224,AA_SharedRows+52736
AA1_SN_Background0: dc.w 16
        incbin "levels/aa1-sn Background 0.bin"
        even
AA1_SN_Background1: dc.w 16
        incbin "levels/aa1-sn Background 1.bin"
        even
AA2_MD_Art: incbin "artnem/AA2-MD Terrain.bin"
        even
AA2_MD_Blocks: incbin "map16/AA2-MD.bin"
        even
AA2_MD_Chunks: incbin "artunc/AA2-MD Runtime Chunks.bin"
        even
AA2_MD_Layout: incbin "artunc/AA2-MD Runtime Layout.bin"
        even
AA2_MD_Regions: equ AA1_MD_Regions
AA2_MD_Primary: incbin "collide/AA2-MD Primary.bin"
        even
AA2_MD_Secondary: equ AA2_MD_Primary
AA2_MD_Rows:
        dc.l AA_SharedRows+0,AA_SharedRows+512,AA_SharedRows+53248,AA_SharedRows+53760,AA_SharedRows+54272,AA_SharedRows+2048,AA_SharedRows+54784,AA_SharedRows+55296
        dc.l AA_SharedRows+3072,AA_SharedRows+55808,AA_SharedRows+56320,AA_SharedRows+56832,AA_SharedRows+57344,AA_SharedRows+57856,AA_SharedRows+58368,AA_SharedRows+58880
        dc.l AA_SharedRows+59392,AA_SharedRows+59904,AA_SharedRows+60416,AA_SharedRows+60928,AA_SharedRows+61440,AA_SharedRows+61952,AA_SharedRows+62464,AA_SharedRows+62976
        dc.l AA_SharedRows+63488,AA_SharedRows+64000,AA_SharedRows+64512,AA_SharedRows+65024,AA_SharedRows+65536,AA_SharedRows+14848,AA_SharedRows+66048,AA_SharedRows+15360
        dc.l AA_SharedRows+66560,AA_SharedRows+67072,AA_SharedRows+67584,AA_SharedRows+68096,AA_SharedRows+68608,AA_SharedRows+69120,AA_SharedRows+69632,AA_SharedRows+70144
        dc.l AA_SharedRows+70656,AA_SharedRows+71168,AA_SharedRows+71680,AA_SharedRows+72192,AA_SharedRows+72704,AA_SharedRows+73216,AA_SharedRows+73728,AA_SharedRows+74240
        dc.l AA_SharedRows+74752,AA_SharedRows+75264,AA_SharedRows+75776,AA_SharedRows+76288,AA_SharedRows+76800,AA_SharedRows+77312,AA_SharedRows+77824,AA_SharedRows+78336
        dc.l AA_SharedRows+78848,AA_SharedRows+79360,AA_SharedRows+79872,AA_SharedRows+80384,AA_SharedRows+80896,AA_SharedRows+81408,AA_SharedRows+33280,AA_SharedRows+81920
        dc.l AA_SharedRows+82432,AA_SharedRows+82944,AA_SharedRows+83456,AA_SharedRows+83968,AA_SharedRows+84480,AA_SharedRows+84992,AA_SharedRows+85504,AA_SharedRows+86016
        dc.l AA_SharedRows+86528,AA_SharedRows+87040,AA_SharedRows+87552,AA_SharedRows+88064,AA_SharedRows+88576,AA_SharedRows+89088,AA_SharedRows+89600,AA_SharedRows+90112
        dc.l AA_SharedRows+43008,AA_SharedRows+90624,AA_SharedRows+91136,AA_SharedRows+91648,AA_SharedRows+92160,AA_SharedRows+92672,AA_SharedRows+46080,AA_SharedRows+46592
        dc.l AA_SharedRows+93184,AA_SharedRows+93696,AA_SharedRows+94208,AA_SharedRows+94720,AA_SharedRows+95232,AA_SharedRows+95744,AA_SharedRows+96256,AA_SharedRows+96768
        dc.l AA_SharedRows+97280,AA_SharedRows+97792,AA_SharedRows+98304,AA_SharedRows+98816,AA_SharedRows+99328,AA_SharedRows+99840
AA2_MD_Background0: dc.w 16
        incbin "levels/aa2-md Background 0.bin"
        even
AA2_MD_Background1: dc.w 16
        incbin "levels/aa2-md Background 1.bin"
        even
AA2_SN_Art: equ AA2_MD_Art
AA2_SN_Blocks: equ AA2_MD_Blocks
AA2_SN_Chunks: equ AA2_MD_Chunks
AA2_SN_Layout: equ AA2_MD_Layout
AA2_SN_Regions: equ AA1_MD_Regions
AA2_SN_Primary: equ AA2_MD_Primary
AA2_SN_Secondary: equ AA2_MD_Primary
AA2_SN_Rows:
        dc.l AA_SharedRows+0,AA_SharedRows+512,AA_SharedRows+53248,AA_SharedRows+53760,AA_SharedRows+54272,AA_SharedRows+2048,AA_SharedRows+54784,AA_SharedRows+55296
        dc.l AA_SharedRows+3072,AA_SharedRows+55808,AA_SharedRows+56320,AA_SharedRows+56832,AA_SharedRows+57344,AA_SharedRows+57856,AA_SharedRows+58368,AA_SharedRows+58880
        dc.l AA_SharedRows+59392,AA_SharedRows+59904,AA_SharedRows+60416,AA_SharedRows+60928,AA_SharedRows+61440,AA_SharedRows+61952,AA_SharedRows+62464,AA_SharedRows+62976
        dc.l AA_SharedRows+63488,AA_SharedRows+64000,AA_SharedRows+64512,AA_SharedRows+65024,AA_SharedRows+65536,AA_SharedRows+14848,AA_SharedRows+66048,AA_SharedRows+15360
        dc.l AA_SharedRows+66560,AA_SharedRows+67072,AA_SharedRows+67584,AA_SharedRows+68096,AA_SharedRows+68608,AA_SharedRows+69120,AA_SharedRows+69632,AA_SharedRows+70144
        dc.l AA_SharedRows+70656,AA_SharedRows+71168,AA_SharedRows+71680,AA_SharedRows+72192,AA_SharedRows+72704,AA_SharedRows+73216,AA_SharedRows+73728,AA_SharedRows+74240
        dc.l AA_SharedRows+74752,AA_SharedRows+75264,AA_SharedRows+75776,AA_SharedRows+76288,AA_SharedRows+76800,AA_SharedRows+77312,AA_SharedRows+77824,AA_SharedRows+78336
        dc.l AA_SharedRows+78848,AA_SharedRows+79360,AA_SharedRows+79872,AA_SharedRows+80384,AA_SharedRows+80896,AA_SharedRows+81408,AA_SharedRows+33280,AA_SharedRows+81920
        dc.l AA_SharedRows+82432,AA_SharedRows+82944,AA_SharedRows+83456,AA_SharedRows+83968,AA_SharedRows+84480,AA_SharedRows+84992,AA_SharedRows+85504,AA_SharedRows+86016
        dc.l AA_SharedRows+86528,AA_SharedRows+87040,AA_SharedRows+87552,AA_SharedRows+88064,AA_SharedRows+88576,AA_SharedRows+89088,AA_SharedRows+89600,AA_SharedRows+90112
        dc.l AA_SharedRows+43008,AA_SharedRows+90624,AA_SharedRows+91136,AA_SharedRows+91648,AA_SharedRows+92160,AA_SharedRows+92672,AA_SharedRows+46080,AA_SharedRows+46592
        dc.l AA_SharedRows+93184,AA_SharedRows+93696,AA_SharedRows+94208,AA_SharedRows+94720,AA_SharedRows+95232,AA_SharedRows+95744,AA_SharedRows+96256,AA_SharedRows+96768
        dc.l AA_SharedRows+97280,AA_SharedRows+97792,AA_SharedRows+98304,AA_SharedRows+98816,AA_SharedRows+99328,AA_SharedRows+99840
AA2_SN_Background0: dc.w 16
        incbin "levels/aa2-sn Background 0.bin"
        even
AA2_SN_Background1: dc.w 16
        incbin "levels/aa2-sn Background 1.bin"
        even
AA3_MD_Art: incbin "artnem/AA3-MD Terrain.bin"
        even
AA3_MD_Blocks: incbin "map16/AA3-MD.bin"
        even
AA3_MD_Chunks: incbin "artunc/AA3-MD Runtime Chunks.bin"
        even
AA3_MD_Layout: incbin "artunc/AA3-MD Runtime Layout.bin"
        even
AA3_MD_Regions: equ AA1_MD_Regions
AA3_MD_Primary: incbin "collide/AA3-MD Primary.bin"
        even
AA3_MD_Secondary: equ AA3_MD_Primary
AA3_MD_Rows:
        dc.l AA_SharedRows+0,AA_SharedRows+512,AA_SharedRows+100352,AA_SharedRows+100864,AA_SharedRows+101376,AA_SharedRows+101888,AA_SharedRows+102400,AA_SharedRows+102912
        dc.l AA_SharedRows+103424,AA_SharedRows+103936,AA_SharedRows+104448,AA_SharedRows+104960,AA_SharedRows+105472,AA_SharedRows+105984,AA_SharedRows+106496,AA_SharedRows+107008
        dc.l AA_SharedRows+107520,AA_SharedRows+108032,AA_SharedRows+108544,AA_SharedRows+109056,AA_SharedRows+109568,AA_SharedRows+110080,AA_SharedRows+110592,AA_SharedRows+111104
        dc.l AA_SharedRows+111616,AA_SharedRows+112128,AA_SharedRows+112640,AA_SharedRows+113152,AA_SharedRows+113664,AA_SharedRows+114176,AA_SharedRows+114688,AA_SharedRows+115200
        dc.l AA_SharedRows+115712,AA_SharedRows+116224,AA_SharedRows+116736,AA_SharedRows+117248,AA_SharedRows+117760,AA_SharedRows+118272,AA_SharedRows+118784,AA_SharedRows+119296
        dc.l AA_SharedRows+119808,AA_SharedRows+120320,AA_SharedRows+120832,AA_SharedRows+121344,AA_SharedRows+121856,AA_SharedRows+122368,AA_SharedRows+122880,AA_SharedRows+123392
        dc.l AA_SharedRows+123904,AA_SharedRows+124416,AA_SharedRows+124928,AA_SharedRows+125440,AA_SharedRows+125952,AA_SharedRows+126464,AA_SharedRows+126976,AA_SharedRows+127488
        dc.l AA_SharedRows+128000,AA_SharedRows+128512,AA_SharedRows+129024,AA_SharedRows+129536,AA_SharedRows+130048,AA_SharedRows+130560,AA_SharedRows+131072,AA_SharedRows+131584
        dc.l AA_SharedRows+132096,AA_SharedRows+132608,AA_SharedRows+133120,AA_SharedRows+133632,AA_SharedRows+134144,AA_SharedRows+134656,AA_SharedRows+135168,AA_SharedRows+135680
        dc.l AA_SharedRows+136192,AA_SharedRows+136704,AA_SharedRows+137216,AA_SharedRows+137728,AA_SharedRows+138240,AA_SharedRows+138752,AA_SharedRows+139264,AA_SharedRows+139776
        dc.l AA_SharedRows+140288,AA_SharedRows+140800,AA_SharedRows+141312,AA_SharedRows+141824,AA_SharedRows+142336,AA_SharedRows+142848,AA_SharedRows+143360,AA_SharedRows+143872
        dc.l AA_SharedRows+144384,AA_SharedRows+144896,AA_SharedRows+145408,AA_SharedRows+145920,AA_SharedRows+146432,AA_SharedRows+146944,AA_SharedRows+147456,AA_SharedRows+147968
        dc.l AA_SharedRows+148480,AA_SharedRows+148992,AA_SharedRows+149504,AA_SharedRows+150016,AA_SharedRows+150528,AA_SharedRows+151040,AA_SharedRows+151552,AA_SharedRows+152064
        dc.l AA_SharedRows+152576,AA_SharedRows+153088,AA_SharedRows+153600,AA_SharedRows+154112,AA_SharedRows+154624,AA_SharedRows+155136,AA_SharedRows+155648,AA_SharedRows+156160
        dc.l AA_SharedRows+156672,AA_SharedRows+157184
AA3_MD_Background0: dc.w 16
        incbin "levels/aa3-md Background 0.bin"
        even
AA3_MD_Background1: dc.w 16
        incbin "levels/aa3-md Background 1.bin"
        even
AA3_SN_Art: equ AA3_MD_Art
AA3_SN_Blocks: equ AA3_MD_Blocks
AA3_SN_Chunks: equ AA3_MD_Chunks
AA3_SN_Layout: equ AA3_MD_Layout
AA3_SN_Regions: equ AA1_MD_Regions
AA3_SN_Primary: equ AA3_MD_Primary
AA3_SN_Secondary: equ AA3_MD_Primary
AA3_SN_Rows:
        dc.l AA_SharedRows+0,AA_SharedRows+512,AA_SharedRows+100352,AA_SharedRows+100864,AA_SharedRows+101376,AA_SharedRows+101888,AA_SharedRows+102400,AA_SharedRows+102912
        dc.l AA_SharedRows+103424,AA_SharedRows+103936,AA_SharedRows+104448,AA_SharedRows+104960,AA_SharedRows+105472,AA_SharedRows+105984,AA_SharedRows+106496,AA_SharedRows+107008
        dc.l AA_SharedRows+107520,AA_SharedRows+108032,AA_SharedRows+108544,AA_SharedRows+109056,AA_SharedRows+109568,AA_SharedRows+110080,AA_SharedRows+110592,AA_SharedRows+111104
        dc.l AA_SharedRows+111616,AA_SharedRows+112128,AA_SharedRows+112640,AA_SharedRows+113152,AA_SharedRows+113664,AA_SharedRows+114176,AA_SharedRows+114688,AA_SharedRows+115200
        dc.l AA_SharedRows+115712,AA_SharedRows+116224,AA_SharedRows+116736,AA_SharedRows+117248,AA_SharedRows+117760,AA_SharedRows+118272,AA_SharedRows+118784,AA_SharedRows+119296
        dc.l AA_SharedRows+119808,AA_SharedRows+120320,AA_SharedRows+120832,AA_SharedRows+121344,AA_SharedRows+121856,AA_SharedRows+122368,AA_SharedRows+122880,AA_SharedRows+123392
        dc.l AA_SharedRows+123904,AA_SharedRows+124416,AA_SharedRows+124928,AA_SharedRows+125440,AA_SharedRows+125952,AA_SharedRows+126464,AA_SharedRows+126976,AA_SharedRows+127488
        dc.l AA_SharedRows+128000,AA_SharedRows+128512,AA_SharedRows+129024,AA_SharedRows+129536,AA_SharedRows+130048,AA_SharedRows+130560,AA_SharedRows+131072,AA_SharedRows+131584
        dc.l AA_SharedRows+132096,AA_SharedRows+132608,AA_SharedRows+133120,AA_SharedRows+133632,AA_SharedRows+134144,AA_SharedRows+134656,AA_SharedRows+135168,AA_SharedRows+135680
        dc.l AA_SharedRows+136192,AA_SharedRows+136704,AA_SharedRows+137216,AA_SharedRows+137728,AA_SharedRows+138240,AA_SharedRows+138752,AA_SharedRows+139264,AA_SharedRows+139776
        dc.l AA_SharedRows+140288,AA_SharedRows+140800,AA_SharedRows+141312,AA_SharedRows+141824,AA_SharedRows+142336,AA_SharedRows+142848,AA_SharedRows+143360,AA_SharedRows+143872
        dc.l AA_SharedRows+144384,AA_SharedRows+144896,AA_SharedRows+145408,AA_SharedRows+145920,AA_SharedRows+146432,AA_SharedRows+146944,AA_SharedRows+147456,AA_SharedRows+147968
        dc.l AA_SharedRows+148480,AA_SharedRows+148992,AA_SharedRows+149504,AA_SharedRows+150016,AA_SharedRows+150528,AA_SharedRows+151040,AA_SharedRows+151552,AA_SharedRows+152064
        dc.l AA_SharedRows+152576,AA_SharedRows+153088,AA_SharedRows+153600,AA_SharedRows+154112,AA_SharedRows+154624,AA_SharedRows+155136,AA_SharedRows+155648,AA_SharedRows+156160
        dc.l AA_SharedRows+156672,AA_SharedRows+157184
AA3_SN_Background0: dc.w 16
        incbin "levels/aa3-sn Background 0.bin"
        even
AA3_SN_Background1: dc.w 16
        incbin "levels/aa3-sn Background 1.bin"
        even
AA4_MD_Art: incbin "artnem/AA4-MD Terrain.bin"
        even
AA4_MD_Blocks: incbin "map16/AA4-MD.bin"
        even
AA4_MD_Chunks: incbin "artunc/AA4-MD Runtime Chunks.bin"
        even
AA4_MD_Layout: incbin "artunc/AA4-MD Runtime Layout.bin"
        even
AA4_MD_Regions: equ AA1_MD_Regions
AA4_MD_Primary: incbin "collide/AA4-MD Primary.bin"
        even
AA4_MD_Secondary: equ AA4_MD_Primary
AA4_MD_Rows:
        dc.l AA_SharedRows+0,AA_SharedRows+512,AA_SharedRows+157696,AA_SharedRows+158208,AA_SharedRows+158720,AA_SharedRows+159232,AA_SharedRows+159744,AA_SharedRows+160256
        dc.l AA_SharedRows+160768,AA_SharedRows+161280,AA_SharedRows+161792,AA_SharedRows+162304,AA_SharedRows+162816,AA_SharedRows+163328,AA_SharedRows+163840,AA_SharedRows+164352
        dc.l AA_SharedRows+164864,AA_SharedRows+165376,AA_SharedRows+165888,AA_SharedRows+166400,AA_SharedRows+166912,AA_SharedRows+167424,AA_SharedRows+167936,AA_SharedRows+168448
        dc.l AA_SharedRows+168960,AA_SharedRows+169472,AA_SharedRows+169984,AA_SharedRows+170496,AA_SharedRows+171008,AA_SharedRows+171520,AA_SharedRows+172032,AA_SharedRows+172544
        dc.l AA_SharedRows+173056,AA_SharedRows+173568,AA_SharedRows+174080,AA_SharedRows+174592,AA_SharedRows+175104,AA_SharedRows+175616,AA_SharedRows+176128,AA_SharedRows+176640
        dc.l AA_SharedRows+177152,AA_SharedRows+177664,AA_SharedRows+178176,AA_SharedRows+178688,AA_SharedRows+179200,AA_SharedRows+179712,AA_SharedRows+180224,AA_SharedRows+180736
        dc.l AA_SharedRows+181248,AA_SharedRows+181760,AA_SharedRows+182272,AA_SharedRows+182784,AA_SharedRows+183296,AA_SharedRows+183808,AA_SharedRows+184320,AA_SharedRows+184832
        dc.l AA_SharedRows+185344,AA_SharedRows+185856,AA_SharedRows+186368,AA_SharedRows+186880,AA_SharedRows+187392,AA_SharedRows+187904,AA_SharedRows+188416,AA_SharedRows+188928
        dc.l AA_SharedRows+189440,AA_SharedRows+189952,AA_SharedRows+190464,AA_SharedRows+190976,AA_SharedRows+191488,AA_SharedRows+192000,AA_SharedRows+192512,AA_SharedRows+193024
        dc.l AA_SharedRows+193536,AA_SharedRows+194048,AA_SharedRows+194560,AA_SharedRows+195072,AA_SharedRows+195584,AA_SharedRows+196096,AA_SharedRows+196608,AA_SharedRows+197120
        dc.l AA_SharedRows+197632,AA_SharedRows+198144,AA_SharedRows+198656,AA_SharedRows+199168,AA_SharedRows+199680,AA_SharedRows+200192,AA_SharedRows+200704,AA_SharedRows+201216
        dc.l AA_SharedRows+201728,AA_SharedRows+202240,AA_SharedRows+202752,AA_SharedRows+203264,AA_SharedRows+203776,AA_SharedRows+204288,AA_SharedRows+204800,AA_SharedRows+205312
        dc.l AA_SharedRows+205824,AA_SharedRows+206336,AA_SharedRows+206848,AA_SharedRows+207360,AA_SharedRows+207872,AA_SharedRows+208384,AA_SharedRows+208896,AA_SharedRows+209408
        dc.l AA_SharedRows+209920,AA_SharedRows+210432,AA_SharedRows+210944,AA_SharedRows+211456,AA_SharedRows+211968,AA_SharedRows+212480,AA_SharedRows+212992,AA_SharedRows+213504
        dc.l AA_SharedRows+214016,AA_SharedRows+214528,AA_SharedRows+215040
AA4_MD_Background0: dc.w 16
        incbin "levels/aa4-md Background 0.bin"
        even
AA4_MD_Background1: dc.w 16
        incbin "levels/aa4-md Background 1.bin"
        even
AA4_SN_Art: equ AA4_MD_Art
AA4_SN_Blocks: equ AA4_MD_Blocks
AA4_SN_Chunks: equ AA4_MD_Chunks
AA4_SN_Layout: equ AA4_MD_Layout
AA4_SN_Regions: equ AA1_MD_Regions
AA4_SN_Primary: equ AA4_MD_Primary
AA4_SN_Secondary: equ AA4_MD_Primary
AA4_SN_Rows:
        dc.l AA_SharedRows+0,AA_SharedRows+512,AA_SharedRows+157696,AA_SharedRows+158208,AA_SharedRows+158720,AA_SharedRows+159232,AA_SharedRows+159744,AA_SharedRows+160256
        dc.l AA_SharedRows+160768,AA_SharedRows+161280,AA_SharedRows+161792,AA_SharedRows+162304,AA_SharedRows+162816,AA_SharedRows+163328,AA_SharedRows+163840,AA_SharedRows+164352
        dc.l AA_SharedRows+164864,AA_SharedRows+165376,AA_SharedRows+165888,AA_SharedRows+166400,AA_SharedRows+166912,AA_SharedRows+167424,AA_SharedRows+167936,AA_SharedRows+168448
        dc.l AA_SharedRows+168960,AA_SharedRows+169472,AA_SharedRows+169984,AA_SharedRows+170496,AA_SharedRows+171008,AA_SharedRows+171520,AA_SharedRows+172032,AA_SharedRows+172544
        dc.l AA_SharedRows+173056,AA_SharedRows+173568,AA_SharedRows+174080,AA_SharedRows+174592,AA_SharedRows+175104,AA_SharedRows+175616,AA_SharedRows+176128,AA_SharedRows+176640
        dc.l AA_SharedRows+177152,AA_SharedRows+177664,AA_SharedRows+178176,AA_SharedRows+178688,AA_SharedRows+179200,AA_SharedRows+179712,AA_SharedRows+180224,AA_SharedRows+180736
        dc.l AA_SharedRows+181248,AA_SharedRows+181760,AA_SharedRows+182272,AA_SharedRows+182784,AA_SharedRows+183296,AA_SharedRows+183808,AA_SharedRows+184320,AA_SharedRows+184832
        dc.l AA_SharedRows+185344,AA_SharedRows+185856,AA_SharedRows+186368,AA_SharedRows+186880,AA_SharedRows+187392,AA_SharedRows+187904,AA_SharedRows+188416,AA_SharedRows+188928
        dc.l AA_SharedRows+189440,AA_SharedRows+189952,AA_SharedRows+190464,AA_SharedRows+190976,AA_SharedRows+191488,AA_SharedRows+192000,AA_SharedRows+192512,AA_SharedRows+193024
        dc.l AA_SharedRows+193536,AA_SharedRows+194048,AA_SharedRows+194560,AA_SharedRows+195072,AA_SharedRows+195584,AA_SharedRows+196096,AA_SharedRows+196608,AA_SharedRows+197120
        dc.l AA_SharedRows+197632,AA_SharedRows+198144,AA_SharedRows+198656,AA_SharedRows+199168,AA_SharedRows+199680,AA_SharedRows+200192,AA_SharedRows+200704,AA_SharedRows+201216
        dc.l AA_SharedRows+201728,AA_SharedRows+202240,AA_SharedRows+202752,AA_SharedRows+203264,AA_SharedRows+203776,AA_SharedRows+204288,AA_SharedRows+204800,AA_SharedRows+205312
        dc.l AA_SharedRows+205824,AA_SharedRows+206336,AA_SharedRows+206848,AA_SharedRows+207360,AA_SharedRows+207872,AA_SharedRows+208384,AA_SharedRows+208896,AA_SharedRows+209408
        dc.l AA_SharedRows+209920,AA_SharedRows+210432,AA_SharedRows+210944,AA_SharedRows+211456,AA_SharedRows+211968,AA_SharedRows+212480,AA_SharedRows+212992,AA_SharedRows+213504
        dc.l AA_SharedRows+214016,AA_SharedRows+214528,AA_SharedRows+215040
AA4_SN_Background0: dc.w 16
        incbin "levels/aa4-sn Background 0.bin"
        even
AA4_SN_Background1: dc.w 16
        incbin "levels/aa4-sn Background 1.bin"
        even
AA5_MD_Art: incbin "artnem/AA5-MD Terrain.bin"
        even
AA5_MD_Blocks: incbin "map16/AA5-MD.bin"
        even
AA5_MD_Chunks: incbin "artunc/AA5-MD Runtime Chunks.bin"
        even
AA5_MD_Layout: incbin "artunc/AA5-MD Runtime Layout.bin"
        even
AA5_MD_Regions: equ AA1_MD_Regions
AA5_MD_Primary: incbin "collide/AA5-MD Primary.bin"
        even
AA5_MD_Secondary: equ AA5_MD_Primary
AA5_MD_Rows:
        dc.l AA_SharedRows+0,AA_SharedRows+512,AA_SharedRows+215552,AA_SharedRows+216064,AA_SharedRows+216576,AA_SharedRows+217088,AA_SharedRows+217600,AA_SharedRows+218112
        dc.l AA_SharedRows+218624,AA_SharedRows+219136,AA_SharedRows+219648,AA_SharedRows+220160,AA_SharedRows+220672,AA_SharedRows+221184,AA_SharedRows+221696,AA_SharedRows+222208
        dc.l AA_SharedRows+222720,AA_SharedRows+223232,AA_SharedRows+223744,AA_SharedRows+224256,AA_SharedRows+224768,AA_SharedRows+225280,AA_SharedRows+225792,AA_SharedRows+226304
        dc.l AA_SharedRows+226816,AA_SharedRows+227328,AA_SharedRows+227840,AA_SharedRows+228352,AA_SharedRows+228864,AA_SharedRows+229376,AA_SharedRows+229888,AA_SharedRows+230400
        dc.l AA_SharedRows+230912,AA_SharedRows+231424,AA_SharedRows+231936,AA_SharedRows+232448,AA_SharedRows+232960,AA_SharedRows+233472,AA_SharedRows+233984,AA_SharedRows+234496
        dc.l AA_SharedRows+235008,AA_SharedRows+235520,AA_SharedRows+236032,AA_SharedRows+236544,AA_SharedRows+237056,AA_SharedRows+237568,AA_SharedRows+238080,AA_SharedRows+238592
        dc.l AA_SharedRows+239104,AA_SharedRows+239616,AA_SharedRows+240128,AA_SharedRows+240640,AA_SharedRows+241152,AA_SharedRows+241664,AA_SharedRows+242176,AA_SharedRows+242688
        dc.l AA_SharedRows+243200,AA_SharedRows+243712,AA_SharedRows+244224,AA_SharedRows+244736,AA_SharedRows+245248,AA_SharedRows+245760,AA_SharedRows+246272,AA_SharedRows+246784
        dc.l AA_SharedRows+247296,AA_SharedRows+247808,AA_SharedRows+248320,AA_SharedRows+248832,AA_SharedRows+249344,AA_SharedRows+249856,AA_SharedRows+250368,AA_SharedRows+250880
        dc.l AA_SharedRows+251392,AA_SharedRows+251904,AA_SharedRows+252416,AA_SharedRows+252928,AA_SharedRows+253440,AA_SharedRows+253952,AA_SharedRows+254464,AA_SharedRows+254976
        dc.l AA_SharedRows+255488,AA_SharedRows+256000,AA_SharedRows+256512,AA_SharedRows+257024,AA_SharedRows+257536,AA_SharedRows+258048,AA_SharedRows+258560,AA_SharedRows+259072
        dc.l AA_SharedRows+259584,AA_SharedRows+260096,AA_SharedRows+260608,AA_SharedRows+261120,AA_SharedRows+261632,AA_SharedRows+262144,AA_SharedRows+262656,AA_SharedRows+263168
        dc.l AA_SharedRows+263680,AA_SharedRows+264192,AA_SharedRows+264704,AA_SharedRows+265216,AA_SharedRows+265728,AA_SharedRows+266240,AA_SharedRows+266752,AA_SharedRows+267264
        dc.l AA_SharedRows+267776,AA_SharedRows+268288,AA_SharedRows+268800,AA_SharedRows+269312,AA_SharedRows+269824,AA_SharedRows+270336,AA_SharedRows+270848,AA_SharedRows+271360
        dc.l AA_SharedRows+271872,AA_SharedRows+272384,AA_SharedRows+272896,AA_SharedRows+273408,AA_SharedRows+273920,AA_SharedRows+274432,AA_SharedRows+274944,AA_SharedRows+275456
AA5_MD_Background0: dc.w 16
        incbin "levels/aa5-md Background 0.bin"
        even
AA5_MD_Background1: dc.w 16
        incbin "levels/aa5-md Background 1.bin"
        even
AA5_SN_Art: equ AA5_MD_Art
AA5_SN_Blocks: equ AA5_MD_Blocks
AA5_SN_Chunks: equ AA5_MD_Chunks
AA5_SN_Layout: equ AA5_MD_Layout
AA5_SN_Regions: equ AA1_MD_Regions
AA5_SN_Primary: equ AA5_MD_Primary
AA5_SN_Secondary: equ AA5_MD_Primary
AA5_SN_Rows:
        dc.l AA_SharedRows+0,AA_SharedRows+512,AA_SharedRows+215552,AA_SharedRows+216064,AA_SharedRows+216576,AA_SharedRows+217088,AA_SharedRows+217600,AA_SharedRows+218112
        dc.l AA_SharedRows+218624,AA_SharedRows+219136,AA_SharedRows+219648,AA_SharedRows+220160,AA_SharedRows+220672,AA_SharedRows+221184,AA_SharedRows+221696,AA_SharedRows+222208
        dc.l AA_SharedRows+222720,AA_SharedRows+223232,AA_SharedRows+223744,AA_SharedRows+224256,AA_SharedRows+224768,AA_SharedRows+225280,AA_SharedRows+225792,AA_SharedRows+226304
        dc.l AA_SharedRows+226816,AA_SharedRows+227328,AA_SharedRows+227840,AA_SharedRows+228352,AA_SharedRows+228864,AA_SharedRows+229376,AA_SharedRows+229888,AA_SharedRows+230400
        dc.l AA_SharedRows+230912,AA_SharedRows+231424,AA_SharedRows+231936,AA_SharedRows+232448,AA_SharedRows+232960,AA_SharedRows+233472,AA_SharedRows+233984,AA_SharedRows+234496
        dc.l AA_SharedRows+235008,AA_SharedRows+235520,AA_SharedRows+236032,AA_SharedRows+236544,AA_SharedRows+237056,AA_SharedRows+237568,AA_SharedRows+238080,AA_SharedRows+238592
        dc.l AA_SharedRows+239104,AA_SharedRows+239616,AA_SharedRows+240128,AA_SharedRows+240640,AA_SharedRows+241152,AA_SharedRows+241664,AA_SharedRows+242176,AA_SharedRows+242688
        dc.l AA_SharedRows+243200,AA_SharedRows+243712,AA_SharedRows+244224,AA_SharedRows+244736,AA_SharedRows+245248,AA_SharedRows+245760,AA_SharedRows+246272,AA_SharedRows+246784
        dc.l AA_SharedRows+247296,AA_SharedRows+247808,AA_SharedRows+248320,AA_SharedRows+248832,AA_SharedRows+249344,AA_SharedRows+249856,AA_SharedRows+250368,AA_SharedRows+250880
        dc.l AA_SharedRows+251392,AA_SharedRows+251904,AA_SharedRows+252416,AA_SharedRows+252928,AA_SharedRows+253440,AA_SharedRows+253952,AA_SharedRows+254464,AA_SharedRows+254976
        dc.l AA_SharedRows+255488,AA_SharedRows+256000,AA_SharedRows+256512,AA_SharedRows+257024,AA_SharedRows+257536,AA_SharedRows+258048,AA_SharedRows+258560,AA_SharedRows+259072
        dc.l AA_SharedRows+259584,AA_SharedRows+260096,AA_SharedRows+260608,AA_SharedRows+261120,AA_SharedRows+261632,AA_SharedRows+262144,AA_SharedRows+262656,AA_SharedRows+263168
        dc.l AA_SharedRows+263680,AA_SharedRows+264192,AA_SharedRows+264704,AA_SharedRows+265216,AA_SharedRows+265728,AA_SharedRows+266240,AA_SharedRows+266752,AA_SharedRows+267264
        dc.l AA_SharedRows+267776,AA_SharedRows+268288,AA_SharedRows+268800,AA_SharedRows+269312,AA_SharedRows+269824,AA_SharedRows+270336,AA_SharedRows+270848,AA_SharedRows+271360
        dc.l AA_SharedRows+271872,AA_SharedRows+272384,AA_SharedRows+272896,AA_SharedRows+273408,AA_SharedRows+273920,AA_SharedRows+274432,AA_SharedRows+274944,AA_SharedRows+275456
AA5_SN_Background0: dc.w 16
        incbin "levels/aa5-sn Background 0.bin"
        even
AA5_SN_Background1: dc.w 16
        incbin "levels/aa5-sn Background 1.bin"
        even
AA_Pal1_0: incbin "palette/Amazing Arena 1 Morning.bin"
        even
AA_Pal1_1: incbin "palette/Amazing Arena 1 Day.bin"
        even
AA_Pal1_2: incbin "palette/Amazing Arena 1 Evening.bin"
        even
AA_Pal1_3: incbin "palette/Amazing Arena 1 Night.bin"
        even
AA_Pal2_0: incbin "palette/Amazing Arena 2 Morning.bin"
        even
AA_Pal2_1: incbin "palette/Amazing Arena 2 Day.bin"
        even
AA_Pal2_2: incbin "palette/Amazing Arena 2 Evening.bin"
        even
AA_Pal2_3: incbin "palette/Amazing Arena 2 Night.bin"
        even
AA_Pal3_0: incbin "palette/Amazing Arena 3 Morning.bin"
        even
AA_Pal3_1: incbin "palette/Amazing Arena 3 Day.bin"
        even
AA_Pal3_2: incbin "palette/Amazing Arena 3 Evening.bin"
        even
AA_Pal3_3: incbin "palette/Amazing Arena 3 Night.bin"
        even
AA_Pal4_0: incbin "palette/Amazing Arena 4 Morning.bin"
        even
AA_Pal4_1: incbin "palette/Amazing Arena 4 Day.bin"
        even
AA_Pal4_2: incbin "palette/Amazing Arena 4 Evening.bin"
        even
AA_Pal4_3: incbin "palette/Amazing Arena 4 Night.bin"
        even
AA_Pal5_0: incbin "palette/Amazing Arena 5 Morning.bin"
        even
AA_Pal5_1: incbin "palette/Amazing Arena 5 Day.bin"
        even
AA_Pal5_2: incbin "palette/Amazing Arena 5 Evening.bin"
        even
AA_Pal5_3: incbin "palette/Amazing Arena 5 Night.bin"
        even
AA_Objects1_0: incbin "objpos/aa1-morning.bin"
        even
AA_Objects1_1: incbin "objpos/aa1-day.bin"
        even
AA_Objects1_2: incbin "objpos/aa1-sunset.bin"
        even
AA_Objects1_3: incbin "objpos/aa1-night.bin"
        even
AA_Objects2_0: incbin "objpos/aa2-morning.bin"
        even
AA_Objects2_1: incbin "objpos/aa2-day.bin"
        even
AA_Objects2_2: incbin "objpos/aa2-sunset.bin"
        even
AA_Objects2_3: incbin "objpos/aa2-night.bin"
        even
AA_Objects3_0: incbin "objpos/aa3-morning.bin"
        even
AA_Objects3_1: incbin "objpos/aa3-day.bin"
        even
AA_Objects3_2: incbin "objpos/aa3-sunset.bin"
        even
AA_Objects3_3: incbin "objpos/aa3-night.bin"
        even
AA_Objects4_0: incbin "objpos/aa4-morning.bin"
        even
AA_Objects4_1: incbin "objpos/aa4-day.bin"
        even
AA_Objects4_2: incbin "objpos/aa4-sunset.bin"
        even
AA_Objects4_3: incbin "objpos/aa4-night.bin"
        even
AA_Objects5_0: incbin "objpos/aa5-morning.bin"
        even
AA_Objects5_1: incbin "objpos/aa5-day.bin"
        even
AA_Objects5_2: incbin "objpos/aa5-sunset.bin"
        even
AA_Objects5_3: incbin "objpos/aa5-night.bin"
        even
AA_SharedRows: incbin "artunc/AA Shared Rows.bin"
        even
