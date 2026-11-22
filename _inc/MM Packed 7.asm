; Derived MM native resource packing. Regenerate with build_mm_archive_packing.py.
        if *<>$0F8000
        inform 3,"MM Packed 7 start changed"
        endc
MM_SharedArt: incbin "artnem/MM Shared Terrain.bin"
        even
        even
MM5_MD_Art: incbin "artnem/MM5-MD Runtime Terrain.bin"
        even
        even
MM_Objects4_3: incbin "objpos/mm4-night.bin"
        even
        even
MM3_MD_Layout: incbin "artunc/MM3-MD Packed Layout.bin"
        even
        even
MM2_MD_Layout: incbin "artunc/MM2-MD Packed Layout.bin"
        even
        even
MM_Objects5_3: incbin "objpos/mm5-night.bin"
        even
        even
MM_Objects5_0: incbin "objpos/mm5-morning.bin"
        even
        even
MM_Objects5_1: incbin "objpos/mm5-day.bin"
        even
        even
MM_Pal1_0: incbin "palette/Marina Madness 1 Morning.bin"
        even
        even
MM_PaletteFrames4: incbin "artunc/MM Scenery/MM_PaletteFrames4.bin"
        even
        even
MM_Animation0: dc.w 6
        dc.l MM_Animation0_0,MM_Animation0_1,MM_Animation0_2,MM_Animation0_3
        dc.l MM_Animation0_4,MM_Animation0_5
        even
MM_Packed7End:
        if *>$100000
        inform 3,"MM Packed 7 exceeds audited ROM hole"
        endc
