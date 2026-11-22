; Local AA terrain/placements; no reference reads in normal builds.
AA1_MD_Art: incbin "artnem/AA1-MD Terrain.bin"
        even
AA1_MD_Blocks: incbin "artunc/Transition Packed/AA/AA1_MD_Blocks.kos"
        even
AA1_MD_Chunks: incbin "artunc/Transition Packed/AA/AA1_MD_Chunks.kos"
        even
AA1_MD_Layout: incbin "artunc/Transition Packed/AA/AA1_MD_Layout.kos"
        even
AA1_MD_Regions: incbin "artunc/Transition Packed/AA/AA1_MD_Regions.kos"
        even
AA1_MD_Primary: incbin "collide/AA1-MD Primary.bin"
        even
AA1_MD_Secondary: equ AA1_MD_Primary
AA1_MD_Rows:
        dc.l AA_SharedRows+0,AA_SharedRows+512,AA_SharedRows+24224,AA_SharedRows+22304,AA_SharedRows+14304,AA_SharedRows+1024,AA_SharedRows+14432,AA_SharedRows+1536
        dc.l AA_SharedRows+2048,AA_SharedRows+2560,AA_SharedRows+3072,AA_SharedRows+3584,AA_SharedRows+4096,AA_SharedRows+4608,AA_SharedRows+24704,AA_SharedRows+25984
        dc.l AA_SharedRows+12384,AA_SharedRows+5120,AA_SharedRows+32512,AA_SharedRows+5632,AA_SharedRows+6144,AA_SharedRows+6656,AA_SharedRows+7168,AA_SharedRows+7680
        dc.l AA_SharedRows+8192,AA_SharedRows+8704,AA_SharedRows+9696,AA_SharedRows+10208,AA_SharedRows+10720,AA_SharedRows+12256,AA_SharedRows+11872,AA_SharedRows+34944
        dc.l AA_SharedRows+11232,AA_SharedRows+11744,AA_SharedRows+12896,AA_SharedRows+13408,AA_SharedRows+13920,AA_SharedRows+15456,AA_SharedRows+20704,AA_SharedRows+67296
        dc.l AA_SharedRows+15968,AA_SharedRows+16480,AA_SharedRows+16992,AA_SharedRows+17504,AA_SharedRows+18016,AA_SharedRows+18528,AA_SharedRows+19040,AA_SharedRows+79072
        dc.l AA_SharedRows+21216,AA_SharedRows+21728,AA_SharedRows+22240,AA_SharedRows+22816,AA_SharedRows+23328,AA_SharedRows+23840,AA_SharedRows+9184,AA_SharedRows+36800
        dc.l AA_SharedRows+25216,AA_SharedRows+14944,AA_SharedRows+192512,AA_SharedRows+118816,AA_SharedRows+26944,AA_SharedRows+70112,AA_SharedRows+25728,AA_SharedRows+26496
        dc.l AA_SharedRows+27456,AA_SharedRows+19872,AA_SharedRows+27968,AA_SharedRows+28480,AA_SharedRows+28992,AA_SharedRows+29504,AA_SharedRows+30016,AA_SharedRows+30528
        dc.l AA_SharedRows+31040,AA_SharedRows+31552,AA_SharedRows+32064,AA_SharedRows+96320,AA_SharedRows+33024,AA_SharedRows+173184,AA_SharedRows+33536,AA_SharedRows+34048
        dc.l AA_SharedRows+34560,AA_SharedRows+19424,AA_SharedRows+35456,AA_SharedRows+35968,AA_SharedRows+20320,AA_SharedRows+37312,AA_SharedRows+96704,AA_SharedRows+37824
        dc.l AA_SharedRows+38336,AA_SharedRows+38848,AA_SharedRows+36416,AA_SharedRows+39296,AA_SharedRows+119968,AA_SharedRows+39808,AA_SharedRows+40320,AA_SharedRows+40832
        dc.l AA_SharedRows+41344,AA_SharedRows+41856,AA_SharedRows+42368,AA_SharedRows+42880,AA_SharedRows+43392,AA_SharedRows+43904,AA_SharedRows+44416,AA_SharedRows+44928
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
        dc.l AA_SharedRows+0,AA_SharedRows+512,AA_SharedRows+24224,AA_SharedRows+22304,AA_SharedRows+14304,AA_SharedRows+1024,AA_SharedRows+14432,AA_SharedRows+1536
        dc.l AA_SharedRows+2048,AA_SharedRows+2560,AA_SharedRows+3072,AA_SharedRows+3584,AA_SharedRows+4096,AA_SharedRows+4608,AA_SharedRows+24704,AA_SharedRows+25984
        dc.l AA_SharedRows+12384,AA_SharedRows+5120,AA_SharedRows+32512,AA_SharedRows+5632,AA_SharedRows+6144,AA_SharedRows+6656,AA_SharedRows+7168,AA_SharedRows+7680
        dc.l AA_SharedRows+8192,AA_SharedRows+8704,AA_SharedRows+9696,AA_SharedRows+10208,AA_SharedRows+10720,AA_SharedRows+12256,AA_SharedRows+11872,AA_SharedRows+34944
        dc.l AA_SharedRows+11232,AA_SharedRows+11744,AA_SharedRows+12896,AA_SharedRows+13408,AA_SharedRows+13920,AA_SharedRows+15456,AA_SharedRows+20704,AA_SharedRows+67296
        dc.l AA_SharedRows+15968,AA_SharedRows+16480,AA_SharedRows+16992,AA_SharedRows+17504,AA_SharedRows+18016,AA_SharedRows+18528,AA_SharedRows+19040,AA_SharedRows+79072
        dc.l AA_SharedRows+21216,AA_SharedRows+21728,AA_SharedRows+22240,AA_SharedRows+22816,AA_SharedRows+23328,AA_SharedRows+23840,AA_SharedRows+9184,AA_SharedRows+36800
        dc.l AA_SharedRows+25216,AA_SharedRows+14944,AA_SharedRows+192512,AA_SharedRows+118816,AA_SharedRows+26944,AA_SharedRows+70112,AA_SharedRows+25728,AA_SharedRows+26496
        dc.l AA_SharedRows+27456,AA_SharedRows+19872,AA_SharedRows+27968,AA_SharedRows+28480,AA_SharedRows+28992,AA_SharedRows+29504,AA_SharedRows+30016,AA_SharedRows+30528
        dc.l AA_SharedRows+31040,AA_SharedRows+31552,AA_SharedRows+32064,AA_SharedRows+96320,AA_SharedRows+33024,AA_SharedRows+173184,AA_SharedRows+33536,AA_SharedRows+34048
        dc.l AA_SharedRows+34560,AA_SharedRows+19424,AA_SharedRows+35456,AA_SharedRows+35968,AA_SharedRows+20320,AA_SharedRows+37312,AA_SharedRows+96704,AA_SharedRows+37824
        dc.l AA_SharedRows+38336,AA_SharedRows+38848,AA_SharedRows+36416,AA_SharedRows+39296,AA_SharedRows+119968,AA_SharedRows+39808,AA_SharedRows+40320,AA_SharedRows+40832
        dc.l AA_SharedRows+41344,AA_SharedRows+41856,AA_SharedRows+42368,AA_SharedRows+42880,AA_SharedRows+43392,AA_SharedRows+43904,AA_SharedRows+44416,AA_SharedRows+44928
AA1_SN_Background0: dc.w 16
        incbin "levels/aa1-sn Background 0.bin"
        even
AA1_SN_Background1: dc.w 16
        incbin "levels/aa1-sn Background 1.bin"
        even
AA2_MD_Art: incbin "artnem/AA2-MD Terrain.bin"
        even
AA2_MD_Blocks: incbin "artunc/Transition Packed/AA/AA2_MD_Blocks.kos"
        even
AA2_MD_Chunks: incbin "artunc/Transition Packed/AA/AA2_MD_Chunks.kos"
        even
AA2_MD_Layout: incbin "artunc/Transition Packed/AA/AA2_MD_Layout.kos"
        even
AA2_MD_Regions: equ AA1_MD_Regions
AA2_MD_Primary: incbin "collide/AA2-MD Primary.bin"
        even
AA2_MD_Secondary: equ AA2_MD_Primary
AA2_MD_Rows:
        dc.l AA_SharedRows+0,AA_SharedRows+512,AA_SharedRows+45440,AA_SharedRows+46432,AA_SharedRows+46944,AA_SharedRows+14304,AA_SharedRows+47456,AA_SharedRows+14560
        dc.l AA_SharedRows+14432,AA_SharedRows+47968,AA_SharedRows+48480,AA_SharedRows+48992,AA_SharedRows+49504,AA_SharedRows+50016,AA_SharedRows+50528,AA_SharedRows+51040
        dc.l AA_SharedRows+45920,AA_SharedRows+12128,AA_SharedRows+51552,AA_SharedRows+76640,AA_SharedRows+52064,AA_SharedRows+52576,AA_SharedRows+53088,AA_SharedRows+53600
        dc.l AA_SharedRows+54112,AA_SharedRows+54624,AA_SharedRows+55136,AA_SharedRows+55648,AA_SharedRows+56160,AA_SharedRows+12256,AA_SharedRows+12000,AA_SharedRows+11872
        dc.l AA_SharedRows+56672,AA_SharedRows+57184,AA_SharedRows+57696,AA_SharedRows+58208,AA_SharedRows+58720,AA_SharedRows+59232,AA_SharedRows+59744,AA_SharedRows+60256
        dc.l AA_SharedRows+60768,AA_SharedRows+61280,AA_SharedRows+61792,AA_SharedRows+62304,AA_SharedRows+62816,AA_SharedRows+63328,AA_SharedRows+63840,AA_SharedRows+64352
        dc.l AA_SharedRows+64864,AA_SharedRows+65376,AA_SharedRows+65888,AA_SharedRows+66400,AA_SharedRows+66912,AA_SharedRows+227744,AA_SharedRows+67808,AA_SharedRows+68320
        dc.l AA_SharedRows+68832,AA_SharedRows+69344,AA_SharedRows+71072,AA_SharedRows+69856,AA_SharedRows+70624,AA_SharedRows+71584,AA_SharedRows+19872,AA_SharedRows+72096
        dc.l AA_SharedRows+72608,AA_SharedRows+73120,AA_SharedRows+73632,AA_SharedRows+74144,AA_SharedRows+74656,AA_SharedRows+75168,AA_SharedRows+75680,AA_SharedRows+76192
        dc.l AA_SharedRows+181888,AA_SharedRows+77152,AA_SharedRows+77664,AA_SharedRows+78176,AA_SharedRows+78688,AA_SharedRows+119200,AA_SharedRows+79584,AA_SharedRows+80096
        dc.l AA_SharedRows+20320,AA_SharedRows+80608,AA_SharedRows+182272,AA_SharedRows+81376,AA_SharedRows+81888,AA_SharedRows+82400,AA_SharedRows+36416,AA_SharedRows+39296
        dc.l AA_SharedRows+82912,AA_SharedRows+83424,AA_SharedRows+80864,AA_SharedRows+83936,AA_SharedRows+84448,AA_SharedRows+84960,AA_SharedRows+85472,AA_SharedRows+85984
        dc.l AA_SharedRows+86496,AA_SharedRows+87008,AA_SharedRows+87520,AA_SharedRows+88032,AA_SharedRows+88544,AA_SharedRows+89056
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
        dc.l AA_SharedRows+0,AA_SharedRows+512,AA_SharedRows+45440,AA_SharedRows+46432,AA_SharedRows+46944,AA_SharedRows+14304,AA_SharedRows+47456,AA_SharedRows+14560
        dc.l AA_SharedRows+14432,AA_SharedRows+47968,AA_SharedRows+48480,AA_SharedRows+48992,AA_SharedRows+49504,AA_SharedRows+50016,AA_SharedRows+50528,AA_SharedRows+51040
        dc.l AA_SharedRows+45920,AA_SharedRows+12128,AA_SharedRows+51552,AA_SharedRows+76640,AA_SharedRows+52064,AA_SharedRows+52576,AA_SharedRows+53088,AA_SharedRows+53600
        dc.l AA_SharedRows+54112,AA_SharedRows+54624,AA_SharedRows+55136,AA_SharedRows+55648,AA_SharedRows+56160,AA_SharedRows+12256,AA_SharedRows+12000,AA_SharedRows+11872
        dc.l AA_SharedRows+56672,AA_SharedRows+57184,AA_SharedRows+57696,AA_SharedRows+58208,AA_SharedRows+58720,AA_SharedRows+59232,AA_SharedRows+59744,AA_SharedRows+60256
        dc.l AA_SharedRows+60768,AA_SharedRows+61280,AA_SharedRows+61792,AA_SharedRows+62304,AA_SharedRows+62816,AA_SharedRows+63328,AA_SharedRows+63840,AA_SharedRows+64352
        dc.l AA_SharedRows+64864,AA_SharedRows+65376,AA_SharedRows+65888,AA_SharedRows+66400,AA_SharedRows+66912,AA_SharedRows+227744,AA_SharedRows+67808,AA_SharedRows+68320
        dc.l AA_SharedRows+68832,AA_SharedRows+69344,AA_SharedRows+71072,AA_SharedRows+69856,AA_SharedRows+70624,AA_SharedRows+71584,AA_SharedRows+19872,AA_SharedRows+72096
        dc.l AA_SharedRows+72608,AA_SharedRows+73120,AA_SharedRows+73632,AA_SharedRows+74144,AA_SharedRows+74656,AA_SharedRows+75168,AA_SharedRows+75680,AA_SharedRows+76192
        dc.l AA_SharedRows+181888,AA_SharedRows+77152,AA_SharedRows+77664,AA_SharedRows+78176,AA_SharedRows+78688,AA_SharedRows+119200,AA_SharedRows+79584,AA_SharedRows+80096
        dc.l AA_SharedRows+20320,AA_SharedRows+80608,AA_SharedRows+182272,AA_SharedRows+81376,AA_SharedRows+81888,AA_SharedRows+82400,AA_SharedRows+36416,AA_SharedRows+39296
        dc.l AA_SharedRows+82912,AA_SharedRows+83424,AA_SharedRows+80864,AA_SharedRows+83936,AA_SharedRows+84448,AA_SharedRows+84960,AA_SharedRows+85472,AA_SharedRows+85984
        dc.l AA_SharedRows+86496,AA_SharedRows+87008,AA_SharedRows+87520,AA_SharedRows+88032,AA_SharedRows+88544,AA_SharedRows+89056
AA2_SN_Background0: dc.w 16
        incbin "levels/aa2-sn Background 0.bin"
        even
AA2_SN_Background1: dc.w 16
        incbin "levels/aa2-sn Background 1.bin"
        even
AA3_MD_Art: incbin "artnem/AA3-MD Terrain.bin"
        even
AA3_MD_Blocks: incbin "artunc/Transition Packed/AA/AA3_MD_Blocks.kos"
        even
AA3_MD_Chunks: incbin "artunc/Transition Packed/AA/AA3_MD_Chunks.kos"
        even
AA3_MD_Layout: incbin "artunc/Transition Packed/AA/AA3_MD_Layout.kos"
        even
AA3_MD_Regions: equ AA1_MD_Regions
AA3_MD_Primary: incbin "collide/AA3-MD Primary.bin"
        even
AA3_MD_Secondary: equ AA3_MD_Primary
AA3_MD_Rows:
        dc.l AA_SharedRows+0,AA_SharedRows+512,AA_SharedRows+97856,AA_SharedRows+89568,AA_SharedRows+90944,AA_SharedRows+98976,AA_SharedRows+91456,AA_SharedRows+99104
        dc.l AA_SharedRows+91968,AA_SharedRows+92480,AA_SharedRows+92992,AA_SharedRows+93504,AA_SharedRows+94016,AA_SharedRows+94528,AA_SharedRows+98336,AA_SharedRows+105376
        dc.l AA_SharedRows+95040,AA_SharedRows+95552,AA_SharedRows+96064,AA_SharedRows+97216,AA_SharedRows+98848,AA_SharedRows+112480,AA_SharedRows+100000,AA_SharedRows+100512
        dc.l AA_SharedRows+101024,AA_SharedRows+101536,AA_SharedRows+102048,AA_SharedRows+97344,AA_SharedRows+97472,AA_SharedRows+131552,AA_SharedRows+102560,AA_SharedRows+103072
        dc.l AA_SharedRows+103584,AA_SharedRows+104096,AA_SharedRows+105888,AA_SharedRows+106400,AA_SharedRows+106912,AA_SharedRows+107424,AA_SharedRows+90432,AA_SharedRows+107936
        dc.l AA_SharedRows+108448,AA_SharedRows+108960,AA_SharedRows+109472,AA_SharedRows+99488,AA_SharedRows+109984,AA_SharedRows+127392,AA_SharedRows+110496,AA_SharedRows+111008
        dc.l AA_SharedRows+111520,AA_SharedRows+112032,AA_SharedRows+112992,AA_SharedRows+113504,AA_SharedRows+114016,AA_SharedRows+114528,AA_SharedRows+115040,AA_SharedRows+115552
        dc.l AA_SharedRows+130848,AA_SharedRows+116064,AA_SharedRows+116832,AA_SharedRows+117344,AA_SharedRows+117856,AA_SharedRows+131168,AA_SharedRows+118368,AA_SharedRows+230048
        dc.l AA_SharedRows+119712,AA_SharedRows+120480,AA_SharedRows+120992,AA_SharedRows+121504,AA_SharedRows+122016,AA_SharedRows+122528,AA_SharedRows+123040,AA_SharedRows+123552
        dc.l AA_SharedRows+124064,AA_SharedRows+124576,AA_SharedRows+125088,AA_SharedRows+125600,AA_SharedRows+126112,AA_SharedRows+126624,AA_SharedRows+116320,AA_SharedRows+127136
        dc.l AA_SharedRows+127904,AA_SharedRows+128416,AA_SharedRows+129312,AA_SharedRows+128928,AA_SharedRows+129824,AA_SharedRows+130336,AA_SharedRows+130720,AA_SharedRows+132064
        dc.l AA_SharedRows+132576,AA_SharedRows+133088,AA_SharedRows+133600,AA_SharedRows+134112,AA_SharedRows+134624,AA_SharedRows+135136,AA_SharedRows+135648,AA_SharedRows+136160
        dc.l AA_SharedRows+136672,AA_SharedRows+137184,AA_SharedRows+90048,AA_SharedRows+137696,AA_SharedRows+138208,AA_SharedRows+138720,AA_SharedRows+139232,AA_SharedRows+139744
        dc.l AA_SharedRows+140256,AA_SharedRows+140768,AA_SharedRows+141280,AA_SharedRows+141792,AA_SharedRows+142304,AA_SharedRows+142816,AA_SharedRows+143328,AA_SharedRows+143840
        dc.l AA_SharedRows+144352,AA_SharedRows+144864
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
        dc.l AA_SharedRows+0,AA_SharedRows+512,AA_SharedRows+97856,AA_SharedRows+89568,AA_SharedRows+90944,AA_SharedRows+98976,AA_SharedRows+91456,AA_SharedRows+99104
        dc.l AA_SharedRows+91968,AA_SharedRows+92480,AA_SharedRows+92992,AA_SharedRows+93504,AA_SharedRows+94016,AA_SharedRows+94528,AA_SharedRows+98336,AA_SharedRows+105376
        dc.l AA_SharedRows+95040,AA_SharedRows+95552,AA_SharedRows+96064,AA_SharedRows+97216,AA_SharedRows+98848,AA_SharedRows+112480,AA_SharedRows+100000,AA_SharedRows+100512
        dc.l AA_SharedRows+101024,AA_SharedRows+101536,AA_SharedRows+102048,AA_SharedRows+97344,AA_SharedRows+97472,AA_SharedRows+131552,AA_SharedRows+102560,AA_SharedRows+103072
        dc.l AA_SharedRows+103584,AA_SharedRows+104096,AA_SharedRows+105888,AA_SharedRows+106400,AA_SharedRows+106912,AA_SharedRows+107424,AA_SharedRows+90432,AA_SharedRows+107936
        dc.l AA_SharedRows+108448,AA_SharedRows+108960,AA_SharedRows+109472,AA_SharedRows+99488,AA_SharedRows+109984,AA_SharedRows+127392,AA_SharedRows+110496,AA_SharedRows+111008
        dc.l AA_SharedRows+111520,AA_SharedRows+112032,AA_SharedRows+112992,AA_SharedRows+113504,AA_SharedRows+114016,AA_SharedRows+114528,AA_SharedRows+115040,AA_SharedRows+115552
        dc.l AA_SharedRows+130848,AA_SharedRows+116064,AA_SharedRows+116832,AA_SharedRows+117344,AA_SharedRows+117856,AA_SharedRows+131168,AA_SharedRows+118368,AA_SharedRows+230048
        dc.l AA_SharedRows+119712,AA_SharedRows+120480,AA_SharedRows+120992,AA_SharedRows+121504,AA_SharedRows+122016,AA_SharedRows+122528,AA_SharedRows+123040,AA_SharedRows+123552
        dc.l AA_SharedRows+124064,AA_SharedRows+124576,AA_SharedRows+125088,AA_SharedRows+125600,AA_SharedRows+126112,AA_SharedRows+126624,AA_SharedRows+116320,AA_SharedRows+127136
        dc.l AA_SharedRows+127904,AA_SharedRows+128416,AA_SharedRows+129312,AA_SharedRows+128928,AA_SharedRows+129824,AA_SharedRows+130336,AA_SharedRows+130720,AA_SharedRows+132064
        dc.l AA_SharedRows+132576,AA_SharedRows+133088,AA_SharedRows+133600,AA_SharedRows+134112,AA_SharedRows+134624,AA_SharedRows+135136,AA_SharedRows+135648,AA_SharedRows+136160
        dc.l AA_SharedRows+136672,AA_SharedRows+137184,AA_SharedRows+90048,AA_SharedRows+137696,AA_SharedRows+138208,AA_SharedRows+138720,AA_SharedRows+139232,AA_SharedRows+139744
        dc.l AA_SharedRows+140256,AA_SharedRows+140768,AA_SharedRows+141280,AA_SharedRows+141792,AA_SharedRows+142304,AA_SharedRows+142816,AA_SharedRows+143328,AA_SharedRows+143840
        dc.l AA_SharedRows+144352,AA_SharedRows+144864
AA3_SN_Background0: dc.w 16
        incbin "levels/aa3-sn Background 0.bin"
        even
AA3_SN_Background1: dc.w 16
        incbin "levels/aa3-sn Background 1.bin"
        even
AA4_MD_Art: incbin "artnem/AA4-MD Terrain.bin"
        even
AA4_MD_Blocks: incbin "artunc/Transition Packed/AA/AA4_MD_Blocks.kos"
        even
AA4_MD_Chunks: incbin "artunc/Transition Packed/AA/AA4_MD_Chunks.kos"
        even
AA4_MD_Layout: incbin "artunc/Transition Packed/AA/AA4_MD_Layout.kos"
        even
AA4_MD_Regions: equ AA1_MD_Regions
AA4_MD_Primary: incbin "collide/AA4-MD Primary.bin"
        even
AA4_MD_Secondary: equ AA4_MD_Primary
AA4_MD_Rows:
        dc.l AA_SharedRows+0,AA_SharedRows+512,AA_SharedRows+170208,AA_SharedRows+211200,AA_SharedRows+145376,AA_SharedRows+145888,AA_SharedRows+146400,AA_SharedRows+104608
        dc.l AA_SharedRows+146912,AA_SharedRows+104224,AA_SharedRows+147424,AA_SharedRows+147936,AA_SharedRows+148448,AA_SharedRows+148960,AA_SharedRows+149472,AA_SharedRows+149984
        dc.l AA_SharedRows+170688,AA_SharedRows+229152,AA_SharedRows+104480,AA_SharedRows+150496,AA_SharedRows+165920,AA_SharedRows+151008,AA_SharedRows+151520,AA_SharedRows+152032
        dc.l AA_SharedRows+152544,AA_SharedRows+153056,AA_SharedRows+153568,AA_SharedRows+154080,AA_SharedRows+154592,AA_SharedRows+155104,AA_SharedRows+155616,AA_SharedRows+229280
        dc.l AA_SharedRows+229024,AA_SharedRows+187648,AA_SharedRows+156128,AA_SharedRows+156640,AA_SharedRows+157152,AA_SharedRows+157664,AA_SharedRows+158176,AA_SharedRows+158688
        dc.l AA_SharedRows+160352,AA_SharedRows+159840,AA_SharedRows+160864,AA_SharedRows+161376,AA_SharedRows+161888,AA_SharedRows+162400,AA_SharedRows+162912,AA_SharedRows+163424
        dc.l AA_SharedRows+163936,AA_SharedRows+164448,AA_SharedRows+164960,AA_SharedRows+165472,AA_SharedRows+166432,AA_SharedRows+166944,AA_SharedRows+167456,AA_SharedRows+167968
        dc.l AA_SharedRows+168480,AA_SharedRows+168992,AA_SharedRows+169504,AA_SharedRows+171200,AA_SharedRows+171712,AA_SharedRows+172224,AA_SharedRows+169824,AA_SharedRows+172736
        dc.l AA_SharedRows+173696,AA_SharedRows+181632,AA_SharedRows+174208,AA_SharedRows+174720,AA_SharedRows+175232,AA_SharedRows+175744,AA_SharedRows+176256,AA_SharedRows+176768
        dc.l AA_SharedRows+177280,AA_SharedRows+177792,AA_SharedRows+178304,AA_SharedRows+178816,AA_SharedRows+179328,AA_SharedRows+179840,AA_SharedRows+180352,AA_SharedRows+180864
        dc.l AA_SharedRows+181376,AA_SharedRows+182784,AA_SharedRows+183296,AA_SharedRows+184192,AA_SharedRows+183808,AA_SharedRows+184704,AA_SharedRows+185216,AA_SharedRows+185728
        dc.l AA_SharedRows+186240,AA_SharedRows+186752,AA_SharedRows+187264,AA_SharedRows+188160,AA_SharedRows+188672,AA_SharedRows+189184,AA_SharedRows+189696,AA_SharedRows+190208
        dc.l AA_SharedRows+190720,AA_SharedRows+159200,AA_SharedRows+159328,AA_SharedRows+159456,AA_SharedRows+159072,AA_SharedRows+191616,AA_SharedRows+191232,AA_SharedRows+192128
        dc.l AA_SharedRows+193024,AA_SharedRows+193536,AA_SharedRows+194048,AA_SharedRows+194560,AA_SharedRows+195072,AA_SharedRows+195584,AA_SharedRows+196096,AA_SharedRows+196608
        dc.l AA_SharedRows+197120,AA_SharedRows+197632,AA_SharedRows+198144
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
        dc.l AA_SharedRows+0,AA_SharedRows+512,AA_SharedRows+170208,AA_SharedRows+211200,AA_SharedRows+145376,AA_SharedRows+145888,AA_SharedRows+146400,AA_SharedRows+104608
        dc.l AA_SharedRows+146912,AA_SharedRows+104224,AA_SharedRows+147424,AA_SharedRows+147936,AA_SharedRows+148448,AA_SharedRows+148960,AA_SharedRows+149472,AA_SharedRows+149984
        dc.l AA_SharedRows+170688,AA_SharedRows+229152,AA_SharedRows+104480,AA_SharedRows+150496,AA_SharedRows+165920,AA_SharedRows+151008,AA_SharedRows+151520,AA_SharedRows+152032
        dc.l AA_SharedRows+152544,AA_SharedRows+153056,AA_SharedRows+153568,AA_SharedRows+154080,AA_SharedRows+154592,AA_SharedRows+155104,AA_SharedRows+155616,AA_SharedRows+229280
        dc.l AA_SharedRows+229024,AA_SharedRows+187648,AA_SharedRows+156128,AA_SharedRows+156640,AA_SharedRows+157152,AA_SharedRows+157664,AA_SharedRows+158176,AA_SharedRows+158688
        dc.l AA_SharedRows+160352,AA_SharedRows+159840,AA_SharedRows+160864,AA_SharedRows+161376,AA_SharedRows+161888,AA_SharedRows+162400,AA_SharedRows+162912,AA_SharedRows+163424
        dc.l AA_SharedRows+163936,AA_SharedRows+164448,AA_SharedRows+164960,AA_SharedRows+165472,AA_SharedRows+166432,AA_SharedRows+166944,AA_SharedRows+167456,AA_SharedRows+167968
        dc.l AA_SharedRows+168480,AA_SharedRows+168992,AA_SharedRows+169504,AA_SharedRows+171200,AA_SharedRows+171712,AA_SharedRows+172224,AA_SharedRows+169824,AA_SharedRows+172736
        dc.l AA_SharedRows+173696,AA_SharedRows+181632,AA_SharedRows+174208,AA_SharedRows+174720,AA_SharedRows+175232,AA_SharedRows+175744,AA_SharedRows+176256,AA_SharedRows+176768
        dc.l AA_SharedRows+177280,AA_SharedRows+177792,AA_SharedRows+178304,AA_SharedRows+178816,AA_SharedRows+179328,AA_SharedRows+179840,AA_SharedRows+180352,AA_SharedRows+180864
        dc.l AA_SharedRows+181376,AA_SharedRows+182784,AA_SharedRows+183296,AA_SharedRows+184192,AA_SharedRows+183808,AA_SharedRows+184704,AA_SharedRows+185216,AA_SharedRows+185728
        dc.l AA_SharedRows+186240,AA_SharedRows+186752,AA_SharedRows+187264,AA_SharedRows+188160,AA_SharedRows+188672,AA_SharedRows+189184,AA_SharedRows+189696,AA_SharedRows+190208
        dc.l AA_SharedRows+190720,AA_SharedRows+159200,AA_SharedRows+159328,AA_SharedRows+159456,AA_SharedRows+159072,AA_SharedRows+191616,AA_SharedRows+191232,AA_SharedRows+192128
        dc.l AA_SharedRows+193024,AA_SharedRows+193536,AA_SharedRows+194048,AA_SharedRows+194560,AA_SharedRows+195072,AA_SharedRows+195584,AA_SharedRows+196096,AA_SharedRows+196608
        dc.l AA_SharedRows+197120,AA_SharedRows+197632,AA_SharedRows+198144
AA4_SN_Background0: dc.w 16
        incbin "levels/aa4-sn Background 0.bin"
        even
AA4_SN_Background1: dc.w 16
        incbin "levels/aa4-sn Background 1.bin"
        even
AA5_MD_Art: incbin "artnem/AA5-MD Terrain.bin"
        even
AA5_MD_Blocks: incbin "artunc/Transition Packed/AA/AA5_MD_Blocks.kos"
        even
AA5_MD_Chunks: incbin "artunc/Transition Packed/AA/AA5_MD_Chunks.kos"
        even
AA5_MD_Layout: incbin "artunc/Transition Packed/AA/AA5_MD_Layout.kos"
        even
AA5_MD_Regions: equ AA1_MD_Regions
AA5_MD_Primary: incbin "collide/AA5-MD Primary.bin"
        even
AA5_MD_Secondary: equ AA5_MD_Primary
AA5_MD_Rows:
        dc.l AA_SharedRows+0,AA_SharedRows+512,AA_SharedRows+222400,AA_SharedRows+198656,AA_SharedRows+199168,AA_SharedRows+199680,AA_SharedRows+105120,AA_SharedRows+200192
        dc.l AA_SharedRows+104864,AA_SharedRows+104736,AA_SharedRows+200704,AA_SharedRows+201216,AA_SharedRows+201728,AA_SharedRows+202240,AA_SharedRows+202752,AA_SharedRows+203264
        dc.l AA_SharedRows+222880,AA_SharedRows+203776,AA_SharedRows+204288,AA_SharedRows+229664,AA_SharedRows+204800,AA_SharedRows+217664,AA_SharedRows+205312,AA_SharedRows+205824
        dc.l AA_SharedRows+206336,AA_SharedRows+206848,AA_SharedRows+207360,AA_SharedRows+207872,AA_SharedRows+208384,AA_SharedRows+208896,AA_SharedRows+209408,AA_SharedRows+229792
        dc.l AA_SharedRows+229536,AA_SharedRows+229408,AA_SharedRows+250080,AA_SharedRows+209920,AA_SharedRows+210432,AA_SharedRows+210944,AA_SharedRows+211712,AA_SharedRows+212224
        dc.l AA_SharedRows+212736,AA_SharedRows+213632,AA_SharedRows+214144,AA_SharedRows+214656,AA_SharedRows+215168,AA_SharedRows+215680,AA_SharedRows+216192,AA_SharedRows+213120
        dc.l AA_SharedRows+216704,AA_SharedRows+217216,AA_SharedRows+218176,AA_SharedRows+218688,AA_SharedRows+219584,AA_SharedRows+220096,AA_SharedRows+220480,AA_SharedRows+219072
        dc.l AA_SharedRows+220992,AA_SharedRows+221504,AA_SharedRows+222016,AA_SharedRows+223392,AA_SharedRows+223904,AA_SharedRows+224416,AA_SharedRows+224928,AA_SharedRows+225440
        dc.l AA_SharedRows+225952,AA_SharedRows+226464,AA_SharedRows+228256,AA_SharedRows+228768,AA_SharedRows+243616,AA_SharedRows+230560,AA_SharedRows+249184,AA_SharedRows+231072
        dc.l AA_SharedRows+231584,AA_SharedRows+232096,AA_SharedRows+232608,AA_SharedRows+233120,AA_SharedRows+233632,AA_SharedRows+234144,AA_SharedRows+234656,AA_SharedRows+235168
        dc.l AA_SharedRows+235680,AA_SharedRows+236192,AA_SharedRows+236704,AA_SharedRows+237216,AA_SharedRows+237728,AA_SharedRows+238688,AA_SharedRows+239200,AA_SharedRows+239712
        dc.l AA_SharedRows+240224,AA_SharedRows+246432,AA_SharedRows+240736,AA_SharedRows+241248,AA_SharedRows+241760,AA_SharedRows+242272,AA_SharedRows+226912,AA_SharedRows+242784
        dc.l AA_SharedRows+244128,AA_SharedRows+243232,AA_SharedRows+244640,AA_SharedRows+245152,AA_SharedRows+245664,AA_SharedRows+246176,AA_SharedRows+247776,AA_SharedRows+246944
        dc.l AA_SharedRows+238176,AA_SharedRows+247456,AA_SharedRows+248288,AA_SharedRows+248800,AA_SharedRows+227360,AA_SharedRows+249696,AA_SharedRows+250592,AA_SharedRows+251104
        dc.l AA_SharedRows+251616,AA_SharedRows+252128,AA_SharedRows+252640,AA_SharedRows+253152,AA_SharedRows+253664,AA_SharedRows+254176,AA_SharedRows+254688,AA_SharedRows+255200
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
        dc.l AA_SharedRows+0,AA_SharedRows+512,AA_SharedRows+222400,AA_SharedRows+198656,AA_SharedRows+199168,AA_SharedRows+199680,AA_SharedRows+105120,AA_SharedRows+200192
        dc.l AA_SharedRows+104864,AA_SharedRows+104736,AA_SharedRows+200704,AA_SharedRows+201216,AA_SharedRows+201728,AA_SharedRows+202240,AA_SharedRows+202752,AA_SharedRows+203264
        dc.l AA_SharedRows+222880,AA_SharedRows+203776,AA_SharedRows+204288,AA_SharedRows+229664,AA_SharedRows+204800,AA_SharedRows+217664,AA_SharedRows+205312,AA_SharedRows+205824
        dc.l AA_SharedRows+206336,AA_SharedRows+206848,AA_SharedRows+207360,AA_SharedRows+207872,AA_SharedRows+208384,AA_SharedRows+208896,AA_SharedRows+209408,AA_SharedRows+229792
        dc.l AA_SharedRows+229536,AA_SharedRows+229408,AA_SharedRows+250080,AA_SharedRows+209920,AA_SharedRows+210432,AA_SharedRows+210944,AA_SharedRows+211712,AA_SharedRows+212224
        dc.l AA_SharedRows+212736,AA_SharedRows+213632,AA_SharedRows+214144,AA_SharedRows+214656,AA_SharedRows+215168,AA_SharedRows+215680,AA_SharedRows+216192,AA_SharedRows+213120
        dc.l AA_SharedRows+216704,AA_SharedRows+217216,AA_SharedRows+218176,AA_SharedRows+218688,AA_SharedRows+219584,AA_SharedRows+220096,AA_SharedRows+220480,AA_SharedRows+219072
        dc.l AA_SharedRows+220992,AA_SharedRows+221504,AA_SharedRows+222016,AA_SharedRows+223392,AA_SharedRows+223904,AA_SharedRows+224416,AA_SharedRows+224928,AA_SharedRows+225440
        dc.l AA_SharedRows+225952,AA_SharedRows+226464,AA_SharedRows+228256,AA_SharedRows+228768,AA_SharedRows+243616,AA_SharedRows+230560,AA_SharedRows+249184,AA_SharedRows+231072
        dc.l AA_SharedRows+231584,AA_SharedRows+232096,AA_SharedRows+232608,AA_SharedRows+233120,AA_SharedRows+233632,AA_SharedRows+234144,AA_SharedRows+234656,AA_SharedRows+235168
        dc.l AA_SharedRows+235680,AA_SharedRows+236192,AA_SharedRows+236704,AA_SharedRows+237216,AA_SharedRows+237728,AA_SharedRows+238688,AA_SharedRows+239200,AA_SharedRows+239712
        dc.l AA_SharedRows+240224,AA_SharedRows+246432,AA_SharedRows+240736,AA_SharedRows+241248,AA_SharedRows+241760,AA_SharedRows+242272,AA_SharedRows+226912,AA_SharedRows+242784
        dc.l AA_SharedRows+244128,AA_SharedRows+243232,AA_SharedRows+244640,AA_SharedRows+245152,AA_SharedRows+245664,AA_SharedRows+246176,AA_SharedRows+247776,AA_SharedRows+246944
        dc.l AA_SharedRows+238176,AA_SharedRows+247456,AA_SharedRows+248288,AA_SharedRows+248800,AA_SharedRows+227360,AA_SharedRows+249696,AA_SharedRows+250592,AA_SharedRows+251104
        dc.l AA_SharedRows+251616,AA_SharedRows+252128,AA_SharedRows+252640,AA_SharedRows+253152,AA_SharedRows+253664,AA_SharedRows+254176,AA_SharedRows+254688,AA_SharedRows+255200
AA5_SN_Background0: dc.w 16
        incbin "levels/aa5-sn Background 0.bin"
        even
AA5_SN_Background1: dc.w 16
        incbin "levels/aa5-sn Background 1.bin"
        even
AA_Pal1_0: incbin "palette/Amazing Arena 1 Morning.bin"
        even
AA_Pal1_1: equ AA_Pal1_0
        even
AA_Pal1_2: incbin "palette/Amazing Arena 1 Evening.bin"
        even
AA_Pal1_3: equ AA_Pal1_2
        even
AA_Pal2_0: equ AA_Pal1_0
        even
AA_Pal2_1: equ AA_Pal1_0
        even
AA_Pal2_2: equ AA_Pal1_2
        even
AA_Pal2_3: equ AA_Pal1_2
        even
AA_Pal3_0: incbin "palette/Amazing Arena 3 Morning.bin"
        even
AA_Pal3_1: equ AA_Pal3_0
        even
AA_Pal3_2: equ AA_Pal3_0
        even
AA_Pal3_3: equ AA_Pal3_0
        even
AA_Pal4_0: equ AA_Pal3_0
        even
AA_Pal4_1: equ AA_Pal3_0
        even
AA_Pal4_2: equ AA_Pal3_0
        even
AA_Pal4_3: equ AA_Pal3_0
        even
AA_Pal5_0: incbin "palette/Amazing Arena 5 Morning.bin"
        even
AA_Pal5_1: equ AA_Pal5_0
        even
AA_Pal5_2: equ AA_Pal5_0
        even
AA_Pal5_3: equ AA_Pal5_0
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
AA_SharedRows: incbin "artunc/Transition Packed/AA/Shared Rows.bin"
        even
