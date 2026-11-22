BBZ_Parallax: incbin "artunc/BBZ Scenery/Parallax.bin"
        even
BBZ_AnimationPixels: incbin "artunc/BBZ Scenery/Animation.bin"
        even
BBZ_AnimationLevel1:
        dc.l BBZ_Anim1_0,BBZ_Anim1_1,BBZ_Anim1_2,BBZ_Anim1_3
BBZ_Anim1_0: dc.w 3
        dc.b 4,4,4,0
        dc.l BBZ_Anim1_0_Frame0,BBZ_Anim1_0_Frame1,BBZ_Anim1_0_Frame2
BBZ_Anim1_0_Frame0: dc.w 0
        dc.l BBZ_AnimationPixels+0
        dc.w $4D40,23
BBZ_Anim1_0_Frame1: dc.w 0
        dc.l BBZ_AnimationPixels+768
        dc.w $4D40,23
BBZ_Anim1_0_Frame2: dc.w 0
        dc.l BBZ_AnimationPixels+1536
        dc.w $4D40,23
BBZ_Anim1_1: dc.w 3
        dc.b 120,5,3,0
        dc.l BBZ_Anim1_1_Frame0,BBZ_Anim1_1_Frame1,BBZ_Anim1_1_Frame2
BBZ_Anim1_1_Frame0: dc.w 0
        dc.l BBZ_AnimationPixels+2304
        dc.w $5140,3
BBZ_Anim1_1_Frame1: dc.w 0
        dc.l BBZ_AnimationPixels+2432
        dc.w $5140,3
BBZ_Anim1_1_Frame2: dc.w 0
        dc.l BBZ_AnimationPixels+2560
        dc.w $5140,3
BBZ_Anim1_2: dc.w 4
        dc.b 5,5,5,5
        dc.l BBZ_Anim1_2_Frame0,BBZ_Anim1_2_Frame1,BBZ_Anim1_2_Frame2,BBZ_Anim1_2_Frame1
BBZ_Anim1_2_Frame0: dc.w 0
        dc.l BBZ_AnimationPixels+2688
        dc.w $51C0,3
BBZ_Anim1_2_Frame1: dc.w 0
        dc.l BBZ_AnimationPixels+2816
        dc.w $51C0,3
BBZ_Anim1_2_Frame2: dc.w 0
        dc.l BBZ_AnimationPixels+2944
        dc.w $51C0,3
BBZ_Anim1_3: dc.w 4
        dc.b 40,5,40,5
        dc.l BBZ_Anim1_3_Frame0,BBZ_Anim1_3_Frame1,BBZ_Anim1_3_Frame2,BBZ_Anim1_3_Frame1
BBZ_Anim1_3_Frame0: dc.w 0
        dc.l BBZ_AnimationPixels+3072
        dc.w $5040,7
BBZ_Anim1_3_Frame1: dc.w 0
        dc.l BBZ_AnimationPixels+3328
        dc.w $5040,7
BBZ_Anim1_3_Frame2: dc.w 0
        dc.l BBZ_AnimationPixels+3584
        dc.w $5040,7
BBZ_AnimationLevel2:
        dc.l BBZ_Anim2_0,BBZ_Anim2_1,BBZ_Anim2_2,BBZ_Anim2_3
BBZ_Anim2_0: dc.w 3
        dc.b 4,4,4,0
        dc.l BBZ_Anim2_0_Frame0,BBZ_Anim2_0_Frame1,BBZ_Anim2_0_Frame2
BBZ_Anim2_0_Frame0: dc.w 0
        dc.l BBZ_AnimationPixels+0
        dc.w $4EE0,23
BBZ_Anim2_0_Frame1: dc.w 0
        dc.l BBZ_AnimationPixels+768
        dc.w $4EE0,23
BBZ_Anim2_0_Frame2: dc.w 0
        dc.l BBZ_AnimationPixels+1536
        dc.w $4EE0,23
BBZ_Anim2_1: dc.w 3
        dc.b 120,5,3,0
        dc.l BBZ_Anim2_1_Frame0,BBZ_Anim2_1_Frame1,BBZ_Anim2_1_Frame2
BBZ_Anim2_1_Frame0: dc.w 0
        dc.l BBZ_AnimationPixels+2304
        dc.w $52E0,3
BBZ_Anim2_1_Frame1: dc.w 0
        dc.l BBZ_AnimationPixels+2432
        dc.w $52E0,3
BBZ_Anim2_1_Frame2: dc.w 0
        dc.l BBZ_AnimationPixels+2560
        dc.w $52E0,3
BBZ_Anim2_2: dc.w 4
        dc.b 5,5,5,5
        dc.l BBZ_Anim2_2_Frame0,BBZ_Anim2_2_Frame1,BBZ_Anim2_2_Frame2,BBZ_Anim2_2_Frame1
BBZ_Anim2_2_Frame0: dc.w 0
        dc.l BBZ_AnimationPixels+2688
        dc.w $5360,3
BBZ_Anim2_2_Frame1: dc.w 0
        dc.l BBZ_AnimationPixels+2816
        dc.w $5360,3
BBZ_Anim2_2_Frame2: dc.w 0
        dc.l BBZ_AnimationPixels+2944
        dc.w $5360,3
BBZ_Anim2_3: dc.w 4
        dc.b 40,5,40,5
        dc.l BBZ_Anim2_3_Frame0,BBZ_Anim2_3_Frame1,BBZ_Anim2_3_Frame2,BBZ_Anim2_3_Frame1
BBZ_Anim2_3_Frame0: dc.w 0
        dc.l BBZ_AnimationPixels+3072
        dc.w $51E0,7
BBZ_Anim2_3_Frame1: dc.w 0
        dc.l BBZ_AnimationPixels+3328
        dc.w $51E0,7
BBZ_Anim2_3_Frame2: dc.w 0
        dc.l BBZ_AnimationPixels+3584
        dc.w $51E0,7
BBZ_AnimationLevel3:
        dc.l BBZ_Anim3_0,BBZ_Anim3_1,BBZ_Anim3_2,BBZ_Anim3_3
BBZ_Anim3_0: dc.w 3
        dc.b 4,4,4,0
        dc.l BBZ_Anim3_0_Frame0,BBZ_Anim3_0_Frame1,BBZ_Anim3_0_Frame2
BBZ_Anim3_0_Frame0: dc.w -1
BBZ_Anim3_0_Frame1: dc.w -1
BBZ_Anim3_0_Frame2: dc.w -1
BBZ_Anim3_1: dc.w 3
        dc.b 120,5,3,0
        dc.l BBZ_Anim3_1_Frame0,BBZ_Anim3_1_Frame1,BBZ_Anim3_1_Frame2
BBZ_Anim3_1_Frame0: dc.w 0
        dc.l BBZ_AnimationPixels+2304
        dc.w $47E0,3
BBZ_Anim3_1_Frame1: dc.w 0
        dc.l BBZ_AnimationPixels+2432
        dc.w $47E0,3
BBZ_Anim3_1_Frame2: dc.w 0
        dc.l BBZ_AnimationPixels+2560
        dc.w $47E0,3
BBZ_Anim3_2: dc.w 4
        dc.b 5,5,5,5
        dc.l BBZ_Anim3_2_Frame0,BBZ_Anim3_2_Frame1,BBZ_Anim3_2_Frame2,BBZ_Anim3_2_Frame1
BBZ_Anim3_2_Frame0: dc.w 0
        dc.l BBZ_AnimationPixels+2688
        dc.w $4860,3
BBZ_Anim3_2_Frame1: dc.w 0
        dc.l BBZ_AnimationPixels+2816
        dc.w $4860,3
BBZ_Anim3_2_Frame2: dc.w 0
        dc.l BBZ_AnimationPixels+2944
        dc.w $4860,3
BBZ_Anim3_3: dc.w 4
        dc.b 40,5,40,5
        dc.l BBZ_Anim3_3_Frame0,BBZ_Anim3_3_Frame1,BBZ_Anim3_3_Frame2,BBZ_Anim3_3_Frame1
BBZ_Anim3_3_Frame0: dc.w 0
        dc.l BBZ_AnimationPixels+3072
        dc.w $46E0,7
BBZ_Anim3_3_Frame1: dc.w 0
        dc.l BBZ_AnimationPixels+3328
        dc.w $46E0,7
BBZ_Anim3_3_Frame2: dc.w 0
        dc.l BBZ_AnimationPixels+3584
        dc.w $46E0,7
BBZ_AnimationLevel4:
        dc.l BBZ_Anim4_0,BBZ_Anim4_1,BBZ_Anim4_2,BBZ_Anim4_3
BBZ_Anim4_0: dc.w 3
        dc.b 4,4,4,0
        dc.l BBZ_Anim4_0_Frame0,BBZ_Anim4_0_Frame1,BBZ_Anim4_0_Frame2
BBZ_Anim4_0_Frame0: dc.w -1
BBZ_Anim4_0_Frame1: dc.w -1
BBZ_Anim4_0_Frame2: dc.w -1
BBZ_Anim4_1: dc.w 3
        dc.b 120,5,3,0
        dc.l BBZ_Anim4_1_Frame0,BBZ_Anim4_1_Frame1,BBZ_Anim4_1_Frame2
BBZ_Anim4_1_Frame0: dc.w 0
        dc.l BBZ_AnimationPixels+2304
        dc.w $4FA0,3
BBZ_Anim4_1_Frame1: dc.w 0
        dc.l BBZ_AnimationPixels+2432
        dc.w $4FA0,3
BBZ_Anim4_1_Frame2: dc.w 0
        dc.l BBZ_AnimationPixels+2560
        dc.w $4FA0,3
BBZ_Anim4_2: dc.w 4
        dc.b 5,5,5,5
        dc.l BBZ_Anim4_2_Frame0,BBZ_Anim4_2_Frame1,BBZ_Anim4_2_Frame2,BBZ_Anim4_2_Frame1
BBZ_Anim4_2_Frame0: dc.w 0
        dc.l BBZ_AnimationPixels+2688
        dc.w $5020,3
BBZ_Anim4_2_Frame1: dc.w 0
        dc.l BBZ_AnimationPixels+2816
        dc.w $5020,3
BBZ_Anim4_2_Frame2: dc.w 0
        dc.l BBZ_AnimationPixels+2944
        dc.w $5020,3
BBZ_Anim4_3: dc.w 4
        dc.b 40,5,40,5
        dc.l BBZ_Anim4_3_Frame0,BBZ_Anim4_3_Frame1,BBZ_Anim4_3_Frame2,BBZ_Anim4_3_Frame1
BBZ_Anim4_3_Frame0: dc.w 0
        dc.l BBZ_AnimationPixels+3072
        dc.w $4EA0,7
BBZ_Anim4_3_Frame1: dc.w 0
        dc.l BBZ_AnimationPixels+3328
        dc.w $4EA0,7
BBZ_Anim4_3_Frame2: dc.w 0
        dc.l BBZ_AnimationPixels+3584
        dc.w $4EA0,7
BBZ_AnimationLevel5:
        dc.l BBZ_Anim5_0,BBZ_Anim5_1,BBZ_Anim5_2,BBZ_Anim5_3
BBZ_Anim5_0: dc.w 3
        dc.b 4,4,4,0
        dc.l BBZ_Anim5_0_Frame0,BBZ_Anim5_0_Frame1,BBZ_Anim5_0_Frame2
BBZ_Anim5_0_Frame0: dc.w -1
BBZ_Anim5_0_Frame1: dc.w -1
BBZ_Anim5_0_Frame2: dc.w -1
BBZ_Anim5_1: dc.w 3
        dc.b 120,5,3,0
        dc.l BBZ_Anim5_1_Frame0,BBZ_Anim5_1_Frame1,BBZ_Anim5_1_Frame2
BBZ_Anim5_1_Frame0: dc.w 0
        dc.l BBZ_AnimationPixels+2304
        dc.w $4AA0,3
BBZ_Anim5_1_Frame1: dc.w 0
        dc.l BBZ_AnimationPixels+2432
        dc.w $4AA0,3
BBZ_Anim5_1_Frame2: dc.w 0
        dc.l BBZ_AnimationPixels+2560
        dc.w $4AA0,3
BBZ_Anim5_2: dc.w 4
        dc.b 5,5,5,5
        dc.l BBZ_Anim5_2_Frame0,BBZ_Anim5_2_Frame1,BBZ_Anim5_2_Frame2,BBZ_Anim5_2_Frame1
BBZ_Anim5_2_Frame0: dc.w 0
        dc.l BBZ_AnimationPixels+2688
        dc.w $4B20,3
BBZ_Anim5_2_Frame1: dc.w 0
        dc.l BBZ_AnimationPixels+2816
        dc.w $4B20,3
BBZ_Anim5_2_Frame2: dc.w 0
        dc.l BBZ_AnimationPixels+2944
        dc.w $4B20,3
BBZ_Anim5_3: dc.w 4
        dc.b 40,5,40,5
        dc.l BBZ_Anim5_3_Frame0,BBZ_Anim5_3_Frame1,BBZ_Anim5_3_Frame2,BBZ_Anim5_3_Frame1
BBZ_Anim5_3_Frame0: dc.w 0
        dc.l BBZ_AnimationPixels+3072
        dc.w $49A0,7
BBZ_Anim5_3_Frame1: dc.w 0
        dc.l BBZ_AnimationPixels+3328
        dc.w $49A0,7
BBZ_Anim5_3_Frame2: dc.w 0
        dc.l BBZ_AnimationPixels+3584
        dc.w $49A0,7
