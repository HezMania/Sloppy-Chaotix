; Derived MM native resource packing. Regenerate with build_mm_archive_packing.py.
        if *<>$3D3B00
        inform 3,"MM Packed 5 start changed"
        endc
CB_Bank_bbz: incbin "32x/generated/boss-bbz-object-bank-packed.bin"
        even
MM_Objects3_3: incbin "objpos/mm3-night.bin"
        even
        even
MM1_MD_Layout: incbin "artunc/MM1-MD Packed Layout.bin"
        even
        even
MM4_MD_Layout: incbin "artunc/MM4-MD Packed Layout.bin"
        even
        even
MM_Objects2_2: incbin "objpos/mm2-sunset.bin"
        even
        even
MM_Objects3_2: incbin "objpos/mm3-sunset.bin"
        even
        even
MM_Objects2_3: incbin "objpos/mm2-night.bin"
        even
        even
MM_Objects2_0: incbin "objpos/mm2-morning.bin"
        even
        even
MM1_MD_Regions: incbin "artunc/MM1-MD Packed Regions.bin"
        even
        even
MM_ShipScript7: incbin "artunc/MM Scenery/MM_ShipScript7.bin"
        even
        even
MM_Packed5End:
        if *>$3E0000
        inform 3,"MM Packed 5 exceeds audited ROM hole"
        endc
