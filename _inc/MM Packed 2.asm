; Derived MM native resource packing. Regenerate with build_mm_archive_packing.py.
        if *<>$15B100
        inform 3,"MM Packed 2 start changed"
        endc
MM4_MD_Art: incbin "artnem/MM4-MD Runtime Terrain.bin"
        even
        even
MM_AtlasLow0: incbin "artunc/MM Scenery/MM_AtlasLow0.bin"
        even
        even
MM_AtlasHigh1: incbin "artunc/MM Scenery/MM_AtlasHigh1.bin"
        even
        even
MM_Pal2_0: incbin "palette/Marina Madness 2 Morning.bin"
        even
        even
MM_Pal2_1: incbin "palette/Marina Madness 2 Day.bin"
        even
        even
MM_Pal2_2: incbin "palette/Marina Madness 2 Evening.bin"
        even
        even
MM_ShipScript10: incbin "artunc/MM Scenery/MM_ShipScript10.bin"
        even
        even
MM_ShipScript8: incbin "artunc/MM Scenery/MM_ShipScript8.bin"
        even
        even
MM_Animation5_2: dc.w 2,2
        dc.w $93D0,$9400,$9530,$96CD
        dc.w $977F,$42A0,$0080
        dc.w $9310,$9400,$9500,$96D8
        dc.w $977F,$4440,$0080
        even
MM_Packed2End:
        if *>$160000
        inform 3,"MM Packed 2 exceeds audited ROM hole"
        endc
