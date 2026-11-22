; Local SSZ terrain/placements; no reference reads in normal builds.
SSZ1_MD_Art: incbin "artnem/SSZ1-MD Terrain.bin"
        even
SSZ1_MD_Blocks: incbin "artunc/Transition Packed/SSZ/SSZ1_MD_Blocks.kos"
        even
SSZ1_MD_Chunks: incbin "artunc/Transition Packed/SSZ/SSZ1_MD_Chunks.kos"
        even
SSZ1_MD_Layout: incbin "artunc/Transition Packed/SSZ/SSZ1_MD_Layout.kos"
        even
SSZ1_MD_Regions: incbin "artunc/Transition Packed/SSZ/SSZ1_MD_Regions.kos"
        even
SSZ1_MD_Primary: incbin "collide/SSZ1-MD Primary.bin"
        even
SSZ1_MD_Secondary: incbin "collide/SSZ1-MD Secondary.bin"
        even
SSZ1_MD_Rows:
        dc.l SSZ_SharedRows+0,SSZ_SharedRows+4736,SSZ_SharedRows+512,SSZ_SharedRows+96960,SSZ_SharedRows+182624,SSZ_SharedRows+150336,SSZ_SharedRows+1408,SSZ_SharedRows+2368
        dc.l SSZ_SharedRows+2880,SSZ_SharedRows+3392,SSZ_SharedRows+3904,SSZ_SharedRows+187040,SSZ_SharedRows+352160,SSZ_SharedRows+356064,SSZ_SharedRows+4416,SSZ_SharedRows+5312
        dc.l SSZ_SharedRows+5824,SSZ_SharedRows+6336,SSZ_SharedRows+6848,SSZ_SharedRows+7360,SSZ_SharedRows+7872,SSZ_SharedRows+8384,SSZ_SharedRows+8896,SSZ_SharedRows+9408
        dc.l SSZ_SharedRows+9920,SSZ_SharedRows+10432,SSZ_SharedRows+10944,SSZ_SharedRows+11200,SSZ_SharedRows+11712,SSZ_SharedRows+12224,SSZ_SharedRows+12736,SSZ_SharedRows+222752
        dc.l SSZ_SharedRows+64192,SSZ_SharedRows+13248,SSZ_SharedRows+1856,SSZ_SharedRows+64640,SSZ_SharedRows+13760,SSZ_SharedRows+14272,SSZ_SharedRows+14784,SSZ_SharedRows+18560
        dc.l SSZ_SharedRows+15296,SSZ_SharedRows+15808,SSZ_SharedRows+16320,SSZ_SharedRows+16832,SSZ_SharedRows+17344,SSZ_SharedRows+17600,SSZ_SharedRows+4800,SSZ_SharedRows+18112
        dc.l SSZ_SharedRows+19072,SSZ_SharedRows+19584,SSZ_SharedRows+36800,SSZ_SharedRows+20096,SSZ_SharedRows+20608,SSZ_SharedRows+21120,SSZ_SharedRows+22080,SSZ_SharedRows+22592
        dc.l SSZ_SharedRows+23104,SSZ_SharedRows+21568,SSZ_SharedRows+24064,SSZ_SharedRows+24576,SSZ_SharedRows+25088,SSZ_SharedRows+25600,SSZ_SharedRows+23552,SSZ_SharedRows+26112
        dc.l SSZ_SharedRows+26624,SSZ_SharedRows+27136,SSZ_SharedRows+27648,SSZ_SharedRows+28160,SSZ_SharedRows+28672,SSZ_SharedRows+29184,SSZ_SharedRows+29696,SSZ_SharedRows+30208
        dc.l SSZ_SharedRows+30720,SSZ_SharedRows+31232,SSZ_SharedRows+37760,SSZ_SharedRows+31744,SSZ_SharedRows+32256,SSZ_SharedRows+32768,SSZ_SharedRows+33280,SSZ_SharedRows+33792
        dc.l SSZ_SharedRows+40256,SSZ_SharedRows+34304,SSZ_SharedRows+34816,SSZ_SharedRows+41728,SSZ_SharedRows+35328,SSZ_SharedRows+35840,SSZ_SharedRows+36352,SSZ_SharedRows+37312
        dc.l SSZ_SharedRows+38272,SSZ_SharedRows+38784,SSZ_SharedRows+39296,SSZ_SharedRows+39808,SSZ_SharedRows+40768,SSZ_SharedRows+41280,SSZ_SharedRows+42240,SSZ_SharedRows+42752
        dc.l SSZ_SharedRows+44224,SSZ_SharedRows+43264,SSZ_SharedRows+43776,SSZ_SharedRows+44736,SSZ_SharedRows+45248,SSZ_SharedRows+45760,SSZ_SharedRows+46272,SSZ_SharedRows+46784
        dc.l SSZ_SharedRows+47296,SSZ_SharedRows+47808,SSZ_SharedRows+49280,SSZ_SharedRows+48320,SSZ_SharedRows+48832,SSZ_SharedRows+49792,SSZ_SharedRows+50304,SSZ_SharedRows+50816
        dc.l SSZ_SharedRows+51328,SSZ_SharedRows+51840,SSZ_SharedRows+52352,SSZ_SharedRows+52864,SSZ_SharedRows+53376,SSZ_SharedRows+53888,SSZ_SharedRows+54400,SSZ_SharedRows+54912
        dc.l SSZ_SharedRows+55424,SSZ_SharedRows+55936,SSZ_SharedRows+57664,SSZ_SharedRows+56448,SSZ_SharedRows+57408,SSZ_SharedRows+58176,SSZ_SharedRows+58688,SSZ_SharedRows+59328
        dc.l SSZ_SharedRows+59200,SSZ_SharedRows+59840,SSZ_SharedRows+60352,SSZ_SharedRows+60864,SSZ_SharedRows+56896,SSZ_SharedRows+61376,SSZ_SharedRows+61888,SSZ_SharedRows+62400
        dc.l SSZ_SharedRows+149952,SSZ_SharedRows+63296,SSZ_SharedRows+63808,SSZ_SharedRows+62784,SSZ_SharedRows+65152,SSZ_SharedRows+65664,SSZ_SharedRows+66176,SSZ_SharedRows+66688
        dc.l SSZ_SharedRows+109184,SSZ_SharedRows+67200,SSZ_SharedRows+67712,SSZ_SharedRows+68224,SSZ_SharedRows+68736,SSZ_SharedRows+69248,SSZ_SharedRows+69760,SSZ_SharedRows+70272
        dc.l SSZ_SharedRows+70784,SSZ_SharedRows+71296,SSZ_SharedRows+71808,SSZ_SharedRows+72320,SSZ_SharedRows+72832,SSZ_SharedRows+74656,SSZ_SharedRows+73280,SSZ_SharedRows+84416
        dc.l SSZ_SharedRows+75168,SSZ_SharedRows+75680,SSZ_SharedRows+76192,SSZ_SharedRows+77152,SSZ_SharedRows+77664,SSZ_SharedRows+78176,SSZ_SharedRows+79168,SSZ_SharedRows+80160
        dc.l SSZ_SharedRows+80672,SSZ_SharedRows+81184,SSZ_SharedRows+78656,SSZ_SharedRows+79648,SSZ_SharedRows+87968,SSZ_SharedRows+81696,SSZ_SharedRows+82208
SSZ1_MD_Background0: dc.w 8
        incbin "levels/ssz1-md Background 0.bin"
        even
SSZ1_MD_Background1: dc.w 8
        incbin "levels/ssz1-md Background 1.bin"
        even
SSZ1_SN_Art: incbin "artnem/SSZ1-SN Terrain.bin"
        even
SSZ1_SN_Blocks: equ SSZ1_MD_Blocks
        even
SSZ1_SN_Chunks: incbin "artunc/Transition Packed/SSZ/SSZ1_SN_Chunks.kos"
        even
SSZ1_SN_Layout: incbin "artunc/Transition Packed/SSZ/SSZ1_SN_Layout.kos"
        even
SSZ1_SN_Regions: incbin "artunc/Transition Packed/SSZ/SSZ1_SN_Regions.kos"
        even
SSZ1_SN_Primary: equ SSZ1_MD_Primary
        even
SSZ1_SN_Secondary: equ SSZ1_MD_Secondary
        even
SSZ1_SN_Rows:
        dc.l SSZ_SharedRows+0,SSZ_SharedRows+4736,SSZ_SharedRows+512,SSZ_SharedRows+96960,SSZ_SharedRows+182624,SSZ_SharedRows+150336,SSZ_SharedRows+1408,SSZ_SharedRows+2368
        dc.l SSZ_SharedRows+2880,SSZ_SharedRows+3392,SSZ_SharedRows+3904,SSZ_SharedRows+187040,SSZ_SharedRows+352160,SSZ_SharedRows+356064,SSZ_SharedRows+4416,SSZ_SharedRows+5312
        dc.l SSZ_SharedRows+5824,SSZ_SharedRows+6336,SSZ_SharedRows+6848,SSZ_SharedRows+7360,SSZ_SharedRows+7872,SSZ_SharedRows+8384,SSZ_SharedRows+8896,SSZ_SharedRows+9408
        dc.l SSZ_SharedRows+9920,SSZ_SharedRows+10432,SSZ_SharedRows+10944,SSZ_SharedRows+11200,SSZ_SharedRows+11712,SSZ_SharedRows+12224,SSZ_SharedRows+12736,SSZ_SharedRows+222752
        dc.l SSZ_SharedRows+64192,SSZ_SharedRows+13248,SSZ_SharedRows+1856,SSZ_SharedRows+64640,SSZ_SharedRows+13760,SSZ_SharedRows+14272,SSZ_SharedRows+14784,SSZ_SharedRows+18560
        dc.l SSZ_SharedRows+15296,SSZ_SharedRows+15808,SSZ_SharedRows+16320,SSZ_SharedRows+16832,SSZ_SharedRows+17344,SSZ_SharedRows+17600,SSZ_SharedRows+4800,SSZ_SharedRows+18112
        dc.l SSZ_SharedRows+19072,SSZ_SharedRows+19584,SSZ_SharedRows+36800,SSZ_SharedRows+20096,SSZ_SharedRows+20608,SSZ_SharedRows+21120,SSZ_SharedRows+22080,SSZ_SharedRows+22592
        dc.l SSZ_SharedRows+23104,SSZ_SharedRows+21568,SSZ_SharedRows+24064,SSZ_SharedRows+24576,SSZ_SharedRows+25088,SSZ_SharedRows+25600,SSZ_SharedRows+23552,SSZ_SharedRows+26112
        dc.l SSZ_SharedRows+26624,SSZ_SharedRows+27136,SSZ_SharedRows+27648,SSZ_SharedRows+28160,SSZ_SharedRows+28672,SSZ_SharedRows+29184,SSZ_SharedRows+29696,SSZ_SharedRows+30208
        dc.l SSZ_SharedRows+30720,SSZ_SharedRows+31232,SSZ_SharedRows+37760,SSZ_SharedRows+31744,SSZ_SharedRows+32256,SSZ_SharedRows+32768,SSZ_SharedRows+33280,SSZ_SharedRows+33792
        dc.l SSZ_SharedRows+40256,SSZ_SharedRows+34304,SSZ_SharedRows+34816,SSZ_SharedRows+41728,SSZ_SharedRows+35328,SSZ_SharedRows+35840,SSZ_SharedRows+36352,SSZ_SharedRows+37312
        dc.l SSZ_SharedRows+38272,SSZ_SharedRows+38784,SSZ_SharedRows+39296,SSZ_SharedRows+39808,SSZ_SharedRows+40768,SSZ_SharedRows+41280,SSZ_SharedRows+42240,SSZ_SharedRows+42752
        dc.l SSZ_SharedRows+44224,SSZ_SharedRows+43264,SSZ_SharedRows+43776,SSZ_SharedRows+44736,SSZ_SharedRows+45248,SSZ_SharedRows+45760,SSZ_SharedRows+46272,SSZ_SharedRows+46784
        dc.l SSZ_SharedRows+47296,SSZ_SharedRows+47808,SSZ_SharedRows+49280,SSZ_SharedRows+48320,SSZ_SharedRows+48832,SSZ_SharedRows+49792,SSZ_SharedRows+50304,SSZ_SharedRows+50816
        dc.l SSZ_SharedRows+51328,SSZ_SharedRows+51840,SSZ_SharedRows+52352,SSZ_SharedRows+52864,SSZ_SharedRows+53376,SSZ_SharedRows+53888,SSZ_SharedRows+54400,SSZ_SharedRows+54912
        dc.l SSZ_SharedRows+55424,SSZ_SharedRows+55936,SSZ_SharedRows+57664,SSZ_SharedRows+56448,SSZ_SharedRows+57408,SSZ_SharedRows+58176,SSZ_SharedRows+58688,SSZ_SharedRows+59328
        dc.l SSZ_SharedRows+59200,SSZ_SharedRows+59840,SSZ_SharedRows+60352,SSZ_SharedRows+60864,SSZ_SharedRows+56896,SSZ_SharedRows+61376,SSZ_SharedRows+61888,SSZ_SharedRows+62400
        dc.l SSZ_SharedRows+149952,SSZ_SharedRows+63296,SSZ_SharedRows+63808,SSZ_SharedRows+62784,SSZ_SharedRows+65152,SSZ_SharedRows+65664,SSZ_SharedRows+66176,SSZ_SharedRows+66688
        dc.l SSZ_SharedRows+109184,SSZ_SharedRows+67200,SSZ_SharedRows+67712,SSZ_SharedRows+68224,SSZ_SharedRows+68736,SSZ_SharedRows+69248,SSZ_SharedRows+69760,SSZ_SharedRows+70272
        dc.l SSZ_SharedRows+70784,SSZ_SharedRows+71296,SSZ_SharedRows+82720,SSZ_SharedRows+83232,SSZ_SharedRows+83744,SSZ_SharedRows+84160,SSZ_SharedRows+84928,SSZ_SharedRows+85440
        dc.l SSZ_SharedRows+85952,SSZ_SharedRows+86464,SSZ_SharedRows+86976,SSZ_SharedRows+76640,SSZ_SharedRows+73664,SSZ_SharedRows+87488,SSZ_SharedRows+88480,SSZ_SharedRows+89472
        dc.l SSZ_SharedRows+89984,SSZ_SharedRows+90496,SSZ_SharedRows+88960,SSZ_SharedRows+91008,SSZ_SharedRows+91520,SSZ_SharedRows+92032,SSZ_SharedRows+92544,SSZ_SharedRows+93056
        dc.l SSZ_SharedRows+93568
SSZ1_SN_Background0: dc.w 10
        incbin "levels/ssz1-sn Background 0.bin"
        even
SSZ1_SN_Background1: dc.w 10
        incbin "levels/ssz1-sn Background 1.bin"
        even
SSZ2_MD_Art: incbin "artnem/SSZ2-MD Terrain.bin"
        even
SSZ2_MD_Blocks: incbin "artunc/Transition Packed/SSZ/SSZ2_MD_Blocks.kos"
        even
SSZ2_MD_Chunks: incbin "artunc/Transition Packed/SSZ/SSZ2_MD_Chunks.kos"
        even
SSZ2_MD_Layout: incbin "artunc/Transition Packed/SSZ/SSZ2_MD_Layout.kos"
        even
SSZ2_MD_Regions: equ SSZ1_MD_Regions
        even
SSZ2_MD_Primary: incbin "collide/SSZ2-MD Primary.bin"
        even
SSZ2_MD_Secondary: incbin "collide/SSZ2-MD Secondary.bin"
        even
SSZ2_MD_Rows:
        dc.l SSZ_SharedRows+0,SSZ_SharedRows+4736,SSZ_SharedRows+94080,SSZ_SharedRows+96960,SSZ_SharedRows+122944,SSZ_SharedRows+125440,SSZ_SharedRows+94592,SSZ_SharedRows+95104
        dc.l SSZ_SharedRows+95616,SSZ_SharedRows+96128,SSZ_SharedRows+126912,SSZ_SharedRows+96640,SSZ_SharedRows+97472,SSZ_SharedRows+97984,SSZ_SharedRows+98496,SSZ_SharedRows+99008
        dc.l SSZ_SharedRows+99520,SSZ_SharedRows+100032,SSZ_SharedRows+100544,SSZ_SharedRows+101056,SSZ_SharedRows+101568,SSZ_SharedRows+102080,SSZ_SharedRows+102592,SSZ_SharedRows+103104
        dc.l SSZ_SharedRows+103360,SSZ_SharedRows+103872,SSZ_SharedRows+104384,SSZ_SharedRows+129920,SSZ_SharedRows+149504,SSZ_SharedRows+104896,SSZ_SharedRows+105408,SSZ_SharedRows+105920
        dc.l SSZ_SharedRows+137024,SSZ_SharedRows+106432,SSZ_SharedRows+106944,SSZ_SharedRows+107456,SSZ_SharedRows+107968,SSZ_SharedRows+108224,SSZ_SharedRows+4800,SSZ_SharedRows+108736
        dc.l SSZ_SharedRows+109696,SSZ_SharedRows+110208,SSZ_SharedRows+36800,SSZ_SharedRows+110720,SSZ_SharedRows+111232,SSZ_SharedRows+21120,SSZ_SharedRows+111744,SSZ_SharedRows+112256
        dc.l SSZ_SharedRows+23104,SSZ_SharedRows+21568,SSZ_SharedRows+112768,SSZ_SharedRows+113280,SSZ_SharedRows+25088,SSZ_SharedRows+25600,SSZ_SharedRows+23552,SSZ_SharedRows+113792
        dc.l SSZ_SharedRows+114304,SSZ_SharedRows+114816,SSZ_SharedRows+115328,SSZ_SharedRows+115840,SSZ_SharedRows+116352,SSZ_SharedRows+116864,SSZ_SharedRows+117376,SSZ_SharedRows+117888
        dc.l SSZ_SharedRows+118400,SSZ_SharedRows+118912,SSZ_SharedRows+180768,SSZ_SharedRows+119424,SSZ_SharedRows+119936,SSZ_SharedRows+120448,SSZ_SharedRows+194400,SSZ_SharedRows+120960
        dc.l SSZ_SharedRows+121472,SSZ_SharedRows+214432,SSZ_SharedRows+121984,SSZ_SharedRows+122496,SSZ_SharedRows+123456,SSZ_SharedRows+123968,SSZ_SharedRows+124480,SSZ_SharedRows+124992
        dc.l SSZ_SharedRows+125952,SSZ_SharedRows+126464,SSZ_SharedRows+127424,SSZ_SharedRows+127936,SSZ_SharedRows+215392,SSZ_SharedRows+128448,SSZ_SharedRows+128960,SSZ_SharedRows+129472
        dc.l SSZ_SharedRows+130432,SSZ_SharedRows+130944,SSZ_SharedRows+131456,SSZ_SharedRows+131968,SSZ_SharedRows+132480,SSZ_SharedRows+217888,SSZ_SharedRows+132992,SSZ_SharedRows+133504
        dc.l SSZ_SharedRows+134016,SSZ_SharedRows+134528,SSZ_SharedRows+135040,SSZ_SharedRows+135552,SSZ_SharedRows+219360,SSZ_SharedRows+136064,SSZ_SharedRows+136576,SSZ_SharedRows+137536
        dc.l SSZ_SharedRows+138048,SSZ_SharedRows+138560,SSZ_SharedRows+139072,SSZ_SharedRows+139584,SSZ_SharedRows+140096,SSZ_SharedRows+140608,SSZ_SharedRows+141120,SSZ_SharedRows+141632
        dc.l SSZ_SharedRows+142144,SSZ_SharedRows+142656,SSZ_SharedRows+143168,SSZ_SharedRows+143680,SSZ_SharedRows+144448,SSZ_SharedRows+144192,SSZ_SharedRows+144960,SSZ_SharedRows+145600
        dc.l SSZ_SharedRows+145472,SSZ_SharedRows+146112,SSZ_SharedRows+146560,SSZ_SharedRows+147072,SSZ_SharedRows+147584,SSZ_SharedRows+148096,SSZ_SharedRows+222368,SSZ_SharedRows+148608
        dc.l SSZ_SharedRows+149120,SSZ_SharedRows+150848,SSZ_SharedRows+151360,SSZ_SharedRows+151872,SSZ_SharedRows+152384,SSZ_SharedRows+229344,SSZ_SharedRows+152896,SSZ_SharedRows+153408
        dc.l SSZ_SharedRows+153920,SSZ_SharedRows+154432,SSZ_SharedRows+154944,SSZ_SharedRows+155456,SSZ_SharedRows+155968,SSZ_SharedRows+156480,SSZ_SharedRows+156992,SSZ_SharedRows+157504
        dc.l SSZ_SharedRows+158016,SSZ_SharedRows+158528,SSZ_SharedRows+159040,SSZ_SharedRows+159552,SSZ_SharedRows+160896,SSZ_SharedRows+160000,SSZ_SharedRows+170656,SSZ_SharedRows+161408
        dc.l SSZ_SharedRows+161920,SSZ_SharedRows+162432,SSZ_SharedRows+163392,SSZ_SharedRows+163904,SSZ_SharedRows+164416,SSZ_SharedRows+165408,SSZ_SharedRows+166400,SSZ_SharedRows+166912
        dc.l SSZ_SharedRows+167424,SSZ_SharedRows+164896,SSZ_SharedRows+165888,SSZ_SharedRows+174208,SSZ_SharedRows+167936,SSZ_SharedRows+168448
SSZ2_MD_Background0: dc.w 8
        incbin "levels/ssz2-md Background 0.bin"
        even
SSZ2_MD_Background1: dc.w 8
        incbin "levels/ssz2-md Background 1.bin"
        even
SSZ2_SN_Art: incbin "artnem/SSZ2-SN Terrain.bin"
        even
SSZ2_SN_Blocks: equ SSZ2_MD_Blocks
        even
SSZ2_SN_Chunks: incbin "artunc/Transition Packed/SSZ/SSZ2_SN_Chunks.kos"
        even
SSZ2_SN_Layout: incbin "artunc/Transition Packed/SSZ/SSZ2_SN_Layout.kos"
        even
SSZ2_SN_Regions: equ SSZ1_SN_Regions
        even
SSZ2_SN_Primary: equ SSZ2_MD_Primary
        even
SSZ2_SN_Secondary: equ SSZ2_MD_Secondary
        even
SSZ2_SN_Rows:
        dc.l SSZ_SharedRows+0,SSZ_SharedRows+4736,SSZ_SharedRows+94080,SSZ_SharedRows+96960,SSZ_SharedRows+122944,SSZ_SharedRows+125440,SSZ_SharedRows+94592,SSZ_SharedRows+95104
        dc.l SSZ_SharedRows+95616,SSZ_SharedRows+96128,SSZ_SharedRows+126912,SSZ_SharedRows+96640,SSZ_SharedRows+97472,SSZ_SharedRows+97984,SSZ_SharedRows+98496,SSZ_SharedRows+99008
        dc.l SSZ_SharedRows+99520,SSZ_SharedRows+100032,SSZ_SharedRows+100544,SSZ_SharedRows+101056,SSZ_SharedRows+101568,SSZ_SharedRows+102080,SSZ_SharedRows+102592,SSZ_SharedRows+103104
        dc.l SSZ_SharedRows+103360,SSZ_SharedRows+103872,SSZ_SharedRows+104384,SSZ_SharedRows+129920,SSZ_SharedRows+149504,SSZ_SharedRows+104896,SSZ_SharedRows+105408,SSZ_SharedRows+105920
        dc.l SSZ_SharedRows+137024,SSZ_SharedRows+106432,SSZ_SharedRows+106944,SSZ_SharedRows+107456,SSZ_SharedRows+107968,SSZ_SharedRows+108224,SSZ_SharedRows+4800,SSZ_SharedRows+108736
        dc.l SSZ_SharedRows+109696,SSZ_SharedRows+110208,SSZ_SharedRows+36800,SSZ_SharedRows+110720,SSZ_SharedRows+111232,SSZ_SharedRows+21120,SSZ_SharedRows+111744,SSZ_SharedRows+112256
        dc.l SSZ_SharedRows+23104,SSZ_SharedRows+21568,SSZ_SharedRows+112768,SSZ_SharedRows+113280,SSZ_SharedRows+25088,SSZ_SharedRows+25600,SSZ_SharedRows+23552,SSZ_SharedRows+113792
        dc.l SSZ_SharedRows+114304,SSZ_SharedRows+114816,SSZ_SharedRows+115328,SSZ_SharedRows+115840,SSZ_SharedRows+116352,SSZ_SharedRows+116864,SSZ_SharedRows+117376,SSZ_SharedRows+117888
        dc.l SSZ_SharedRows+118400,SSZ_SharedRows+118912,SSZ_SharedRows+180768,SSZ_SharedRows+119424,SSZ_SharedRows+119936,SSZ_SharedRows+120448,SSZ_SharedRows+194400,SSZ_SharedRows+120960
        dc.l SSZ_SharedRows+121472,SSZ_SharedRows+214432,SSZ_SharedRows+121984,SSZ_SharedRows+122496,SSZ_SharedRows+123456,SSZ_SharedRows+123968,SSZ_SharedRows+124480,SSZ_SharedRows+124992
        dc.l SSZ_SharedRows+125952,SSZ_SharedRows+126464,SSZ_SharedRows+127424,SSZ_SharedRows+127936,SSZ_SharedRows+215392,SSZ_SharedRows+128448,SSZ_SharedRows+128960,SSZ_SharedRows+129472
        dc.l SSZ_SharedRows+130432,SSZ_SharedRows+130944,SSZ_SharedRows+131456,SSZ_SharedRows+131968,SSZ_SharedRows+132480,SSZ_SharedRows+217888,SSZ_SharedRows+132992,SSZ_SharedRows+133504
        dc.l SSZ_SharedRows+134016,SSZ_SharedRows+134528,SSZ_SharedRows+135040,SSZ_SharedRows+135552,SSZ_SharedRows+219360,SSZ_SharedRows+136064,SSZ_SharedRows+136576,SSZ_SharedRows+137536
        dc.l SSZ_SharedRows+138048,SSZ_SharedRows+138560,SSZ_SharedRows+139072,SSZ_SharedRows+139584,SSZ_SharedRows+140096,SSZ_SharedRows+140608,SSZ_SharedRows+141120,SSZ_SharedRows+141632
        dc.l SSZ_SharedRows+142144,SSZ_SharedRows+142656,SSZ_SharedRows+143168,SSZ_SharedRows+143680,SSZ_SharedRows+144448,SSZ_SharedRows+144192,SSZ_SharedRows+144960,SSZ_SharedRows+145600
        dc.l SSZ_SharedRows+145472,SSZ_SharedRows+146112,SSZ_SharedRows+146560,SSZ_SharedRows+147072,SSZ_SharedRows+147584,SSZ_SharedRows+148096,SSZ_SharedRows+222368,SSZ_SharedRows+148608
        dc.l SSZ_SharedRows+149120,SSZ_SharedRows+150848,SSZ_SharedRows+151360,SSZ_SharedRows+151872,SSZ_SharedRows+152384,SSZ_SharedRows+229344,SSZ_SharedRows+152896,SSZ_SharedRows+153408
        dc.l SSZ_SharedRows+153920,SSZ_SharedRows+154432,SSZ_SharedRows+154944,SSZ_SharedRows+155456,SSZ_SharedRows+155968,SSZ_SharedRows+156480,SSZ_SharedRows+156992,SSZ_SharedRows+157504
        dc.l SSZ_SharedRows+158016,SSZ_SharedRows+168960,SSZ_SharedRows+169472,SSZ_SharedRows+169984,SSZ_SharedRows+170400,SSZ_SharedRows+171168,SSZ_SharedRows+171680,SSZ_SharedRows+172192
        dc.l SSZ_SharedRows+172704,SSZ_SharedRows+173216,SSZ_SharedRows+162880,SSZ_SharedRows+160384,SSZ_SharedRows+173728,SSZ_SharedRows+174720,SSZ_SharedRows+175712,SSZ_SharedRows+74144
        dc.l SSZ_SharedRows+176224,SSZ_SharedRows+175200,SSZ_SharedRows+176736,SSZ_SharedRows+177248,SSZ_SharedRows+177760,SSZ_SharedRows+178272,SSZ_SharedRows+178784,SSZ_SharedRows+179296
SSZ2_SN_Background0: dc.w 10
        incbin "levels/ssz2-sn Background 0.bin"
        even
SSZ2_SN_Background1: dc.w 10
        incbin "levels/ssz2-sn Background 1.bin"
        even
SSZ3_MD_Art: incbin "artnem/SSZ3-MD Terrain.bin"
        even
SSZ3_MD_Blocks: incbin "artunc/Transition Packed/SSZ/SSZ3_MD_Blocks.kos"
        even
SSZ3_MD_Chunks: incbin "artunc/Transition Packed/SSZ/SSZ3_MD_Chunks.kos"
        even
SSZ3_MD_Layout: incbin "artunc/Transition Packed/SSZ/SSZ3_MD_Layout.kos"
        even
SSZ3_MD_Regions: incbin "artunc/Transition Packed/SSZ/SSZ3_MD_Regions.kos"
        even
SSZ3_MD_Primary: incbin "collide/SSZ3-MD Primary.bin"
        even
SSZ3_MD_Secondary: incbin "collide/SSZ3-MD Secondary.bin"
        even
SSZ3_MD_Rows:
        dc.l SSZ_SharedRows+0,SSZ_SharedRows+4736,SSZ_SharedRows+179808,SSZ_SharedRows+282304,SSZ_SharedRows+182624,SSZ_SharedRows+150336,SSZ_SharedRows+180320,SSZ_SharedRows+2368
        dc.l SSZ_SharedRows+181280,SSZ_SharedRows+181792,SSZ_SharedRows+3904,SSZ_SharedRows+356064,SSZ_SharedRows+182304,SSZ_SharedRows+183136,SSZ_SharedRows+183648,SSZ_SharedRows+184160
        dc.l SSZ_SharedRows+184672,SSZ_SharedRows+185184,SSZ_SharedRows+185696,SSZ_SharedRows+186208,SSZ_SharedRows+186720,SSZ_SharedRows+187552,SSZ_SharedRows+188064,SSZ_SharedRows+188576
        dc.l SSZ_SharedRows+288128,SSZ_SharedRows+189088,SSZ_SharedRows+189600,SSZ_SharedRows+190112,SSZ_SharedRows+190624,SSZ_SharedRows+191136,SSZ_SharedRows+191392,SSZ_SharedRows+191904
        dc.l SSZ_SharedRows+192416,SSZ_SharedRows+192928,SSZ_SharedRows+193440,SSZ_SharedRows+310464,SSZ_SharedRows+193952,SSZ_SharedRows+194912,SSZ_SharedRows+347744,SSZ_SharedRows+195424
        dc.l SSZ_SharedRows+13760,SSZ_SharedRows+195936,SSZ_SharedRows+14784,SSZ_SharedRows+18560,SSZ_SharedRows+15296,SSZ_SharedRows+15808,SSZ_SharedRows+196448,SSZ_SharedRows+196960
        dc.l SSZ_SharedRows+197472,SSZ_SharedRows+197728,SSZ_SharedRows+362912,SSZ_SharedRows+198240,SSZ_SharedRows+198752,SSZ_SharedRows+370272,SSZ_SharedRows+199264,SSZ_SharedRows+199776
        dc.l SSZ_SharedRows+200288,SSZ_SharedRows+201248,SSZ_SharedRows+201760,SSZ_SharedRows+202272,SSZ_SharedRows+200736,SSZ_SharedRows+203232,SSZ_SharedRows+203744,SSZ_SharedRows+204256
        dc.l SSZ_SharedRows+204768,SSZ_SharedRows+202720,SSZ_SharedRows+205280,SSZ_SharedRows+205792,SSZ_SharedRows+206304,SSZ_SharedRows+206816,SSZ_SharedRows+207328,SSZ_SharedRows+207840
        dc.l SSZ_SharedRows+208352,SSZ_SharedRows+208864,SSZ_SharedRows+209376,SSZ_SharedRows+209888,SSZ_SharedRows+210400,SSZ_SharedRows+390560,SSZ_SharedRows+210912,SSZ_SharedRows+211424
        dc.l SSZ_SharedRows+211936,SSZ_SharedRows+391520,SSZ_SharedRows+212448,SSZ_SharedRows+212960,SSZ_SharedRows+394016,SSZ_SharedRows+213472,SSZ_SharedRows+213984,SSZ_SharedRows+214944
        dc.l SSZ_SharedRows+215904,SSZ_SharedRows+216416,SSZ_SharedRows+216928,SSZ_SharedRows+217440,SSZ_SharedRows+218400,SSZ_SharedRows+218912,SSZ_SharedRows+219872,SSZ_SharedRows+220384
        dc.l SSZ_SharedRows+220896,SSZ_SharedRows+221408,SSZ_SharedRows+221920,SSZ_SharedRows+223264,SSZ_SharedRows+223776,SSZ_SharedRows+224288,SSZ_SharedRows+224800,SSZ_SharedRows+225312
        dc.l SSZ_SharedRows+395488,SSZ_SharedRows+225824,SSZ_SharedRows+226336,SSZ_SharedRows+226848,SSZ_SharedRows+227360,SSZ_SharedRows+227872,SSZ_SharedRows+399008,SSZ_SharedRows+228384
        dc.l SSZ_SharedRows+228896,SSZ_SharedRows+229856,SSZ_SharedRows+230368,SSZ_SharedRows+230880,SSZ_SharedRows+231392,SSZ_SharedRows+231904,SSZ_SharedRows+232416,SSZ_SharedRows+232928
        dc.l SSZ_SharedRows+233440,SSZ_SharedRows+233952,SSZ_SharedRows+234464,SSZ_SharedRows+234976,SSZ_SharedRows+235488,SSZ_SharedRows+236000,SSZ_SharedRows+236512,SSZ_SharedRows+237024
        dc.l SSZ_SharedRows+237536,SSZ_SharedRows+238048,SSZ_SharedRows+238560,SSZ_SharedRows+239072,SSZ_SharedRows+239584,SSZ_SharedRows+240096,SSZ_SharedRows+240608,SSZ_SharedRows+245088
        dc.l SSZ_SharedRows+241120,SSZ_SharedRows+241632,SSZ_SharedRows+242144,SSZ_SharedRows+242656,SSZ_SharedRows+243168,SSZ_SharedRows+243680,SSZ_SharedRows+244192,SSZ_SharedRows+244704
        dc.l SSZ_SharedRows+245600,SSZ_SharedRows+246112,SSZ_SharedRows+246624,SSZ_SharedRows+247136,SSZ_SharedRows+247648,SSZ_SharedRows+248160,SSZ_SharedRows+248672,SSZ_SharedRows+249184
        dc.l SSZ_SharedRows+249696,SSZ_SharedRows+250208,SSZ_SharedRows+250720,SSZ_SharedRows+251232,SSZ_SharedRows+251744,SSZ_SharedRows+252256,SSZ_SharedRows+252768,SSZ_SharedRows+253280
        dc.l SSZ_SharedRows+406112,SSZ_SharedRows+253792,SSZ_SharedRows+896,SSZ_SharedRows+254304,SSZ_SharedRows+254816,SSZ_SharedRows+255328,SSZ_SharedRows+255840,SSZ_SharedRows+256352
        dc.l SSZ_SharedRows+256864,SSZ_SharedRows+257376,SSZ_SharedRows+257888,SSZ_SharedRows+258400,SSZ_SharedRows+258912,SSZ_SharedRows+259424,SSZ_SharedRows+260768,SSZ_SharedRows+259872
        dc.l SSZ_SharedRows+273152,SSZ_SharedRows+261280,SSZ_SharedRows+261792,SSZ_SharedRows+262304,SSZ_SharedRows+263264,SSZ_SharedRows+263776,SSZ_SharedRows+264288,SSZ_SharedRows+264800
        dc.l SSZ_SharedRows+265312,SSZ_SharedRows+265824,SSZ_SharedRows+266336,SSZ_SharedRows+266848,SSZ_SharedRows+267360,SSZ_SharedRows+267872,SSZ_SharedRows+268384,SSZ_SharedRows+268896
        dc.l SSZ_SharedRows+269408,SSZ_SharedRows+269920,SSZ_SharedRows+270432,SSZ_SharedRows+270944
SSZ3_MD_Background0: dc.w 10
        incbin "levels/ssz3-md Background 0.bin"
        even
SSZ3_MD_Background1: dc.w 10
        incbin "levels/ssz3-md Background 1.bin"
        even
SSZ3_SN_Art: incbin "artnem/SSZ3-SN Terrain.bin"
        even
SSZ3_SN_Blocks: equ SSZ3_MD_Blocks
        even
SSZ3_SN_Chunks: incbin "artunc/Transition Packed/SSZ/SSZ3_SN_Chunks.kos"
        even
SSZ3_SN_Layout: incbin "artunc/Transition Packed/SSZ/SSZ3_SN_Layout.kos"
        even
SSZ3_SN_Regions: incbin "artunc/Transition Packed/SSZ/SSZ3_SN_Regions.kos"
        even
SSZ3_SN_Primary: equ SSZ3_MD_Primary
        even
SSZ3_SN_Secondary: equ SSZ3_MD_Secondary
        even
SSZ3_SN_Rows:
        dc.l SSZ_SharedRows+0,SSZ_SharedRows+4736,SSZ_SharedRows+179808,SSZ_SharedRows+282304,SSZ_SharedRows+182624,SSZ_SharedRows+150336,SSZ_SharedRows+180320,SSZ_SharedRows+2368
        dc.l SSZ_SharedRows+181280,SSZ_SharedRows+181792,SSZ_SharedRows+3904,SSZ_SharedRows+356064,SSZ_SharedRows+182304,SSZ_SharedRows+183136,SSZ_SharedRows+183648,SSZ_SharedRows+184160
        dc.l SSZ_SharedRows+184672,SSZ_SharedRows+185184,SSZ_SharedRows+185696,SSZ_SharedRows+186208,SSZ_SharedRows+186720,SSZ_SharedRows+187552,SSZ_SharedRows+188064,SSZ_SharedRows+188576
        dc.l SSZ_SharedRows+288128,SSZ_SharedRows+189088,SSZ_SharedRows+189600,SSZ_SharedRows+190112,SSZ_SharedRows+190624,SSZ_SharedRows+191136,SSZ_SharedRows+191392,SSZ_SharedRows+191904
        dc.l SSZ_SharedRows+192416,SSZ_SharedRows+192928,SSZ_SharedRows+193440,SSZ_SharedRows+310464,SSZ_SharedRows+193952,SSZ_SharedRows+194912,SSZ_SharedRows+347744,SSZ_SharedRows+195424
        dc.l SSZ_SharedRows+13760,SSZ_SharedRows+195936,SSZ_SharedRows+14784,SSZ_SharedRows+18560,SSZ_SharedRows+15296,SSZ_SharedRows+15808,SSZ_SharedRows+196448,SSZ_SharedRows+196960
        dc.l SSZ_SharedRows+197472,SSZ_SharedRows+197728,SSZ_SharedRows+362912,SSZ_SharedRows+198240,SSZ_SharedRows+198752,SSZ_SharedRows+370272,SSZ_SharedRows+199264,SSZ_SharedRows+199776
        dc.l SSZ_SharedRows+200288,SSZ_SharedRows+201248,SSZ_SharedRows+201760,SSZ_SharedRows+202272,SSZ_SharedRows+200736,SSZ_SharedRows+203232,SSZ_SharedRows+203744,SSZ_SharedRows+204256
        dc.l SSZ_SharedRows+204768,SSZ_SharedRows+202720,SSZ_SharedRows+205280,SSZ_SharedRows+205792,SSZ_SharedRows+206304,SSZ_SharedRows+206816,SSZ_SharedRows+207328,SSZ_SharedRows+207840
        dc.l SSZ_SharedRows+208352,SSZ_SharedRows+208864,SSZ_SharedRows+209376,SSZ_SharedRows+209888,SSZ_SharedRows+210400,SSZ_SharedRows+390560,SSZ_SharedRows+210912,SSZ_SharedRows+211424
        dc.l SSZ_SharedRows+211936,SSZ_SharedRows+391520,SSZ_SharedRows+212448,SSZ_SharedRows+212960,SSZ_SharedRows+394016,SSZ_SharedRows+213472,SSZ_SharedRows+213984,SSZ_SharedRows+214944
        dc.l SSZ_SharedRows+215904,SSZ_SharedRows+216416,SSZ_SharedRows+216928,SSZ_SharedRows+217440,SSZ_SharedRows+218400,SSZ_SharedRows+218912,SSZ_SharedRows+219872,SSZ_SharedRows+220384
        dc.l SSZ_SharedRows+220896,SSZ_SharedRows+221408,SSZ_SharedRows+221920,SSZ_SharedRows+223264,SSZ_SharedRows+223776,SSZ_SharedRows+224288,SSZ_SharedRows+224800,SSZ_SharedRows+225312
        dc.l SSZ_SharedRows+395488,SSZ_SharedRows+225824,SSZ_SharedRows+226336,SSZ_SharedRows+226848,SSZ_SharedRows+227360,SSZ_SharedRows+227872,SSZ_SharedRows+399008,SSZ_SharedRows+228384
        dc.l SSZ_SharedRows+228896,SSZ_SharedRows+229856,SSZ_SharedRows+230368,SSZ_SharedRows+230880,SSZ_SharedRows+231392,SSZ_SharedRows+231904,SSZ_SharedRows+232416,SSZ_SharedRows+232928
        dc.l SSZ_SharedRows+233440,SSZ_SharedRows+233952,SSZ_SharedRows+234464,SSZ_SharedRows+234976,SSZ_SharedRows+235488,SSZ_SharedRows+236000,SSZ_SharedRows+236512,SSZ_SharedRows+237024
        dc.l SSZ_SharedRows+237536,SSZ_SharedRows+238048,SSZ_SharedRows+238560,SSZ_SharedRows+239072,SSZ_SharedRows+239584,SSZ_SharedRows+240096,SSZ_SharedRows+240608,SSZ_SharedRows+245088
        dc.l SSZ_SharedRows+241120,SSZ_SharedRows+241632,SSZ_SharedRows+242144,SSZ_SharedRows+242656,SSZ_SharedRows+243168,SSZ_SharedRows+243680,SSZ_SharedRows+244192,SSZ_SharedRows+244704
        dc.l SSZ_SharedRows+245600,SSZ_SharedRows+246112,SSZ_SharedRows+246624,SSZ_SharedRows+247136,SSZ_SharedRows+247648,SSZ_SharedRows+248160,SSZ_SharedRows+248672,SSZ_SharedRows+249184
        dc.l SSZ_SharedRows+249696,SSZ_SharedRows+250208,SSZ_SharedRows+250720,SSZ_SharedRows+251232,SSZ_SharedRows+251744,SSZ_SharedRows+252256,SSZ_SharedRows+252768,SSZ_SharedRows+253280
        dc.l SSZ_SharedRows+406112,SSZ_SharedRows+253792,SSZ_SharedRows+896,SSZ_SharedRows+254304,SSZ_SharedRows+254816,SSZ_SharedRows+255328,SSZ_SharedRows+255840,SSZ_SharedRows+256352
        dc.l SSZ_SharedRows+256864,SSZ_SharedRows+257376,SSZ_SharedRows+257888,SSZ_SharedRows+271456,SSZ_SharedRows+271968,SSZ_SharedRows+272480,SSZ_SharedRows+272896,SSZ_SharedRows+273664
        dc.l SSZ_SharedRows+274176,SSZ_SharedRows+274688,SSZ_SharedRows+275200,SSZ_SharedRows+275712,SSZ_SharedRows+262752,SSZ_SharedRows+264288,SSZ_SharedRows+264800,SSZ_SharedRows+265312
        dc.l SSZ_SharedRows+265824,SSZ_SharedRows+276224,SSZ_SharedRows+276736,SSZ_SharedRows+277248,SSZ_SharedRows+277760,SSZ_SharedRows+278272,SSZ_SharedRows+278784,SSZ_SharedRows+279296
        dc.l SSZ_SharedRows+279808,SSZ_SharedRows+280320,SSZ_SharedRows+280832,SSZ_SharedRows+281344,SSZ_SharedRows+260256
SSZ3_SN_Background0: dc.w 12
        incbin "levels/ssz3-sn Background 0.bin"
        even
SSZ3_SN_Background1: dc.w 12
        incbin "levels/ssz3-sn Background 1.bin"
        even
SSZ4_MD_Art: incbin "artnem/SSZ4-MD Terrain.bin"
        even
SSZ4_MD_Blocks: incbin "artunc/Transition Packed/SSZ/SSZ4_MD_Blocks.kos"
        even
SSZ4_MD_Chunks: incbin "artunc/Transition Packed/SSZ/SSZ4_MD_Chunks.kos"
        even
SSZ4_MD_Layout: incbin "artunc/Transition Packed/SSZ/SSZ4_MD_Layout.kos"
        even
SSZ4_MD_Regions: equ SSZ3_SN_Regions
        even
SSZ4_MD_Primary: incbin "collide/SSZ4-MD Primary.bin"
        even
SSZ4_MD_Secondary: incbin "collide/SSZ4-MD Secondary.bin"
        even
SSZ4_MD_Rows:
        dc.l SSZ_SharedRows+0,SSZ_SharedRows+4736,SSZ_SharedRows+94080,SSZ_SharedRows+96960,SSZ_SharedRows+122944,SSZ_SharedRows+125440,SSZ_SharedRows+281856,SSZ_SharedRows+94592
        dc.l SSZ_SharedRows+95104,SSZ_SharedRows+95616,SSZ_SharedRows+96128,SSZ_SharedRows+425888,SSZ_SharedRows+126912,SSZ_SharedRows+427872,SSZ_SharedRows+96640,SSZ_SharedRows+97472
        dc.l SSZ_SharedRows+97984,SSZ_SharedRows+98496,SSZ_SharedRows+99008,SSZ_SharedRows+99520,SSZ_SharedRows+100544,SSZ_SharedRows+282816,SSZ_SharedRows+283328,SSZ_SharedRows+283584
        dc.l SSZ_SharedRows+284096,SSZ_SharedRows+101568,SSZ_SharedRows+102080,SSZ_SharedRows+102592,SSZ_SharedRows+103104,SSZ_SharedRows+103360,SSZ_SharedRows+103872,SSZ_SharedRows+284608
        dc.l SSZ_SharedRows+104384,SSZ_SharedRows+285120,SSZ_SharedRows+129920,SSZ_SharedRows+104896,SSZ_SharedRows+285632,SSZ_SharedRows+105408,SSZ_SharedRows+105920,SSZ_SharedRows+286144
        dc.l SSZ_SharedRows+137024,SSZ_SharedRows+106944,SSZ_SharedRows+107456,SSZ_SharedRows+107968,SSZ_SharedRows+108224,SSZ_SharedRows+4800,SSZ_SharedRows+108736,SSZ_SharedRows+109696
        dc.l SSZ_SharedRows+110208,SSZ_SharedRows+36800,SSZ_SharedRows+110720,SSZ_SharedRows+111232,SSZ_SharedRows+21120,SSZ_SharedRows+111744,SSZ_SharedRows+112256,SSZ_SharedRows+23104
        dc.l SSZ_SharedRows+21568,SSZ_SharedRows+112768,SSZ_SharedRows+113280,SSZ_SharedRows+25088,SSZ_SharedRows+25600,SSZ_SharedRows+23552,SSZ_SharedRows+113792,SSZ_SharedRows+114304
        dc.l SSZ_SharedRows+114816,SSZ_SharedRows+115328,SSZ_SharedRows+115840,SSZ_SharedRows+116352,SSZ_SharedRows+116864,SSZ_SharedRows+117376,SSZ_SharedRows+117888,SSZ_SharedRows+118400
        dc.l SSZ_SharedRows+118912,SSZ_SharedRows+180768,SSZ_SharedRows+286656,SSZ_SharedRows+287168,SSZ_SharedRows+119424,SSZ_SharedRows+119936,SSZ_SharedRows+120448,SSZ_SharedRows+194400
        dc.l SSZ_SharedRows+120960,SSZ_SharedRows+121472,SSZ_SharedRows+214432,SSZ_SharedRows+122496,SSZ_SharedRows+287680,SSZ_SharedRows+124480,SSZ_SharedRows+124992,SSZ_SharedRows+125952
        dc.l SSZ_SharedRows+126464,SSZ_SharedRows+127424,SSZ_SharedRows+127936,SSZ_SharedRows+215392,SSZ_SharedRows+128448,SSZ_SharedRows+130432,SSZ_SharedRows+131456,SSZ_SharedRows+131968
        dc.l SSZ_SharedRows+288640,SSZ_SharedRows+132480,SSZ_SharedRows+217888,SSZ_SharedRows+132992,SSZ_SharedRows+134016,SSZ_SharedRows+134528,SSZ_SharedRows+135040,SSZ_SharedRows+135552
        dc.l SSZ_SharedRows+219360,SSZ_SharedRows+136064,SSZ_SharedRows+136576,SSZ_SharedRows+137536,SSZ_SharedRows+138048,SSZ_SharedRows+289152,SSZ_SharedRows+289664,SSZ_SharedRows+290176
        dc.l SSZ_SharedRows+290688,SSZ_SharedRows+291200,SSZ_SharedRows+291712,SSZ_SharedRows+292224,SSZ_SharedRows+292736,SSZ_SharedRows+293248,SSZ_SharedRows+293760,SSZ_SharedRows+294272
        dc.l SSZ_SharedRows+294784,SSZ_SharedRows+295296,SSZ_SharedRows+295808,SSZ_SharedRows+296320,SSZ_SharedRows+296832,SSZ_SharedRows+297344,SSZ_SharedRows+297856,SSZ_SharedRows+298368
        dc.l SSZ_SharedRows+305408,SSZ_SharedRows+298880,SSZ_SharedRows+299392,SSZ_SharedRows+299904,SSZ_SharedRows+300416,SSZ_SharedRows+300928,SSZ_SharedRows+301440,SSZ_SharedRows+301952
        dc.l SSZ_SharedRows+302464,SSZ_SharedRows+302976,SSZ_SharedRows+303488,SSZ_SharedRows+304000,SSZ_SharedRows+304512,SSZ_SharedRows+305024,SSZ_SharedRows+305920,SSZ_SharedRows+306432
        dc.l SSZ_SharedRows+306944,SSZ_SharedRows+307456,SSZ_SharedRows+307968,SSZ_SharedRows+308480,SSZ_SharedRows+308992,SSZ_SharedRows+309504,SSZ_SharedRows+310016,SSZ_SharedRows+310976
        dc.l SSZ_SharedRows+311488,SSZ_SharedRows+312000,SSZ_SharedRows+312512,SSZ_SharedRows+313024,SSZ_SharedRows+313536,SSZ_SharedRows+314048,SSZ_SharedRows+314560,SSZ_SharedRows+315072
        dc.l SSZ_SharedRows+315584,SSZ_SharedRows+316096,SSZ_SharedRows+316608,SSZ_SharedRows+317120,SSZ_SharedRows+317632,SSZ_SharedRows+318144,SSZ_SharedRows+318656,SSZ_SharedRows+319168
        dc.l SSZ_SharedRows+319680,SSZ_SharedRows+320192,SSZ_SharedRows+320704,SSZ_SharedRows+321216,SSZ_SharedRows+321728,SSZ_SharedRows+322240,SSZ_SharedRows+322752,SSZ_SharedRows+323264
        dc.l SSZ_SharedRows+324608,SSZ_SharedRows+323712,SSZ_SharedRows+337568,SSZ_SharedRows+325120,SSZ_SharedRows+325632,SSZ_SharedRows+326144,SSZ_SharedRows+327104,SSZ_SharedRows+327616
        dc.l SSZ_SharedRows+328128,SSZ_SharedRows+328640,SSZ_SharedRows+329152,SSZ_SharedRows+329664,SSZ_SharedRows+330176,SSZ_SharedRows+331168,SSZ_SharedRows+332160,SSZ_SharedRows+332672
        dc.l SSZ_SharedRows+333184,SSZ_SharedRows+330656,SSZ_SharedRows+331648,SSZ_SharedRows+333696,SSZ_SharedRows+334208,SSZ_SharedRows+335360,SSZ_SharedRows+334720,SSZ_SharedRows+335232
SSZ4_MD_Background0: dc.w 12
        incbin "levels/ssz4-md Background 0.bin"
        even
SSZ4_MD_Background1: dc.w 12
        incbin "levels/ssz4-md Background 1.bin"
        even
SSZ4_SN_Art: incbin "artnem/SSZ4-SN Terrain.bin"
        even
SSZ4_SN_Blocks: equ SSZ4_MD_Blocks
        even
SSZ4_SN_Chunks: incbin "artunc/Transition Packed/SSZ/SSZ4_SN_Chunks.kos"
        even
SSZ4_SN_Layout: incbin "artunc/Transition Packed/SSZ/SSZ4_SN_Layout.kos"
        even
SSZ4_SN_Regions: equ SSZ3_SN_Regions
        even
SSZ4_SN_Primary: equ SSZ4_MD_Primary
        even
SSZ4_SN_Secondary: equ SSZ4_MD_Secondary
        even
SSZ4_SN_Rows:
        dc.l SSZ_SharedRows+0,SSZ_SharedRows+4736,SSZ_SharedRows+94080,SSZ_SharedRows+96960,SSZ_SharedRows+122944,SSZ_SharedRows+125440,SSZ_SharedRows+281856,SSZ_SharedRows+94592
        dc.l SSZ_SharedRows+95104,SSZ_SharedRows+95616,SSZ_SharedRows+96128,SSZ_SharedRows+425888,SSZ_SharedRows+126912,SSZ_SharedRows+427872,SSZ_SharedRows+96640,SSZ_SharedRows+97472
        dc.l SSZ_SharedRows+97984,SSZ_SharedRows+98496,SSZ_SharedRows+99008,SSZ_SharedRows+99520,SSZ_SharedRows+100544,SSZ_SharedRows+282816,SSZ_SharedRows+283328,SSZ_SharedRows+283584
        dc.l SSZ_SharedRows+284096,SSZ_SharedRows+101568,SSZ_SharedRows+102080,SSZ_SharedRows+102592,SSZ_SharedRows+103104,SSZ_SharedRows+103360,SSZ_SharedRows+103872,SSZ_SharedRows+284608
        dc.l SSZ_SharedRows+104384,SSZ_SharedRows+285120,SSZ_SharedRows+129920,SSZ_SharedRows+104896,SSZ_SharedRows+285632,SSZ_SharedRows+105408,SSZ_SharedRows+105920,SSZ_SharedRows+286144
        dc.l SSZ_SharedRows+137024,SSZ_SharedRows+106944,SSZ_SharedRows+107456,SSZ_SharedRows+107968,SSZ_SharedRows+108224,SSZ_SharedRows+4800,SSZ_SharedRows+108736,SSZ_SharedRows+109696
        dc.l SSZ_SharedRows+110208,SSZ_SharedRows+36800,SSZ_SharedRows+110720,SSZ_SharedRows+111232,SSZ_SharedRows+21120,SSZ_SharedRows+111744,SSZ_SharedRows+112256,SSZ_SharedRows+23104
        dc.l SSZ_SharedRows+21568,SSZ_SharedRows+112768,SSZ_SharedRows+113280,SSZ_SharedRows+25088,SSZ_SharedRows+25600,SSZ_SharedRows+23552,SSZ_SharedRows+113792,SSZ_SharedRows+114304
        dc.l SSZ_SharedRows+114816,SSZ_SharedRows+115328,SSZ_SharedRows+115840,SSZ_SharedRows+116352,SSZ_SharedRows+116864,SSZ_SharedRows+117376,SSZ_SharedRows+117888,SSZ_SharedRows+118400
        dc.l SSZ_SharedRows+118912,SSZ_SharedRows+180768,SSZ_SharedRows+286656,SSZ_SharedRows+287168,SSZ_SharedRows+119424,SSZ_SharedRows+119936,SSZ_SharedRows+120448,SSZ_SharedRows+194400
        dc.l SSZ_SharedRows+120960,SSZ_SharedRows+121472,SSZ_SharedRows+214432,SSZ_SharedRows+122496,SSZ_SharedRows+287680,SSZ_SharedRows+124480,SSZ_SharedRows+124992,SSZ_SharedRows+125952
        dc.l SSZ_SharedRows+126464,SSZ_SharedRows+127424,SSZ_SharedRows+127936,SSZ_SharedRows+215392,SSZ_SharedRows+128448,SSZ_SharedRows+130432,SSZ_SharedRows+131456,SSZ_SharedRows+131968
        dc.l SSZ_SharedRows+288640,SSZ_SharedRows+132480,SSZ_SharedRows+217888,SSZ_SharedRows+132992,SSZ_SharedRows+134016,SSZ_SharedRows+134528,SSZ_SharedRows+135040,SSZ_SharedRows+135552
        dc.l SSZ_SharedRows+219360,SSZ_SharedRows+136064,SSZ_SharedRows+136576,SSZ_SharedRows+137536,SSZ_SharedRows+138048,SSZ_SharedRows+289152,SSZ_SharedRows+289664,SSZ_SharedRows+290176
        dc.l SSZ_SharedRows+290688,SSZ_SharedRows+291200,SSZ_SharedRows+291712,SSZ_SharedRows+292224,SSZ_SharedRows+292736,SSZ_SharedRows+293248,SSZ_SharedRows+293760,SSZ_SharedRows+294272
        dc.l SSZ_SharedRows+294784,SSZ_SharedRows+295296,SSZ_SharedRows+295808,SSZ_SharedRows+296320,SSZ_SharedRows+296832,SSZ_SharedRows+297344,SSZ_SharedRows+297856,SSZ_SharedRows+298368
        dc.l SSZ_SharedRows+305408,SSZ_SharedRows+298880,SSZ_SharedRows+299392,SSZ_SharedRows+299904,SSZ_SharedRows+300416,SSZ_SharedRows+300928,SSZ_SharedRows+301440,SSZ_SharedRows+301952
        dc.l SSZ_SharedRows+302464,SSZ_SharedRows+302976,SSZ_SharedRows+303488,SSZ_SharedRows+304000,SSZ_SharedRows+304512,SSZ_SharedRows+305024,SSZ_SharedRows+305920,SSZ_SharedRows+306432
        dc.l SSZ_SharedRows+306944,SSZ_SharedRows+307456,SSZ_SharedRows+307968,SSZ_SharedRows+308480,SSZ_SharedRows+308992,SSZ_SharedRows+309504,SSZ_SharedRows+310016,SSZ_SharedRows+310976
        dc.l SSZ_SharedRows+311488,SSZ_SharedRows+312000,SSZ_SharedRows+312512,SSZ_SharedRows+313024,SSZ_SharedRows+313536,SSZ_SharedRows+314048,SSZ_SharedRows+314560,SSZ_SharedRows+315072
        dc.l SSZ_SharedRows+315584,SSZ_SharedRows+316096,SSZ_SharedRows+316608,SSZ_SharedRows+317120,SSZ_SharedRows+317632,SSZ_SharedRows+318144,SSZ_SharedRows+318656,SSZ_SharedRows+319168
        dc.l SSZ_SharedRows+319680,SSZ_SharedRows+320192,SSZ_SharedRows+320704,SSZ_SharedRows+321216,SSZ_SharedRows+321728,SSZ_SharedRows+335872,SSZ_SharedRows+336384,SSZ_SharedRows+336896
        dc.l SSZ_SharedRows+337312,SSZ_SharedRows+338080,SSZ_SharedRows+338592,SSZ_SharedRows+339104,SSZ_SharedRows+339616,SSZ_SharedRows+340128,SSZ_SharedRows+326592,SSZ_SharedRows+328128
        dc.l SSZ_SharedRows+328640,SSZ_SharedRows+329152,SSZ_SharedRows+329664,SSZ_SharedRows+340640,SSZ_SharedRows+341152,SSZ_SharedRows+341664,SSZ_SharedRows+342176,SSZ_SharedRows+342688
        dc.l SSZ_SharedRows+330656,SSZ_SharedRows+331648,SSZ_SharedRows+343200,SSZ_SharedRows+343712,SSZ_SharedRows+344224,SSZ_SharedRows+344736,SSZ_SharedRows+324096
SSZ4_SN_Background0: dc.w 12
        incbin "levels/ssz4-sn Background 0.bin"
        even
SSZ4_SN_Background1: dc.w 12
        incbin "levels/ssz4-sn Background 1.bin"
        even
SSZ5_MD_Art: incbin "artnem/SSZ5-MD Terrain.bin"
        even
SSZ5_MD_Blocks: incbin "artunc/Transition Packed/SSZ/SSZ5_MD_Blocks.kos"
        even
SSZ5_MD_Chunks: incbin "artunc/Transition Packed/SSZ/SSZ5_MD_Chunks.kos"
        even
SSZ5_MD_Layout: incbin "artunc/Transition Packed/SSZ/SSZ5_MD_Layout.kos"
        even
SSZ5_MD_Regions: incbin "artunc/Transition Packed/SSZ/SSZ5_MD_Regions.kos"
        even
SSZ5_MD_Primary: incbin "collide/SSZ5-MD Primary.bin"
        even
SSZ5_MD_Secondary: incbin "collide/SSZ5-MD Secondary.bin"
        even
SSZ5_MD_Rows:
        dc.l SSZ_SharedRows+0,SSZ_SharedRows+4736,SSZ_SharedRows+345248,SSZ_SharedRows+345760,SSZ_SharedRows+346272,SSZ_SharedRows+346784,SSZ_SharedRows+347296,SSZ_SharedRows+348256
        dc.l SSZ_SharedRows+348768,SSZ_SharedRows+349280,SSZ_SharedRows+349792,SSZ_SharedRows+350304,SSZ_SharedRows+350816,SSZ_SharedRows+351328,SSZ_SharedRows+351840,SSZ_SharedRows+352672
        dc.l SSZ_SharedRows+353184,SSZ_SharedRows+353696,SSZ_SharedRows+354208,SSZ_SharedRows+354720,SSZ_SharedRows+355232,SSZ_SharedRows+355744,SSZ_SharedRows+356576,SSZ_SharedRows+357088
        dc.l SSZ_SharedRows+357600,SSZ_SharedRows+358112,SSZ_SharedRows+358624,SSZ_SharedRows+359136,SSZ_SharedRows+359648,SSZ_SharedRows+359904,SSZ_SharedRows+360416,SSZ_SharedRows+360928
        dc.l SSZ_SharedRows+361440,SSZ_SharedRows+361952,SSZ_SharedRows+362464,SSZ_SharedRows+363424,SSZ_SharedRows+363936,SSZ_SharedRows+364448,SSZ_SharedRows+364960,SSZ_SharedRows+365472
        dc.l SSZ_SharedRows+365984,SSZ_SharedRows+366496,SSZ_SharedRows+367008,SSZ_SharedRows+367520,SSZ_SharedRows+368032,SSZ_SharedRows+368544,SSZ_SharedRows+368800,SSZ_SharedRows+369312
        dc.l SSZ_SharedRows+369824,SSZ_SharedRows+370784,SSZ_SharedRows+371296,SSZ_SharedRows+371808,SSZ_SharedRows+372320,SSZ_SharedRows+372832,SSZ_SharedRows+373344,SSZ_SharedRows+374304
        dc.l SSZ_SharedRows+374816,SSZ_SharedRows+375328,SSZ_SharedRows+373792,SSZ_SharedRows+376288,SSZ_SharedRows+376800,SSZ_SharedRows+377312,SSZ_SharedRows+377824,SSZ_SharedRows+375776
        dc.l SSZ_SharedRows+378336,SSZ_SharedRows+378848,SSZ_SharedRows+379360,SSZ_SharedRows+379872,SSZ_SharedRows+380384,SSZ_SharedRows+380896,SSZ_SharedRows+381408,SSZ_SharedRows+381920
        dc.l SSZ_SharedRows+382432,SSZ_SharedRows+382944,SSZ_SharedRows+383456,SSZ_SharedRows+383968,SSZ_SharedRows+384480,SSZ_SharedRows+384992,SSZ_SharedRows+385504,SSZ_SharedRows+386016
        dc.l SSZ_SharedRows+386528,SSZ_SharedRows+387040,SSZ_SharedRows+387552,SSZ_SharedRows+388064,SSZ_SharedRows+388576,SSZ_SharedRows+389088,SSZ_SharedRows+389600,SSZ_SharedRows+390112
        dc.l SSZ_SharedRows+391072,SSZ_SharedRows+392032,SSZ_SharedRows+392544,SSZ_SharedRows+393056,SSZ_SharedRows+393568,SSZ_SharedRows+394528,SSZ_SharedRows+395040,SSZ_SharedRows+396000
        dc.l SSZ_SharedRows+396512,SSZ_SharedRows+397024,SSZ_SharedRows+397536,SSZ_SharedRows+398048,SSZ_SharedRows+398560,SSZ_SharedRows+399520,SSZ_SharedRows+400032,SSZ_SharedRows+400544
        dc.l SSZ_SharedRows+401056,SSZ_SharedRows+401568,SSZ_SharedRows+402080,SSZ_SharedRows+402592,SSZ_SharedRows+403104,SSZ_SharedRows+403616,SSZ_SharedRows+404128,SSZ_SharedRows+404640
        dc.l SSZ_SharedRows+405152,SSZ_SharedRows+405664,SSZ_SharedRows+406624,SSZ_SharedRows+407136,SSZ_SharedRows+407648,SSZ_SharedRows+408160,SSZ_SharedRows+408672,SSZ_SharedRows+409184
        dc.l SSZ_SharedRows+409696,SSZ_SharedRows+410208,SSZ_SharedRows+410720,SSZ_SharedRows+411232,SSZ_SharedRows+411744,SSZ_SharedRows+412256,SSZ_SharedRows+412768,SSZ_SharedRows+413280
        dc.l SSZ_SharedRows+413792,SSZ_SharedRows+414304,SSZ_SharedRows+414816,SSZ_SharedRows+415328,SSZ_SharedRows+415840,SSZ_SharedRows+416352,SSZ_SharedRows+416864,SSZ_SharedRows+417376
        dc.l SSZ_SharedRows+417888,SSZ_SharedRows+421344,SSZ_SharedRows+418400,SSZ_SharedRows+418912,SSZ_SharedRows+419424,SSZ_SharedRows+419936,SSZ_SharedRows+420448,SSZ_SharedRows+420960
        dc.l SSZ_SharedRows+421856,SSZ_SharedRows+422368,SSZ_SharedRows+422880,SSZ_SharedRows+423392,SSZ_SharedRows+423904,SSZ_SharedRows+424416,SSZ_SharedRows+424928,SSZ_SharedRows+425440
        dc.l SSZ_SharedRows+426400,SSZ_SharedRows+426912,SSZ_SharedRows+427424,SSZ_SharedRows+428384,SSZ_SharedRows+428896,SSZ_SharedRows+429408,SSZ_SharedRows+429920,SSZ_SharedRows+430432
        dc.l SSZ_SharedRows+430944,SSZ_SharedRows+431456,SSZ_SharedRows+431968,SSZ_SharedRows+432480,SSZ_SharedRows+432992,SSZ_SharedRows+433504,SSZ_SharedRows+434016,SSZ_SharedRows+434528
        dc.l SSZ_SharedRows+435040,SSZ_SharedRows+435552,SSZ_SharedRows+436064,SSZ_SharedRows+436576,SSZ_SharedRows+437088,SSZ_SharedRows+437600,SSZ_SharedRows+438112,SSZ_SharedRows+438624
        dc.l SSZ_SharedRows+439136,SSZ_SharedRows+439648,SSZ_SharedRows+440160,SSZ_SharedRows+440672,SSZ_SharedRows+441184,SSZ_SharedRows+441696,SSZ_SharedRows+442208,SSZ_SharedRows+443552
        dc.l SSZ_SharedRows+442656,SSZ_SharedRows+456512,SSZ_SharedRows+444064,SSZ_SharedRows+444576,SSZ_SharedRows+445088,SSZ_SharedRows+446048,SSZ_SharedRows+446560,SSZ_SharedRows+447072
        dc.l SSZ_SharedRows+447584,SSZ_SharedRows+448096,SSZ_SharedRows+448608,SSZ_SharedRows+449120,SSZ_SharedRows+450112,SSZ_SharedRows+451104,SSZ_SharedRows+451616,SSZ_SharedRows+452128
        dc.l SSZ_SharedRows+449600,SSZ_SharedRows+450592,SSZ_SharedRows+452640,SSZ_SharedRows+453152,SSZ_SharedRows+454304,SSZ_SharedRows+453664,SSZ_SharedRows+454176
SSZ5_MD_Background0: dc.w 12
        incbin "levels/ssz5-md Background 0.bin"
        even
SSZ5_MD_Background1: dc.w 12
        incbin "levels/ssz5-md Background 1.bin"
        even
SSZ5_SN_Art: incbin "artnem/SSZ5-SN Terrain.bin"
        even
SSZ5_SN_Blocks: equ SSZ5_MD_Blocks
        even
SSZ5_SN_Chunks: incbin "artunc/Transition Packed/SSZ/SSZ5_SN_Chunks.kos"
        even
SSZ5_SN_Layout: incbin "artunc/Transition Packed/SSZ/SSZ5_SN_Layout.kos"
        even
SSZ5_SN_Regions: equ SSZ5_MD_Regions
        even
SSZ5_SN_Primary: equ SSZ5_MD_Primary
        even
SSZ5_SN_Secondary: equ SSZ5_MD_Secondary
        even
SSZ5_SN_Rows:
        dc.l SSZ_SharedRows+0,SSZ_SharedRows+4736,SSZ_SharedRows+345248,SSZ_SharedRows+345760,SSZ_SharedRows+346272,SSZ_SharedRows+346784,SSZ_SharedRows+347296,SSZ_SharedRows+348256
        dc.l SSZ_SharedRows+348768,SSZ_SharedRows+349280,SSZ_SharedRows+349792,SSZ_SharedRows+350304,SSZ_SharedRows+350816,SSZ_SharedRows+351328,SSZ_SharedRows+351840,SSZ_SharedRows+352672
        dc.l SSZ_SharedRows+353184,SSZ_SharedRows+353696,SSZ_SharedRows+354208,SSZ_SharedRows+354720,SSZ_SharedRows+355232,SSZ_SharedRows+355744,SSZ_SharedRows+356576,SSZ_SharedRows+357088
        dc.l SSZ_SharedRows+357600,SSZ_SharedRows+358112,SSZ_SharedRows+358624,SSZ_SharedRows+359136,SSZ_SharedRows+359648,SSZ_SharedRows+359904,SSZ_SharedRows+360416,SSZ_SharedRows+360928
        dc.l SSZ_SharedRows+361440,SSZ_SharedRows+361952,SSZ_SharedRows+362464,SSZ_SharedRows+363424,SSZ_SharedRows+363936,SSZ_SharedRows+364448,SSZ_SharedRows+364960,SSZ_SharedRows+365472
        dc.l SSZ_SharedRows+365984,SSZ_SharedRows+366496,SSZ_SharedRows+367008,SSZ_SharedRows+367520,SSZ_SharedRows+368032,SSZ_SharedRows+368544,SSZ_SharedRows+368800,SSZ_SharedRows+369312
        dc.l SSZ_SharedRows+369824,SSZ_SharedRows+370784,SSZ_SharedRows+371296,SSZ_SharedRows+371808,SSZ_SharedRows+372320,SSZ_SharedRows+372832,SSZ_SharedRows+373344,SSZ_SharedRows+374304
        dc.l SSZ_SharedRows+374816,SSZ_SharedRows+375328,SSZ_SharedRows+373792,SSZ_SharedRows+376288,SSZ_SharedRows+376800,SSZ_SharedRows+377312,SSZ_SharedRows+377824,SSZ_SharedRows+375776
        dc.l SSZ_SharedRows+378336,SSZ_SharedRows+378848,SSZ_SharedRows+379360,SSZ_SharedRows+379872,SSZ_SharedRows+380384,SSZ_SharedRows+380896,SSZ_SharedRows+381408,SSZ_SharedRows+381920
        dc.l SSZ_SharedRows+382432,SSZ_SharedRows+382944,SSZ_SharedRows+383456,SSZ_SharedRows+383968,SSZ_SharedRows+384480,SSZ_SharedRows+384992,SSZ_SharedRows+385504,SSZ_SharedRows+386016
        dc.l SSZ_SharedRows+386528,SSZ_SharedRows+387040,SSZ_SharedRows+387552,SSZ_SharedRows+388064,SSZ_SharedRows+388576,SSZ_SharedRows+389088,SSZ_SharedRows+389600,SSZ_SharedRows+390112
        dc.l SSZ_SharedRows+391072,SSZ_SharedRows+392032,SSZ_SharedRows+392544,SSZ_SharedRows+393056,SSZ_SharedRows+393568,SSZ_SharedRows+394528,SSZ_SharedRows+395040,SSZ_SharedRows+396000
        dc.l SSZ_SharedRows+396512,SSZ_SharedRows+397024,SSZ_SharedRows+397536,SSZ_SharedRows+398048,SSZ_SharedRows+398560,SSZ_SharedRows+399520,SSZ_SharedRows+400032,SSZ_SharedRows+400544
        dc.l SSZ_SharedRows+401056,SSZ_SharedRows+401568,SSZ_SharedRows+402080,SSZ_SharedRows+402592,SSZ_SharedRows+403104,SSZ_SharedRows+403616,SSZ_SharedRows+404128,SSZ_SharedRows+404640
        dc.l SSZ_SharedRows+405152,SSZ_SharedRows+405664,SSZ_SharedRows+406624,SSZ_SharedRows+407136,SSZ_SharedRows+407648,SSZ_SharedRows+408160,SSZ_SharedRows+408672,SSZ_SharedRows+409184
        dc.l SSZ_SharedRows+409696,SSZ_SharedRows+410208,SSZ_SharedRows+410720,SSZ_SharedRows+411232,SSZ_SharedRows+411744,SSZ_SharedRows+412256,SSZ_SharedRows+412768,SSZ_SharedRows+413280
        dc.l SSZ_SharedRows+413792,SSZ_SharedRows+414304,SSZ_SharedRows+414816,SSZ_SharedRows+415328,SSZ_SharedRows+415840,SSZ_SharedRows+416352,SSZ_SharedRows+416864,SSZ_SharedRows+417376
        dc.l SSZ_SharedRows+417888,SSZ_SharedRows+421344,SSZ_SharedRows+418400,SSZ_SharedRows+418912,SSZ_SharedRows+419424,SSZ_SharedRows+419936,SSZ_SharedRows+420448,SSZ_SharedRows+420960
        dc.l SSZ_SharedRows+421856,SSZ_SharedRows+422368,SSZ_SharedRows+422880,SSZ_SharedRows+423392,SSZ_SharedRows+423904,SSZ_SharedRows+424416,SSZ_SharedRows+424928,SSZ_SharedRows+425440
        dc.l SSZ_SharedRows+426400,SSZ_SharedRows+426912,SSZ_SharedRows+427424,SSZ_SharedRows+428384,SSZ_SharedRows+428896,SSZ_SharedRows+429408,SSZ_SharedRows+429920,SSZ_SharedRows+430432
        dc.l SSZ_SharedRows+430944,SSZ_SharedRows+431456,SSZ_SharedRows+431968,SSZ_SharedRows+432480,SSZ_SharedRows+432992,SSZ_SharedRows+433504,SSZ_SharedRows+434016,SSZ_SharedRows+434528
        dc.l SSZ_SharedRows+435040,SSZ_SharedRows+435552,SSZ_SharedRows+436064,SSZ_SharedRows+436576,SSZ_SharedRows+437088,SSZ_SharedRows+437600,SSZ_SharedRows+438112,SSZ_SharedRows+438624
        dc.l SSZ_SharedRows+439136,SSZ_SharedRows+439648,SSZ_SharedRows+440160,SSZ_SharedRows+440672,SSZ_SharedRows+454816,SSZ_SharedRows+455328,SSZ_SharedRows+455840,SSZ_SharedRows+456256
        dc.l SSZ_SharedRows+457024,SSZ_SharedRows+457536,SSZ_SharedRows+458048,SSZ_SharedRows+458560,SSZ_SharedRows+459072,SSZ_SharedRows+445536,SSZ_SharedRows+447072,SSZ_SharedRows+447584
        dc.l SSZ_SharedRows+448096,SSZ_SharedRows+448608,SSZ_SharedRows+459584,SSZ_SharedRows+460096,SSZ_SharedRows+460608,SSZ_SharedRows+461120,SSZ_SharedRows+461632,SSZ_SharedRows+449600
        dc.l SSZ_SharedRows+450592,SSZ_SharedRows+462144,SSZ_SharedRows+462656,SSZ_SharedRows+463168,SSZ_SharedRows+463680,SSZ_SharedRows+443040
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
SSZ_Pal2_0: equ SSZ_Pal1_0
        even
SSZ_Pal2_1: equ SSZ_Pal1_1
        even
SSZ_Pal2_2: equ SSZ_Pal1_2
        even
SSZ_Pal2_3: equ SSZ_Pal1_3
        even
SSZ_Pal3_0: equ SSZ_Pal1_0
        even
SSZ_Pal3_1: equ SSZ_Pal1_1
        even
SSZ_Pal3_2: incbin "palette/Speed Slider 3 Evening.bin"
        even
SSZ_Pal3_3: equ SSZ_Pal1_3
        even
SSZ_Pal4_0: equ SSZ_Pal1_0
        even
SSZ_Pal4_1: equ SSZ_Pal1_1
        even
SSZ_Pal4_2: equ SSZ_Pal3_2
        even
SSZ_Pal4_3: equ SSZ_Pal1_3
        even
SSZ_Pal5_0: equ SSZ_Pal1_0
        even
SSZ_Pal5_1: equ SSZ_Pal1_1
        even
SSZ_Pal5_2: equ SSZ_Pal3_2
        even
SSZ_Pal5_3: equ SSZ_Pal1_3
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
SSZ_SharedRows: incbin "artunc/Transition Packed/SSZ/Shared Rows.bin"
        even
