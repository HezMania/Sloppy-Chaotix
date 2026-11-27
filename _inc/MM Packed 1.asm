; Derived MM native resource packing. Regenerate with build_mm_archive_packing.py.
        if *<>$0DF200
        inform 3,"MM Packed 1 start changed"
        endc
MM_SharedArtTiles: equ 547
MM1_MD_Blocks: equ 0 ; row archive supplies native terrain art
MM1_MD_Background1: equ MM1_MD_Background0
MM1_SN_Art: equ MM1_MD_Art
MM1_SN_Blocks: equ 0 ; row archive supplies native terrain art
MM1_SN_Chunks: equ MM1_MD_Chunks
MM1_SN_Layout: equ MM1_MD_Layout
MM1_SN_Regions: equ MM1_MD_Regions
MM1_SN_Primary: equ MM1_MD_Primary
MM1_SN_Secondary: equ MM1_MD_Secondary
MM1_SN_Background0: equ MM1_MD_Background0
MM1_SN_Background1: equ MM1_MD_Background0
MM2_MD_Blocks: equ 0 ; row archive supplies native terrain art
MM2_MD_Background1: equ MM2_MD_Background0
MM2_SN_Art: equ MM2_MD_Art
MM2_SN_Blocks: equ 0 ; row archive supplies native terrain art
MM2_SN_Chunks: equ MM2_MD_Chunks
MM2_SN_Layout: equ MM2_MD_Layout
MM2_SN_Regions: equ MM2_MD_Regions
MM2_SN_Primary: equ MM2_MD_Primary
MM2_SN_Secondary: equ MM2_MD_Secondary
MM2_SN_Background0: equ MM2_MD_Background0
MM2_SN_Background1: equ MM2_MD_Background0
MM3_MD_Blocks: equ 0 ; row archive supplies native terrain art
MM3_MD_Regions: equ MM2_MD_Regions
MM3_MD_Background1: equ MM3_MD_Background0
MM3_SN_Art: equ MM3_MD_Art
MM3_SN_Blocks: equ 0 ; row archive supplies native terrain art
MM3_SN_Chunks: equ MM3_MD_Chunks
MM3_SN_Layout: equ MM3_MD_Layout
MM3_SN_Regions: equ MM2_MD_Regions
MM3_SN_Primary: equ MM3_MD_Primary
MM3_SN_Secondary: equ MM3_MD_Secondary
MM3_SN_Background0: equ MM3_MD_Background0
MM3_SN_Background1: equ MM3_MD_Background0
MM4_MD_Blocks: equ 0 ; row archive supplies native terrain art
MM4_MD_Regions: equ MM2_MD_Regions
MM4_MD_Background1: equ MM4_MD_Background0
MM4_SN_Art: equ MM4_MD_Art
MM4_SN_Blocks: equ 0 ; row archive supplies native terrain art
MM4_SN_Chunks: equ MM4_MD_Chunks
MM4_SN_Layout: equ MM4_MD_Layout
MM4_SN_Regions: equ MM2_MD_Regions
MM4_SN_Primary: equ MM4_MD_Primary
MM4_SN_Secondary: equ MM4_MD_Secondary
MM4_SN_Background0: equ MM4_MD_Background0
MM4_SN_Background1: equ MM4_MD_Background0
MM5_MD_Blocks: equ 0 ; row archive supplies native terrain art
MM5_MD_Regions: equ MM2_MD_Regions
MM5_MD_Background1: equ MM5_MD_Background0
MM5_SN_Art: equ MM5_MD_Art
MM5_SN_Blocks: equ 0 ; row archive supplies native terrain art
MM5_SN_Chunks: equ MM5_MD_Chunks
MM5_SN_Layout: equ MM5_MD_Layout
MM5_SN_Regions: equ MM2_MD_Regions
MM5_SN_Primary: equ MM5_MD_Primary
MM5_SN_Secondary: equ MM5_MD_Secondary
MM5_SN_Background0: equ MM5_MD_Background0
MM5_SN_Background1: equ MM5_MD_Background0
MM_SharedRows: equ MM_DictChunk_0
        even
MM2_MD_Art: incbin "artnem/MM2-MD Runtime Terrain.bin"
        even
        even
MM1_MD_Art: incbin "artnem/MM1-MD Runtime Terrain.bin"
        even
        even
MM_Objects2_0: incbin "objpos/mm2-morning.bin"
        even
        even
MM_Objects4_0: incbin "objpos/mm4-morning.bin"
        even
        even
MM5_MD_Layout: incbin "artunc/MM5-MD Packed Layout.bin"
        even
        even
MM_Objects2_1: incbin "objpos/mm2-day.bin"
        even
        even
MM1_MD_Primary: incbin "collide/MM1-MD Primary.bin"
        even
        even
MM1_MD_Secondary: incbin "collide/MM1-MD Secondary.bin"
        even
        even
MM2_MD_Primary: incbin "collide/MM2-MD Primary.bin"
        even
        even
MM2_MD_Secondary: incbin "collide/MM2-MD Secondary.bin"
        even
        even
MM3_MD_Primary: incbin "collide/MM3-MD Primary.bin"
        even
        even
MM3_MD_Secondary: incbin "collide/MM3-MD Secondary.bin"
        even
        even
MM4_MD_Primary: incbin "collide/MM4-MD Primary.bin"
        even
        even
MM4_MD_Secondary: incbin "collide/MM4-MD Secondary.bin"
        even
        even
MM5_MD_Primary: incbin "collide/MM5-MD Primary.bin"
        even
        even
MM5_MD_Secondary: incbin "collide/MM5-MD Secondary.bin"
        even
        even
MM_Objects4_1: incbin "objpos/mm4-day.bin"
        even
        even
MM_Objects1_3: incbin "objpos/mm1-night.bin"
        even
        even
MM_Objects1_0: incbin "objpos/mm1-morning.bin"
        even
        even
MM_Objects1_1: incbin "objpos/mm1-day.bin"
        even
        even
MM4_MD_Rows:
        dc.l MM_DictChunk_0,MM_DictChunk_1,MM_DictChunk_249,MM_DictChunk_250
        dc.l MM_DictChunk_2,MM_DictChunk_17,MM_DictChunk_3,MM_DictChunk_251
        dc.l MM_DictChunk_252,MM_DictChunk_5,MM_DictChunk_6,MM_DictChunk_7
        dc.l MM_DictChunk_8,MM_DictChunk_9,MM_DictChunk_181,MM_DictChunk_10
        dc.l MM_DictChunk_253,MM_DictChunk_254,MM_DictChunk_255,MM_DictChunk_256
        dc.l MM_DictChunk_257,MM_DictChunk_258,MM_DictChunk_259,MM_DictChunk_260
        dc.l MM_DictChunk_39,MM_DictChunk_261,MM_DictChunk_262,MM_DictChunk_263
        dc.l MM_DictChunk_264,MM_DictChunk_265,MM_DictChunk_266,MM_DictChunk_267
        dc.l MM_DictChunk_268,MM_DictChunk_269,MM_DictChunk_270,MM_DictChunk_271
        dc.l MM_DictChunk_272,MM_DictChunk_273,MM_DictChunk_274,MM_DictChunk_275
        dc.l MM_DictChunk_276,MM_DictChunk_277,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_45,MM_DictChunk_46,MM_DictChunk_47,MM_DictChunk_48
        dc.l MM_DictChunk_141,MM_DictChunk_49,MM_DictChunk_278,MM_DictChunk_279
        dc.l MM_DictChunk_52,MM_DictChunk_53,MM_DictChunk_54,MM_DictChunk_145
        dc.l MM_DictChunk_55,MM_DictChunk_56,MM_DictChunk_280,MM_DictChunk_281
        dc.l MM_DictChunk_60,MM_DictChunk_61,MM_DictChunk_62,MM_DictChunk_282
        dc.l MM_DictChunk_65,MM_DictChunk_150,MM_DictChunk_283,MM_DictChunk_67
        dc.l MM_DictChunk_68,MM_DictChunk_152,MM_DictChunk_69,MM_DictChunk_284
        dc.l MM_DictChunk_70,MM_DictChunk_71,MM_DictChunk_73,MM_DictChunk_74
        dc.l MM_DictChunk_75,MM_DictChunk_76,MM_DictChunk_77,MM_DictChunk_78
        dc.l MM_DictChunk_79,MM_DictChunk_285,MM_DictChunk_286,MM_DictChunk_287
        dc.l MM_DictChunk_81,MM_DictChunk_157,MM_DictChunk_158,MM_DictChunk_82
        dc.l MM_DictChunk_83,MM_DictChunk_84,MM_DictChunk_85,MM_DictChunk_87
        dc.l MM_DictChunk_88,MM_DictChunk_224,MM_DictChunk_288,MM_DictChunk_289
        dc.l MM_DictChunk_290,MM_DictChunk_291,MM_DictChunk_292,MM_DictChunk_293
        dc.l MM_DictChunk_294,MM_DictChunk_295,MM_DictChunk_296,MM_DictChunk_297
        dc.l MM_DictChunk_298,MM_DictChunk_299,MM_DictChunk_300,MM_DictChunk_301
        dc.l MM_DictChunk_302,MM_DictChunk_303,MM_DictChunk_304,MM_DictChunk_305
        dc.l MM_DictChunk_306,MM_DictChunk_307,MM_DictChunk_308,MM_DictChunk_309
        even
MM4_SN_Rows:
        dc.l MM_DictChunk_0,MM_DictChunk_1,MM_DictChunk_249,MM_DictChunk_250
        dc.l MM_DictChunk_2,MM_DictChunk_17,MM_DictChunk_3,MM_DictChunk_251
        dc.l MM_DictChunk_252,MM_DictChunk_5,MM_DictChunk_6,MM_DictChunk_7
        dc.l MM_DictChunk_8,MM_DictChunk_9,MM_DictChunk_181,MM_DictChunk_10
        dc.l MM_DictChunk_253,MM_DictChunk_254,MM_DictChunk_255,MM_DictChunk_256
        dc.l MM_DictChunk_257,MM_DictChunk_258,MM_DictChunk_259,MM_DictChunk_260
        dc.l MM_DictChunk_39,MM_DictChunk_261,MM_DictChunk_262,MM_DictChunk_263
        dc.l MM_DictChunk_264,MM_DictChunk_265,MM_DictChunk_266,MM_DictChunk_267
        dc.l MM_DictChunk_268,MM_DictChunk_269,MM_DictChunk_270,MM_DictChunk_271
        dc.l MM_DictChunk_272,MM_DictChunk_273,MM_DictChunk_274,MM_DictChunk_275
        dc.l MM_DictChunk_276,MM_DictChunk_277,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_45,MM_DictChunk_46,MM_DictChunk_47,MM_DictChunk_48
        dc.l MM_DictChunk_141,MM_DictChunk_49,MM_DictChunk_278,MM_DictChunk_279
        dc.l MM_DictChunk_52,MM_DictChunk_53,MM_DictChunk_54,MM_DictChunk_145
        dc.l MM_DictChunk_55,MM_DictChunk_56,MM_DictChunk_280,MM_DictChunk_281
        dc.l MM_DictChunk_60,MM_DictChunk_61,MM_DictChunk_62,MM_DictChunk_282
        dc.l MM_DictChunk_65,MM_DictChunk_150,MM_DictChunk_283,MM_DictChunk_67
        dc.l MM_DictChunk_68,MM_DictChunk_152,MM_DictChunk_69,MM_DictChunk_284
        dc.l MM_DictChunk_70,MM_DictChunk_71,MM_DictChunk_73,MM_DictChunk_74
        dc.l MM_DictChunk_75,MM_DictChunk_76,MM_DictChunk_77,MM_DictChunk_78
        dc.l MM_DictChunk_79,MM_DictChunk_285,MM_DictChunk_286,MM_DictChunk_287
        dc.l MM_DictChunk_81,MM_DictChunk_157,MM_DictChunk_158,MM_DictChunk_82
        dc.l MM_DictChunk_83,MM_DictChunk_84,MM_DictChunk_85,MM_DictChunk_87
        dc.l MM_DictChunk_88,MM_DictChunk_224,MM_DictChunk_288,MM_DictChunk_289
        dc.l MM_DictChunk_290,MM_DictChunk_291,MM_DictChunk_292,MM_DictChunk_293
        dc.l MM_DictChunk_294,MM_DictChunk_295,MM_DictChunk_296,MM_DictChunk_297
        dc.l MM_DictChunk_298,MM_DictChunk_299,MM_DictChunk_300,MM_DictChunk_301
        dc.l MM_DictChunk_302,MM_DictChunk_303,MM_DictChunk_304,MM_DictChunk_305
        dc.l MM_DictChunk_306,MM_DictChunk_307,MM_DictChunk_308,MM_DictChunk_309
        even
MM2_MD_Rows:
        dc.l MM_DictChunk_0,MM_DictChunk_1,MM_DictChunk_113,MM_DictChunk_2
        dc.l MM_DictChunk_17,MM_DictChunk_3,MM_DictChunk_5,MM_DictChunk_6
        dc.l MM_DictChunk_7,MM_DictChunk_8,MM_DictChunk_9,MM_DictChunk_10
        dc.l MM_DictChunk_11,MM_DictChunk_114,MM_DictChunk_115,MM_DictChunk_116
        dc.l MM_DictChunk_117,MM_DictChunk_118,MM_DictChunk_119,MM_DictChunk_120
        dc.l MM_DictChunk_121,MM_DictChunk_122,MM_DictChunk_123,MM_DictChunk_124
        dc.l MM_DictChunk_125,MM_DictChunk_126,MM_DictChunk_127,MM_DictChunk_128
        dc.l MM_DictChunk_129,MM_DictChunk_130,MM_DictChunk_131,MM_DictChunk_132
        dc.l MM_DictChunk_133,MM_DictChunk_134,MM_DictChunk_135,MM_DictChunk_36
        dc.l MM_DictChunk_37,MM_DictChunk_136,MM_DictChunk_39,MM_DictChunk_40
        dc.l MM_DictChunk_137,MM_DictChunk_138,MM_DictChunk_139,MM_DictChunk_140
        dc.l MM_DictChunk_44,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_45,MM_DictChunk_46,MM_DictChunk_47,MM_DictChunk_48
        dc.l MM_DictChunk_141,MM_DictChunk_49,MM_DictChunk_142,MM_DictChunk_143
        dc.l MM_DictChunk_52,MM_DictChunk_144,MM_DictChunk_53,MM_DictChunk_54
        dc.l MM_DictChunk_145,MM_DictChunk_55,MM_DictChunk_56,MM_DictChunk_146
        dc.l MM_DictChunk_147,MM_DictChunk_148,MM_DictChunk_60,MM_DictChunk_61
        dc.l MM_DictChunk_62,MM_DictChunk_149,MM_DictChunk_150,MM_DictChunk_151
        dc.l MM_DictChunk_67,MM_DictChunk_68,MM_DictChunk_152,MM_DictChunk_69
        dc.l MM_DictChunk_153,MM_DictChunk_70,MM_DictChunk_154,MM_DictChunk_73
        dc.l MM_DictChunk_74,MM_DictChunk_75,MM_DictChunk_155,MM_DictChunk_76
        dc.l MM_DictChunk_77,MM_DictChunk_156,MM_DictChunk_78,MM_DictChunk_79
        dc.l MM_DictChunk_81,MM_DictChunk_157,MM_DictChunk_158,MM_DictChunk_82
        dc.l MM_DictChunk_83,MM_DictChunk_84,MM_DictChunk_85,MM_DictChunk_87
        dc.l MM_DictChunk_88,MM_DictChunk_159,MM_DictChunk_160,MM_DictChunk_161
        dc.l MM_DictChunk_162,MM_DictChunk_92,MM_DictChunk_93,MM_DictChunk_163
        dc.l MM_DictChunk_164,MM_DictChunk_165,MM_DictChunk_166,MM_DictChunk_167
        dc.l MM_DictChunk_168,MM_DictChunk_169,MM_DictChunk_170,MM_DictChunk_171
        dc.l MM_DictChunk_172,MM_DictChunk_173,MM_DictChunk_174,MM_DictChunk_175
        dc.l MM_DictChunk_176,MM_DictChunk_177
        even
MM2_SN_Rows:
        dc.l MM_DictChunk_0,MM_DictChunk_1,MM_DictChunk_113,MM_DictChunk_2
        dc.l MM_DictChunk_17,MM_DictChunk_3,MM_DictChunk_5,MM_DictChunk_6
        dc.l MM_DictChunk_7,MM_DictChunk_8,MM_DictChunk_9,MM_DictChunk_10
        dc.l MM_DictChunk_11,MM_DictChunk_114,MM_DictChunk_115,MM_DictChunk_116
        dc.l MM_DictChunk_117,MM_DictChunk_118,MM_DictChunk_119,MM_DictChunk_120
        dc.l MM_DictChunk_121,MM_DictChunk_122,MM_DictChunk_123,MM_DictChunk_124
        dc.l MM_DictChunk_125,MM_DictChunk_126,MM_DictChunk_127,MM_DictChunk_128
        dc.l MM_DictChunk_129,MM_DictChunk_130,MM_DictChunk_131,MM_DictChunk_132
        dc.l MM_DictChunk_133,MM_DictChunk_134,MM_DictChunk_135,MM_DictChunk_36
        dc.l MM_DictChunk_37,MM_DictChunk_136,MM_DictChunk_39,MM_DictChunk_40
        dc.l MM_DictChunk_137,MM_DictChunk_138,MM_DictChunk_139,MM_DictChunk_140
        dc.l MM_DictChunk_44,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_45,MM_DictChunk_46,MM_DictChunk_47,MM_DictChunk_48
        dc.l MM_DictChunk_141,MM_DictChunk_49,MM_DictChunk_142,MM_DictChunk_143
        dc.l MM_DictChunk_52,MM_DictChunk_144,MM_DictChunk_53,MM_DictChunk_54
        dc.l MM_DictChunk_145,MM_DictChunk_55,MM_DictChunk_56,MM_DictChunk_146
        dc.l MM_DictChunk_147,MM_DictChunk_148,MM_DictChunk_60,MM_DictChunk_61
        dc.l MM_DictChunk_62,MM_DictChunk_149,MM_DictChunk_150,MM_DictChunk_151
        dc.l MM_DictChunk_67,MM_DictChunk_68,MM_DictChunk_152,MM_DictChunk_69
        dc.l MM_DictChunk_153,MM_DictChunk_70,MM_DictChunk_154,MM_DictChunk_73
        dc.l MM_DictChunk_74,MM_DictChunk_75,MM_DictChunk_155,MM_DictChunk_76
        dc.l MM_DictChunk_77,MM_DictChunk_156,MM_DictChunk_78,MM_DictChunk_79
        dc.l MM_DictChunk_81,MM_DictChunk_157,MM_DictChunk_158,MM_DictChunk_82
        dc.l MM_DictChunk_83,MM_DictChunk_84,MM_DictChunk_85,MM_DictChunk_87
        dc.l MM_DictChunk_88,MM_DictChunk_159,MM_DictChunk_160,MM_DictChunk_161
        dc.l MM_DictChunk_162,MM_DictChunk_92,MM_DictChunk_93,MM_DictChunk_163
        dc.l MM_DictChunk_164,MM_DictChunk_165,MM_DictChunk_166,MM_DictChunk_167
        dc.l MM_DictChunk_168,MM_DictChunk_169,MM_DictChunk_170,MM_DictChunk_171
        dc.l MM_DictChunk_172,MM_DictChunk_173,MM_DictChunk_174,MM_DictChunk_175
        dc.l MM_DictChunk_176,MM_DictChunk_177
        even
MM1_MD_Rows:
        dc.l MM_DictChunk_0,MM_DictChunk_1,MM_DictChunk_2,MM_DictChunk_3
        dc.l MM_DictChunk_4,MM_DictChunk_5,MM_DictChunk_6,MM_DictChunk_7
        dc.l MM_DictChunk_8,MM_DictChunk_9,MM_DictChunk_10,MM_DictChunk_11
        dc.l MM_DictChunk_12,MM_DictChunk_13,MM_DictChunk_14,MM_DictChunk_15
        dc.l MM_DictChunk_16,MM_DictChunk_17,MM_DictChunk_18,MM_DictChunk_19
        dc.l MM_DictChunk_20,MM_DictChunk_21,MM_DictChunk_22,MM_DictChunk_23
        dc.l MM_DictChunk_24,MM_DictChunk_25,MM_DictChunk_26,MM_DictChunk_27
        dc.l MM_DictChunk_28,MM_DictChunk_29,MM_DictChunk_30,MM_DictChunk_31
        dc.l MM_DictChunk_32,MM_DictChunk_33,MM_DictChunk_34,MM_DictChunk_35
        dc.l MM_DictChunk_36,MM_DictChunk_37,MM_DictChunk_38,MM_DictChunk_39
        dc.l MM_DictChunk_40,MM_DictChunk_41,MM_DictChunk_42,MM_DictChunk_43
        dc.l MM_DictChunk_44,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_45,MM_DictChunk_46,MM_DictChunk_47,MM_DictChunk_48
        dc.l MM_DictChunk_49,MM_DictChunk_50,MM_DictChunk_51,MM_DictChunk_52
        dc.l MM_DictChunk_53,MM_DictChunk_54,MM_DictChunk_55,MM_DictChunk_56
        dc.l MM_DictChunk_57,MM_DictChunk_58,MM_DictChunk_59,MM_DictChunk_60
        dc.l MM_DictChunk_61,MM_DictChunk_62,MM_DictChunk_63,MM_DictChunk_64
        dc.l MM_DictChunk_65,MM_DictChunk_66,MM_DictChunk_67,MM_DictChunk_68
        dc.l MM_DictChunk_69,MM_DictChunk_70,MM_DictChunk_71,MM_DictChunk_72
        dc.l MM_DictChunk_73,MM_DictChunk_74,MM_DictChunk_75,MM_DictChunk_76
        dc.l MM_DictChunk_77,MM_DictChunk_78,MM_DictChunk_79,MM_DictChunk_80
        dc.l MM_DictChunk_81,MM_DictChunk_82,MM_DictChunk_83,MM_DictChunk_84
        dc.l MM_DictChunk_85,MM_DictChunk_86,MM_DictChunk_87,MM_DictChunk_88
        dc.l MM_DictChunk_89,MM_DictChunk_90,MM_DictChunk_91,MM_DictChunk_92
        dc.l MM_DictChunk_93,MM_DictChunk_94,MM_DictChunk_95,MM_DictChunk_96
        dc.l MM_DictChunk_97,MM_DictChunk_98,MM_DictChunk_99,MM_DictChunk_100
        dc.l MM_DictChunk_101,MM_DictChunk_102,MM_DictChunk_103,MM_DictChunk_104
        dc.l MM_DictChunk_105,MM_DictChunk_106,MM_DictChunk_107,MM_DictChunk_108
        dc.l MM_DictChunk_109,MM_DictChunk_110,MM_DictChunk_111,MM_DictChunk_112
        even
MM1_SN_Rows:
        dc.l MM_DictChunk_0,MM_DictChunk_1,MM_DictChunk_2,MM_DictChunk_3
        dc.l MM_DictChunk_4,MM_DictChunk_5,MM_DictChunk_6,MM_DictChunk_7
        dc.l MM_DictChunk_8,MM_DictChunk_9,MM_DictChunk_10,MM_DictChunk_11
        dc.l MM_DictChunk_12,MM_DictChunk_13,MM_DictChunk_14,MM_DictChunk_15
        dc.l MM_DictChunk_16,MM_DictChunk_17,MM_DictChunk_18,MM_DictChunk_19
        dc.l MM_DictChunk_20,MM_DictChunk_21,MM_DictChunk_22,MM_DictChunk_23
        dc.l MM_DictChunk_24,MM_DictChunk_25,MM_DictChunk_26,MM_DictChunk_27
        dc.l MM_DictChunk_28,MM_DictChunk_29,MM_DictChunk_30,MM_DictChunk_31
        dc.l MM_DictChunk_32,MM_DictChunk_33,MM_DictChunk_34,MM_DictChunk_35
        dc.l MM_DictChunk_36,MM_DictChunk_37,MM_DictChunk_38,MM_DictChunk_39
        dc.l MM_DictChunk_40,MM_DictChunk_41,MM_DictChunk_42,MM_DictChunk_43
        dc.l MM_DictChunk_44,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_45,MM_DictChunk_46,MM_DictChunk_47,MM_DictChunk_48
        dc.l MM_DictChunk_49,MM_DictChunk_50,MM_DictChunk_51,MM_DictChunk_52
        dc.l MM_DictChunk_53,MM_DictChunk_54,MM_DictChunk_55,MM_DictChunk_56
        dc.l MM_DictChunk_57,MM_DictChunk_58,MM_DictChunk_59,MM_DictChunk_60
        dc.l MM_DictChunk_61,MM_DictChunk_62,MM_DictChunk_63,MM_DictChunk_64
        dc.l MM_DictChunk_65,MM_DictChunk_66,MM_DictChunk_67,MM_DictChunk_68
        dc.l MM_DictChunk_69,MM_DictChunk_70,MM_DictChunk_71,MM_DictChunk_72
        dc.l MM_DictChunk_73,MM_DictChunk_74,MM_DictChunk_75,MM_DictChunk_76
        dc.l MM_DictChunk_77,MM_DictChunk_78,MM_DictChunk_79,MM_DictChunk_80
        dc.l MM_DictChunk_81,MM_DictChunk_82,MM_DictChunk_83,MM_DictChunk_84
        dc.l MM_DictChunk_85,MM_DictChunk_86,MM_DictChunk_87,MM_DictChunk_88
        dc.l MM_DictChunk_89,MM_DictChunk_90,MM_DictChunk_91,MM_DictChunk_92
        dc.l MM_DictChunk_93,MM_DictChunk_94,MM_DictChunk_95,MM_DictChunk_96
        dc.l MM_DictChunk_97,MM_DictChunk_98,MM_DictChunk_99,MM_DictChunk_100
        dc.l MM_DictChunk_101,MM_DictChunk_102,MM_DictChunk_103,MM_DictChunk_104
        dc.l MM_DictChunk_105,MM_DictChunk_106,MM_DictChunk_107,MM_DictChunk_108
        dc.l MM_DictChunk_109,MM_DictChunk_110,MM_DictChunk_111,MM_DictChunk_112
        even
MM5_MD_Rows:
        dc.l MM_DictChunk_0,MM_DictChunk_1,MM_DictChunk_310,MM_DictChunk_311
        dc.l MM_DictChunk_2,MM_DictChunk_17,MM_DictChunk_3,MM_DictChunk_312
        dc.l MM_DictChunk_313,MM_DictChunk_5,MM_DictChunk_7,MM_DictChunk_8
        dc.l MM_DictChunk_9,MM_DictChunk_181,MM_DictChunk_10,MM_DictChunk_314
        dc.l MM_DictChunk_315,MM_DictChunk_316,MM_DictChunk_317,MM_DictChunk_318
        dc.l MM_DictChunk_319,MM_DictChunk_320,MM_DictChunk_321,MM_DictChunk_322
        dc.l MM_DictChunk_323,MM_DictChunk_324,MM_DictChunk_325,MM_DictChunk_326
        dc.l MM_DictChunk_327,MM_DictChunk_328,MM_DictChunk_329,MM_DictChunk_330
        dc.l MM_DictChunk_331,MM_DictChunk_332,MM_DictChunk_333,MM_DictChunk_334
        dc.l MM_DictChunk_335,MM_DictChunk_336,MM_DictChunk_337,MM_DictChunk_338
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_45,MM_DictChunk_46,MM_DictChunk_48,MM_DictChunk_141
        dc.l MM_DictChunk_49,MM_DictChunk_339,MM_DictChunk_340,MM_DictChunk_52
        dc.l MM_DictChunk_144,MM_DictChunk_53,MM_DictChunk_54,MM_DictChunk_145
        dc.l MM_DictChunk_55,MM_DictChunk_56,MM_DictChunk_341,MM_DictChunk_342
        dc.l MM_DictChunk_343,MM_DictChunk_344,MM_DictChunk_345,MM_DictChunk_60
        dc.l MM_DictChunk_61,MM_DictChunk_62,MM_DictChunk_346,MM_DictChunk_150
        dc.l MM_DictChunk_347,MM_DictChunk_67,MM_DictChunk_68,MM_DictChunk_152
        dc.l MM_DictChunk_69,MM_DictChunk_348,MM_DictChunk_70,MM_DictChunk_71
        dc.l MM_DictChunk_349,MM_DictChunk_73,MM_DictChunk_75,MM_DictChunk_155
        dc.l MM_DictChunk_76,MM_DictChunk_77,MM_DictChunk_156,MM_DictChunk_78
        dc.l MM_DictChunk_79,MM_DictChunk_350,MM_DictChunk_351,MM_DictChunk_352
        dc.l MM_DictChunk_81,MM_DictChunk_157,MM_DictChunk_158,MM_DictChunk_84
        dc.l MM_DictChunk_85,MM_DictChunk_86,MM_DictChunk_87,MM_DictChunk_88
        dc.l MM_DictChunk_353,MM_DictChunk_354,MM_DictChunk_355,MM_DictChunk_356
        dc.l MM_DictChunk_357,MM_DictChunk_358,MM_DictChunk_359,MM_DictChunk_360
        dc.l MM_DictChunk_361,MM_DictChunk_362,MM_DictChunk_363,MM_DictChunk_364
        dc.l MM_DictChunk_365,MM_DictChunk_366,MM_DictChunk_367,MM_DictChunk_368
        even
MM5_SN_Rows:
        dc.l MM_DictChunk_0,MM_DictChunk_1,MM_DictChunk_310,MM_DictChunk_311
        dc.l MM_DictChunk_2,MM_DictChunk_17,MM_DictChunk_3,MM_DictChunk_312
        dc.l MM_DictChunk_313,MM_DictChunk_5,MM_DictChunk_7,MM_DictChunk_8
        dc.l MM_DictChunk_9,MM_DictChunk_181,MM_DictChunk_10,MM_DictChunk_314
        dc.l MM_DictChunk_315,MM_DictChunk_316,MM_DictChunk_317,MM_DictChunk_318
        dc.l MM_DictChunk_319,MM_DictChunk_320,MM_DictChunk_321,MM_DictChunk_322
        dc.l MM_DictChunk_323,MM_DictChunk_324,MM_DictChunk_325,MM_DictChunk_326
        dc.l MM_DictChunk_327,MM_DictChunk_328,MM_DictChunk_329,MM_DictChunk_330
        dc.l MM_DictChunk_331,MM_DictChunk_332,MM_DictChunk_333,MM_DictChunk_334
        dc.l MM_DictChunk_335,MM_DictChunk_336,MM_DictChunk_337,MM_DictChunk_338
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_45,MM_DictChunk_46,MM_DictChunk_48,MM_DictChunk_141
        dc.l MM_DictChunk_49,MM_DictChunk_339,MM_DictChunk_340,MM_DictChunk_52
        dc.l MM_DictChunk_144,MM_DictChunk_53,MM_DictChunk_54,MM_DictChunk_145
        dc.l MM_DictChunk_55,MM_DictChunk_56,MM_DictChunk_341,MM_DictChunk_342
        dc.l MM_DictChunk_343,MM_DictChunk_344,MM_DictChunk_345,MM_DictChunk_60
        dc.l MM_DictChunk_61,MM_DictChunk_62,MM_DictChunk_346,MM_DictChunk_150
        dc.l MM_DictChunk_347,MM_DictChunk_67,MM_DictChunk_68,MM_DictChunk_152
        dc.l MM_DictChunk_69,MM_DictChunk_348,MM_DictChunk_70,MM_DictChunk_71
        dc.l MM_DictChunk_349,MM_DictChunk_73,MM_DictChunk_75,MM_DictChunk_155
        dc.l MM_DictChunk_76,MM_DictChunk_77,MM_DictChunk_156,MM_DictChunk_78
        dc.l MM_DictChunk_79,MM_DictChunk_350,MM_DictChunk_351,MM_DictChunk_352
        dc.l MM_DictChunk_81,MM_DictChunk_157,MM_DictChunk_158,MM_DictChunk_84
        dc.l MM_DictChunk_85,MM_DictChunk_86,MM_DictChunk_87,MM_DictChunk_88
        dc.l MM_DictChunk_353,MM_DictChunk_354,MM_DictChunk_355,MM_DictChunk_356
        dc.l MM_DictChunk_357,MM_DictChunk_358,MM_DictChunk_359,MM_DictChunk_360
        dc.l MM_DictChunk_361,MM_DictChunk_362,MM_DictChunk_363,MM_DictChunk_364
        dc.l MM_DictChunk_365,MM_DictChunk_366,MM_DictChunk_367,MM_DictChunk_368
        even
MM3_MD_Rows:
        dc.l MM_DictChunk_0,MM_DictChunk_1,MM_DictChunk_178,MM_DictChunk_2
        dc.l MM_DictChunk_17,MM_DictChunk_3,MM_DictChunk_179,MM_DictChunk_180
        dc.l MM_DictChunk_5,MM_DictChunk_6,MM_DictChunk_7,MM_DictChunk_8
        dc.l MM_DictChunk_9,MM_DictChunk_181,MM_DictChunk_10,MM_DictChunk_182
        dc.l MM_DictChunk_183,MM_DictChunk_184,MM_DictChunk_185,MM_DictChunk_186
        dc.l MM_DictChunk_187,MM_DictChunk_188,MM_DictChunk_189,MM_DictChunk_190
        dc.l MM_DictChunk_191,MM_DictChunk_192,MM_DictChunk_193,MM_DictChunk_194
        dc.l MM_DictChunk_195,MM_DictChunk_196,MM_DictChunk_197,MM_DictChunk_198
        dc.l MM_DictChunk_199,MM_DictChunk_200,MM_DictChunk_201,MM_DictChunk_36
        dc.l MM_DictChunk_202,MM_DictChunk_203,MM_DictChunk_39,MM_DictChunk_204
        dc.l MM_DictChunk_205,MM_DictChunk_206,MM_DictChunk_207,MM_DictChunk_208
        dc.l MM_DictChunk_209,MM_DictChunk_210,MM_DictChunk_211,MM_DictChunk_212
        dc.l MM_DictChunk_213,MM_DictChunk_214,MM_DictChunk_215,MM_DictChunk_216
        dc.l MM_DictChunk_217,MM_DictChunk_218,MM_DictChunk_219,MM_DictChunk_220
        dc.l MM_DictChunk_221,MM_DictChunk_222,MM_DictChunk_223,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_45,MM_DictChunk_46,MM_DictChunk_47,MM_DictChunk_48
        dc.l MM_DictChunk_141,MM_DictChunk_49,MM_DictChunk_52,MM_DictChunk_144
        dc.l MM_DictChunk_53,MM_DictChunk_54,MM_DictChunk_145,MM_DictChunk_55
        dc.l MM_DictChunk_56,MM_DictChunk_60,MM_DictChunk_61,MM_DictChunk_62
        dc.l MM_DictChunk_64,MM_DictChunk_65,MM_DictChunk_67,MM_DictChunk_68
        dc.l MM_DictChunk_152,MM_DictChunk_69,MM_DictChunk_70,MM_DictChunk_71
        dc.l MM_DictChunk_73,MM_DictChunk_74,MM_DictChunk_75,MM_DictChunk_76
        dc.l MM_DictChunk_77,MM_DictChunk_156,MM_DictChunk_78,MM_DictChunk_79
        dc.l MM_DictChunk_81,MM_DictChunk_157,MM_DictChunk_158,MM_DictChunk_82
        dc.l MM_DictChunk_83,MM_DictChunk_84,MM_DictChunk_85,MM_DictChunk_86
        dc.l MM_DictChunk_87,MM_DictChunk_88,MM_DictChunk_224,MM_DictChunk_225
        dc.l MM_DictChunk_226,MM_DictChunk_227,MM_DictChunk_228,MM_DictChunk_229
        dc.l MM_DictChunk_230,MM_DictChunk_231,MM_DictChunk_232,MM_DictChunk_233
        dc.l MM_DictChunk_234,MM_DictChunk_235,MM_DictChunk_236,MM_DictChunk_237
        dc.l MM_DictChunk_238,MM_DictChunk_239,MM_DictChunk_240,MM_DictChunk_241
        dc.l MM_DictChunk_242,MM_DictChunk_243,MM_DictChunk_244,MM_DictChunk_245
        dc.l MM_DictChunk_246,MM_DictChunk_247,MM_DictChunk_248
        even
MM3_SN_Rows:
        dc.l MM_DictChunk_0,MM_DictChunk_1,MM_DictChunk_178,MM_DictChunk_2
        dc.l MM_DictChunk_17,MM_DictChunk_3,MM_DictChunk_179,MM_DictChunk_180
        dc.l MM_DictChunk_5,MM_DictChunk_6,MM_DictChunk_7,MM_DictChunk_8
        dc.l MM_DictChunk_9,MM_DictChunk_181,MM_DictChunk_10,MM_DictChunk_182
        dc.l MM_DictChunk_183,MM_DictChunk_184,MM_DictChunk_185,MM_DictChunk_186
        dc.l MM_DictChunk_187,MM_DictChunk_188,MM_DictChunk_189,MM_DictChunk_190
        dc.l MM_DictChunk_191,MM_DictChunk_192,MM_DictChunk_193,MM_DictChunk_194
        dc.l MM_DictChunk_195,MM_DictChunk_196,MM_DictChunk_197,MM_DictChunk_198
        dc.l MM_DictChunk_199,MM_DictChunk_200,MM_DictChunk_201,MM_DictChunk_36
        dc.l MM_DictChunk_202,MM_DictChunk_203,MM_DictChunk_39,MM_DictChunk_204
        dc.l MM_DictChunk_205,MM_DictChunk_206,MM_DictChunk_207,MM_DictChunk_208
        dc.l MM_DictChunk_209,MM_DictChunk_210,MM_DictChunk_211,MM_DictChunk_212
        dc.l MM_DictChunk_213,MM_DictChunk_214,MM_DictChunk_215,MM_DictChunk_216
        dc.l MM_DictChunk_217,MM_DictChunk_218,MM_DictChunk_219,MM_DictChunk_220
        dc.l MM_DictChunk_221,MM_DictChunk_222,MM_DictChunk_223,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0,MM_DictChunk_0
        dc.l MM_DictChunk_45,MM_DictChunk_46,MM_DictChunk_47,MM_DictChunk_48
        dc.l MM_DictChunk_141,MM_DictChunk_49,MM_DictChunk_52,MM_DictChunk_144
        dc.l MM_DictChunk_53,MM_DictChunk_54,MM_DictChunk_145,MM_DictChunk_55
        dc.l MM_DictChunk_56,MM_DictChunk_60,MM_DictChunk_61,MM_DictChunk_62
        dc.l MM_DictChunk_64,MM_DictChunk_65,MM_DictChunk_67,MM_DictChunk_68
        dc.l MM_DictChunk_152,MM_DictChunk_69,MM_DictChunk_70,MM_DictChunk_71
        dc.l MM_DictChunk_73,MM_DictChunk_74,MM_DictChunk_75,MM_DictChunk_76
        dc.l MM_DictChunk_77,MM_DictChunk_156,MM_DictChunk_78,MM_DictChunk_79
        dc.l MM_DictChunk_81,MM_DictChunk_157,MM_DictChunk_158,MM_DictChunk_82
        dc.l MM_DictChunk_83,MM_DictChunk_84,MM_DictChunk_85,MM_DictChunk_86
        dc.l MM_DictChunk_87,MM_DictChunk_88,MM_DictChunk_224,MM_DictChunk_225
        dc.l MM_DictChunk_226,MM_DictChunk_227,MM_DictChunk_228,MM_DictChunk_229
        dc.l MM_DictChunk_230,MM_DictChunk_231,MM_DictChunk_232,MM_DictChunk_233
        dc.l MM_DictChunk_234,MM_DictChunk_235,MM_DictChunk_236,MM_DictChunk_237
        dc.l MM_DictChunk_238,MM_DictChunk_239,MM_DictChunk_240,MM_DictChunk_241
        dc.l MM_DictChunk_242,MM_DictChunk_243,MM_DictChunk_244,MM_DictChunk_245
        dc.l MM_DictChunk_246,MM_DictChunk_247,MM_DictChunk_248
        even
MM_SceneryRecords:
        dc.l MM_ShipScript7,MM_AnimationSet0
        dc.w 0,1664,3776,0
        dc.w 1920,0,0,1664
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript7,MM_AnimationSet0
        dc.w 0,1664,3776,0
        dc.w 1920,0,0,1664
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript7,MM_AnimationSet0
        dc.w 0,1664,3776,0
        dc.w 1920,0,0,1664
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript7,MM_AnimationSet0
        dc.w 0,1664,3776,0
        dc.w 1920,0,0,1664
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript8,MM_AnimationSet1
        dc.w 0,1408,3776,0
        dc.w 1792,0,0,1408
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript8,MM_AnimationSet1
        dc.w 0,1408,3776,0
        dc.w 1792,0,0,1408
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript8,MM_AnimationSet1
        dc.w 0,1408,3776,0
        dc.w 1792,0,0,1408
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript8,MM_AnimationSet1
        dc.w 0,1408,3776,0
        dc.w 1792,0,0,1408
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript9,MM_AnimationSet1
        dc.w 0,1024,3776,0
        dc.w 1792,0,0,1024
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript9,MM_AnimationSet1
        dc.w 0,1024,3776,0
        dc.w 1792,0,0,1024
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript9,MM_AnimationSet1
        dc.w 0,1024,3776,0
        dc.w 1792,0,0,1024
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript9,MM_AnimationSet1
        dc.w 0,1024,3776,0
        dc.w 1792,0,0,1024
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript10,MM_AnimationSet1
        dc.w 0,640,3776,0
        dc.w 1792,0,0,640
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript10,MM_AnimationSet1
        dc.w 0,640,3776,0
        dc.w 1792,0,0,640
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript10,MM_AnimationSet1
        dc.w 0,640,3776,0
        dc.w 1792,0,0,640
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript10,MM_AnimationSet1
        dc.w 0,640,3776,0
        dc.w 1792,0,0,640
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript9,MM_AnimationSet1
        dc.w 0,256,3776,0
        dc.w 1792,0,0,256
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript9,MM_AnimationSet1
        dc.w 0,256,3776,0
        dc.w 1792,0,0,256
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript9,MM_AnimationSet1
        dc.w 0,256,3776,0
        dc.w 1792,0,0,256
        dc.l MM_Cycles009B9D5A,0
        dc.l MM_ShipScript9,MM_AnimationSet1
        dc.w 0,256,3776,0
        dc.w 1792,0,0,256
        dc.l MM_Cycles009B9D5A,0
        even
MM1_MD_Background0: dc.w 17
        incbin "artunc/MM1-MD Runtime Background 0.bin"
        even
        even
MM3_MD_Background0: dc.w 16
        incbin "artunc/MM3-MD Runtime Background 0.bin"
        even
        even
MM4_MD_Background0: dc.w 16
        incbin "artunc/MM4-MD Runtime Background 0.bin"
        even
        even
MM5_MD_Background0: dc.w 16
        incbin "artunc/MM5-MD Runtime Background 0.bin"
        even
        even
MM_Pal2_2: incbin "palette/Marina Madness 2 Evening.bin"
        even
        even
MM_Pal2_3: incbin "palette/Marina Madness 2 Night.bin"
        even
        even
MM_Pal3_0: incbin "palette/Marina Madness 3 Morning.bin"
        even
        even
MM_Pal3_1: incbin "palette/Marina Madness 3 Day.bin"
        even
        even
MM_Pal3_2: incbin "palette/Marina Madness 3 Evening.bin"
        even
        even
MM_Pal3_3: incbin "palette/Marina Madness 3 Night.bin"
        even
        even
MM_Pal4_0: incbin "palette/Marina Madness 4 Morning.bin"
        even
        even
MM_Pal4_1: incbin "palette/Marina Madness 4 Day.bin"
        even
        even
MM_Pal4_2: incbin "palette/Marina Madness 4 Evening.bin"
        even
        even
MM_Pal4_3: incbin "palette/Marina Madness 4 Night.bin"
        even
        even
MM_Pal5_0: incbin "palette/Marina Madness 5 Morning.bin"
        even
        even
MM_Pal5_1: incbin "palette/Marina Madness 5 Day.bin"
        even
        even
MM_Pal5_2: incbin "palette/Marina Madness 5 Evening.bin"
        even
        even
MM_Pal5_3: incbin "palette/Marina Madness 5 Night.bin"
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
MM_AnimationSet1: dc.w 6
        dc.l MM_Animation0,MM_Animation1,MM_Animation2,MM_Animation3
        dc.l MM_Animation5,MM_Animation4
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
        even
MM_Animation0_0: dc.w 6,1
        dc.w $93C0,$9400,$9500,$96C8
        dc.w $977F,$4020,$0080
        even
MM_Animation0_1: dc.w 6,1
        dc.w $93C0,$9400,$9520,$96C8
        dc.w $977F,$4020,$0080
        even
MM_Animation0_2: dc.w 6,1
        dc.w $93C0,$9400,$9540,$96C8
        dc.w $977F,$4020,$0080
        even
MM_Animation0_3: dc.w 6,1
        dc.w $93C0,$9400,$9560,$96C8
        dc.w $977F,$4020,$0080
        even
MM_Animation0_4: dc.w 6,1
        dc.w $93C0,$9400,$9580,$96C8
        dc.w $977F,$4020,$0080
        even
MM_Animation0_5: dc.w 6,1
        dc.w $93C0,$9400,$95A0,$96C8
        dc.w $977F,$4020,$0080
        even
MM_Animation1_0: dc.w 2,1
        dc.w $9380,$9400,$9560,$96C9
        dc.w $977F,$41A0,$0080
        even
MM_Animation1_1: dc.w 2,1
        dc.w $9380,$9400,$95E0,$96C9
        dc.w $977F,$41A0,$0080
        even
MM_Animation1_2: dc.w 2,1
        dc.w $9380,$9400,$9560,$96CA
        dc.w $977F,$41A0,$0080
        even
MM_Animation2_0: dc.w 5,1
        dc.w $9310,$9400,$95E0,$96CA
        dc.w $977F,$4460,$0080
        even
MM_Animation2_1: dc.w 5,1
        dc.w $9310,$9400,$95F0,$96CA
        dc.w $977F,$4460,$0080
        even
MM_Animation2_2: dc.w 5,1
        dc.w $9310,$9400,$9500,$96CB
        dc.w $977F,$4460,$0080
        even
MM_Animation3_0: dc.w 5,1
        dc.w $9320,$9400,$9510,$96CB
        dc.w $977F,$4480,$0080
        even
MM_Animation3_1: dc.w 5,1
        dc.w $9320,$9400,$9530,$96CB
        dc.w $977F,$4480,$0080
        even
MM_Animation3_2: dc.w 5,1
        dc.w $9320,$9400,$9550,$96CB
        dc.w $977F,$4480,$0080
        even
MM_Animation4_0: dc.w 2,1
        dc.w $93B0,$9400,$9590,$96DB
        dc.w $977F,$44C0,$0080
        even
MM_Animation4_1: dc.w 2,1
        dc.w $93B0,$9400,$9540,$96DC
        dc.w $977F,$44C0,$0080
        even
MM_Animation4_2: dc.w 2,1
        dc.w $93B0,$9400,$95F0,$96DC
        dc.w $977F,$44C0,$0080
        even
MM_Animation5_0: dc.w 2,1
        dc.w $93E0,$9400,$9570,$96CB
        dc.w $977F,$42A0,$0080
        even
MM_Animation5_1: dc.w 2,1
        dc.w $93E0,$9400,$9550,$96CC
        dc.w $977F,$42A0,$0080
        even
MM_Animation5_3: dc.w 2,1
        dc.w $93E0,$9400,$9510,$96D8
        dc.w $977F,$42A0,$0080
        even
MM_Animation5_4: dc.w 2,1
        dc.w $93E0,$9400,$95F0,$96D8
        dc.w $977F,$42A0,$0080
        even
MM_Animation5_5: dc.w 2,1
        dc.w $93E0,$9400,$95D0,$96D9
        dc.w $977F,$42A0,$0080
        even
MM_Animation5_6: dc.w 2,1
        dc.w $93E0,$9400,$95B0,$96DA
        dc.w $977F,$42A0,$0080
        even
MM_DictChunk_0: dc.w 0,0,0,0,0,0,0,0
        even
MM_DictChunk_1: dc.w 1,1,1,1,1,1,1,1
        even
MM_DictChunk_10: dc.w 39,10,40,41,42,43,44,10
        even
MM_DictChunk_100: dc.w 1,420,421,422,79,80,367,368
        even
MM_DictChunk_101: dc.w 363,364,423,424,425,426,427,428
        even
MM_DictChunk_102: dc.w 429,430,431,432,433,434,435,428
        even
MM_DictChunk_103: dc.w 436,370,437,438,79,439,440,428
        even
MM_DictChunk_104: dc.w 1,441,442,443,444,445,446,393
        even
MM_DictChunk_105: dc.w 1,1,1,447,448,449,450,451
        even
MM_DictChunk_106: dc.w 452,364,453,454,79,80,60,428
        even
MM_DictChunk_107: dc.w 455,430,456,457,79,80,60,428
        even
MM_DictChunk_108: dc.w 458,459,460,461,79,80,60,428
        even
MM_DictChunk_109: dc.w 1,175,176,177,462,463,464,465
        even
MM_DictChunk_11: dc.w 45,46,47,48,49,50,51,52
        even
MM_DictChunk_110: dc.w 410,466,77,78,79,80,367,368
        even
MM_DictChunk_111: dc.w 467,468,469,470,79,80,122,471
        even
MM_DictChunk_112: dc.w 1,420,378,472,79,80,60,473
        even
MM_DictChunk_113: dc.w 474,475,476,477,478,479,480,1
        even
MM_DictChunk_114: dc.w 481,60,61,62,63,64,1,1
        even
MM_DictChunk_115: dc.w 481,60,61,65,66,67,1,1
        even
MM_DictChunk_116: dc.w 482,483,484,485,486,73,1,74
        even
MM_DictChunk_117: dc.w 487,76,77,78,79,80,81,82
        even
MM_DictChunk_118: dc.w 487,76,77,78,79,80,60,60
        even
MM_DictChunk_119: dc.w 488,91,92,93,1,1,1,1
        even
MM_DictChunk_12: dc.w 53,54,55,56,57,58,28,29
        even
MM_DictChunk_120: dc.w 489,490,61,65,66,67,1,1
        even
MM_DictChunk_121: dc.w 491,76,77,78,79,80,492,493
        even
MM_DictChunk_122: dc.w 494,76,77,78,79,103,104,105
        even
MM_DictChunk_123: dc.w 495,496,108,109,110,111,112,113
        even
MM_DictChunk_124: dc.w 1,1,1,1,1,1,1,497
        even
MM_DictChunk_125: dc.w 487,76,77,78,79,103,104,105
        even
MM_DictChunk_126: dc.w 1,1,1,1,1,498,499,500
        even
MM_DictChunk_127: dc.w 488,91,115,93,1,1,1,1
        even
MM_DictChunk_128: dc.w 481,501,502,118,119,120,121,1
        even
MM_DictChunk_129: dc.w 481,503,503,504,505,506,126,127
        even
MM_DictChunk_13: dc.w 59,60,61,62,63,64,1,1
        even
MM_DictChunk_130: dc.w 128,60,507,508,509,510,511,512
        even
MM_DictChunk_131: dc.w 135,136,137,513,514,113,140,141
        even
MM_DictChunk_132: dc.w 1,1,515,516,144,517,518,519
        even
MM_DictChunk_133: dc.w 489,60,60,520,521,522,65,66
        even
MM_DictChunk_134: dc.w 489,60,60,523,524,525,65,66
        even
MM_DictChunk_135: dc.w 526,527,155,156,1,1,1,1
        even
MM_DictChunk_136: dc.w 528,1,1,1,1,1,1,1
        even
MM_DictChunk_137: dc.w 1,529,530,531,532,533,534,535
        even
MM_DictChunk_138: dc.w 529,536,537,538,539,540,541,542
        even
MM_DictChunk_139: dc.w 1,1,543,544,545,546,547,548
        even
MM_DictChunk_14: dc.w 59,60,61,65,66,67,1,1
        even
MM_DictChunk_140: dc.w 1,529,549,550,551,552,553,554
        even
MM_DictChunk_141: dc.w 1,1,555,556,557,558,559,560
        even
MM_DictChunk_142: dc.w 561,562,563,564,565,562,566,567
        even
MM_DictChunk_143: dc.w 568,569,570,571,572,573,574,575
        even
MM_DictChunk_144: dc.w 1,1,576,577,1,1,1,1
        even
MM_DictChunk_145: dc.w 1,1,265,266,1,1,1,1
        even
MM_DictChunk_146: dc.w 578,579,580,581,582,583,584,585
        even
MM_DictChunk_147: dc.w 586,587,588,589,590,591,592,593
        even
MM_DictChunk_148: dc.w 594,595,596,597,598,595,599,600
        even
MM_DictChunk_149: dc.w 601,602,603,604,605,606,607,608
        even
MM_DictChunk_15: dc.w 68,69,70,71,72,73,1,74
        even
MM_DictChunk_150: dc.w 113,113,293,294,295,609,610,611
        even
MM_DictChunk_151: dc.w 1,1,1,1,1,1,612,613
        even
MM_DictChunk_152: dc.w 614,615,616,617,618,619,620,241
        even
MM_DictChunk_153: dc.w 287,288,621,290,622,623,624,625
        even
MM_DictChunk_154: dc.w 1,1,1,1,1,1,626,627
        even
MM_DictChunk_155: dc.w 1,1,1,1,287,288,289,628
        even
MM_DictChunk_156: dc.w 1,1,333,334,335,336,1,1
        even
MM_DictChunk_157: dc.w 340,322,323,324,1,1,1,1
        even
MM_DictChunk_158: dc.w 1,1,340,322,323,324,1,1
        even
MM_DictChunk_159: dc.w 629,595,596,597,598,595,599,600
        even
MM_DictChunk_16: dc.w 75,76,77,78,79,80,81,82
        even
MM_DictChunk_160: dc.w 630,631,365,632,79,80,367,633
        even
MM_DictChunk_161: dc.w 634,635,371,636,79,80,60,373
        even
MM_DictChunk_162: dc.w 1,1,1,374,375,637,638,378
        even
MM_DictChunk_163: dc.w 1,1,1,639,640,641,392,642
        even
MM_DictChunk_164: dc.w 1,1,1,643,644,645,646,378
        even
MM_DictChunk_165: dc.w 1,647,648,649,650,651,652,653
        even
MM_DictChunk_166: dc.w 1,175,654,655,656,657,658,659
        even
MM_DictChunk_167: dc.w 398,660,661,662,663,403,121,1
        even
MM_DictChunk_168: dc.w 404,664,665,78,79,407,408,409
        even
MM_DictChunk_169: dc.w 410,411,666,413,667,668,669,670
        even
MM_DictChunk_17: dc.w 1,83,84,85,86,87,88,89
        even
MM_DictChunk_170: dc.w 418,671,77,78,79,80,367,633
        even
MM_DictChunk_171: dc.w 1,420,421,672,79,80,367,633
        even
MM_DictChunk_172: dc.w 630,631,673,674,675,676,677,678
        even
MM_DictChunk_173: dc.w 679,680,681,682,683,434,684,678
        even
MM_DictChunk_174: dc.w 685,635,686,687,79,439,688,678
        even
MM_DictChunk_175: dc.w 1,689,690,691,692,693,694,642
        even
MM_DictChunk_176: dc.w 1,1,1,695,696,697,698,451
        even
MM_DictChunk_177: dc.w 529,536,529,536,699,700,701,384
        even
MM_DictChunk_178: dc.w 702,703,704,704,704,705,705,706
        even
MM_DictChunk_179: dc.w 707,708,709,710,711,712,712,713
        even
MM_DictChunk_18: dc.w 75,76,77,78,79,80,60,60
        even
MM_DictChunk_180: dc.w 1,1,1,714,715,716,717,718
        even
MM_DictChunk_181: dc.w 1,719,720,721,9,10,9,10
        even
MM_DictChunk_182: dc.w 722,60,61,62,63,723,1,1
        even
MM_DictChunk_183: dc.w 722,60,61,65,66,67,1,1
        even
MM_DictChunk_184: dc.w 724,725,726,727,728,729,1,74
        even
MM_DictChunk_185: dc.w 730,76,77,78,79,80,81,82
        even
MM_DictChunk_186: dc.w 730,76,77,78,79,80,60,60
        even
MM_DictChunk_187: dc.w 731,91,92,93,1,1,1,1
        even
MM_DictChunk_188: dc.w 732,733,61,65,66,67,1,1
        even
MM_DictChunk_189: dc.w 734,76,77,78,79,80,735,736
        even
MM_DictChunk_19: dc.w 90,91,92,93,1,1,1,1
        even
MM_DictChunk_190: dc.w 737,76,77,78,79,103,104,105
        even
MM_DictChunk_191: dc.w 738,739,108,109,110,111,112,113
        even
MM_DictChunk_192: dc.w 1,1,1,1,1,1,1,740
        even
MM_DictChunk_193: dc.w 731,91,115,93,1,1,1,1
        even
MM_DictChunk_194: dc.w 722,741,742,118,119,120,121,1
        even
MM_DictChunk_195: dc.w 722,743,743,744,745,746,126,127
        even
MM_DictChunk_196: dc.w 128,60,747,748,749,750,751,752
        even
MM_DictChunk_197: dc.w 135,136,137,753,754,113,140,141
        even
MM_DictChunk_198: dc.w 1,1,755,756,757,758,759,760
        even
MM_DictChunk_199: dc.w 732,60,60,761,762,763,65,66
        even
MM_DictChunk_2: dc.w 1,2,3,4,5,6,7,8
        even
MM_DictChunk_20: dc.w 94,95,61,65,66,67,1,1
        even
MM_DictChunk_200: dc.w 732,60,60,764,765,766,65,66
        even
MM_DictChunk_201: dc.w 153,767,155,156,1,1,1,1
        even
MM_DictChunk_202: dc.w 768,1,1,1,1,1,1,1
        even
MM_DictChunk_203: dc.w 769,1,1,1,1,1,1,1
        even
MM_DictChunk_204: dc.w 770,1,1,1,1,1,1,1
        even
MM_DictChunk_205: dc.w 1,529,771,772,773,774,775,776
        even
MM_DictChunk_206: dc.w 529,777,778,779,780,781,782,783
        even
MM_DictChunk_207: dc.w 1,1,543,784,785,786,787,788
        even
MM_DictChunk_208: dc.w 1,529,789,790,791,792,793,794
        even
MM_DictChunk_209: dc.w 529,789,795,796,797,798,799,800
        even
MM_DictChunk_21: dc.w 59,95,95,96,97,98,65,66
        even
MM_DictChunk_210: dc.w 801,802,803,804,805,806,807,808
        even
MM_DictChunk_211: dc.w 1,809,810,811,812,813,814,815
        even
MM_DictChunk_212: dc.w 1,543,784,816,817,785,786,787
        even
MM_DictChunk_213: dc.w 529,818,779,819,820,821,822,823
        even
MM_DictChunk_214: dc.w 737,76,824,78,79,103,825,105
        even
MM_DictChunk_215: dc.w 60,826,61,827,828,829,1,1
        even
MM_DictChunk_216: dc.w 830,831,832,833,834,835,126,127
        even
MM_DictChunk_217: dc.w 836,832,61,837,838,839,1,1
        even
MM_DictChunk_218: dc.w 840,841,842,843,844,120,121,1
        even
MM_DictChunk_219: dc.w 845,846,61,827,828,829,1,1
        even
MM_DictChunk_22: dc.w 99,76,77,78,79,80,100,101
        even
MM_DictChunk_220: dc.w 737,76,77,78,79,103,847,848
        even
MM_DictChunk_221: dc.w 849,841,846,850,851,852,65,66
        even
MM_DictChunk_222: dc.w 830,831,832,853,854,855,65,66
        even
MM_DictChunk_223: dc.w 60,856,61,837,838,839,1,1
        even
MM_DictChunk_224: dc.w 857,858,859,860,861,862,863,864
        even
MM_DictChunk_225: dc.w 865,1,1,1,1,1,1,1
        even
MM_DictChunk_226: dc.w 866,867,371,868,79,80,60,373
        even
MM_DictChunk_227: dc.w 1,1,379,380,381,382,869,384
        even
MM_DictChunk_228: dc.w 1,1,1,1,385,386,870,388
        even
MM_DictChunk_229: dc.w 1,1,1,871,872,873,874,875
        even
MM_DictChunk_23: dc.w 102,76,77,78,79,103,104,105
        even
MM_DictChunk_230: dc.w 1,1,1,876,877,878,879,378
        even
MM_DictChunk_231: dc.w 398,880,881,882,883,403,121,1
        even
MM_DictChunk_232: dc.w 404,884,885,78,79,407,408,409
        even
MM_DictChunk_233: dc.w 410,411,886,887,888,889,890,891
        even
MM_DictChunk_234: dc.w 418,892,77,78,79,80,367,893
        even
MM_DictChunk_235: dc.w 1,894,421,895,79,80,367,893
        even
MM_DictChunk_236: dc.w 896,897,898,899,900,901,902,903
        even
MM_DictChunk_237: dc.w 429,904,905,906,907,434,908,903
        even
MM_DictChunk_238: dc.w 909,867,910,911,79,439,912,903
        even
MM_DictChunk_239: dc.w 1,913,914,915,916,917,918,875
        even
MM_DictChunk_24: dc.w 106,107,108,109,110,111,112,113
        even
MM_DictChunk_240: dc.w 1,1,1,919,920,921,922,451
        even
MM_DictChunk_241: dc.w 529,777,529,777,923,924,925,384
        even
MM_DictChunk_242: dc.w 1,894,421,895,79,80,926,927
        even
MM_DictChunk_243: dc.w 410,411,928,929,930,931,932,933
        even
MM_DictChunk_244: dc.w 418,892,77,78,79,80,934,935
        even
MM_DictChunk_245: dc.w 896,897,365,936,79,80,926,927
        even
MM_DictChunk_246: dc.w 866,867,937,936,79,80,938,939
        even
MM_DictChunk_247: dc.w 940,904,905,906,907,434,941,935
        even
MM_DictChunk_248: dc.w 942,867,910,911,79,439,926,927
        even
MM_DictChunk_249: dc.w 943,475,476,477,478,479,480,1
        even
MM_DictChunk_25: dc.w 1,1,1,1,1,1,1,114
        even
MM_DictChunk_250: dc.w 944,945,946,946,946,947,947,948
        even
MM_DictChunk_251: dc.w 949,950,951,952,953,954,954,955
        even
MM_DictChunk_252: dc.w 1,1,1,956,957,958,959,960
        even
MM_DictChunk_253: dc.w 961,60,61,62,63,962,1,1
        even
MM_DictChunk_254: dc.w 961,60,61,65,66,67,1,1
        even
MM_DictChunk_255: dc.w 963,964,965,966,967,968,1,74
        even
MM_DictChunk_256: dc.w 969,76,77,78,79,103,104,105
        even
MM_DictChunk_257: dc.w 970,971,108,109,110,111,112,113
        even
MM_DictChunk_258: dc.w 1,1,1,1,1,1,1,972
        even
MM_DictChunk_259: dc.w 973,91,115,93,1,1,1,1
        even
MM_DictChunk_26: dc.w 75,76,77,78,79,103,104,105
        even
MM_DictChunk_260: dc.w 974,975,155,156,1,1,1,1
        even
MM_DictChunk_261: dc.w 1,1,976,977,978,979,980,981
        even
MM_DictChunk_262: dc.w 1,529,982,983,984,985,986,987
        even
MM_DictChunk_263: dc.w 529,988,989,990,991,992,993,994
        even
MM_DictChunk_264: dc.w 1,1,543,995,996,997,998,999
        even
MM_DictChunk_265: dc.w 1,529,1000,1001,1002,1003,1004,1005
        even
MM_DictChunk_266: dc.w 1,1006,1007,1008,1009,1010,1011,1012
        even
MM_DictChunk_267: dc.w 91,92,93,1,1,1,1,1
        even
MM_DictChunk_268: dc.w 60,1013,1014,1015,1016,1,1,1
        even
MM_DictChunk_269: dc.w 1017,1018,1019,65,66,1020,1021,1
        even
MM_DictChunk_27: dc.w 90,91,115,93,1,1,1,1
        even
MM_DictChunk_270: dc.w 1022,1023,1024,1025,66,1026,1027,1
        even
MM_DictChunk_271: dc.w 1028,1029,1030,1031,1032,1020,1021,1
        even
MM_DictChunk_272: dc.w 1033,1034,1035,1036,1037,1,1,1
        even
MM_DictChunk_273: dc.w 1,1038,1039,1040,1041,1042,1043,1044
        even
MM_DictChunk_274: dc.w 1045,1046,1047,1015,1016,1,1,1
        even
MM_DictChunk_275: dc.w 1048,1049,1050,65,66,1020,1021,1
        even
MM_DictChunk_276: dc.w 1051,1052,1053,1031,1032,1020,1021,1
        even
MM_DictChunk_277: dc.w 1054,1055,1056,1057,1058,1020,1021,1
        even
MM_DictChunk_278: dc.w 1059,1060,1061,1062,1063,1060,1064,1065
        even
MM_DictChunk_279: dc.w 1066,1067,1068,1069,1070,1071,1072,1073
        even
MM_DictChunk_28: dc.w 59,116,117,118,119,120,121,1
        even
MM_DictChunk_280: dc.w 1074,1075,1076,1077,1078,1079,1080,1081
        even
MM_DictChunk_281: dc.w 1082,1083,1084,1085,1086,1087,1088,1089
        even
MM_DictChunk_282: dc.w 1090,1091,1092,1093,1094,1095,1096,1097
        even
MM_DictChunk_283: dc.w 1,1,1,1,1,1,1098,1099
        even
MM_DictChunk_284: dc.w 287,288,621,290,622,1100,624,625
        even
MM_DictChunk_285: dc.w 1,1,1,1,1101,1102,1103,1104
        even
MM_DictChunk_286: dc.w 1101,1102,1103,1104,1105,1106,1,1
        even
MM_DictChunk_287: dc.w 1105,1106,1,1,1,1,1,1
        even
MM_DictChunk_288: dc.w 1107,1108,1109,1110,1111,1108,1111,1112
        even
MM_DictChunk_289: dc.w 1113,1114,365,1115,79,80,367,1116
        even
MM_DictChunk_29: dc.w 59,122,122,123,124,125,126,127
        even
MM_DictChunk_290: dc.w 1117,1118,371,1119,79,80,60,373
        even
MM_DictChunk_291: dc.w 1,1,1,1,385,386,1120,388
        even
MM_DictChunk_292: dc.w 1,1,1,1121,1122,1123,1124,1125
        even
MM_DictChunk_293: dc.w 1,1,1,1126,1127,1128,1129,378
        even
MM_DictChunk_294: dc.w 398,1130,1131,1132,1133,403,121,1
        even
MM_DictChunk_295: dc.w 404,1134,1135,78,79,407,408,409
        even
MM_DictChunk_296: dc.w 410,411,1136,1137,1138,1139,1140,1141
        even
MM_DictChunk_297: dc.w 418,1142,77,78,79,80,367,1116
        even
MM_DictChunk_298: dc.w 1143,1144,1145,1146,1147,1148,1149,1150
        even
MM_DictChunk_299: dc.w 378,1151,1152,1153,1154,1155,1156,1157
        even
MM_DictChunk_3: dc.w 9,10,11,12,9,10,9,10
        even
MM_DictChunk_30: dc.w 128,60,129,130,131,132,133,134
        even
MM_DictChunk_300: dc.w 453,1151,1158,1159,1154,1160,1161,1162
        even
MM_DictChunk_301: dc.w 456,1163,1164,1165,1154,1166,1167,60
        even
MM_DictChunk_302: dc.w 1168,1169,1170,1171,1172,1173,1174,1175
        even
MM_DictChunk_303: dc.w 456,1176,1177,1178,1179,1180,1181,1182
        even
MM_DictChunk_304: dc.w 1183,1184,1185,1186,1187,1188,1189,1
        even
MM_DictChunk_305: dc.w 1,1190,1191,1192,1193,1194,1195,1196
        even
MM_DictChunk_306: dc.w 1,1197,1198,1199,1200,1201,1202,1203
        even
MM_DictChunk_307: dc.w 453,1151,1158,1159,1154,1055,1056,1162
        even
MM_DictChunk_308: dc.w 378,1151,1152,1153,1154,1204,1205,1206
        even
MM_DictChunk_309: dc.w 1168,1169,1170,1171,1172,1207,1208,1175
        even
MM_DictChunk_31: dc.w 135,136,137,138,139,113,140,141
        even
MM_DictChunk_310: dc.w 1209,475,476,477,478,479,480,1
        even
MM_DictChunk_311: dc.w 1210,1211,1212,1212,1212,1213,1213,1214
        even
MM_DictChunk_312: dc.w 1215,1216,1217,1218,1219,1220,1220,1221
        even
MM_DictChunk_313: dc.w 1,1,1,1222,1223,1224,1225,1226
        even
MM_DictChunk_314: dc.w 1227,1,1,1,1,1,1,1
        even
MM_DictChunk_315: dc.w 1228,1229,1230,1231,1232,1233,21,10
        even
MM_DictChunk_316: dc.w 45,46,47,48,49,50,1234,1235
        even
MM_DictChunk_317: dc.w 1220,1220,1220,1220,1220,1220,1220,1221
        even
MM_DictChunk_318: dc.w 1,1215,1216,1236,1237,1238,1239,1220
        even
MM_DictChunk_319: dc.w 1,529,1240,1241,1242,1243,1244,1245
        even
MM_DictChunk_32: dc.w 1,1,142,143,144,145,146,147
        even
MM_DictChunk_320: dc.w 529,1246,1247,1248,1249,1250,1251,1252
        even
MM_DictChunk_321: dc.w 1,1,543,1253,1254,1255,1256,1257
        even
MM_DictChunk_322: dc.w 1,529,1258,1259,1260,1261,1262,1263
        even
MM_DictChunk_323: dc.w 1,1264,1265,1266,1267,1268,1269,1
        even
MM_DictChunk_324: dc.w 1270,1271,1,1,1,1,1,1
        even
MM_DictChunk_325: dc.w 1272,1273,1274,1275,1276,1277,1,1
        even
MM_DictChunk_326: dc.w 1278,1279,1280,1281,1282,1283,1284,1021
        even
MM_DictChunk_327: dc.w 65,66,1285,1286,1287,1288,1289,1290
        even
MM_DictChunk_328: dc.w 1291,66,1292,1293,1294,1295,1,1
        even
MM_DictChunk_329: dc.w 1296,1297,1,1,1,1,1,1
        even
MM_DictChunk_33: dc.w 94,60,60,96,148,149,65,66
        even
MM_DictChunk_330: dc.w 1,1298,1299,1300,1301,1302,1303,1304
        even
MM_DictChunk_331: dc.w 801,1305,1306,1307,1308,1309,1310,1311
        even
MM_DictChunk_332: dc.w 1,1,529,1312,1313,1314,1315,1316
        even
MM_DictChunk_333: dc.w 1,1,1,1317,1318,1319,1320,1321
        even
MM_DictChunk_334: dc.w 1,1,1,1322,1323,1324,1325,1326
        even
MM_DictChunk_335: dc.w 1327,1328,1329,1330,1331,1332,160,1
        even
MM_DictChunk_336: dc.w 1333,1334,1335,1336,1337,1338,1339,1272
        even
MM_DictChunk_337: dc.w 1340,1341,1342,1343,1344,1345,1346,1347
        even
MM_DictChunk_338: dc.w 1340,1341,1342,1348,1349,1350,1351,1347
        even
MM_DictChunk_339: dc.w 1352,1353,1354,1355,1356,1353,1357,1358
        even
MM_DictChunk_34: dc.w 94,60,60,150,151,152,65,66
        even
MM_DictChunk_340: dc.w 1359,1360,1361,1362,1363,1364,1365,1366
        even
MM_DictChunk_341: dc.w 1367,1368,1369,1370,1371,1372,1373,1374
        even
MM_DictChunk_342: dc.w 1375,1376,1377,1378,1379,1380,1381,1382
        even
MM_DictChunk_343: dc.w 1383,1384,1385,1386,1387,1384,1388,1389
        even
MM_DictChunk_344: dc.w 1390,1391,1392,1393,1394,1395,1396,1397
        even
MM_DictChunk_345: dc.w 1398,1395,1396,1397,241,241,241,241
        even
MM_DictChunk_346: dc.w 1399,1400,1401,1402,1403,1404,1405,1406
        even
MM_DictChunk_347: dc.w 1,1,1,1,1,1,1407,1408
        even
MM_DictChunk_348: dc.w 287,288,621,290,622,1409,624,625
        even
MM_DictChunk_349: dc.w 1,1,1,1,1,1,1410,1411
        even
MM_DictChunk_35: dc.w 153,154,155,156,1,1,1,1
        even
MM_DictChunk_350: dc.w 1,1,1,1,1412,1413,1414,1415
        even
MM_DictChunk_351: dc.w 1412,1413,1414,1415,1416,1417,1,1
        even
MM_DictChunk_352: dc.w 1416,1417,1,1,1,1,1,1
        even
MM_DictChunk_353: dc.w 1418,1419,1420,1421,1422,1423,1424,1425
        even
MM_DictChunk_354: dc.w 1426,1427,1428,1429,1430,1427,1431,1432
        even
MM_DictChunk_355: dc.w 1359,1433,1434,1435,1436,1437,1438,1439
        even
MM_DictChunk_356: dc.w 1,1,1440,1441,185,186,1442,1443
        even
MM_DictChunk_357: dc.w 1444,1445,1446,241,241,241,241,241
        even
MM_DictChunk_358: dc.w 1143,1333,1447,1448,1449,1450,1451,1452
        even
MM_DictChunk_359: dc.w 378,1333,1334,1335,1336,1337,1338,1339
        even
MM_DictChunk_36: dc.w 157,1,1,1,1,1,1,1
        even
MM_DictChunk_360: dc.w 453,1340,1341,1342,1343,1344,1345,1346
        even
MM_DictChunk_361: dc.w 456,1340,1341,1342,1348,1349,1350,1351
        even
MM_DictChunk_362: dc.w 434,411,1453,1454,1455,1456,1457,1458
        even
MM_DictChunk_363: dc.w 378,466,1459,1460,1461,1462,1463,1464
        even
MM_DictChunk_364: dc.w 1465,1466,1467,1468,1469,1470,1471,1472
        even
MM_DictChunk_365: dc.w 1,1,1473,1474,1318,1319,1320,1321
        even
MM_DictChunk_366: dc.w 1,1,1475,1476,1323,1324,1325,1326
        even
MM_DictChunk_367: dc.w 1,1,1477,1478,1479,1480,1481,1482
        even
MM_DictChunk_368: dc.w 411,1453,1483,1484,1485,1486,1487,1488
        even
MM_DictChunk_37: dc.w 158,1,1,1,1,1,1,1
        even
MM_DictChunk_38: dc.w 159,1,1,1,1,1,1,1
        even
MM_DictChunk_39: dc.w 160,1,1,1,1,1,1,1
        even
MM_DictChunk_4: dc.w 1,1,1,1,1,13,14,15
        even
MM_DictChunk_40: dc.w 161,1,1,1,1,1,1,1
        even
MM_DictChunk_41: dc.w 1,1,1,1,1,1,162,163
        even
MM_DictChunk_42: dc.w 1,1,1,1,1,164,165,166
        even
MM_DictChunk_43: dc.w 167,122,61,62,63,64,1,1
        even
MM_DictChunk_44: dc.w 60,60,61,65,66,67,1,1
        even
MM_DictChunk_45: dc.w 168,169,170,171,172,173,174,173
        even
MM_DictChunk_46: dc.w 175,176,177,178,179,180,181,182
        even
MM_DictChunk_47: dc.w 1,1,183,184,185,186,187,188
        even
MM_DictChunk_48: dc.w 20,189,190,191,192,9,193,194
        even
MM_DictChunk_49: dc.w 195,196,197,198,199,200,201,201
        even
MM_DictChunk_5: dc.w 9,16,17,18,19,20,21,10
        even
MM_DictChunk_50: dc.w 202,203,204,205,206,203,207,208
        even
MM_DictChunk_51: dc.w 209,210,211,212,213,214,215,216
        even
MM_DictChunk_52: dc.w 217,218,219,220,221,222,223,1
        even
MM_DictChunk_53: dc.w 1,1,1,1,224,225,226,227
        even
MM_DictChunk_54: dc.w 1,1,1,1,228,229,217,218
        even
MM_DictChunk_55: dc.w 230,231,232,233,234,235,236,237
        even
MM_DictChunk_56: dc.w 238,239,240,241,241,241,241,241
        even
MM_DictChunk_57: dc.w 242,243,244,245,246,247,248,249
        even
MM_DictChunk_58: dc.w 250,251,252,253,254,255,256,257
        even
MM_DictChunk_59: dc.w 258,259,260,261,262,259,263,264
        even
MM_DictChunk_6: dc.w 22,23,24,25,26,27,28,29
        even
MM_DictChunk_60: dc.w 1,1,1,1,265,266,1,1
        even
MM_DictChunk_61: dc.w 267,268,269,270,271,272,273,274
        even
MM_DictChunk_62: dc.w 275,275,275,276,185,186,277,278
        even
MM_DictChunk_63: dc.w 279,280,281,282,283,284,285,286
        even
MM_DictChunk_64: dc.w 1,1,287,288,289,290,291,292
        even
MM_DictChunk_65: dc.w 1,1,1,1,293,294,295,296
        even
MM_DictChunk_66: dc.w 1,1,1,1,1,1,297,298
        even
MM_DictChunk_67: dc.w 1,1,1,1,299,300,193,194
        even
MM_DictChunk_68: dc.w 195,301,302,303,304,305,275,275
        even
MM_DictChunk_69: dc.w 195,196,197,198,199,200,201,195
        even
MM_DictChunk_7: dc.w 30,31,32,33,33,33,32,34
        even
MM_DictChunk_70: dc.w 265,266,1,1,1,1,1,1
        even
MM_DictChunk_71: dc.w 293,294,295,306,307,308,309,310
        even
MM_DictChunk_72: dc.w 1,1,1,1,1,1,311,312
        even
MM_DictChunk_73: dc.w 313,314,315,316,317,318,319,320
        even
MM_DictChunk_74: dc.w 1,1,1,1,321,322,323,324
        even
MM_DictChunk_75: dc.w 217,218,1,1,1,1,1,1
        even
MM_DictChunk_76: dc.w 325,326,327,328,329,330,331,332
        even
MM_DictChunk_77: dc.w 1,1,1,1,333,334,335,336
        even
MM_DictChunk_78: dc.w 333,334,335,336,1,1,1,1
        even
MM_DictChunk_79: dc.w 335,336,1,1,1,1,1,1
        even
MM_DictChunk_8: dc.w 1,1,1,1,1,1,35,36
        even
MM_DictChunk_80: dc.w 337,338,1,1,1,1,1,1
        even
MM_DictChunk_81: dc.w 1,1,1,1,1,1,333,334
        even
MM_DictChunk_82: dc.w 1,1,339,1,1,1,340,322
        even
MM_DictChunk_83: dc.w 323,324,1,1,1,341,1,1
        even
MM_DictChunk_84: dc.w 217,218,342,343,21,344,345,346
        even
MM_DictChunk_85: dc.w 1,347,265,266,20,10,9,10
        even
MM_DictChunk_86: dc.w 348,349,350,351,352,353,354,353
        even
MM_DictChunk_87: dc.w 346,344,9,10,9,10,217,218
        even
MM_DictChunk_88: dc.w 355,356,357,358,359,360,361,362
        even
MM_DictChunk_89: dc.w 363,364,365,366,79,80,367,368
        even
MM_DictChunk_9: dc.w 1,1,1,1,1,1,37,38
        even
MM_DictChunk_90: dc.w 369,370,371,372,79,80,60,373
        even
MM_DictChunk_91: dc.w 1,1,1,374,375,376,377,378
        even
MM_DictChunk_92: dc.w 1,1,379,380,381,382,383,384
        even
MM_DictChunk_93: dc.w 1,1,1,1,385,386,387,388
        even
MM_DictChunk_94: dc.w 1,1,1,389,390,391,392,393
        even
MM_DictChunk_95: dc.w 1,1,1,394,395,396,397,378
        even
MM_DictChunk_96: dc.w 398,399,400,401,402,403,121,1
        even
MM_DictChunk_97: dc.w 404,405,406,78,79,407,408,409
        even
MM_DictChunk_98: dc.w 410,411,412,413,414,415,416,417
        even
MM_DictChunk_99: dc.w 418,419,77,78,79,80,367,368
        even
MM_Animation1: dc.w 3
        dc.l MM_Animation1_0,MM_Animation1_1,MM_Animation1_2
        even
MM_Animation2: dc.w 3
        dc.l MM_Animation2_0,MM_Animation2_1,MM_Animation2_2
        even
MM_Animation3: dc.w 3
        dc.l MM_Animation3_0,MM_Animation3_1,MM_Animation3_2
        even
MM_Animation4: dc.w 3
        dc.l MM_Animation4_0,MM_Animation4_1,MM_Animation4_2
        even
MM_AtlasInfo: dc.l MM_AtlasLow0,MM_AtlasHigh1
        dc.w 3072,2880
        even
MM_PaletteFrames2: incbin "artunc/MM Scenery/MM_PaletteFrames2.bin"
        even
        even
MM_TransferPaletteProgram: dc.l MM_Cycles009B930A
        even
MM_Packed1End:
        if *>$0F0000
        inform 3,"MM Packed 1 exceeds audited ROM hole"
        endc
