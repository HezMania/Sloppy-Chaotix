; Local SSZ terrain/placements; no reference reads in normal builds.
SSZ1_MD_Art: incbin "artnem/SSZ1-MD Terrain.bin"
        even
SSZ1_MD_Blocks: incbin "map16/SSZ1-MD.bin"
        even
SSZ1_MD_Chunks: incbin "artunc/SSZ1-MD Runtime Chunks.bin"
        even
SSZ1_MD_Layout: incbin "levels/ssz1-md.bin"
        even
SSZ1_MD_Regions: incbin "levels/regions/ssz1-md.bin"
        even
SSZ1_MD_Primary: incbin "collide/SSZ1-MD Primary.bin"
        even
SSZ1_MD_Secondary: incbin "collide/SSZ1-MD Secondary.bin"
        even
SSZ1_MD_Rows:
        dc.l SSZ_SharedRows+0,SSZ_SharedRows+512,SSZ_SharedRows+1024,SSZ_SharedRows+1536,SSZ_SharedRows+2048,SSZ_SharedRows+2560,SSZ_SharedRows+3072,SSZ_SharedRows+3584
        dc.l SSZ_SharedRows+4096,SSZ_SharedRows+4608,SSZ_SharedRows+5120,SSZ_SharedRows+5632,SSZ_SharedRows+6144,SSZ_SharedRows+6656,SSZ_SharedRows+7168,SSZ_SharedRows+7680
        dc.l SSZ_SharedRows+8192,SSZ_SharedRows+8704,SSZ_SharedRows+9216,SSZ_SharedRows+9728,SSZ_SharedRows+10240,SSZ_SharedRows+10752,SSZ_SharedRows+11264,SSZ_SharedRows+11776
        dc.l SSZ_SharedRows+12288,SSZ_SharedRows+12800,SSZ_SharedRows+13312,SSZ_SharedRows+13824,SSZ_SharedRows+14336,SSZ_SharedRows+14848,SSZ_SharedRows+15360,SSZ_SharedRows+15872
        dc.l SSZ_SharedRows+16384,SSZ_SharedRows+16896,SSZ_SharedRows+17408,SSZ_SharedRows+17920,SSZ_SharedRows+18432,SSZ_SharedRows+18944,SSZ_SharedRows+19456,SSZ_SharedRows+19968
        dc.l SSZ_SharedRows+20480,SSZ_SharedRows+20992,SSZ_SharedRows+21504,SSZ_SharedRows+22016,SSZ_SharedRows+22528,SSZ_SharedRows+23040,SSZ_SharedRows+23552,SSZ_SharedRows+24064
        dc.l SSZ_SharedRows+24576,SSZ_SharedRows+25088,SSZ_SharedRows+25600,SSZ_SharedRows+26112,SSZ_SharedRows+26624,SSZ_SharedRows+27136,SSZ_SharedRows+27648,SSZ_SharedRows+28160
        dc.l SSZ_SharedRows+28672,SSZ_SharedRows+29184,SSZ_SharedRows+29696,SSZ_SharedRows+30208,SSZ_SharedRows+30720,SSZ_SharedRows+31232,SSZ_SharedRows+31744,SSZ_SharedRows+32256
        dc.l SSZ_SharedRows+32768,SSZ_SharedRows+33280,SSZ_SharedRows+33792,SSZ_SharedRows+34304,SSZ_SharedRows+34816,SSZ_SharedRows+35328,SSZ_SharedRows+35840,SSZ_SharedRows+36352
        dc.l SSZ_SharedRows+36864,SSZ_SharedRows+37376,SSZ_SharedRows+37888,SSZ_SharedRows+38400,SSZ_SharedRows+38912,SSZ_SharedRows+39424,SSZ_SharedRows+39936,SSZ_SharedRows+40448
        dc.l SSZ_SharedRows+40960,SSZ_SharedRows+41472,SSZ_SharedRows+41984,SSZ_SharedRows+42496,SSZ_SharedRows+43008,SSZ_SharedRows+43520,SSZ_SharedRows+44032,SSZ_SharedRows+44544
        dc.l SSZ_SharedRows+45056,SSZ_SharedRows+45568,SSZ_SharedRows+46080,SSZ_SharedRows+46592,SSZ_SharedRows+47104,SSZ_SharedRows+47616,SSZ_SharedRows+48128,SSZ_SharedRows+48640
        dc.l SSZ_SharedRows+49152,SSZ_SharedRows+49664,SSZ_SharedRows+50176,SSZ_SharedRows+50688,SSZ_SharedRows+51200,SSZ_SharedRows+51712,SSZ_SharedRows+52224,SSZ_SharedRows+52736
        dc.l SSZ_SharedRows+53248,SSZ_SharedRows+53760,SSZ_SharedRows+54272,SSZ_SharedRows+54784,SSZ_SharedRows+55296,SSZ_SharedRows+55808,SSZ_SharedRows+56320,SSZ_SharedRows+56832
        dc.l SSZ_SharedRows+57344,SSZ_SharedRows+57856,SSZ_SharedRows+58368,SSZ_SharedRows+58880,SSZ_SharedRows+59392,SSZ_SharedRows+59904,SSZ_SharedRows+60416,SSZ_SharedRows+60928
        dc.l SSZ_SharedRows+61440,SSZ_SharedRows+61952,SSZ_SharedRows+62464,SSZ_SharedRows+62976,SSZ_SharedRows+63488,SSZ_SharedRows+64000,SSZ_SharedRows+64512,SSZ_SharedRows+65024
        dc.l SSZ_SharedRows+65536,SSZ_SharedRows+66048,SSZ_SharedRows+66560,SSZ_SharedRows+67072,SSZ_SharedRows+67584,SSZ_SharedRows+68096,SSZ_SharedRows+68608,SSZ_SharedRows+69120
        dc.l SSZ_SharedRows+69632,SSZ_SharedRows+70144,SSZ_SharedRows+70656,SSZ_SharedRows+71168,SSZ_SharedRows+71680,SSZ_SharedRows+72192,SSZ_SharedRows+72704,SSZ_SharedRows+73216
        dc.l SSZ_SharedRows+73728,SSZ_SharedRows+74240,SSZ_SharedRows+74752,SSZ_SharedRows+75264,SSZ_SharedRows+75776,SSZ_SharedRows+76288,SSZ_SharedRows+76800,SSZ_SharedRows+77312
        dc.l SSZ_SharedRows+77824,SSZ_SharedRows+78336,SSZ_SharedRows+78848,SSZ_SharedRows+79360,SSZ_SharedRows+79872,SSZ_SharedRows+80384,SSZ_SharedRows+80896,SSZ_SharedRows+81408
        dc.l SSZ_SharedRows+81920,SSZ_SharedRows+82432,SSZ_SharedRows+82944,SSZ_SharedRows+83456,SSZ_SharedRows+83968,SSZ_SharedRows+84480,SSZ_SharedRows+84992,SSZ_SharedRows+85504
        dc.l SSZ_SharedRows+86016,SSZ_SharedRows+86528,SSZ_SharedRows+87040,SSZ_SharedRows+87552,SSZ_SharedRows+88064,SSZ_SharedRows+88576,SSZ_SharedRows+89088
SSZ1_MD_Background0: dc.w 8
        incbin "levels/ssz1-md Background 0.bin"
        even
SSZ1_MD_Background1: dc.w 8
        incbin "levels/ssz1-md Background 1.bin"
        even
SSZ1_SN_Art: incbin "artnem/SSZ1-SN Terrain.bin"
        even
SSZ1_SN_Blocks: incbin "map16/SSZ1-SN.bin"
        even
SSZ1_SN_Chunks: incbin "artunc/SSZ1-SN Runtime Chunks.bin"
        even
SSZ1_SN_Layout: incbin "levels/ssz1-sn.bin"
        even
SSZ1_SN_Regions: incbin "levels/regions/ssz1-sn.bin"
        even
SSZ1_SN_Primary: incbin "collide/SSZ1-SN Primary.bin"
        even
SSZ1_SN_Secondary: incbin "collide/SSZ1-SN Secondary.bin"
        even
SSZ1_SN_Rows:
        dc.l SSZ_SharedRows+0,SSZ_SharedRows+512,SSZ_SharedRows+1024,SSZ_SharedRows+1536,SSZ_SharedRows+2048,SSZ_SharedRows+2560,SSZ_SharedRows+3072,SSZ_SharedRows+3584
        dc.l SSZ_SharedRows+4096,SSZ_SharedRows+4608,SSZ_SharedRows+5120,SSZ_SharedRows+5632,SSZ_SharedRows+6144,SSZ_SharedRows+6656,SSZ_SharedRows+7168,SSZ_SharedRows+7680
        dc.l SSZ_SharedRows+8192,SSZ_SharedRows+8704,SSZ_SharedRows+9216,SSZ_SharedRows+9728,SSZ_SharedRows+10240,SSZ_SharedRows+10752,SSZ_SharedRows+11264,SSZ_SharedRows+11776
        dc.l SSZ_SharedRows+12288,SSZ_SharedRows+12800,SSZ_SharedRows+13312,SSZ_SharedRows+13824,SSZ_SharedRows+14336,SSZ_SharedRows+14848,SSZ_SharedRows+15360,SSZ_SharedRows+15872
        dc.l SSZ_SharedRows+16384,SSZ_SharedRows+16896,SSZ_SharedRows+17408,SSZ_SharedRows+17920,SSZ_SharedRows+18432,SSZ_SharedRows+18944,SSZ_SharedRows+19456,SSZ_SharedRows+19968
        dc.l SSZ_SharedRows+20480,SSZ_SharedRows+20992,SSZ_SharedRows+21504,SSZ_SharedRows+22016,SSZ_SharedRows+22528,SSZ_SharedRows+23040,SSZ_SharedRows+23552,SSZ_SharedRows+24064
        dc.l SSZ_SharedRows+24576,SSZ_SharedRows+25088,SSZ_SharedRows+25600,SSZ_SharedRows+26112,SSZ_SharedRows+26624,SSZ_SharedRows+27136,SSZ_SharedRows+27648,SSZ_SharedRows+28160
        dc.l SSZ_SharedRows+28672,SSZ_SharedRows+29184,SSZ_SharedRows+29696,SSZ_SharedRows+30208,SSZ_SharedRows+30720,SSZ_SharedRows+31232,SSZ_SharedRows+31744,SSZ_SharedRows+32256
        dc.l SSZ_SharedRows+32768,SSZ_SharedRows+33280,SSZ_SharedRows+33792,SSZ_SharedRows+34304,SSZ_SharedRows+34816,SSZ_SharedRows+35328,SSZ_SharedRows+35840,SSZ_SharedRows+36352
        dc.l SSZ_SharedRows+36864,SSZ_SharedRows+37376,SSZ_SharedRows+37888,SSZ_SharedRows+38400,SSZ_SharedRows+38912,SSZ_SharedRows+39424,SSZ_SharedRows+39936,SSZ_SharedRows+40448
        dc.l SSZ_SharedRows+40960,SSZ_SharedRows+41472,SSZ_SharedRows+41984,SSZ_SharedRows+42496,SSZ_SharedRows+43008,SSZ_SharedRows+43520,SSZ_SharedRows+44032,SSZ_SharedRows+44544
        dc.l SSZ_SharedRows+45056,SSZ_SharedRows+45568,SSZ_SharedRows+46080,SSZ_SharedRows+46592,SSZ_SharedRows+47104,SSZ_SharedRows+47616,SSZ_SharedRows+48128,SSZ_SharedRows+48640
        dc.l SSZ_SharedRows+49152,SSZ_SharedRows+49664,SSZ_SharedRows+50176,SSZ_SharedRows+50688,SSZ_SharedRows+51200,SSZ_SharedRows+51712,SSZ_SharedRows+52224,SSZ_SharedRows+52736
        dc.l SSZ_SharedRows+53248,SSZ_SharedRows+53760,SSZ_SharedRows+54272,SSZ_SharedRows+54784,SSZ_SharedRows+55296,SSZ_SharedRows+55808,SSZ_SharedRows+56320,SSZ_SharedRows+56832
        dc.l SSZ_SharedRows+57344,SSZ_SharedRows+57856,SSZ_SharedRows+58368,SSZ_SharedRows+58880,SSZ_SharedRows+59392,SSZ_SharedRows+59904,SSZ_SharedRows+60416,SSZ_SharedRows+60928
        dc.l SSZ_SharedRows+61440,SSZ_SharedRows+61952,SSZ_SharedRows+62464,SSZ_SharedRows+62976,SSZ_SharedRows+63488,SSZ_SharedRows+64000,SSZ_SharedRows+64512,SSZ_SharedRows+65024
        dc.l SSZ_SharedRows+65536,SSZ_SharedRows+66048,SSZ_SharedRows+66560,SSZ_SharedRows+67072,SSZ_SharedRows+67584,SSZ_SharedRows+68096,SSZ_SharedRows+68608,SSZ_SharedRows+69120
        dc.l SSZ_SharedRows+69632,SSZ_SharedRows+70144,SSZ_SharedRows+70656,SSZ_SharedRows+71168,SSZ_SharedRows+71680,SSZ_SharedRows+72192,SSZ_SharedRows+72704,SSZ_SharedRows+73216
        dc.l SSZ_SharedRows+73728,SSZ_SharedRows+74240,SSZ_SharedRows+74752,SSZ_SharedRows+75264,SSZ_SharedRows+75776,SSZ_SharedRows+76288,SSZ_SharedRows+76800,SSZ_SharedRows+77312
        dc.l SSZ_SharedRows+77824,SSZ_SharedRows+78336,SSZ_SharedRows+89600,SSZ_SharedRows+90112,SSZ_SharedRows+90624,SSZ_SharedRows+91136,SSZ_SharedRows+91648,SSZ_SharedRows+92160
        dc.l SSZ_SharedRows+92672,SSZ_SharedRows+93184,SSZ_SharedRows+93696,SSZ_SharedRows+94208,SSZ_SharedRows+94720,SSZ_SharedRows+95232,SSZ_SharedRows+95744,SSZ_SharedRows+96256
        dc.l SSZ_SharedRows+96768,SSZ_SharedRows+97280,SSZ_SharedRows+97792,SSZ_SharedRows+98304,SSZ_SharedRows+98816,SSZ_SharedRows+99328,SSZ_SharedRows+99840,SSZ_SharedRows+100352
        dc.l SSZ_SharedRows+100864
SSZ1_SN_Background0: dc.w 10
        incbin "levels/ssz1-sn Background 0.bin"
        even
SSZ1_SN_Background1: dc.w 10
        incbin "levels/ssz1-sn Background 1.bin"
        even
SSZ2_MD_Art: incbin "artnem/SSZ2-MD Terrain.bin"
        even
SSZ2_MD_Blocks: incbin "map16/SSZ2-MD.bin"
        even
SSZ2_MD_Chunks: incbin "artunc/SSZ2-MD Runtime Chunks.bin"
        even
SSZ2_MD_Layout: incbin "levels/ssz2-md.bin"
        even
SSZ2_MD_Regions: incbin "levels/regions/ssz2-md.bin"
        even
SSZ2_MD_Primary: incbin "collide/SSZ2-MD Primary.bin"
        even
SSZ2_MD_Secondary: incbin "collide/SSZ2-MD Secondary.bin"
        even
SSZ2_MD_Rows:
        dc.l SSZ_SharedRows+0,SSZ_SharedRows+512,SSZ_SharedRows+101376,SSZ_SharedRows+1536,SSZ_SharedRows+101888,SSZ_SharedRows+102400,SSZ_SharedRows+102912,SSZ_SharedRows+103424
        dc.l SSZ_SharedRows+103936,SSZ_SharedRows+104448,SSZ_SharedRows+104960,SSZ_SharedRows+105472,SSZ_SharedRows+105984,SSZ_SharedRows+106496,SSZ_SharedRows+107008,SSZ_SharedRows+107520
        dc.l SSZ_SharedRows+108032,SSZ_SharedRows+108544,SSZ_SharedRows+109056,SSZ_SharedRows+109568,SSZ_SharedRows+110080,SSZ_SharedRows+110592,SSZ_SharedRows+111104,SSZ_SharedRows+111616
        dc.l SSZ_SharedRows+112128,SSZ_SharedRows+112640,SSZ_SharedRows+113152,SSZ_SharedRows+113664,SSZ_SharedRows+114176,SSZ_SharedRows+114688,SSZ_SharedRows+115200,SSZ_SharedRows+115712
        dc.l SSZ_SharedRows+116224,SSZ_SharedRows+116736,SSZ_SharedRows+117248,SSZ_SharedRows+117760,SSZ_SharedRows+118272,SSZ_SharedRows+118784,SSZ_SharedRows+23552,SSZ_SharedRows+119296
        dc.l SSZ_SharedRows+119808,SSZ_SharedRows+120320,SSZ_SharedRows+25600,SSZ_SharedRows+120832,SSZ_SharedRows+121344,SSZ_SharedRows+27136,SSZ_SharedRows+121856,SSZ_SharedRows+122368
        dc.l SSZ_SharedRows+28672,SSZ_SharedRows+29184,SSZ_SharedRows+122880,SSZ_SharedRows+123392,SSZ_SharedRows+30720,SSZ_SharedRows+31232,SSZ_SharedRows+31744,SSZ_SharedRows+123904
        dc.l SSZ_SharedRows+124416,SSZ_SharedRows+124928,SSZ_SharedRows+125440,SSZ_SharedRows+125952,SSZ_SharedRows+126464,SSZ_SharedRows+126976,SSZ_SharedRows+127488,SSZ_SharedRows+128000
        dc.l SSZ_SharedRows+128512,SSZ_SharedRows+129024,SSZ_SharedRows+129536,SSZ_SharedRows+130048,SSZ_SharedRows+130560,SSZ_SharedRows+131072,SSZ_SharedRows+131584,SSZ_SharedRows+132096
        dc.l SSZ_SharedRows+132608,SSZ_SharedRows+133120,SSZ_SharedRows+133632,SSZ_SharedRows+134144,SSZ_SharedRows+134656,SSZ_SharedRows+135168,SSZ_SharedRows+135680,SSZ_SharedRows+136192
        dc.l SSZ_SharedRows+136704,SSZ_SharedRows+137216,SSZ_SharedRows+137728,SSZ_SharedRows+138240,SSZ_SharedRows+138752,SSZ_SharedRows+139264,SSZ_SharedRows+139776,SSZ_SharedRows+140288
        dc.l SSZ_SharedRows+140800,SSZ_SharedRows+141312,SSZ_SharedRows+141824,SSZ_SharedRows+142336,SSZ_SharedRows+142848,SSZ_SharedRows+143360,SSZ_SharedRows+143872,SSZ_SharedRows+144384
        dc.l SSZ_SharedRows+144896,SSZ_SharedRows+145408,SSZ_SharedRows+145920,SSZ_SharedRows+146432,SSZ_SharedRows+146944,SSZ_SharedRows+147456,SSZ_SharedRows+147968,SSZ_SharedRows+148480
        dc.l SSZ_SharedRows+148992,SSZ_SharedRows+149504,SSZ_SharedRows+150016,SSZ_SharedRows+150528,SSZ_SharedRows+151040,SSZ_SharedRows+151552,SSZ_SharedRows+152064,SSZ_SharedRows+152576
        dc.l SSZ_SharedRows+153088,SSZ_SharedRows+153600,SSZ_SharedRows+154112,SSZ_SharedRows+154624,SSZ_SharedRows+155136,SSZ_SharedRows+155648,SSZ_SharedRows+156160,SSZ_SharedRows+156672
        dc.l SSZ_SharedRows+157184,SSZ_SharedRows+157696,SSZ_SharedRows+158208,SSZ_SharedRows+158720,SSZ_SharedRows+159232,SSZ_SharedRows+159744,SSZ_SharedRows+160256,SSZ_SharedRows+160768
        dc.l SSZ_SharedRows+161280,SSZ_SharedRows+161792,SSZ_SharedRows+162304,SSZ_SharedRows+162816,SSZ_SharedRows+163328,SSZ_SharedRows+163840,SSZ_SharedRows+164352,SSZ_SharedRows+164864
        dc.l SSZ_SharedRows+165376,SSZ_SharedRows+165888,SSZ_SharedRows+166400,SSZ_SharedRows+166912,SSZ_SharedRows+167424,SSZ_SharedRows+167936,SSZ_SharedRows+168448,SSZ_SharedRows+168960
        dc.l SSZ_SharedRows+169472,SSZ_SharedRows+169984,SSZ_SharedRows+170496,SSZ_SharedRows+171008,SSZ_SharedRows+171520,SSZ_SharedRows+172032,SSZ_SharedRows+172544,SSZ_SharedRows+173056
        dc.l SSZ_SharedRows+173568,SSZ_SharedRows+174080,SSZ_SharedRows+174592,SSZ_SharedRows+175104,SSZ_SharedRows+175616,SSZ_SharedRows+176128,SSZ_SharedRows+176640,SSZ_SharedRows+177152
        dc.l SSZ_SharedRows+177664,SSZ_SharedRows+178176,SSZ_SharedRows+178688,SSZ_SharedRows+179200,SSZ_SharedRows+179712,SSZ_SharedRows+180224
SSZ2_MD_Background0: dc.w 8
        incbin "levels/ssz2-md Background 0.bin"
        even
SSZ2_MD_Background1: dc.w 8
        incbin "levels/ssz2-md Background 1.bin"
        even
SSZ2_SN_Art: incbin "artnem/SSZ2-SN Terrain.bin"
        even
SSZ2_SN_Blocks: incbin "map16/SSZ2-SN.bin"
        even
SSZ2_SN_Chunks: incbin "artunc/SSZ2-SN Runtime Chunks.bin"
        even
SSZ2_SN_Layout: incbin "levels/ssz2-sn.bin"
        even
SSZ2_SN_Regions: incbin "levels/regions/ssz2-sn.bin"
        even
SSZ2_SN_Primary: incbin "collide/SSZ2-SN Primary.bin"
        even
SSZ2_SN_Secondary: incbin "collide/SSZ2-SN Secondary.bin"
        even
SSZ2_SN_Rows:
        dc.l SSZ_SharedRows+0,SSZ_SharedRows+512,SSZ_SharedRows+101376,SSZ_SharedRows+1536,SSZ_SharedRows+101888,SSZ_SharedRows+102400,SSZ_SharedRows+102912,SSZ_SharedRows+103424
        dc.l SSZ_SharedRows+103936,SSZ_SharedRows+104448,SSZ_SharedRows+104960,SSZ_SharedRows+105472,SSZ_SharedRows+105984,SSZ_SharedRows+106496,SSZ_SharedRows+107008,SSZ_SharedRows+107520
        dc.l SSZ_SharedRows+108032,SSZ_SharedRows+108544,SSZ_SharedRows+109056,SSZ_SharedRows+109568,SSZ_SharedRows+110080,SSZ_SharedRows+110592,SSZ_SharedRows+111104,SSZ_SharedRows+111616
        dc.l SSZ_SharedRows+112128,SSZ_SharedRows+112640,SSZ_SharedRows+113152,SSZ_SharedRows+113664,SSZ_SharedRows+114176,SSZ_SharedRows+114688,SSZ_SharedRows+115200,SSZ_SharedRows+115712
        dc.l SSZ_SharedRows+116224,SSZ_SharedRows+116736,SSZ_SharedRows+117248,SSZ_SharedRows+117760,SSZ_SharedRows+118272,SSZ_SharedRows+118784,SSZ_SharedRows+23552,SSZ_SharedRows+119296
        dc.l SSZ_SharedRows+119808,SSZ_SharedRows+120320,SSZ_SharedRows+25600,SSZ_SharedRows+120832,SSZ_SharedRows+121344,SSZ_SharedRows+27136,SSZ_SharedRows+121856,SSZ_SharedRows+122368
        dc.l SSZ_SharedRows+28672,SSZ_SharedRows+29184,SSZ_SharedRows+122880,SSZ_SharedRows+123392,SSZ_SharedRows+30720,SSZ_SharedRows+31232,SSZ_SharedRows+31744,SSZ_SharedRows+123904
        dc.l SSZ_SharedRows+124416,SSZ_SharedRows+124928,SSZ_SharedRows+125440,SSZ_SharedRows+125952,SSZ_SharedRows+126464,SSZ_SharedRows+126976,SSZ_SharedRows+127488,SSZ_SharedRows+128000
        dc.l SSZ_SharedRows+128512,SSZ_SharedRows+129024,SSZ_SharedRows+129536,SSZ_SharedRows+130048,SSZ_SharedRows+130560,SSZ_SharedRows+131072,SSZ_SharedRows+131584,SSZ_SharedRows+132096
        dc.l SSZ_SharedRows+132608,SSZ_SharedRows+133120,SSZ_SharedRows+133632,SSZ_SharedRows+134144,SSZ_SharedRows+134656,SSZ_SharedRows+135168,SSZ_SharedRows+135680,SSZ_SharedRows+136192
        dc.l SSZ_SharedRows+136704,SSZ_SharedRows+137216,SSZ_SharedRows+137728,SSZ_SharedRows+138240,SSZ_SharedRows+138752,SSZ_SharedRows+139264,SSZ_SharedRows+139776,SSZ_SharedRows+140288
        dc.l SSZ_SharedRows+140800,SSZ_SharedRows+141312,SSZ_SharedRows+141824,SSZ_SharedRows+142336,SSZ_SharedRows+142848,SSZ_SharedRows+143360,SSZ_SharedRows+143872,SSZ_SharedRows+144384
        dc.l SSZ_SharedRows+144896,SSZ_SharedRows+145408,SSZ_SharedRows+145920,SSZ_SharedRows+146432,SSZ_SharedRows+146944,SSZ_SharedRows+147456,SSZ_SharedRows+147968,SSZ_SharedRows+148480
        dc.l SSZ_SharedRows+148992,SSZ_SharedRows+149504,SSZ_SharedRows+150016,SSZ_SharedRows+150528,SSZ_SharedRows+151040,SSZ_SharedRows+151552,SSZ_SharedRows+152064,SSZ_SharedRows+152576
        dc.l SSZ_SharedRows+153088,SSZ_SharedRows+153600,SSZ_SharedRows+154112,SSZ_SharedRows+154624,SSZ_SharedRows+155136,SSZ_SharedRows+155648,SSZ_SharedRows+156160,SSZ_SharedRows+156672
        dc.l SSZ_SharedRows+157184,SSZ_SharedRows+157696,SSZ_SharedRows+158208,SSZ_SharedRows+158720,SSZ_SharedRows+159232,SSZ_SharedRows+159744,SSZ_SharedRows+160256,SSZ_SharedRows+160768
        dc.l SSZ_SharedRows+161280,SSZ_SharedRows+161792,SSZ_SharedRows+162304,SSZ_SharedRows+162816,SSZ_SharedRows+163328,SSZ_SharedRows+163840,SSZ_SharedRows+164352,SSZ_SharedRows+164864
        dc.l SSZ_SharedRows+165376,SSZ_SharedRows+165888,SSZ_SharedRows+166400,SSZ_SharedRows+166912,SSZ_SharedRows+167424,SSZ_SharedRows+167936,SSZ_SharedRows+168448,SSZ_SharedRows+168960
        dc.l SSZ_SharedRows+169472,SSZ_SharedRows+180736,SSZ_SharedRows+181248,SSZ_SharedRows+181760,SSZ_SharedRows+182272,SSZ_SharedRows+182784,SSZ_SharedRows+183296,SSZ_SharedRows+183808
        dc.l SSZ_SharedRows+184320,SSZ_SharedRows+184832,SSZ_SharedRows+185344,SSZ_SharedRows+185856,SSZ_SharedRows+186368,SSZ_SharedRows+186880,SSZ_SharedRows+187392,SSZ_SharedRows+187904
        dc.l SSZ_SharedRows+188416,SSZ_SharedRows+188928,SSZ_SharedRows+189440,SSZ_SharedRows+189952,SSZ_SharedRows+190464,SSZ_SharedRows+190976,SSZ_SharedRows+191488,SSZ_SharedRows+192000
SSZ2_SN_Background0: dc.w 10
        incbin "levels/ssz2-sn Background 0.bin"
        even
SSZ2_SN_Background1: dc.w 10
        incbin "levels/ssz2-sn Background 1.bin"
        even
SSZ3_MD_Art: incbin "artnem/SSZ3-MD Terrain.bin"
        even
SSZ3_MD_Blocks: incbin "map16/SSZ3-MD.bin"
        even
SSZ3_MD_Chunks: incbin "artunc/SSZ3-MD Runtime Chunks.bin"
        even
SSZ3_MD_Layout: incbin "levels/ssz3-md.bin"
        even
SSZ3_MD_Regions: incbin "levels/regions/ssz3-md.bin"
        even
SSZ3_MD_Primary: incbin "collide/SSZ3-MD Primary.bin"
        even
SSZ3_MD_Secondary: incbin "collide/SSZ3-MD Secondary.bin"
        even
SSZ3_MD_Rows:
        dc.l SSZ_SharedRows+0,SSZ_SharedRows+512,SSZ_SharedRows+192512,SSZ_SharedRows+193024,SSZ_SharedRows+2048,SSZ_SharedRows+2560,SSZ_SharedRows+193536,SSZ_SharedRows+3584
        dc.l SSZ_SharedRows+194048,SSZ_SharedRows+194560,SSZ_SharedRows+5120,SSZ_SharedRows+6656,SSZ_SharedRows+195072,SSZ_SharedRows+195584,SSZ_SharedRows+196096,SSZ_SharedRows+196608
        dc.l SSZ_SharedRows+197120,SSZ_SharedRows+197632,SSZ_SharedRows+198144,SSZ_SharedRows+198656,SSZ_SharedRows+199168,SSZ_SharedRows+199680,SSZ_SharedRows+200192,SSZ_SharedRows+200704
        dc.l SSZ_SharedRows+201216,SSZ_SharedRows+201728,SSZ_SharedRows+202240,SSZ_SharedRows+202752,SSZ_SharedRows+203264,SSZ_SharedRows+203776,SSZ_SharedRows+204288,SSZ_SharedRows+204800
        dc.l SSZ_SharedRows+205312,SSZ_SharedRows+205824,SSZ_SharedRows+206336,SSZ_SharedRows+206848,SSZ_SharedRows+207360,SSZ_SharedRows+207872,SSZ_SharedRows+208384,SSZ_SharedRows+208896
        dc.l SSZ_SharedRows+18432,SSZ_SharedRows+209408,SSZ_SharedRows+19456,SSZ_SharedRows+19968,SSZ_SharedRows+20480,SSZ_SharedRows+20992,SSZ_SharedRows+209920,SSZ_SharedRows+210432
        dc.l SSZ_SharedRows+210944,SSZ_SharedRows+211456,SSZ_SharedRows+211968,SSZ_SharedRows+212480,SSZ_SharedRows+212992,SSZ_SharedRows+213504,SSZ_SharedRows+214016,SSZ_SharedRows+214528
        dc.l SSZ_SharedRows+215040,SSZ_SharedRows+215552,SSZ_SharedRows+216064,SSZ_SharedRows+216576,SSZ_SharedRows+217088,SSZ_SharedRows+217600,SSZ_SharedRows+218112,SSZ_SharedRows+218624
        dc.l SSZ_SharedRows+219136,SSZ_SharedRows+219648,SSZ_SharedRows+220160,SSZ_SharedRows+220672,SSZ_SharedRows+221184,SSZ_SharedRows+221696,SSZ_SharedRows+222208,SSZ_SharedRows+222720
        dc.l SSZ_SharedRows+223232,SSZ_SharedRows+223744,SSZ_SharedRows+224256,SSZ_SharedRows+224768,SSZ_SharedRows+225280,SSZ_SharedRows+225792,SSZ_SharedRows+226304,SSZ_SharedRows+226816
        dc.l SSZ_SharedRows+227328,SSZ_SharedRows+227840,SSZ_SharedRows+228352,SSZ_SharedRows+228864,SSZ_SharedRows+229376,SSZ_SharedRows+229888,SSZ_SharedRows+230400,SSZ_SharedRows+230912
        dc.l SSZ_SharedRows+231424,SSZ_SharedRows+231936,SSZ_SharedRows+232448,SSZ_SharedRows+232960,SSZ_SharedRows+233472,SSZ_SharedRows+233984,SSZ_SharedRows+234496,SSZ_SharedRows+235008
        dc.l SSZ_SharedRows+235520,SSZ_SharedRows+236032,SSZ_SharedRows+236544,SSZ_SharedRows+237056,SSZ_SharedRows+237568,SSZ_SharedRows+238080,SSZ_SharedRows+238592,SSZ_SharedRows+239104
        dc.l SSZ_SharedRows+239616,SSZ_SharedRows+240128,SSZ_SharedRows+240640,SSZ_SharedRows+241152,SSZ_SharedRows+241664,SSZ_SharedRows+242176,SSZ_SharedRows+242688,SSZ_SharedRows+243200
        dc.l SSZ_SharedRows+243712,SSZ_SharedRows+244224,SSZ_SharedRows+244736,SSZ_SharedRows+245248,SSZ_SharedRows+245760,SSZ_SharedRows+246272,SSZ_SharedRows+246784,SSZ_SharedRows+247296
        dc.l SSZ_SharedRows+247808,SSZ_SharedRows+248320,SSZ_SharedRows+248832,SSZ_SharedRows+249344,SSZ_SharedRows+249856,SSZ_SharedRows+250368,SSZ_SharedRows+250880,SSZ_SharedRows+251392
        dc.l SSZ_SharedRows+251904,SSZ_SharedRows+252416,SSZ_SharedRows+252928,SSZ_SharedRows+253440,SSZ_SharedRows+253952,SSZ_SharedRows+254464,SSZ_SharedRows+254976,SSZ_SharedRows+255488
        dc.l SSZ_SharedRows+256000,SSZ_SharedRows+256512,SSZ_SharedRows+257024,SSZ_SharedRows+257536,SSZ_SharedRows+258048,SSZ_SharedRows+258560,SSZ_SharedRows+259072,SSZ_SharedRows+259584
        dc.l SSZ_SharedRows+260096,SSZ_SharedRows+260608,SSZ_SharedRows+261120,SSZ_SharedRows+261632,SSZ_SharedRows+262144,SSZ_SharedRows+262656,SSZ_SharedRows+263168,SSZ_SharedRows+263680
        dc.l SSZ_SharedRows+264192,SSZ_SharedRows+264704,SSZ_SharedRows+265216,SSZ_SharedRows+265728,SSZ_SharedRows+266240,SSZ_SharedRows+266752,SSZ_SharedRows+267264,SSZ_SharedRows+267776
        dc.l SSZ_SharedRows+268288,SSZ_SharedRows+268800,SSZ_SharedRows+269312,SSZ_SharedRows+269824,SSZ_SharedRows+270336,SSZ_SharedRows+270848,SSZ_SharedRows+271360,SSZ_SharedRows+271872
        dc.l SSZ_SharedRows+272384,SSZ_SharedRows+272896,SSZ_SharedRows+273408,SSZ_SharedRows+273920,SSZ_SharedRows+274432,SSZ_SharedRows+274944,SSZ_SharedRows+275456,SSZ_SharedRows+275968
        dc.l SSZ_SharedRows+276480,SSZ_SharedRows+276992,SSZ_SharedRows+277504,SSZ_SharedRows+278016,SSZ_SharedRows+278528,SSZ_SharedRows+279040,SSZ_SharedRows+279552,SSZ_SharedRows+280064
        dc.l SSZ_SharedRows+280576,SSZ_SharedRows+281088,SSZ_SharedRows+281600,SSZ_SharedRows+282112,SSZ_SharedRows+282624,SSZ_SharedRows+283136,SSZ_SharedRows+283648,SSZ_SharedRows+284160
        dc.l SSZ_SharedRows+284672,SSZ_SharedRows+285184,SSZ_SharedRows+285696,SSZ_SharedRows+286208
SSZ3_MD_Background0: dc.w 10
        incbin "levels/ssz3-md Background 0.bin"
        even
SSZ3_MD_Background1: dc.w 10
        incbin "levels/ssz3-md Background 1.bin"
        even
SSZ3_SN_Art: incbin "artnem/SSZ3-SN Terrain.bin"
        even
SSZ3_SN_Blocks: incbin "map16/SSZ3-SN.bin"
        even
SSZ3_SN_Chunks: incbin "artunc/SSZ3-SN Runtime Chunks.bin"
        even
SSZ3_SN_Layout: incbin "levels/ssz3-sn.bin"
        even
SSZ3_SN_Regions: incbin "levels/regions/ssz3-sn.bin"
        even
SSZ3_SN_Primary: incbin "collide/SSZ3-SN Primary.bin"
        even
SSZ3_SN_Secondary: incbin "collide/SSZ3-SN Secondary.bin"
        even
SSZ3_SN_Rows:
        dc.l SSZ_SharedRows+0,SSZ_SharedRows+512,SSZ_SharedRows+192512,SSZ_SharedRows+193024,SSZ_SharedRows+2048,SSZ_SharedRows+2560,SSZ_SharedRows+193536,SSZ_SharedRows+3584
        dc.l SSZ_SharedRows+194048,SSZ_SharedRows+194560,SSZ_SharedRows+5120,SSZ_SharedRows+6656,SSZ_SharedRows+195072,SSZ_SharedRows+195584,SSZ_SharedRows+196096,SSZ_SharedRows+196608
        dc.l SSZ_SharedRows+197120,SSZ_SharedRows+197632,SSZ_SharedRows+198144,SSZ_SharedRows+198656,SSZ_SharedRows+199168,SSZ_SharedRows+199680,SSZ_SharedRows+200192,SSZ_SharedRows+200704
        dc.l SSZ_SharedRows+201216,SSZ_SharedRows+201728,SSZ_SharedRows+202240,SSZ_SharedRows+202752,SSZ_SharedRows+203264,SSZ_SharedRows+203776,SSZ_SharedRows+204288,SSZ_SharedRows+204800
        dc.l SSZ_SharedRows+205312,SSZ_SharedRows+205824,SSZ_SharedRows+206336,SSZ_SharedRows+206848,SSZ_SharedRows+207360,SSZ_SharedRows+207872,SSZ_SharedRows+208384,SSZ_SharedRows+208896
        dc.l SSZ_SharedRows+18432,SSZ_SharedRows+209408,SSZ_SharedRows+19456,SSZ_SharedRows+19968,SSZ_SharedRows+20480,SSZ_SharedRows+20992,SSZ_SharedRows+209920,SSZ_SharedRows+210432
        dc.l SSZ_SharedRows+210944,SSZ_SharedRows+211456,SSZ_SharedRows+211968,SSZ_SharedRows+212480,SSZ_SharedRows+212992,SSZ_SharedRows+213504,SSZ_SharedRows+214016,SSZ_SharedRows+214528
        dc.l SSZ_SharedRows+215040,SSZ_SharedRows+215552,SSZ_SharedRows+216064,SSZ_SharedRows+216576,SSZ_SharedRows+217088,SSZ_SharedRows+217600,SSZ_SharedRows+218112,SSZ_SharedRows+218624
        dc.l SSZ_SharedRows+219136,SSZ_SharedRows+219648,SSZ_SharedRows+220160,SSZ_SharedRows+220672,SSZ_SharedRows+221184,SSZ_SharedRows+221696,SSZ_SharedRows+222208,SSZ_SharedRows+222720
        dc.l SSZ_SharedRows+223232,SSZ_SharedRows+223744,SSZ_SharedRows+224256,SSZ_SharedRows+224768,SSZ_SharedRows+225280,SSZ_SharedRows+225792,SSZ_SharedRows+226304,SSZ_SharedRows+226816
        dc.l SSZ_SharedRows+227328,SSZ_SharedRows+227840,SSZ_SharedRows+228352,SSZ_SharedRows+228864,SSZ_SharedRows+229376,SSZ_SharedRows+229888,SSZ_SharedRows+230400,SSZ_SharedRows+230912
        dc.l SSZ_SharedRows+231424,SSZ_SharedRows+231936,SSZ_SharedRows+232448,SSZ_SharedRows+232960,SSZ_SharedRows+233472,SSZ_SharedRows+233984,SSZ_SharedRows+234496,SSZ_SharedRows+235008
        dc.l SSZ_SharedRows+235520,SSZ_SharedRows+236032,SSZ_SharedRows+236544,SSZ_SharedRows+237056,SSZ_SharedRows+237568,SSZ_SharedRows+238080,SSZ_SharedRows+238592,SSZ_SharedRows+239104
        dc.l SSZ_SharedRows+239616,SSZ_SharedRows+240128,SSZ_SharedRows+240640,SSZ_SharedRows+241152,SSZ_SharedRows+241664,SSZ_SharedRows+242176,SSZ_SharedRows+242688,SSZ_SharedRows+243200
        dc.l SSZ_SharedRows+243712,SSZ_SharedRows+244224,SSZ_SharedRows+244736,SSZ_SharedRows+245248,SSZ_SharedRows+245760,SSZ_SharedRows+246272,SSZ_SharedRows+246784,SSZ_SharedRows+247296
        dc.l SSZ_SharedRows+247808,SSZ_SharedRows+248320,SSZ_SharedRows+248832,SSZ_SharedRows+249344,SSZ_SharedRows+249856,SSZ_SharedRows+250368,SSZ_SharedRows+250880,SSZ_SharedRows+251392
        dc.l SSZ_SharedRows+251904,SSZ_SharedRows+252416,SSZ_SharedRows+252928,SSZ_SharedRows+253440,SSZ_SharedRows+253952,SSZ_SharedRows+254464,SSZ_SharedRows+254976,SSZ_SharedRows+255488
        dc.l SSZ_SharedRows+256000,SSZ_SharedRows+256512,SSZ_SharedRows+257024,SSZ_SharedRows+257536,SSZ_SharedRows+258048,SSZ_SharedRows+258560,SSZ_SharedRows+259072,SSZ_SharedRows+259584
        dc.l SSZ_SharedRows+260096,SSZ_SharedRows+260608,SSZ_SharedRows+261120,SSZ_SharedRows+261632,SSZ_SharedRows+262144,SSZ_SharedRows+262656,SSZ_SharedRows+263168,SSZ_SharedRows+263680
        dc.l SSZ_SharedRows+264192,SSZ_SharedRows+264704,SSZ_SharedRows+265216,SSZ_SharedRows+265728,SSZ_SharedRows+266240,SSZ_SharedRows+266752,SSZ_SharedRows+267264,SSZ_SharedRows+267776
        dc.l SSZ_SharedRows+268288,SSZ_SharedRows+268800,SSZ_SharedRows+269312,SSZ_SharedRows+269824,SSZ_SharedRows+270336,SSZ_SharedRows+270848,SSZ_SharedRows+271360,SSZ_SharedRows+271872
        dc.l SSZ_SharedRows+272384,SSZ_SharedRows+272896,SSZ_SharedRows+273408,SSZ_SharedRows+286720,SSZ_SharedRows+287232,SSZ_SharedRows+287744,SSZ_SharedRows+288256,SSZ_SharedRows+288768
        dc.l SSZ_SharedRows+289280,SSZ_SharedRows+289792,SSZ_SharedRows+290304,SSZ_SharedRows+290816,SSZ_SharedRows+291328,SSZ_SharedRows+279552,SSZ_SharedRows+280064,SSZ_SharedRows+280576
        dc.l SSZ_SharedRows+281088,SSZ_SharedRows+291840,SSZ_SharedRows+292352,SSZ_SharedRows+292864,SSZ_SharedRows+293376,SSZ_SharedRows+293888,SSZ_SharedRows+294400,SSZ_SharedRows+294912
        dc.l SSZ_SharedRows+295424,SSZ_SharedRows+295936,SSZ_SharedRows+296448,SSZ_SharedRows+296960,SSZ_SharedRows+297472
SSZ3_SN_Background0: dc.w 12
        incbin "levels/ssz3-sn Background 0.bin"
        even
SSZ3_SN_Background1: dc.w 12
        incbin "levels/ssz3-sn Background 1.bin"
        even
SSZ4_MD_Art: incbin "artnem/SSZ4-MD Terrain.bin"
        even
SSZ4_MD_Blocks: incbin "map16/SSZ4-MD.bin"
        even
SSZ4_MD_Chunks: incbin "artunc/SSZ4-MD Runtime Chunks.bin"
        even
SSZ4_MD_Layout: incbin "levels/ssz4-md.bin"
        even
SSZ4_MD_Regions: incbin "levels/regions/ssz4-md.bin"
        even
SSZ4_MD_Primary: incbin "collide/SSZ4-MD Primary.bin"
        even
SSZ4_MD_Secondary: incbin "collide/SSZ4-MD Secondary.bin"
        even
SSZ4_MD_Rows:
        dc.l SSZ_SharedRows+0,SSZ_SharedRows+512,SSZ_SharedRows+101376,SSZ_SharedRows+1536,SSZ_SharedRows+101888,SSZ_SharedRows+102400,SSZ_SharedRows+297984,SSZ_SharedRows+102912
        dc.l SSZ_SharedRows+103424,SSZ_SharedRows+103936,SSZ_SharedRows+104448,SSZ_SharedRows+298496,SSZ_SharedRows+104960,SSZ_SharedRows+299008,SSZ_SharedRows+105472,SSZ_SharedRows+105984
        dc.l SSZ_SharedRows+106496,SSZ_SharedRows+107008,SSZ_SharedRows+107520,SSZ_SharedRows+108032,SSZ_SharedRows+109056,SSZ_SharedRows+299520,SSZ_SharedRows+300032,SSZ_SharedRows+300544
        dc.l SSZ_SharedRows+301056,SSZ_SharedRows+110080,SSZ_SharedRows+110592,SSZ_SharedRows+111104,SSZ_SharedRows+111616,SSZ_SharedRows+112128,SSZ_SharedRows+112640,SSZ_SharedRows+301568
        dc.l SSZ_SharedRows+113152,SSZ_SharedRows+302080,SSZ_SharedRows+113664,SSZ_SharedRows+114688,SSZ_SharedRows+302592,SSZ_SharedRows+115200,SSZ_SharedRows+115712,SSZ_SharedRows+303104
        dc.l SSZ_SharedRows+116224,SSZ_SharedRows+117248,SSZ_SharedRows+117760,SSZ_SharedRows+118272,SSZ_SharedRows+118784,SSZ_SharedRows+23552,SSZ_SharedRows+119296,SSZ_SharedRows+119808
        dc.l SSZ_SharedRows+120320,SSZ_SharedRows+25600,SSZ_SharedRows+120832,SSZ_SharedRows+121344,SSZ_SharedRows+27136,SSZ_SharedRows+121856,SSZ_SharedRows+122368,SSZ_SharedRows+28672
        dc.l SSZ_SharedRows+29184,SSZ_SharedRows+122880,SSZ_SharedRows+123392,SSZ_SharedRows+30720,SSZ_SharedRows+31232,SSZ_SharedRows+31744,SSZ_SharedRows+123904,SSZ_SharedRows+124416
        dc.l SSZ_SharedRows+124928,SSZ_SharedRows+125440,SSZ_SharedRows+125952,SSZ_SharedRows+126464,SSZ_SharedRows+126976,SSZ_SharedRows+127488,SSZ_SharedRows+128000,SSZ_SharedRows+128512
        dc.l SSZ_SharedRows+129024,SSZ_SharedRows+129536,SSZ_SharedRows+303616,SSZ_SharedRows+304128,SSZ_SharedRows+130048,SSZ_SharedRows+130560,SSZ_SharedRows+131072,SSZ_SharedRows+131584
        dc.l SSZ_SharedRows+132096,SSZ_SharedRows+132608,SSZ_SharedRows+133120,SSZ_SharedRows+134144,SSZ_SharedRows+304640,SSZ_SharedRows+135680,SSZ_SharedRows+136192,SSZ_SharedRows+136704
        dc.l SSZ_SharedRows+137216,SSZ_SharedRows+137728,SSZ_SharedRows+138240,SSZ_SharedRows+138752,SSZ_SharedRows+139264,SSZ_SharedRows+140800,SSZ_SharedRows+141824,SSZ_SharedRows+142336
        dc.l SSZ_SharedRows+305152,SSZ_SharedRows+142848,SSZ_SharedRows+143360,SSZ_SharedRows+143872,SSZ_SharedRows+144896,SSZ_SharedRows+145408,SSZ_SharedRows+145920,SSZ_SharedRows+146432
        dc.l SSZ_SharedRows+146944,SSZ_SharedRows+147456,SSZ_SharedRows+147968,SSZ_SharedRows+148480,SSZ_SharedRows+148992,SSZ_SharedRows+305664,SSZ_SharedRows+306176,SSZ_SharedRows+306688
        dc.l SSZ_SharedRows+307200,SSZ_SharedRows+307712,SSZ_SharedRows+308224,SSZ_SharedRows+308736,SSZ_SharedRows+309248,SSZ_SharedRows+309760,SSZ_SharedRows+310272,SSZ_SharedRows+310784
        dc.l SSZ_SharedRows+311296,SSZ_SharedRows+311808,SSZ_SharedRows+312320,SSZ_SharedRows+312832,SSZ_SharedRows+313344,SSZ_SharedRows+313856,SSZ_SharedRows+314368,SSZ_SharedRows+314880
        dc.l SSZ_SharedRows+315392,SSZ_SharedRows+315904,SSZ_SharedRows+316416,SSZ_SharedRows+316928,SSZ_SharedRows+317440,SSZ_SharedRows+317952,SSZ_SharedRows+318464,SSZ_SharedRows+318976
        dc.l SSZ_SharedRows+319488,SSZ_SharedRows+320000,SSZ_SharedRows+320512,SSZ_SharedRows+321024,SSZ_SharedRows+321536,SSZ_SharedRows+322048,SSZ_SharedRows+322560,SSZ_SharedRows+323072
        dc.l SSZ_SharedRows+323584,SSZ_SharedRows+324096,SSZ_SharedRows+324608,SSZ_SharedRows+325120,SSZ_SharedRows+325632,SSZ_SharedRows+326144,SSZ_SharedRows+326656,SSZ_SharedRows+327168
        dc.l SSZ_SharedRows+327680,SSZ_SharedRows+328192,SSZ_SharedRows+328704,SSZ_SharedRows+329216,SSZ_SharedRows+329728,SSZ_SharedRows+330240,SSZ_SharedRows+330752,SSZ_SharedRows+331264
        dc.l SSZ_SharedRows+331776,SSZ_SharedRows+332288,SSZ_SharedRows+332800,SSZ_SharedRows+333312,SSZ_SharedRows+333824,SSZ_SharedRows+334336,SSZ_SharedRows+334848,SSZ_SharedRows+335360
        dc.l SSZ_SharedRows+335872,SSZ_SharedRows+336384,SSZ_SharedRows+336896,SSZ_SharedRows+337408,SSZ_SharedRows+337920,SSZ_SharedRows+338432,SSZ_SharedRows+338944,SSZ_SharedRows+339456
        dc.l SSZ_SharedRows+339968,SSZ_SharedRows+340480,SSZ_SharedRows+340992,SSZ_SharedRows+341504,SSZ_SharedRows+342016,SSZ_SharedRows+342528,SSZ_SharedRows+343040,SSZ_SharedRows+343552
        dc.l SSZ_SharedRows+344064,SSZ_SharedRows+344576,SSZ_SharedRows+345088,SSZ_SharedRows+345600,SSZ_SharedRows+346112,SSZ_SharedRows+346624,SSZ_SharedRows+347136,SSZ_SharedRows+347648
        dc.l SSZ_SharedRows+348160,SSZ_SharedRows+348672,SSZ_SharedRows+349184,SSZ_SharedRows+349696,SSZ_SharedRows+350208,SSZ_SharedRows+350720,SSZ_SharedRows+351232,SSZ_SharedRows+351744
SSZ4_MD_Background0: dc.w 12
        incbin "levels/ssz4-md Background 0.bin"
        even
SSZ4_MD_Background1: dc.w 12
        incbin "levels/ssz4-md Background 1.bin"
        even
SSZ4_SN_Art: incbin "artnem/SSZ4-SN Terrain.bin"
        even
SSZ4_SN_Blocks: incbin "map16/SSZ4-SN.bin"
        even
SSZ4_SN_Chunks: incbin "artunc/SSZ4-SN Runtime Chunks.bin"
        even
SSZ4_SN_Layout: incbin "levels/ssz4-sn.bin"
        even
SSZ4_SN_Regions: incbin "levels/regions/ssz4-sn.bin"
        even
SSZ4_SN_Primary: incbin "collide/SSZ4-SN Primary.bin"
        even
SSZ4_SN_Secondary: incbin "collide/SSZ4-SN Secondary.bin"
        even
SSZ4_SN_Rows:
        dc.l SSZ_SharedRows+0,SSZ_SharedRows+512,SSZ_SharedRows+101376,SSZ_SharedRows+1536,SSZ_SharedRows+101888,SSZ_SharedRows+102400,SSZ_SharedRows+297984,SSZ_SharedRows+102912
        dc.l SSZ_SharedRows+103424,SSZ_SharedRows+103936,SSZ_SharedRows+104448,SSZ_SharedRows+298496,SSZ_SharedRows+104960,SSZ_SharedRows+299008,SSZ_SharedRows+105472,SSZ_SharedRows+105984
        dc.l SSZ_SharedRows+106496,SSZ_SharedRows+107008,SSZ_SharedRows+107520,SSZ_SharedRows+108032,SSZ_SharedRows+109056,SSZ_SharedRows+299520,SSZ_SharedRows+300032,SSZ_SharedRows+300544
        dc.l SSZ_SharedRows+301056,SSZ_SharedRows+110080,SSZ_SharedRows+110592,SSZ_SharedRows+111104,SSZ_SharedRows+111616,SSZ_SharedRows+112128,SSZ_SharedRows+112640,SSZ_SharedRows+301568
        dc.l SSZ_SharedRows+113152,SSZ_SharedRows+302080,SSZ_SharedRows+113664,SSZ_SharedRows+114688,SSZ_SharedRows+302592,SSZ_SharedRows+115200,SSZ_SharedRows+115712,SSZ_SharedRows+303104
        dc.l SSZ_SharedRows+116224,SSZ_SharedRows+117248,SSZ_SharedRows+117760,SSZ_SharedRows+118272,SSZ_SharedRows+118784,SSZ_SharedRows+23552,SSZ_SharedRows+119296,SSZ_SharedRows+119808
        dc.l SSZ_SharedRows+120320,SSZ_SharedRows+25600,SSZ_SharedRows+120832,SSZ_SharedRows+121344,SSZ_SharedRows+27136,SSZ_SharedRows+121856,SSZ_SharedRows+122368,SSZ_SharedRows+28672
        dc.l SSZ_SharedRows+29184,SSZ_SharedRows+122880,SSZ_SharedRows+123392,SSZ_SharedRows+30720,SSZ_SharedRows+31232,SSZ_SharedRows+31744,SSZ_SharedRows+123904,SSZ_SharedRows+124416
        dc.l SSZ_SharedRows+124928,SSZ_SharedRows+125440,SSZ_SharedRows+125952,SSZ_SharedRows+126464,SSZ_SharedRows+126976,SSZ_SharedRows+127488,SSZ_SharedRows+128000,SSZ_SharedRows+128512
        dc.l SSZ_SharedRows+129024,SSZ_SharedRows+129536,SSZ_SharedRows+303616,SSZ_SharedRows+304128,SSZ_SharedRows+130048,SSZ_SharedRows+130560,SSZ_SharedRows+131072,SSZ_SharedRows+131584
        dc.l SSZ_SharedRows+132096,SSZ_SharedRows+132608,SSZ_SharedRows+133120,SSZ_SharedRows+134144,SSZ_SharedRows+304640,SSZ_SharedRows+135680,SSZ_SharedRows+136192,SSZ_SharedRows+136704
        dc.l SSZ_SharedRows+137216,SSZ_SharedRows+137728,SSZ_SharedRows+138240,SSZ_SharedRows+138752,SSZ_SharedRows+139264,SSZ_SharedRows+140800,SSZ_SharedRows+141824,SSZ_SharedRows+142336
        dc.l SSZ_SharedRows+305152,SSZ_SharedRows+142848,SSZ_SharedRows+143360,SSZ_SharedRows+143872,SSZ_SharedRows+144896,SSZ_SharedRows+145408,SSZ_SharedRows+145920,SSZ_SharedRows+146432
        dc.l SSZ_SharedRows+146944,SSZ_SharedRows+147456,SSZ_SharedRows+147968,SSZ_SharedRows+148480,SSZ_SharedRows+148992,SSZ_SharedRows+305664,SSZ_SharedRows+306176,SSZ_SharedRows+306688
        dc.l SSZ_SharedRows+307200,SSZ_SharedRows+307712,SSZ_SharedRows+308224,SSZ_SharedRows+308736,SSZ_SharedRows+309248,SSZ_SharedRows+309760,SSZ_SharedRows+310272,SSZ_SharedRows+310784
        dc.l SSZ_SharedRows+311296,SSZ_SharedRows+311808,SSZ_SharedRows+312320,SSZ_SharedRows+312832,SSZ_SharedRows+313344,SSZ_SharedRows+313856,SSZ_SharedRows+314368,SSZ_SharedRows+314880
        dc.l SSZ_SharedRows+315392,SSZ_SharedRows+315904,SSZ_SharedRows+316416,SSZ_SharedRows+316928,SSZ_SharedRows+317440,SSZ_SharedRows+317952,SSZ_SharedRows+318464,SSZ_SharedRows+318976
        dc.l SSZ_SharedRows+319488,SSZ_SharedRows+320000,SSZ_SharedRows+320512,SSZ_SharedRows+321024,SSZ_SharedRows+321536,SSZ_SharedRows+322048,SSZ_SharedRows+322560,SSZ_SharedRows+323072
        dc.l SSZ_SharedRows+323584,SSZ_SharedRows+324096,SSZ_SharedRows+324608,SSZ_SharedRows+325120,SSZ_SharedRows+325632,SSZ_SharedRows+326144,SSZ_SharedRows+326656,SSZ_SharedRows+327168
        dc.l SSZ_SharedRows+327680,SSZ_SharedRows+328192,SSZ_SharedRows+328704,SSZ_SharedRows+329216,SSZ_SharedRows+329728,SSZ_SharedRows+330240,SSZ_SharedRows+330752,SSZ_SharedRows+331264
        dc.l SSZ_SharedRows+331776,SSZ_SharedRows+332288,SSZ_SharedRows+332800,SSZ_SharedRows+333312,SSZ_SharedRows+333824,SSZ_SharedRows+334336,SSZ_SharedRows+334848,SSZ_SharedRows+335360
        dc.l SSZ_SharedRows+335872,SSZ_SharedRows+336384,SSZ_SharedRows+336896,SSZ_SharedRows+337408,SSZ_SharedRows+337920,SSZ_SharedRows+352256,SSZ_SharedRows+352768,SSZ_SharedRows+353280
        dc.l SSZ_SharedRows+353792,SSZ_SharedRows+354304,SSZ_SharedRows+354816,SSZ_SharedRows+355328,SSZ_SharedRows+355840,SSZ_SharedRows+356352,SSZ_SharedRows+356864,SSZ_SharedRows+344064
        dc.l SSZ_SharedRows+344576,SSZ_SharedRows+345088,SSZ_SharedRows+345600,SSZ_SharedRows+357376,SSZ_SharedRows+357888,SSZ_SharedRows+358400,SSZ_SharedRows+358912,SSZ_SharedRows+359424
        dc.l SSZ_SharedRows+348672,SSZ_SharedRows+349184,SSZ_SharedRows+359936,SSZ_SharedRows+360448,SSZ_SharedRows+360960,SSZ_SharedRows+361472,SSZ_SharedRows+361984
SSZ4_SN_Background0: dc.w 12
        incbin "levels/ssz4-sn Background 0.bin"
        even
SSZ4_SN_Background1: dc.w 12
        incbin "levels/ssz4-sn Background 1.bin"
        even
SSZ5_MD_Art: incbin "artnem/SSZ5-MD Terrain.bin"
        even
SSZ5_MD_Blocks: incbin "map16/SSZ5-MD.bin"
        even
SSZ5_MD_Chunks: incbin "artunc/SSZ5-MD Runtime Chunks.bin"
        even
SSZ5_MD_Layout: incbin "levels/ssz5-md.bin"
        even
SSZ5_MD_Regions: incbin "levels/regions/ssz5-md.bin"
        even
SSZ5_MD_Primary: incbin "collide/SSZ5-MD Primary.bin"
        even
SSZ5_MD_Secondary: incbin "collide/SSZ5-MD Secondary.bin"
        even
SSZ5_MD_Rows:
        dc.l SSZ_SharedRows+0,SSZ_SharedRows+512,SSZ_SharedRows+362496,SSZ_SharedRows+363008,SSZ_SharedRows+363520,SSZ_SharedRows+364032,SSZ_SharedRows+364544,SSZ_SharedRows+365056
        dc.l SSZ_SharedRows+365568,SSZ_SharedRows+366080,SSZ_SharedRows+366592,SSZ_SharedRows+367104,SSZ_SharedRows+367616,SSZ_SharedRows+368128,SSZ_SharedRows+368640,SSZ_SharedRows+369152
        dc.l SSZ_SharedRows+369664,SSZ_SharedRows+370176,SSZ_SharedRows+370688,SSZ_SharedRows+371200,SSZ_SharedRows+371712,SSZ_SharedRows+372224,SSZ_SharedRows+372736,SSZ_SharedRows+373248
        dc.l SSZ_SharedRows+373760,SSZ_SharedRows+374272,SSZ_SharedRows+374784,SSZ_SharedRows+375296,SSZ_SharedRows+375808,SSZ_SharedRows+376320,SSZ_SharedRows+376832,SSZ_SharedRows+377344
        dc.l SSZ_SharedRows+377856,SSZ_SharedRows+378368,SSZ_SharedRows+378880,SSZ_SharedRows+379392,SSZ_SharedRows+379904,SSZ_SharedRows+380416,SSZ_SharedRows+380928,SSZ_SharedRows+381440
        dc.l SSZ_SharedRows+381952,SSZ_SharedRows+382464,SSZ_SharedRows+382976,SSZ_SharedRows+383488,SSZ_SharedRows+384000,SSZ_SharedRows+384512,SSZ_SharedRows+385024,SSZ_SharedRows+385536
        dc.l SSZ_SharedRows+386048,SSZ_SharedRows+386560,SSZ_SharedRows+387072,SSZ_SharedRows+387584,SSZ_SharedRows+388096,SSZ_SharedRows+388608,SSZ_SharedRows+389120,SSZ_SharedRows+389632
        dc.l SSZ_SharedRows+390144,SSZ_SharedRows+390656,SSZ_SharedRows+391168,SSZ_SharedRows+391680,SSZ_SharedRows+392192,SSZ_SharedRows+392704,SSZ_SharedRows+393216,SSZ_SharedRows+393728
        dc.l SSZ_SharedRows+394240,SSZ_SharedRows+394752,SSZ_SharedRows+395264,SSZ_SharedRows+395776,SSZ_SharedRows+396288,SSZ_SharedRows+396800,SSZ_SharedRows+397312,SSZ_SharedRows+397824
        dc.l SSZ_SharedRows+398336,SSZ_SharedRows+398848,SSZ_SharedRows+399360,SSZ_SharedRows+399872,SSZ_SharedRows+400384,SSZ_SharedRows+400896,SSZ_SharedRows+401408,SSZ_SharedRows+401920
        dc.l SSZ_SharedRows+402432,SSZ_SharedRows+402944,SSZ_SharedRows+403456,SSZ_SharedRows+403968,SSZ_SharedRows+404480,SSZ_SharedRows+404992,SSZ_SharedRows+405504,SSZ_SharedRows+406016
        dc.l SSZ_SharedRows+406528,SSZ_SharedRows+407040,SSZ_SharedRows+407552,SSZ_SharedRows+408064,SSZ_SharedRows+408576,SSZ_SharedRows+409088,SSZ_SharedRows+409600,SSZ_SharedRows+410112
        dc.l SSZ_SharedRows+410624,SSZ_SharedRows+411136,SSZ_SharedRows+411648,SSZ_SharedRows+412160,SSZ_SharedRows+412672,SSZ_SharedRows+413184,SSZ_SharedRows+413696,SSZ_SharedRows+414208
        dc.l SSZ_SharedRows+414720,SSZ_SharedRows+415232,SSZ_SharedRows+415744,SSZ_SharedRows+416256,SSZ_SharedRows+416768,SSZ_SharedRows+417280,SSZ_SharedRows+417792,SSZ_SharedRows+418304
        dc.l SSZ_SharedRows+418816,SSZ_SharedRows+419328,SSZ_SharedRows+419840,SSZ_SharedRows+420352,SSZ_SharedRows+420864,SSZ_SharedRows+421376,SSZ_SharedRows+421888,SSZ_SharedRows+422400
        dc.l SSZ_SharedRows+422912,SSZ_SharedRows+423424,SSZ_SharedRows+423936,SSZ_SharedRows+424448,SSZ_SharedRows+424960,SSZ_SharedRows+425472,SSZ_SharedRows+425984,SSZ_SharedRows+426496
        dc.l SSZ_SharedRows+427008,SSZ_SharedRows+427520,SSZ_SharedRows+428032,SSZ_SharedRows+428544,SSZ_SharedRows+429056,SSZ_SharedRows+429568,SSZ_SharedRows+430080,SSZ_SharedRows+430592
        dc.l SSZ_SharedRows+431104,SSZ_SharedRows+431616,SSZ_SharedRows+432128,SSZ_SharedRows+432640,SSZ_SharedRows+433152,SSZ_SharedRows+433664,SSZ_SharedRows+434176,SSZ_SharedRows+434688
        dc.l SSZ_SharedRows+435200,SSZ_SharedRows+435712,SSZ_SharedRows+436224,SSZ_SharedRows+436736,SSZ_SharedRows+437248,SSZ_SharedRows+437760,SSZ_SharedRows+438272,SSZ_SharedRows+438784
        dc.l SSZ_SharedRows+439296,SSZ_SharedRows+439808,SSZ_SharedRows+440320,SSZ_SharedRows+440832,SSZ_SharedRows+441344,SSZ_SharedRows+441856,SSZ_SharedRows+442368,SSZ_SharedRows+442880
        dc.l SSZ_SharedRows+443392,SSZ_SharedRows+443904,SSZ_SharedRows+444416,SSZ_SharedRows+444928,SSZ_SharedRows+445440,SSZ_SharedRows+445952,SSZ_SharedRows+446464,SSZ_SharedRows+446976
        dc.l SSZ_SharedRows+447488,SSZ_SharedRows+448000,SSZ_SharedRows+448512,SSZ_SharedRows+449024,SSZ_SharedRows+449536,SSZ_SharedRows+450048,SSZ_SharedRows+450560,SSZ_SharedRows+451072
        dc.l SSZ_SharedRows+451584,SSZ_SharedRows+452096,SSZ_SharedRows+452608,SSZ_SharedRows+453120,SSZ_SharedRows+453632,SSZ_SharedRows+454144,SSZ_SharedRows+454656,SSZ_SharedRows+455168
        dc.l SSZ_SharedRows+455680,SSZ_SharedRows+456192,SSZ_SharedRows+456704,SSZ_SharedRows+457216,SSZ_SharedRows+457728,SSZ_SharedRows+458240,SSZ_SharedRows+458752,SSZ_SharedRows+459264
        dc.l SSZ_SharedRows+459776,SSZ_SharedRows+460288,SSZ_SharedRows+460800,SSZ_SharedRows+461312,SSZ_SharedRows+461824,SSZ_SharedRows+462336,SSZ_SharedRows+462848,SSZ_SharedRows+463360
        dc.l SSZ_SharedRows+463872,SSZ_SharedRows+464384,SSZ_SharedRows+464896,SSZ_SharedRows+465408,SSZ_SharedRows+465920,SSZ_SharedRows+466432,SSZ_SharedRows+466944
SSZ5_MD_Background0: dc.w 12
        incbin "levels/ssz5-md Background 0.bin"
        even
SSZ5_MD_Background1: dc.w 12
        incbin "levels/ssz5-md Background 1.bin"
        even
SSZ5_SN_Art: incbin "artnem/SSZ5-SN Terrain.bin"
        even
SSZ5_SN_Blocks: incbin "map16/SSZ5-SN.bin"
        even
SSZ5_SN_Chunks: incbin "artunc/SSZ5-SN Runtime Chunks.bin"
        even
SSZ5_SN_Layout: incbin "levels/ssz5-sn.bin"
        even
SSZ5_SN_Regions: incbin "levels/regions/ssz5-sn.bin"
        even
SSZ5_SN_Primary: incbin "collide/SSZ5-SN Primary.bin"
        even
SSZ5_SN_Secondary: incbin "collide/SSZ5-SN Secondary.bin"
        even
SSZ5_SN_Rows:
        dc.l SSZ_SharedRows+0,SSZ_SharedRows+512,SSZ_SharedRows+362496,SSZ_SharedRows+363008,SSZ_SharedRows+363520,SSZ_SharedRows+364032,SSZ_SharedRows+364544,SSZ_SharedRows+365056
        dc.l SSZ_SharedRows+365568,SSZ_SharedRows+366080,SSZ_SharedRows+366592,SSZ_SharedRows+367104,SSZ_SharedRows+367616,SSZ_SharedRows+368128,SSZ_SharedRows+368640,SSZ_SharedRows+369152
        dc.l SSZ_SharedRows+369664,SSZ_SharedRows+370176,SSZ_SharedRows+370688,SSZ_SharedRows+371200,SSZ_SharedRows+371712,SSZ_SharedRows+372224,SSZ_SharedRows+372736,SSZ_SharedRows+373248
        dc.l SSZ_SharedRows+373760,SSZ_SharedRows+374272,SSZ_SharedRows+374784,SSZ_SharedRows+375296,SSZ_SharedRows+375808,SSZ_SharedRows+376320,SSZ_SharedRows+376832,SSZ_SharedRows+377344
        dc.l SSZ_SharedRows+377856,SSZ_SharedRows+378368,SSZ_SharedRows+378880,SSZ_SharedRows+379392,SSZ_SharedRows+379904,SSZ_SharedRows+380416,SSZ_SharedRows+380928,SSZ_SharedRows+381440
        dc.l SSZ_SharedRows+381952,SSZ_SharedRows+382464,SSZ_SharedRows+382976,SSZ_SharedRows+383488,SSZ_SharedRows+384000,SSZ_SharedRows+384512,SSZ_SharedRows+385024,SSZ_SharedRows+385536
        dc.l SSZ_SharedRows+386048,SSZ_SharedRows+386560,SSZ_SharedRows+387072,SSZ_SharedRows+387584,SSZ_SharedRows+388096,SSZ_SharedRows+388608,SSZ_SharedRows+389120,SSZ_SharedRows+389632
        dc.l SSZ_SharedRows+390144,SSZ_SharedRows+390656,SSZ_SharedRows+391168,SSZ_SharedRows+391680,SSZ_SharedRows+392192,SSZ_SharedRows+392704,SSZ_SharedRows+393216,SSZ_SharedRows+393728
        dc.l SSZ_SharedRows+394240,SSZ_SharedRows+394752,SSZ_SharedRows+395264,SSZ_SharedRows+395776,SSZ_SharedRows+396288,SSZ_SharedRows+396800,SSZ_SharedRows+397312,SSZ_SharedRows+397824
        dc.l SSZ_SharedRows+398336,SSZ_SharedRows+398848,SSZ_SharedRows+399360,SSZ_SharedRows+399872,SSZ_SharedRows+400384,SSZ_SharedRows+400896,SSZ_SharedRows+401408,SSZ_SharedRows+401920
        dc.l SSZ_SharedRows+402432,SSZ_SharedRows+402944,SSZ_SharedRows+403456,SSZ_SharedRows+403968,SSZ_SharedRows+404480,SSZ_SharedRows+404992,SSZ_SharedRows+405504,SSZ_SharedRows+406016
        dc.l SSZ_SharedRows+406528,SSZ_SharedRows+407040,SSZ_SharedRows+407552,SSZ_SharedRows+408064,SSZ_SharedRows+408576,SSZ_SharedRows+409088,SSZ_SharedRows+409600,SSZ_SharedRows+410112
        dc.l SSZ_SharedRows+410624,SSZ_SharedRows+411136,SSZ_SharedRows+411648,SSZ_SharedRows+412160,SSZ_SharedRows+412672,SSZ_SharedRows+413184,SSZ_SharedRows+413696,SSZ_SharedRows+414208
        dc.l SSZ_SharedRows+414720,SSZ_SharedRows+415232,SSZ_SharedRows+415744,SSZ_SharedRows+416256,SSZ_SharedRows+416768,SSZ_SharedRows+417280,SSZ_SharedRows+417792,SSZ_SharedRows+418304
        dc.l SSZ_SharedRows+418816,SSZ_SharedRows+419328,SSZ_SharedRows+419840,SSZ_SharedRows+420352,SSZ_SharedRows+420864,SSZ_SharedRows+421376,SSZ_SharedRows+421888,SSZ_SharedRows+422400
        dc.l SSZ_SharedRows+422912,SSZ_SharedRows+423424,SSZ_SharedRows+423936,SSZ_SharedRows+424448,SSZ_SharedRows+424960,SSZ_SharedRows+425472,SSZ_SharedRows+425984,SSZ_SharedRows+426496
        dc.l SSZ_SharedRows+427008,SSZ_SharedRows+427520,SSZ_SharedRows+428032,SSZ_SharedRows+428544,SSZ_SharedRows+429056,SSZ_SharedRows+429568,SSZ_SharedRows+430080,SSZ_SharedRows+430592
        dc.l SSZ_SharedRows+431104,SSZ_SharedRows+431616,SSZ_SharedRows+432128,SSZ_SharedRows+432640,SSZ_SharedRows+433152,SSZ_SharedRows+433664,SSZ_SharedRows+434176,SSZ_SharedRows+434688
        dc.l SSZ_SharedRows+435200,SSZ_SharedRows+435712,SSZ_SharedRows+436224,SSZ_SharedRows+436736,SSZ_SharedRows+437248,SSZ_SharedRows+437760,SSZ_SharedRows+438272,SSZ_SharedRows+438784
        dc.l SSZ_SharedRows+439296,SSZ_SharedRows+439808,SSZ_SharedRows+440320,SSZ_SharedRows+440832,SSZ_SharedRows+441344,SSZ_SharedRows+441856,SSZ_SharedRows+442368,SSZ_SharedRows+442880
        dc.l SSZ_SharedRows+443392,SSZ_SharedRows+443904,SSZ_SharedRows+444416,SSZ_SharedRows+444928,SSZ_SharedRows+445440,SSZ_SharedRows+445952,SSZ_SharedRows+446464,SSZ_SharedRows+446976
        dc.l SSZ_SharedRows+447488,SSZ_SharedRows+448000,SSZ_SharedRows+448512,SSZ_SharedRows+449024,SSZ_SharedRows+449536,SSZ_SharedRows+450048,SSZ_SharedRows+450560,SSZ_SharedRows+451072
        dc.l SSZ_SharedRows+451584,SSZ_SharedRows+452096,SSZ_SharedRows+452608,SSZ_SharedRows+453120,SSZ_SharedRows+467456,SSZ_SharedRows+467968,SSZ_SharedRows+468480,SSZ_SharedRows+468992
        dc.l SSZ_SharedRows+469504,SSZ_SharedRows+470016,SSZ_SharedRows+470528,SSZ_SharedRows+471040,SSZ_SharedRows+471552,SSZ_SharedRows+472064,SSZ_SharedRows+459264,SSZ_SharedRows+459776
        dc.l SSZ_SharedRows+460288,SSZ_SharedRows+460800,SSZ_SharedRows+472576,SSZ_SharedRows+473088,SSZ_SharedRows+473600,SSZ_SharedRows+474112,SSZ_SharedRows+474624,SSZ_SharedRows+463872
        dc.l SSZ_SharedRows+464384,SSZ_SharedRows+475136,SSZ_SharedRows+475648,SSZ_SharedRows+476160,SSZ_SharedRows+476672,SSZ_SharedRows+477184
SSZ5_SN_Background0: dc.w 12
        incbin "levels/ssz5-sn Background 0.bin"
        even
SSZ5_SN_Background1: dc.w 12
        incbin "levels/ssz5-sn Background 1.bin"
        even
SSZ_Pal1_0: incbin "palette/Speed Slider 1 Morning.bin"
        even
SSZ_Pal1_1: incbin "palette/Speed Slider 1 Day.bin"
        even
SSZ_Pal1_2: incbin "palette/Speed Slider 1 Evening.bin"
        even
SSZ_Pal1_3: incbin "palette/Speed Slider 1 Night.bin"
        even
SSZ_Pal2_0: incbin "palette/Speed Slider 2 Morning.bin"
        even
SSZ_Pal2_1: incbin "palette/Speed Slider 2 Day.bin"
        even
SSZ_Pal2_2: incbin "palette/Speed Slider 2 Evening.bin"
        even
SSZ_Pal2_3: incbin "palette/Speed Slider 2 Night.bin"
        even
SSZ_Pal3_0: incbin "palette/Speed Slider 3 Morning.bin"
        even
SSZ_Pal3_1: incbin "palette/Speed Slider 3 Day.bin"
        even
SSZ_Pal3_2: incbin "palette/Speed Slider 3 Evening.bin"
        even
SSZ_Pal3_3: incbin "palette/Speed Slider 3 Night.bin"
        even
SSZ_Pal4_0: incbin "palette/Speed Slider 4 Morning.bin"
        even
SSZ_Pal4_1: incbin "palette/Speed Slider 4 Day.bin"
        even
SSZ_Pal4_2: incbin "palette/Speed Slider 4 Evening.bin"
        even
SSZ_Pal4_3: incbin "palette/Speed Slider 4 Night.bin"
        even
SSZ_Pal5_0: incbin "palette/Speed Slider 5 Morning.bin"
        even
SSZ_Pal5_1: incbin "palette/Speed Slider 5 Day.bin"
        even
SSZ_Pal5_2: incbin "palette/Speed Slider 5 Evening.bin"
        even
SSZ_Pal5_3: incbin "palette/Speed Slider 5 Night.bin"
        even
SSZ_Objects1_0: incbin "objpos/ssz1-morning.bin"
        even
SSZ_Objects1_1: incbin "objpos/ssz1-day.bin"
        even
SSZ_Objects1_2: incbin "objpos/ssz1-sunset.bin"
        even
SSZ_Objects1_3: incbin "objpos/ssz1-night.bin"
        even
SSZ_Objects2_0: incbin "objpos/ssz2-morning.bin"
        even
SSZ_Objects2_1: incbin "objpos/ssz2-day.bin"
        even
SSZ_Objects2_2: incbin "objpos/ssz2-sunset.bin"
        even
SSZ_Objects2_3: incbin "objpos/ssz2-night.bin"
        even
SSZ_Objects3_0: incbin "objpos/ssz3-morning.bin"
        even
SSZ_Objects3_1: incbin "objpos/ssz3-day.bin"
        even
SSZ_Objects3_2: incbin "objpos/ssz3-sunset.bin"
        even
SSZ_Objects3_3: incbin "objpos/ssz3-night.bin"
        even
SSZ_Objects4_0: incbin "objpos/ssz4-morning.bin"
        even
SSZ_Objects4_1: incbin "objpos/ssz4-day.bin"
        even
SSZ_Objects4_2: incbin "objpos/ssz4-sunset.bin"
        even
SSZ_Objects4_3: incbin "objpos/ssz4-night.bin"
        even
SSZ_Objects5_0: incbin "objpos/ssz5-morning.bin"
        even
SSZ_Objects5_1: incbin "objpos/ssz5-day.bin"
        even
SSZ_Objects5_2: incbin "objpos/ssz5-sunset.bin"
        even
SSZ_Objects5_3: incbin "objpos/ssz5-night.bin"
        even
SSZ_SharedRows: incbin "artunc/SSZ Shared Rows.bin"
        even
