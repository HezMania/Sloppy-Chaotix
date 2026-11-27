; Derived MM native resource packing. Regenerate with build_mm_archive_packing.py.
        if *<>$1F3F5C
        inform 3,"MM Packed 4 start changed"
        endc
CB_Bank_aa: incbin "32x/generated/boss-aa-object-bank-packed.bin"
        even
MM_Objects3_1: incbin "objpos/mm3-day.bin"
        even
        even
MM_Objects4_2: incbin "objpos/mm4-sunset.bin"
        even
        even
MM2_MD_Regions: incbin "artunc/MM2-MD Packed Regions.bin"
        even
        even
MM_Pal1_2: incbin "palette/Marina Madness 1 Evening.bin"
        even
        even
MM_PaletteFrames5: incbin "artunc/MM Scenery/MM_PaletteFrames5.bin"
        even
        even
MM_PaletteFrames6: incbin "artunc/MM Scenery/MM_PaletteFrames6.bin"
        even
        even
MM_Cycles009B930A: dc.w 1
        dc.w 34
        dc.l MM_PaletteFrames2
        even
MM_Packed4End:
        if *>$200000
        inform 3,"MM Packed 4 exceeds audited ROM hole"
        endc
