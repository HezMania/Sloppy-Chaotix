        cnop 0,4
 if SuperData>=$880000
SuperPhysical: equ SuperData-$880000
 else
SuperPhysical: equ SuperData
 endc
Super_CacheOffsets: equ SuperData+16708
Super_TrimCode: equ SuperData+16716
Super_Alpha: equ SuperData+16780
Super_Frames0: equ SuperData+17672
Super_Frames1: equ SuperData+18284
Super_Water0: equ SuperData+18904
Super_Pairs0: equ SuperData+20768
Super_StarsTail0: equ SuperData+20784
Super_StarGlobals0: equ SuperData+21228
Super_Meta0_0: equ SuperData+21580
Super_Meta0_4: equ SuperData+21812
Super_Water2: equ SuperData+22044
Super_Pairs2: equ SuperData+23944
Super_StarsTail2: equ SuperData+23960
Super_StarGlobals1: equ SuperData+24404
Super_Meta2_0: equ SuperData+24756
Super_Meta2_4: equ SuperData+24988
Super_Water3: equ SuperData+25220
Super_Water4: equ SuperData+27076
Super_Water5: equ SuperData+28952
Super_Meta5_0: equ SuperData+30828
Super_Water6: equ SuperData+31060
Super_Meta9_0: equ SuperData+33008
Super_Meta9_4: equ SuperData+33240
Super_Meta11_0: equ SuperData+33472
Super_GaitPhase:
 dc.b 255,8,255,255,4,255,255,255,0,255,255,255,1,255,255,255
 dc.b 5,255,255,255,10,255,255,255,12,255,255,255,255,255,255,255
 dc.b 255,255,255,255,255,255,255,255,11,255,255,255,13,255,255,255
 dc.b 3,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255
 dc.b 7,255,255,255,255,255,255,255,255,255,255,255,9,255,255,255
 dc.b 255,255,255,255,255,255,255,255,2,255,255,255,6,255
 even
SuperMeta0: equ $6008BBC
SuperMeta1: equ $600F388
Super_FrameMap:
 dc.b 0,0,0,0,0,0,0,0,0,0,0,45,49,0,0,0
 dc.b 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
 dc.b 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
 dc.b 0,0,0,0,0,0,0,0,0,0,0,0,0,65,69,73
 dc.b 77,61,81,85,89,93,2,6,0,0,0,0,0,0,0,0
 dc.b 84,80,0,0,0,0,0,0,0,0,72,41,0,0,0,0
 dc.b 0,0,0,0,0,0,0,0,0,0,0,0,0,10,68,56
 dc.b 60,52,5,17,21,8,12,88,48,4,16,92,64,0,0,0
 dc.b 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
 dc.b 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
 dc.b 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
 dc.b 0,0,0,0,0,1,0,0,0,76,0,0,0,20,40,24
 dc.b 44,53,9,25,29,13,33,37,0,0,0,0,0,0,0,0
 dc.b 0,0,28,32,36,57,0,0,0,0,0,0,0,0,0,0
 dc.b 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
 dc.b 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
 even
SuperProfileTable:
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+34448,SuperPhysical+34604,SuperPhysical+34760,SuperPhysical+34916,SuperPhysical+35072
 dc.l SuperPhysical+35192,SuperPhysical+35348,SuperPhysical+35504,SuperPhysical+35660,SuperPhysical+35816
 dc.l SuperPhysical+35936,SuperPhysical+36092,SuperPhysical+36248,SuperPhysical+36404,SuperPhysical+36560
 dc.l SuperPhysical+36680,SuperPhysical+36836,SuperPhysical+36992,SuperPhysical+37148,SuperPhysical+37304
 dc.l SuperPhysical+37424,SuperPhysical+37580,SuperPhysical+37736,SuperPhysical+37892,SuperPhysical+38048
 dc.l SuperPhysical+38168,SuperPhysical+38324,SuperPhysical+38480,SuperPhysical+38636,SuperPhysical+38792
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+38912,SuperPhysical+39068,SuperPhysical+39224,SuperPhysical+39380,SuperPhysical+39536
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+39656,SuperPhysical+39812,SuperPhysical+39968,SuperPhysical+40124,SuperPhysical+40280
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+40400,SuperPhysical+40556,SuperPhysical+40712,SuperPhysical+40868,SuperPhysical+41024
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+41144,SuperPhysical+41300,SuperPhysical+41456,SuperPhysical+41612,SuperPhysical+41768
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+41888,SuperPhysical+42044,SuperPhysical+42200,SuperPhysical+42356,SuperPhysical+42512
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+33704,SuperPhysical+33860,SuperPhysical+34016,SuperPhysical+34172,SuperPhysical+34328
 dc.l SuperPhysical+42632,SuperPhysical+42788,SuperPhysical+42944,SuperPhysical+43100,SuperPhysical+43256
