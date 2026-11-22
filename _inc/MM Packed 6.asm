; Derived MM native resource packing. Regenerate with build_mm_archive_packing.py.
        if *<>$3ECE00
        inform 3,"MM Packed 6 start changed"
        endc
CB_Bank_ssz: incbin "32x/generated/boss-ssz-object-bank-packed.bin"
        even
MM2_MD_Regions: incbin "artunc/MM2-MD Packed Regions.bin"
        even
        even
MM_ShipScript9: incbin "artunc/MM Scenery/MM_ShipScript9.bin"
        even
        even
MM_PaletteFrames3: incbin "artunc/MM Scenery/MM_PaletteFrames3.bin"
        even
        even
MM_Animation5: dc.w 7
        dc.l MM_Animation5_0,MM_Animation5_1,MM_Animation5_2,MM_Animation5_3
        dc.l MM_Animation5_4,MM_Animation5_5,MM_Animation5_6
        even
MM_AtlasInfo: dc.l MM_AtlasLow0,MM_AtlasHigh1
        dc.w 3072,2880
        even
MM_Packed6End:
        if *>$3F8000
        inform 3,"MM Packed 6 exceeds audited ROM hole"
        endc
