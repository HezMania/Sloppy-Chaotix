; Derived MM native resource packing. Regenerate with build_mm_archive_packing.py.
        if *<>$3ECE00
        inform 3,"MM Packed 6 start changed"
        endc
CB_Bank_ssz: incbin "32x/generated/boss-ssz-object-bank-packed.bin"
        even
MM1_MD_Regions: incbin "artunc/MM1-MD Packed Regions.bin"
        even
        even
MM_Pal1_0: incbin "palette/Marina Madness 1 Morning.bin"
        even
        even
MM_ShipScript7: incbin "artunc/MM Scenery/MM_ShipScript7.bin"
        even
        even
MM_Packed6End:
        if *>$3F8000
        inform 3,"MM Packed 6 exceeds audited ROM hole"
        endc
