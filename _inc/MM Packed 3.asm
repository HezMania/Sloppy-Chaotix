; Derived MM native resource packing. Regenerate with build_mm_archive_packing.py.
        if *<>$171500
        inform 3,"MM Packed 3 start changed"
        endc
MM3_MD_Chunks: incbin "artunc/MM3-MD Runtime Chunks.bin"
        even
        even
MM4_MD_Chunks: incbin "artunc/MM4-MD Runtime Chunks.bin"
        even
        even
MM5_MD_Chunks: incbin "artunc/MM5-MD Runtime Chunks.bin"
        even
        even
MM2_MD_Chunks: incbin "artunc/MM2-MD Runtime Chunks.bin"
        even
        even
MM1_MD_Chunks: incbin "artunc/MM1-MD Runtime Chunks.bin"
        even
        even
MM3_MD_Art: incbin "artnem/MM3-MD Runtime Terrain.bin"
        even
        even
MM_Objects3_0: incbin "objpos/mm3-morning.bin"
        even
        even
MM_Objects5_2: incbin "objpos/mm5-sunset.bin"
        even
        even
MM2_MD_Background0: dc.w 16
        incbin "artunc/MM2-MD Runtime Background 0.bin"
        even
        even
MM_AnimationSet0: dc.w 5
        dc.l MM_Animation0,MM_Animation1,MM_Animation2,MM_Animation3
        dc.l MM_Animation4
        even
MM_Packed3End:
        if *>$180000
        inform 3,"MM Packed 3 exceeds audited ROM hole"
        endc
