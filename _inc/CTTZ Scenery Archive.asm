; Generated CTTZ scenery; normal build never reads reference ROM.
CTTZ_Atlas0: incbin "artunc/CTTZ Scenery/CTTZ_Atlas0.bin"
        even
CTTZ_AtlasSource: dc.l CTTZ_Atlas0
CTTZ_PaletteFrames1: incbin "artunc/CTTZ Scenery/CTTZ_PaletteFrames1.bin"
        even
CTTZ_PaletteFrames2: incbin "artunc/CTTZ Scenery/CTTZ_PaletteFrames2.bin"
        even
CTTZ_Palette009B9C4C: dc.w 2
        dc.w 30
        dc.l CTTZ_PaletteFrames1
        dc.w 62
        dc.l CTTZ_PaletteFrames2
CTTZ_PaletteFrames3: incbin "artunc/CTTZ Scenery/CTTZ_PaletteFrames3.bin"
        even
CTTZ_PaletteFrames4: incbin "artunc/CTTZ Scenery/CTTZ_PaletteFrames4.bin"
        even
CTTZ_PaletteFrames5: incbin "artunc/CTTZ Scenery/CTTZ_PaletteFrames5.bin"
        even
CTTZ_Palette009B9BCC: dc.w 3
        dc.w 48
        dc.l CTTZ_PaletteFrames3
        dc.w 50
        dc.l CTTZ_PaletteFrames4
        dc.w 52
        dc.l CTTZ_PaletteFrames5
CTTZ_Palette009B9C0C: dc.w 3
        dc.w 48
        dc.l CTTZ_PaletteFrames3
        dc.w 50
        dc.l CTTZ_PaletteFrames5
        dc.w 52
        dc.l CTTZ_PaletteFrames4
CTTZ_Raster6: incbin "artunc/CTTZ Scenery/CTTZ_Raster6.bin"
        even
CTTZ_AnimationPose7: incbin "artunc/CTTZ Scenery/CTTZ_AnimationPose7.bin"
        even
CTTZ_AnimationPose8: incbin "artunc/CTTZ Scenery/CTTZ_AnimationPose8.bin"
        even
CTTZ_AnimationPose9: incbin "artunc/CTTZ Scenery/CTTZ_AnimationPose9.bin"
        even
CTTZ_AnimationPose10: incbin "artunc/CTTZ Scenery/CTTZ_AnimationPose10.bin"
        even
CTTZ_AnimationSet0: dc.l CTTZ_AnimationPose7,CTTZ_AnimationPose8,CTTZ_AnimationPose9,CTTZ_AnimationPose10
CTTZ_AnimationSet1: dc.l CTTZ_AnimationPose7,CTTZ_AnimationPose8,CTTZ_AnimationPose9,CTTZ_AnimationPose10
CTTZ_AnimationSet2: dc.l CTTZ_AnimationPose7,CTTZ_AnimationPose8,CTTZ_AnimationPose9,CTTZ_AnimationPose10
CTTZ_Raster11: incbin "artunc/CTTZ Scenery/CTTZ_Raster11.bin"
        even
CTTZ_AnimationSet3: dc.l CTTZ_AnimationPose7,CTTZ_AnimationPose8,CTTZ_AnimationPose9,CTTZ_AnimationPose10
CTTZ_AnimationSet4: dc.l CTTZ_AnimationPose7,CTTZ_AnimationPose8,CTTZ_AnimationPose9,CTTZ_AnimationPose10
CTTZ_AnimationSet5: dc.l CTTZ_AnimationPose7,CTTZ_AnimationPose8,CTTZ_AnimationPose9,CTTZ_AnimationPose10
CTTZ_AnimationSet6: dc.l CTTZ_AnimationPose7,CTTZ_AnimationPose8,CTTZ_AnimationPose9,CTTZ_AnimationPose10
CTTZ_AnimationSet7: dc.l CTTZ_AnimationPose7,CTTZ_AnimationPose8,CTTZ_AnimationPose9,CTTZ_AnimationPose10
CTTZ_Raster12: incbin "artunc/CTTZ Scenery/CTTZ_Raster12.bin"
        even
CTTZ_AnimationSet8: dc.l CTTZ_AnimationPose7,CTTZ_AnimationPose8,CTTZ_AnimationPose9,CTTZ_AnimationPose10
CTTZ_AnimationSet9: dc.l CTTZ_AnimationPose7,CTTZ_AnimationPose8,CTTZ_AnimationPose9,CTTZ_AnimationPose10
CTTZ_AnimationSet10: dc.l CTTZ_AnimationPose7,CTTZ_AnimationPose8,CTTZ_AnimationPose9,CTTZ_AnimationPose10
CTTZ_Raster13: incbin "artunc/CTTZ Scenery/CTTZ_Raster13.bin"
        even
CTTZ_AnimationSet11: dc.l CTTZ_AnimationPose7,CTTZ_AnimationPose8,CTTZ_AnimationPose9,CTTZ_AnimationPose10
CTTZ_AnimationSet12: dc.l CTTZ_AnimationPose7,CTTZ_AnimationPose8,CTTZ_AnimationPose9,CTTZ_AnimationPose10
CTTZ_AnimationSet13: dc.l CTTZ_AnimationPose7,CTTZ_AnimationPose8,CTTZ_AnimationPose9,CTTZ_AnimationPose10
CTTZ_AnimationSet14: dc.l CTTZ_AnimationPose7,CTTZ_AnimationPose8,CTTZ_AnimationPose9,CTTZ_AnimationPose10
CTTZ_AnimationSet15: dc.l CTTZ_AnimationPose7,CTTZ_AnimationPose8,CTTZ_AnimationPose9,CTTZ_AnimationPose10
CTTZ_Raster14: incbin "artunc/CTTZ Scenery/CTTZ_Raster14.bin"
        even
CTTZ_AnimationSet16: dc.l CTTZ_AnimationPose7,CTTZ_AnimationPose8,CTTZ_AnimationPose9,CTTZ_AnimationPose10
CTTZ_AnimationSet17: dc.l CTTZ_AnimationPose7,CTTZ_AnimationPose8,CTTZ_AnimationPose9,CTTZ_AnimationPose10
CTTZ_AnimationSet18: dc.l CTTZ_AnimationPose7,CTTZ_AnimationPose8,CTTZ_AnimationPose9,CTTZ_AnimationPose10
CTTZ_Raster15: incbin "artunc/CTTZ Scenery/CTTZ_Raster15.bin"
        even
CTTZ_AnimationSet19: dc.l CTTZ_AnimationPose7,CTTZ_AnimationPose8,CTTZ_AnimationPose9,CTTZ_AnimationPose10
CTTZ_RasterFine16: incbin "artunc/CTTZ Scenery/CTTZ_RasterFine16.bin"
        even
CTTZ_RasterFine: equ CTTZ_RasterFine16
CTTZ_SceneryRecords:
        dc.w 0,607,768,64,3040,0,0,0
        dc.l CTTZ_Raster6,CTTZ_Palette009B9C4C,CTTZ_Palette009B9BCC,CTTZ_Palette009B9C0C,CTTZ_AnimationSet0
        dc.l 0,0,0,0,0,0,0
        dc.w 0,607,768,64,3040,0,0,0
        dc.l CTTZ_Raster6,CTTZ_Palette009B9C4C,CTTZ_Palette009B9BCC,CTTZ_Palette009B9C0C,CTTZ_AnimationSet1
        dc.l 0,0,0,0,0,0,0
        dc.w 0,607,768,64,3040,0,0,0
        dc.l CTTZ_Raster6,CTTZ_Palette009B9C4C,CTTZ_Palette009B9BCC,CTTZ_Palette009B9C0C,CTTZ_AnimationSet2
        dc.l 0,0,0,0,0,0,0
        dc.w 0,607,768,64,3040,0,0,0
        dc.l CTTZ_Raster11,CTTZ_Palette009B9C4C,CTTZ_Palette009B9BCC,CTTZ_Palette009B9C0C,CTTZ_AnimationSet3
        dc.l 0,0,0,0,0,0,0
        dc.w 0,607,768,64,3040,0,0,0
        dc.l CTTZ_Raster6,CTTZ_Palette009B9C4C,CTTZ_Palette009B9BCC,CTTZ_Palette009B9C0C,CTTZ_AnimationSet4
        dc.l 0,0,0,0,0,0,0
        dc.w 0,607,768,64,3040,0,0,0
        dc.l CTTZ_Raster6,CTTZ_Palette009B9C4C,CTTZ_Palette009B9BCC,CTTZ_Palette009B9C0C,CTTZ_AnimationSet5
        dc.l 0,0,0,0,0,0,0
        dc.w 0,607,768,64,3040,0,0,0
        dc.l CTTZ_Raster6,CTTZ_Palette009B9C4C,CTTZ_Palette009B9BCC,CTTZ_Palette009B9C0C,CTTZ_AnimationSet6
        dc.l 0,0,0,0,0,0,0
        dc.w 0,607,768,64,3040,0,0,0
        dc.l CTTZ_Raster11,CTTZ_Palette009B9C4C,CTTZ_Palette009B9BCC,CTTZ_Palette009B9C0C,CTTZ_AnimationSet7
        dc.l 0,0,0,0,0,0,0
        dc.w 0,607,768,64,3040,0,0,0
        dc.l CTTZ_Raster12,CTTZ_Palette009B9C4C,CTTZ_Palette009B9BCC,CTTZ_Palette009B9C0C,CTTZ_AnimationSet8
        dc.l 0,0,0,0,0,0,0
        dc.w 0,607,768,64,3040,0,0,0
        dc.l CTTZ_Raster12,CTTZ_Palette009B9C4C,CTTZ_Palette009B9BCC,CTTZ_Palette009B9C0C,CTTZ_AnimationSet9
        dc.l 0,0,0,0,0,0,0
        dc.w 0,607,768,64,3040,0,0,0
        dc.l CTTZ_Raster12,CTTZ_Palette009B9C4C,CTTZ_Palette009B9BCC,CTTZ_Palette009B9C0C,CTTZ_AnimationSet10
        dc.l 0,0,0,0,0,0,0
        dc.w 0,607,768,64,3040,0,0,0
        dc.l CTTZ_Raster13,CTTZ_Palette009B9C4C,CTTZ_Palette009B9BCC,CTTZ_Palette009B9C0C,CTTZ_AnimationSet11
        dc.l 0,0,0,0,0,0,0
        dc.w 0,607,768,64,3040,0,0,0
        dc.l CTTZ_Raster12,CTTZ_Palette009B9C4C,CTTZ_Palette009B9BCC,CTTZ_Palette009B9C0C,CTTZ_AnimationSet12
        dc.l 0,0,0,0,0,0,0
        dc.w 0,607,768,64,3040,0,0,0
        dc.l CTTZ_Raster12,CTTZ_Palette009B9C4C,CTTZ_Palette009B9BCC,CTTZ_Palette009B9C0C,CTTZ_AnimationSet13
        dc.l 0,0,0,0,0,0,0
        dc.w 0,607,768,64,3040,0,0,0
        dc.l CTTZ_Raster12,CTTZ_Palette009B9C4C,CTTZ_Palette009B9BCC,CTTZ_Palette009B9C0C,CTTZ_AnimationSet14
        dc.l 0,0,0,0,0,0,0
        dc.w 0,607,768,64,3040,0,0,0
        dc.l CTTZ_Raster13,CTTZ_Palette009B9C4C,CTTZ_Palette009B9BCC,CTTZ_Palette009B9C0C,CTTZ_AnimationSet15
        dc.l 0,0,0,0,0,0,0
        dc.w 0,607,768,64,3040,0,0,0
        dc.l CTTZ_Raster14,CTTZ_Palette009B9C4C,CTTZ_Palette009B9BCC,CTTZ_Palette009B9C0C,CTTZ_AnimationSet16
        dc.l 0,0,0,0,0,0,0
        dc.w 0,607,768,64,3040,0,0,0
        dc.l CTTZ_Raster14,CTTZ_Palette009B9C4C,CTTZ_Palette009B9BCC,CTTZ_Palette009B9C0C,CTTZ_AnimationSet17
        dc.l 0,0,0,0,0,0,0
        dc.w 0,607,768,64,3040,0,0,0
        dc.l CTTZ_Raster14,CTTZ_Palette009B9C4C,CTTZ_Palette009B9BCC,CTTZ_Palette009B9C0C,CTTZ_AnimationSet18
        dc.l 0,0,0,0,0,0,0
        dc.w 0,607,768,64,3040,0,0,0
        dc.l CTTZ_Raster15,CTTZ_Palette009B9C4C,CTTZ_Palette009B9BCC,CTTZ_Palette009B9C0C,CTTZ_AnimationSet19
        dc.l 0,0,0,0,0,0,0
