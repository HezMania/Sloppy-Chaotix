; Generated original Marina Madness native scenery.
MM_AtlasLow0: incbin "artunc/MM Scenery/MM_AtlasLow0.bin"
        even
MM_AtlasHigh1: incbin "artunc/MM Scenery/MM_AtlasHigh1.bin"
        even
MM_AtlasInfo: dc.l MM_AtlasLow0,MM_AtlasHigh1
        dc.w 3072,2880
MM_PaletteFrames2: incbin "artunc/MM Scenery/MM_PaletteFrames2.bin"
        even
MM_Cycles009B930A: dc.w 1
        dc.w 34
        dc.l MM_PaletteFrames2
MM_PaletteFrames3: incbin "artunc/MM Scenery/MM_PaletteFrames3.bin"
        even
MM_PaletteFrames4: incbin "artunc/MM Scenery/MM_PaletteFrames4.bin"
        even
MM_PaletteFrames5: incbin "artunc/MM Scenery/MM_PaletteFrames5.bin"
        even
MM_PaletteFrames6: incbin "artunc/MM Scenery/MM_PaletteFrames6.bin"
        even
MM_Cycles009B9D5A: dc.w 4
        dc.w 6
        dc.l MM_PaletteFrames3
        dc.w 58
        dc.l MM_PaletteFrames4
        dc.w 60
        dc.l MM_PaletteFrames5
        dc.w 62
        dc.l MM_PaletteFrames6
MM_TransferPaletteProgram: dc.l MM_Cycles009B930A
MM_ShipScript7: incbin "artunc/MM Scenery/MM_ShipScript7.bin"
        even
MM_ShipScript8: incbin "artunc/MM Scenery/MM_ShipScript8.bin"
        even
MM_ShipScript9: incbin "artunc/MM Scenery/MM_ShipScript9.bin"
        even
MM_ShipScript10: incbin "artunc/MM Scenery/MM_ShipScript10.bin"
        even
MM_Animation0_0: dc.w 6,1
        dc.w $93C0,$9400,$9500,$96C8,$977F,$4020,$0080
MM_Animation0_1: dc.w 6,1
        dc.w $93C0,$9400,$9520,$96C8,$977F,$4020,$0080
MM_Animation0_2: dc.w 6,1
        dc.w $93C0,$9400,$9540,$96C8,$977F,$4020,$0080
MM_Animation0_3: dc.w 6,1
        dc.w $93C0,$9400,$9560,$96C8,$977F,$4020,$0080
MM_Animation0_4: dc.w 6,1
        dc.w $93C0,$9400,$9580,$96C8,$977F,$4020,$0080
MM_Animation0_5: dc.w 6,1
        dc.w $93C0,$9400,$95A0,$96C8,$977F,$4020,$0080
MM_Animation0: dc.w 6
        dc.l MM_Animation0_0,MM_Animation0_1,MM_Animation0_2,MM_Animation0_3,MM_Animation0_4,MM_Animation0_5
MM_Animation1_0: dc.w 2,1
        dc.w $9380,$9400,$9560,$96C9,$977F,$41A0,$0080
MM_Animation1_1: dc.w 2,1
        dc.w $9380,$9400,$95E0,$96C9,$977F,$41A0,$0080
MM_Animation1_2: dc.w 2,1
        dc.w $9380,$9400,$9560,$96CA,$977F,$41A0,$0080
MM_Animation1: dc.w 3
        dc.l MM_Animation1_0,MM_Animation1_1,MM_Animation1_2
MM_Animation2_0: dc.w 5,1
        dc.w $9310,$9400,$95E0,$96CA,$977F,$4460,$0080
MM_Animation2_1: dc.w 5,1
        dc.w $9310,$9400,$95F0,$96CA,$977F,$4460,$0080
MM_Animation2_2: dc.w 5,1
        dc.w $9310,$9400,$9500,$96CB,$977F,$4460,$0080
MM_Animation2: dc.w 3
        dc.l MM_Animation2_0,MM_Animation2_1,MM_Animation2_2
MM_Animation3_0: dc.w 5,1
        dc.w $9320,$9400,$9510,$96CB,$977F,$4480,$0080
MM_Animation3_1: dc.w 5,1
        dc.w $9320,$9400,$9530,$96CB,$977F,$4480,$0080
MM_Animation3_2: dc.w 5,1
        dc.w $9320,$9400,$9550,$96CB,$977F,$4480,$0080
MM_Animation3: dc.w 3
        dc.l MM_Animation3_0,MM_Animation3_1,MM_Animation3_2
MM_Animation4_0: dc.w 2,1
        dc.w $93B0,$9400,$9590,$96DB,$977F,$44C0,$0080
MM_Animation4_1: dc.w 2,1
        dc.w $93B0,$9400,$9540,$96DC,$977F,$44C0,$0080
MM_Animation4_2: dc.w 2,1
        dc.w $93B0,$9400,$95F0,$96DC,$977F,$44C0,$0080
MM_Animation4: dc.w 3
        dc.l MM_Animation4_0,MM_Animation4_1,MM_Animation4_2
MM_Animation5_0: dc.w 2,1
        dc.w $93E0,$9400,$9570,$96CB,$977F,$42A0,$0080
MM_Animation5_1: dc.w 2,1
        dc.w $93E0,$9400,$9550,$96CC,$977F,$42A0,$0080
MM_Animation5_2: dc.w 2,2
        dc.w $93D0,$9400,$9530,$96CD,$977F,$42A0,$0080
        dc.w $9310,$9400,$9500,$96D8,$977F,$4440,$0080
MM_Animation5_3: dc.w 2,1
        dc.w $93E0,$9400,$9510,$96D8,$977F,$42A0,$0080
MM_Animation5_4: dc.w 2,1
        dc.w $93E0,$9400,$95F0,$96D8,$977F,$42A0,$0080
MM_Animation5_5: dc.w 2,1
        dc.w $93E0,$9400,$95D0,$96D9,$977F,$42A0,$0080
MM_Animation5_6: dc.w 2,1
        dc.w $93E0,$9400,$95B0,$96DA,$977F,$42A0,$0080
MM_Animation5: dc.w 7
        dc.l MM_Animation5_0,MM_Animation5_1,MM_Animation5_2,MM_Animation5_3,MM_Animation5_4,MM_Animation5_5,MM_Animation5_6
MM_AnimationSet0: dc.w 5
        dc.l MM_Animation0,MM_Animation1,MM_Animation2,MM_Animation3,MM_Animation4
MM_AnimationSet1: dc.w 6
        dc.l MM_Animation0,MM_Animation1,MM_Animation2,MM_Animation3,MM_Animation5,MM_Animation4
MM_SceneryRecords:
        dc.l MM_ShipScript7,MM_AnimationSet0
        dc.w 0,1664,3776,0,1920,0,0,1664
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript7,MM_AnimationSet0
        dc.w 0,1664,3776,0,1920,0,0,1664
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript7,MM_AnimationSet0
        dc.w 0,1664,3776,0,1920,0,0,1664
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript7,MM_AnimationSet0
        dc.w 0,1664,3776,0,1920,0,0,1664
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript8,MM_AnimationSet1
        dc.w 0,1408,3776,0,1792,0,0,1408
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript8,MM_AnimationSet1
        dc.w 0,1408,3776,0,1792,0,0,1408
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript8,MM_AnimationSet1
        dc.w 0,1408,3776,0,1792,0,0,1408
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript8,MM_AnimationSet1
        dc.w 0,1408,3776,0,1792,0,0,1408
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript9,MM_AnimationSet1
        dc.w 0,1024,3776,0,1792,0,0,1024
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript9,MM_AnimationSet1
        dc.w 0,1024,3776,0,1792,0,0,1024
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript9,MM_AnimationSet1
        dc.w 0,1024,3776,0,1792,0,0,1024
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript9,MM_AnimationSet1
        dc.w 0,1024,3776,0,1792,0,0,1024
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript10,MM_AnimationSet1
        dc.w 0,640,3776,0,1792,0,0,640
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript10,MM_AnimationSet1
        dc.w 0,640,3776,0,1792,0,0,640
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript10,MM_AnimationSet1
        dc.w 0,640,3776,0,1792,0,0,640
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript10,MM_AnimationSet1
        dc.w 0,640,3776,0,1792,0,0,640
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript9,MM_AnimationSet1
        dc.w 0,256,3776,0,1792,0,0,256
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript9,MM_AnimationSet1
        dc.w 0,256,3776,0,1792,0,0,256
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript9,MM_AnimationSet1
        dc.w 0,256,3776,0,1792,0,0,256
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript9,MM_AnimationSet1
        dc.w 0,256,3776,0,1792,0,0,256
        dc.l MM_Cycles009B9D5A,0
