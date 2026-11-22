; Derived lossless row-pair dictionary. Regenerate with build_native_row_dictionaries.py.
; Generated Chaotix Techno Tower resident native terrain.
CTTZ_SharedArt: incbin "artnem/CTTZ Shared Terrain.bin"
        even
CTTZ_SharedArtTiles: equ 764
CTTZ1_MD_Blocks: equ 0
        even
CTTZ1_MD_Chunks: incbin "artunc/CTTZ1-MD Runtime Chunks.kos"
        even
CTTZ1_MD_Layout: incbin "artunc/CTTZ1-MD Packed Layout.kos"
        even
CTTZ1_MD_Regions: incbin "artunc/CTTZ1-MD Packed Regions.kos"
        even
CTTZ1_MD_Primary: incbin "collide/CTTZ1-MD Primary.bin"
        even
CTTZ1_MD_Secondary: equ CTTZ1_MD_Primary
CTTZ1_MD_Rows:
        dc.l CTTZ_DictChunk_0,CTTZ_DictChunk_50,CTTZ_DictChunk_1,CTTZ_DictChunk_82
        dc.l CTTZ_DictChunk_133,CTTZ_DictChunk_62,CTTZ_DictChunk_137,CTTZ_DictChunk_78
        dc.l CTTZ_DictChunk_2,CTTZ_DictChunk_16,CTTZ_DictChunk_9,CTTZ_DictChunk_37
        dc.l CTTZ_DictChunk_10,CTTZ_DictChunk_11,CTTZ_DictChunk_292,CTTZ_DictChunk_8
        dc.l CTTZ_DictChunk_12,CTTZ_DictChunk_13,CTTZ_DictChunk_14,CTTZ_DictChunk_15
        dc.l CTTZ_DictChunk_17,CTTZ_DictChunk_18,CTTZ_DictChunk_75,CTTZ_DictChunk_79
        dc.l CTTZ_DictChunk_306,CTTZ_DictChunk_3,CTTZ_DictChunk_19,CTTZ_DictChunk_20
        dc.l CTTZ_DictChunk_21,CTTZ_DictChunk_80,CTTZ_DictChunk_35,CTTZ_DictChunk_307
        dc.l CTTZ_DictChunk_177,CTTZ_DictChunk_22,CTTZ_DictChunk_23,CTTZ_DictChunk_24
        dc.l CTTZ_DictChunk_25,CTTZ_DictChunk_26,CTTZ_DictChunk_27,CTTZ_DictChunk_28
        dc.l CTTZ_DictChunk_29,CTTZ_DictChunk_30,CTTZ_DictChunk_31,CTTZ_DictChunk_32
        dc.l CTTZ_DictChunk_33,CTTZ_DictChunk_77,CTTZ_DictChunk_34,CTTZ_DictChunk_36
        dc.l CTTZ_DictChunk_4,CTTZ_DictChunk_55,CTTZ_DictChunk_57,CTTZ_DictChunk_129
        dc.l CTTZ_DictChunk_170,CTTZ_DictChunk_38,CTTZ_DictChunk_39,CTTZ_DictChunk_40
        dc.l CTTZ_DictChunk_41,CTTZ_DictChunk_42,CTTZ_DictChunk_43,CTTZ_DictChunk_288
        dc.l CTTZ_DictChunk_44,CTTZ_DictChunk_45,CTTZ_DictChunk_309,CTTZ_DictChunk_176
        dc.l CTTZ_DictChunk_49,CTTZ_DictChunk_59,CTTZ_DictChunk_60,CTTZ_DictChunk_278
        dc.l CTTZ_DictChunk_175,CTTZ_DictChunk_46,CTTZ_DictChunk_47,CTTZ_DictChunk_48
        dc.l CTTZ_DictChunk_52,CTTZ_DictChunk_183,CTTZ_DictChunk_53,CTTZ_DictChunk_54
        dc.l CTTZ_DictChunk_56,CTTZ_DictChunk_193,CTTZ_DictChunk_200,CTTZ_DictChunk_135
        dc.l CTTZ_DictChunk_198,CTTZ_DictChunk_58,CTTZ_DictChunk_266,CTTZ_DictChunk_63
        dc.l CTTZ_DictChunk_138,CTTZ_DictChunk_65,CTTZ_DictChunk_66,CTTZ_DictChunk_67
        dc.l CTTZ_DictChunk_272,CTTZ_DictChunk_68,CTTZ_DictChunk_280,CTTZ_DictChunk_74
        dc.l CTTZ_DictChunk_76,CTTZ_DictChunk_305,CTTZ_DictChunk_81,CTTZ_DictChunk_83
        dc.l CTTZ_DictChunk_84,CTTZ_DictChunk_85,CTTZ_DictChunk_86,CTTZ_DictChunk_87
        dc.l CTTZ_DictChunk_88,CTTZ_DictChunk_89,CTTZ_DictChunk_90,CTTZ_DictChunk_91
        dc.l CTTZ_DictChunk_92,CTTZ_DictChunk_93,CTTZ_DictChunk_94,CTTZ_DictChunk_95
        dc.l CTTZ_DictChunk_96,CTTZ_DictChunk_97,CTTZ_DictChunk_98,CTTZ_DictChunk_99
        dc.l CTTZ_DictChunk_100,CTTZ_DictChunk_101,CTTZ_DictChunk_102,CTTZ_DictChunk_105
        dc.l CTTZ_DictChunk_106,CTTZ_DictChunk_107,CTTZ_DictChunk_108,CTTZ_DictChunk_104
CTTZ1_SN_Blocks: equ 0
CTTZ1_SN_Art: equ CTTZ1_MD_Art
        even
CTTZ1_SN_Chunks: equ CTTZ1_MD_Chunks
        even
CTTZ1_SN_Layout: incbin "artunc/CTTZ1-SN Packed Layout.kos"
        even
CTTZ1_SN_Regions: equ CTTZ1_MD_Regions
CTTZ1_SN_Primary: incbin "collide/CTTZ1-SN Primary.bin"
        even
CTTZ1_SN_Secondary: equ CTTZ1_SN_Primary
CTTZ1_SN_Rows:
        dc.l CTTZ_DictChunk_0,CTTZ_DictChunk_50,CTTZ_DictChunk_1,CTTZ_DictChunk_82
        dc.l CTTZ_DictChunk_133,CTTZ_DictChunk_62,CTTZ_DictChunk_137,CTTZ_DictChunk_78
        dc.l CTTZ_DictChunk_2,CTTZ_DictChunk_16,CTTZ_DictChunk_9,CTTZ_DictChunk_37
        dc.l CTTZ_DictChunk_10,CTTZ_DictChunk_11,CTTZ_DictChunk_292,CTTZ_DictChunk_8
        dc.l CTTZ_DictChunk_12,CTTZ_DictChunk_13,CTTZ_DictChunk_14,CTTZ_DictChunk_15
        dc.l CTTZ_DictChunk_17,CTTZ_DictChunk_18,CTTZ_DictChunk_75,CTTZ_DictChunk_79
        dc.l CTTZ_DictChunk_306,CTTZ_DictChunk_3,CTTZ_DictChunk_19,CTTZ_DictChunk_20
        dc.l CTTZ_DictChunk_21,CTTZ_DictChunk_80,CTTZ_DictChunk_35,CTTZ_DictChunk_307
        dc.l CTTZ_DictChunk_177,CTTZ_DictChunk_22,CTTZ_DictChunk_23,CTTZ_DictChunk_24
        dc.l CTTZ_DictChunk_25,CTTZ_DictChunk_26,CTTZ_DictChunk_27,CTTZ_DictChunk_28
        dc.l CTTZ_DictChunk_29,CTTZ_DictChunk_30,CTTZ_DictChunk_31,CTTZ_DictChunk_32
        dc.l CTTZ_DictChunk_33,CTTZ_DictChunk_77,CTTZ_DictChunk_34,CTTZ_DictChunk_36
        dc.l CTTZ_DictChunk_4,CTTZ_DictChunk_55,CTTZ_DictChunk_57,CTTZ_DictChunk_129
        dc.l CTTZ_DictChunk_170,CTTZ_DictChunk_38,CTTZ_DictChunk_39,CTTZ_DictChunk_40
        dc.l CTTZ_DictChunk_41,CTTZ_DictChunk_42,CTTZ_DictChunk_43,CTTZ_DictChunk_288
        dc.l CTTZ_DictChunk_44,CTTZ_DictChunk_45,CTTZ_DictChunk_309,CTTZ_DictChunk_176
        dc.l CTTZ_DictChunk_49,CTTZ_DictChunk_59,CTTZ_DictChunk_60,CTTZ_DictChunk_278
        dc.l CTTZ_DictChunk_175,CTTZ_DictChunk_46,CTTZ_DictChunk_47,CTTZ_DictChunk_48
        dc.l CTTZ_DictChunk_52,CTTZ_DictChunk_183,CTTZ_DictChunk_53,CTTZ_DictChunk_54
        dc.l CTTZ_DictChunk_56,CTTZ_DictChunk_193,CTTZ_DictChunk_200,CTTZ_DictChunk_135
        dc.l CTTZ_DictChunk_198,CTTZ_DictChunk_58,CTTZ_DictChunk_266,CTTZ_DictChunk_63
        dc.l CTTZ_DictChunk_138,CTTZ_DictChunk_65,CTTZ_DictChunk_66,CTTZ_DictChunk_67
        dc.l CTTZ_DictChunk_272,CTTZ_DictChunk_68,CTTZ_DictChunk_280,CTTZ_DictChunk_74
        dc.l CTTZ_DictChunk_76,CTTZ_DictChunk_305,CTTZ_DictChunk_81,CTTZ_DictChunk_83
        dc.l CTTZ_DictChunk_84,CTTZ_DictChunk_85,CTTZ_DictChunk_86,CTTZ_DictChunk_87
        dc.l CTTZ_DictChunk_88,CTTZ_DictChunk_89,CTTZ_DictChunk_90,CTTZ_DictChunk_91
        dc.l CTTZ_DictChunk_92,CTTZ_DictChunk_93,CTTZ_DictChunk_94,CTTZ_DictChunk_95
        dc.l CTTZ_DictChunk_96,CTTZ_DictChunk_97,CTTZ_DictChunk_98,CTTZ_DictChunk_103
        dc.l CTTZ_DictChunk_99,CTTZ_DictChunk_109,CTTZ_DictChunk_110,CTTZ_DictChunk_105
        dc.l CTTZ_DictChunk_106,CTTZ_DictChunk_107,CTTZ_DictChunk_108,CTTZ_DictChunk_104
CTTZ2_MD_Blocks: equ 0
CTTZ2_MD_Art: incbin "artnem/CTTZ2-MD Runtime Terrain.bin"
        even
CTTZ2_MD_Chunks: incbin "artunc/CTTZ2-MD Runtime Chunks.kos"
        even
CTTZ2_MD_Layout: incbin "artunc/CTTZ2-MD Packed Layout.kos"
        even
CTTZ2_MD_Regions: equ CTTZ1_MD_Regions
CTTZ2_MD_Primary: incbin "collide/CTTZ2-MD Primary.bin"
        even
CTTZ2_MD_Secondary: equ CTTZ2_MD_Primary
CTTZ2_MD_Rows:
        dc.l CTTZ_DictChunk_0,CTTZ_DictChunk_50,CTTZ_DictChunk_1,CTTZ_DictChunk_82
        dc.l CTTZ_DictChunk_133,CTTZ_DictChunk_62,CTTZ_DictChunk_137,CTTZ_DictChunk_111
        dc.l CTTZ_DictChunk_2,CTTZ_DictChunk_16,CTTZ_DictChunk_9,CTTZ_DictChunk_37
        dc.l CTTZ_DictChunk_10,CTTZ_DictChunk_11,CTTZ_DictChunk_292,CTTZ_DictChunk_8
        dc.l CTTZ_DictChunk_13,CTTZ_DictChunk_14,CTTZ_DictChunk_15,CTTZ_DictChunk_17
        dc.l CTTZ_DictChunk_18,CTTZ_DictChunk_75,CTTZ_DictChunk_79,CTTZ_DictChunk_306
        dc.l CTTZ_DictChunk_3,CTTZ_DictChunk_112,CTTZ_DictChunk_113,CTTZ_DictChunk_114
        dc.l CTTZ_DictChunk_19,CTTZ_DictChunk_20,CTTZ_DictChunk_21,CTTZ_DictChunk_115
        dc.l CTTZ_DictChunk_80,CTTZ_DictChunk_35,CTTZ_DictChunk_307,CTTZ_DictChunk_177
        dc.l CTTZ_DictChunk_22,CTTZ_DictChunk_23,CTTZ_DictChunk_295,CTTZ_DictChunk_296
        dc.l CTTZ_DictChunk_298,CTTZ_DictChunk_116,CTTZ_DictChunk_117,CTTZ_DictChunk_118
        dc.l CTTZ_DictChunk_27,CTTZ_DictChunk_119,CTTZ_DictChunk_120,CTTZ_DictChunk_31
        dc.l CTTZ_DictChunk_69,CTTZ_DictChunk_121,CTTZ_DictChunk_122,CTTZ_DictChunk_32
        dc.l CTTZ_DictChunk_33,CTTZ_DictChunk_77,CTTZ_DictChunk_34,CTTZ_DictChunk_36
        dc.l CTTZ_DictChunk_5,CTTZ_DictChunk_4,CTTZ_DictChunk_55,CTTZ_DictChunk_57
        dc.l CTTZ_DictChunk_129,CTTZ_DictChunk_170,CTTZ_DictChunk_123,CTTZ_DictChunk_38
        dc.l CTTZ_DictChunk_39,CTTZ_DictChunk_124,CTTZ_DictChunk_40,CTTZ_DictChunk_125
        dc.l CTTZ_DictChunk_41,CTTZ_DictChunk_42,CTTZ_DictChunk_72,CTTZ_DictChunk_43
        dc.l CTTZ_DictChunk_288,CTTZ_DictChunk_126,CTTZ_DictChunk_127,CTTZ_DictChunk_128
        dc.l CTTZ_DictChunk_130,CTTZ_DictChunk_309,CTTZ_DictChunk_176,CTTZ_DictChunk_131
        dc.l CTTZ_DictChunk_132,CTTZ_DictChunk_59,CTTZ_DictChunk_60,CTTZ_DictChunk_278
        dc.l CTTZ_DictChunk_175,CTTZ_DictChunk_46,CTTZ_DictChunk_47,CTTZ_DictChunk_48
        dc.l CTTZ_DictChunk_52,CTTZ_DictChunk_53,CTTZ_DictChunk_134,CTTZ_DictChunk_61
        dc.l CTTZ_DictChunk_193,CTTZ_DictChunk_200,CTTZ_DictChunk_135,CTTZ_DictChunk_58
        dc.l CTTZ_DictChunk_136,CTTZ_DictChunk_63,CTTZ_DictChunk_138,CTTZ_DictChunk_65
        dc.l CTTZ_DictChunk_66,CTTZ_DictChunk_67,CTTZ_DictChunk_272,CTTZ_DictChunk_68
        dc.l CTTZ_DictChunk_280,CTTZ_DictChunk_74,CTTZ_DictChunk_76,CTTZ_DictChunk_305
        dc.l CTTZ_DictChunk_81,CTTZ_DictChunk_83,CTTZ_DictChunk_84,CTTZ_DictChunk_85
        dc.l CTTZ_DictChunk_86,CTTZ_DictChunk_89,CTTZ_DictChunk_90,CTTZ_DictChunk_91
        dc.l CTTZ_DictChunk_92,CTTZ_DictChunk_139,CTTZ_DictChunk_140,CTTZ_DictChunk_71
        dc.l CTTZ_DictChunk_141,CTTZ_DictChunk_142,CTTZ_DictChunk_143,CTTZ_DictChunk_144
        dc.l CTTZ_DictChunk_145,CTTZ_DictChunk_146,CTTZ_DictChunk_99,CTTZ_DictChunk_100
        dc.l CTTZ_DictChunk_101,CTTZ_DictChunk_102,CTTZ_DictChunk_147,CTTZ_DictChunk_148
        dc.l CTTZ_DictChunk_149,CTTZ_DictChunk_150,CTTZ_DictChunk_151
CTTZ2_SN_Blocks: equ 0
CTTZ2_SN_Art: equ CTTZ2_MD_Art
        even
CTTZ2_SN_Chunks: equ CTTZ2_MD_Chunks
        even
CTTZ2_SN_Layout: incbin "artunc/CTTZ2-SN Packed Layout.kos"
        even
CTTZ2_SN_Regions: equ CTTZ1_MD_Regions
CTTZ2_SN_Primary: incbin "collide/CTTZ2-SN Primary.bin"
        even
CTTZ2_SN_Secondary: equ CTTZ2_SN_Primary
CTTZ2_SN_Rows:
        dc.l CTTZ_DictChunk_0,CTTZ_DictChunk_50,CTTZ_DictChunk_1,CTTZ_DictChunk_82
        dc.l CTTZ_DictChunk_133,CTTZ_DictChunk_62,CTTZ_DictChunk_137,CTTZ_DictChunk_111
        dc.l CTTZ_DictChunk_2,CTTZ_DictChunk_16,CTTZ_DictChunk_9,CTTZ_DictChunk_37
        dc.l CTTZ_DictChunk_10,CTTZ_DictChunk_11,CTTZ_DictChunk_292,CTTZ_DictChunk_8
        dc.l CTTZ_DictChunk_13,CTTZ_DictChunk_14,CTTZ_DictChunk_15,CTTZ_DictChunk_17
        dc.l CTTZ_DictChunk_18,CTTZ_DictChunk_75,CTTZ_DictChunk_79,CTTZ_DictChunk_306
        dc.l CTTZ_DictChunk_3,CTTZ_DictChunk_112,CTTZ_DictChunk_113,CTTZ_DictChunk_114
        dc.l CTTZ_DictChunk_19,CTTZ_DictChunk_20,CTTZ_DictChunk_21,CTTZ_DictChunk_115
        dc.l CTTZ_DictChunk_80,CTTZ_DictChunk_35,CTTZ_DictChunk_307,CTTZ_DictChunk_177
        dc.l CTTZ_DictChunk_22,CTTZ_DictChunk_23,CTTZ_DictChunk_295,CTTZ_DictChunk_296
        dc.l CTTZ_DictChunk_298,CTTZ_DictChunk_116,CTTZ_DictChunk_117,CTTZ_DictChunk_118
        dc.l CTTZ_DictChunk_27,CTTZ_DictChunk_119,CTTZ_DictChunk_120,CTTZ_DictChunk_31
        dc.l CTTZ_DictChunk_69,CTTZ_DictChunk_121,CTTZ_DictChunk_122,CTTZ_DictChunk_32
        dc.l CTTZ_DictChunk_33,CTTZ_DictChunk_77,CTTZ_DictChunk_34,CTTZ_DictChunk_36
        dc.l CTTZ_DictChunk_5,CTTZ_DictChunk_4,CTTZ_DictChunk_55,CTTZ_DictChunk_57
        dc.l CTTZ_DictChunk_129,CTTZ_DictChunk_170,CTTZ_DictChunk_123,CTTZ_DictChunk_38
        dc.l CTTZ_DictChunk_39,CTTZ_DictChunk_124,CTTZ_DictChunk_40,CTTZ_DictChunk_125
        dc.l CTTZ_DictChunk_41,CTTZ_DictChunk_42,CTTZ_DictChunk_72,CTTZ_DictChunk_43
        dc.l CTTZ_DictChunk_288,CTTZ_DictChunk_126,CTTZ_DictChunk_127,CTTZ_DictChunk_128
        dc.l CTTZ_DictChunk_130,CTTZ_DictChunk_309,CTTZ_DictChunk_176,CTTZ_DictChunk_131
        dc.l CTTZ_DictChunk_132,CTTZ_DictChunk_59,CTTZ_DictChunk_60,CTTZ_DictChunk_278
        dc.l CTTZ_DictChunk_175,CTTZ_DictChunk_46,CTTZ_DictChunk_47,CTTZ_DictChunk_48
        dc.l CTTZ_DictChunk_52,CTTZ_DictChunk_53,CTTZ_DictChunk_134,CTTZ_DictChunk_61
        dc.l CTTZ_DictChunk_193,CTTZ_DictChunk_200,CTTZ_DictChunk_135,CTTZ_DictChunk_58
        dc.l CTTZ_DictChunk_136,CTTZ_DictChunk_63,CTTZ_DictChunk_138,CTTZ_DictChunk_65
        dc.l CTTZ_DictChunk_66,CTTZ_DictChunk_67,CTTZ_DictChunk_272,CTTZ_DictChunk_68
        dc.l CTTZ_DictChunk_280,CTTZ_DictChunk_74,CTTZ_DictChunk_76,CTTZ_DictChunk_305
        dc.l CTTZ_DictChunk_81,CTTZ_DictChunk_83,CTTZ_DictChunk_84,CTTZ_DictChunk_85
        dc.l CTTZ_DictChunk_86,CTTZ_DictChunk_89,CTTZ_DictChunk_90,CTTZ_DictChunk_91
        dc.l CTTZ_DictChunk_92,CTTZ_DictChunk_139,CTTZ_DictChunk_140,CTTZ_DictChunk_71
        dc.l CTTZ_DictChunk_141,CTTZ_DictChunk_142,CTTZ_DictChunk_143,CTTZ_DictChunk_144
        dc.l CTTZ_DictChunk_145,CTTZ_DictChunk_146,CTTZ_DictChunk_103,CTTZ_DictChunk_99
        dc.l CTTZ_DictChunk_152,CTTZ_DictChunk_153,CTTZ_DictChunk_147,CTTZ_DictChunk_148
        dc.l CTTZ_DictChunk_149,CTTZ_DictChunk_150,CTTZ_DictChunk_151
CTTZ3_MD_Blocks: equ 0
        even
CTTZ3_MD_Chunks: incbin "artunc/CTTZ3-MD Runtime Chunks.kos"
        even
CTTZ3_MD_Layout: incbin "artunc/CTTZ3-MD Packed Layout.kos"
        even
CTTZ3_MD_Regions: equ CTTZ1_MD_Regions
CTTZ3_MD_Primary: incbin "collide/CTTZ3-MD Primary.bin"
        even
CTTZ3_MD_Secondary: equ CTTZ3_MD_Primary
CTTZ3_MD_Rows:
        dc.l CTTZ_DictChunk_0,CTTZ_DictChunk_50,CTTZ_DictChunk_1,CTTZ_DictChunk_82
        dc.l CTTZ_DictChunk_133,CTTZ_DictChunk_62,CTTZ_DictChunk_137,CTTZ_DictChunk_154
        dc.l CTTZ_DictChunk_2,CTTZ_DictChunk_16,CTTZ_DictChunk_9,CTTZ_DictChunk_37
        dc.l CTTZ_DictChunk_10,CTTZ_DictChunk_11,CTTZ_DictChunk_292,CTTZ_DictChunk_8
        dc.l CTTZ_DictChunk_13,CTTZ_DictChunk_14,CTTZ_DictChunk_15,CTTZ_DictChunk_17
        dc.l CTTZ_DictChunk_18,CTTZ_DictChunk_75,CTTZ_DictChunk_79,CTTZ_DictChunk_306
        dc.l CTTZ_DictChunk_3,CTTZ_DictChunk_112,CTTZ_DictChunk_155,CTTZ_DictChunk_19
        dc.l CTTZ_DictChunk_20,CTTZ_DictChunk_21,CTTZ_DictChunk_115,CTTZ_DictChunk_80
        dc.l CTTZ_DictChunk_35,CTTZ_DictChunk_307,CTTZ_DictChunk_177,CTTZ_DictChunk_22
        dc.l CTTZ_DictChunk_23,CTTZ_DictChunk_296,CTTZ_DictChunk_298,CTTZ_DictChunk_156
        dc.l CTTZ_DictChunk_157,CTTZ_DictChunk_158,CTTZ_DictChunk_290,CTTZ_DictChunk_249
        dc.l CTTZ_DictChunk_28,CTTZ_DictChunk_159,CTTZ_DictChunk_120,CTTZ_DictChunk_31
        dc.l CTTZ_DictChunk_69,CTTZ_DictChunk_70,CTTZ_DictChunk_277,CTTZ_DictChunk_291
        dc.l CTTZ_DictChunk_121,CTTZ_DictChunk_122,CTTZ_DictChunk_32,CTTZ_DictChunk_33
        dc.l CTTZ_DictChunk_34,CTTZ_DictChunk_36,CTTZ_DictChunk_55,CTTZ_DictChunk_57
        dc.l CTTZ_DictChunk_129,CTTZ_DictChunk_170,CTTZ_DictChunk_160,CTTZ_DictChunk_161
        dc.l CTTZ_DictChunk_123,CTTZ_DictChunk_38,CTTZ_DictChunk_39,CTTZ_DictChunk_124
        dc.l CTTZ_DictChunk_162,CTTZ_DictChunk_40,CTTZ_DictChunk_41,CTTZ_DictChunk_42
        dc.l CTTZ_DictChunk_163,CTTZ_DictChunk_164,CTTZ_DictChunk_72,CTTZ_DictChunk_43
        dc.l CTTZ_DictChunk_288,CTTZ_DictChunk_165,CTTZ_DictChunk_166,CTTZ_DictChunk_167
        dc.l CTTZ_DictChunk_168,CTTZ_DictChunk_309,CTTZ_DictChunk_176,CTTZ_DictChunk_169
        dc.l CTTZ_DictChunk_49,CTTZ_DictChunk_132,CTTZ_DictChunk_171,CTTZ_DictChunk_172
        dc.l CTTZ_DictChunk_252,CTTZ_DictChunk_173,CTTZ_DictChunk_59,CTTZ_DictChunk_60
        dc.l CTTZ_DictChunk_175,CTTZ_DictChunk_174,CTTZ_DictChunk_178,CTTZ_DictChunk_46
        dc.l CTTZ_DictChunk_47,CTTZ_DictChunk_48,CTTZ_DictChunk_52,CTTZ_DictChunk_183
        dc.l CTTZ_DictChunk_53,CTTZ_DictChunk_179,CTTZ_DictChunk_180,CTTZ_DictChunk_181
        dc.l CTTZ_DictChunk_61,CTTZ_DictChunk_193,CTTZ_DictChunk_182,CTTZ_DictChunk_200
        dc.l CTTZ_DictChunk_184,CTTZ_DictChunk_135,CTTZ_DictChunk_198,CTTZ_DictChunk_58
        dc.l CTTZ_DictChunk_266,CTTZ_DictChunk_185,CTTZ_DictChunk_186,CTTZ_DictChunk_187
        dc.l CTTZ_DictChunk_63,CTTZ_DictChunk_65,CTTZ_DictChunk_66,CTTZ_DictChunk_188
        dc.l CTTZ_DictChunk_189,CTTZ_DictChunk_272,CTTZ_DictChunk_68,CTTZ_DictChunk_280
        dc.l CTTZ_DictChunk_76,CTTZ_DictChunk_305,CTTZ_DictChunk_81,CTTZ_DictChunk_84
        dc.l CTTZ_DictChunk_85,CTTZ_DictChunk_86,CTTZ_DictChunk_190,CTTZ_DictChunk_89
        dc.l CTTZ_DictChunk_90,CTTZ_DictChunk_91,CTTZ_DictChunk_92,CTTZ_DictChunk_191
        dc.l CTTZ_DictChunk_192,CTTZ_DictChunk_195,CTTZ_DictChunk_196,CTTZ_DictChunk_197
        dc.l CTTZ_DictChunk_199,CTTZ_DictChunk_201,CTTZ_DictChunk_203,CTTZ_DictChunk_204
        dc.l CTTZ_DictChunk_205,CTTZ_DictChunk_73,CTTZ_DictChunk_64,CTTZ_DictChunk_206
        dc.l CTTZ_DictChunk_207,CTTZ_DictChunk_208,CTTZ_DictChunk_99,CTTZ_DictChunk_100
        dc.l CTTZ_DictChunk_101,CTTZ_DictChunk_102,CTTZ_DictChunk_209,CTTZ_DictChunk_210
        dc.l CTTZ_DictChunk_211,CTTZ_DictChunk_212,CTTZ_DictChunk_213
CTTZ3_SN_Blocks: equ 0
CTTZ3_SN_Art: equ CTTZ3_MD_Art
        even
CTTZ3_SN_Chunks: equ CTTZ3_MD_Chunks
        even
CTTZ3_SN_Layout: incbin "artunc/CTTZ3-SN Packed Layout.kos"
        even
CTTZ3_SN_Regions: equ CTTZ1_MD_Regions
CTTZ3_SN_Primary: incbin "collide/CTTZ3-SN Primary.bin"
        even
CTTZ3_SN_Secondary: equ CTTZ3_SN_Primary
CTTZ3_SN_Rows:
        dc.l CTTZ_DictChunk_0,CTTZ_DictChunk_50,CTTZ_DictChunk_1,CTTZ_DictChunk_82
        dc.l CTTZ_DictChunk_133,CTTZ_DictChunk_62,CTTZ_DictChunk_137,CTTZ_DictChunk_154
        dc.l CTTZ_DictChunk_2,CTTZ_DictChunk_16,CTTZ_DictChunk_9,CTTZ_DictChunk_37
        dc.l CTTZ_DictChunk_10,CTTZ_DictChunk_11,CTTZ_DictChunk_292,CTTZ_DictChunk_8
        dc.l CTTZ_DictChunk_13,CTTZ_DictChunk_14,CTTZ_DictChunk_15,CTTZ_DictChunk_17
        dc.l CTTZ_DictChunk_18,CTTZ_DictChunk_75,CTTZ_DictChunk_79,CTTZ_DictChunk_306
        dc.l CTTZ_DictChunk_3,CTTZ_DictChunk_112,CTTZ_DictChunk_155,CTTZ_DictChunk_19
        dc.l CTTZ_DictChunk_20,CTTZ_DictChunk_21,CTTZ_DictChunk_115,CTTZ_DictChunk_80
        dc.l CTTZ_DictChunk_35,CTTZ_DictChunk_307,CTTZ_DictChunk_177,CTTZ_DictChunk_22
        dc.l CTTZ_DictChunk_23,CTTZ_DictChunk_296,CTTZ_DictChunk_298,CTTZ_DictChunk_156
        dc.l CTTZ_DictChunk_157,CTTZ_DictChunk_158,CTTZ_DictChunk_290,CTTZ_DictChunk_249
        dc.l CTTZ_DictChunk_28,CTTZ_DictChunk_159,CTTZ_DictChunk_120,CTTZ_DictChunk_31
        dc.l CTTZ_DictChunk_69,CTTZ_DictChunk_70,CTTZ_DictChunk_277,CTTZ_DictChunk_291
        dc.l CTTZ_DictChunk_121,CTTZ_DictChunk_122,CTTZ_DictChunk_32,CTTZ_DictChunk_33
        dc.l CTTZ_DictChunk_34,CTTZ_DictChunk_36,CTTZ_DictChunk_55,CTTZ_DictChunk_57
        dc.l CTTZ_DictChunk_129,CTTZ_DictChunk_170,CTTZ_DictChunk_160,CTTZ_DictChunk_161
        dc.l CTTZ_DictChunk_123,CTTZ_DictChunk_38,CTTZ_DictChunk_39,CTTZ_DictChunk_124
        dc.l CTTZ_DictChunk_162,CTTZ_DictChunk_40,CTTZ_DictChunk_41,CTTZ_DictChunk_42
        dc.l CTTZ_DictChunk_163,CTTZ_DictChunk_164,CTTZ_DictChunk_72,CTTZ_DictChunk_43
        dc.l CTTZ_DictChunk_288,CTTZ_DictChunk_165,CTTZ_DictChunk_166,CTTZ_DictChunk_167
        dc.l CTTZ_DictChunk_168,CTTZ_DictChunk_309,CTTZ_DictChunk_176,CTTZ_DictChunk_169
        dc.l CTTZ_DictChunk_49,CTTZ_DictChunk_132,CTTZ_DictChunk_171,CTTZ_DictChunk_172
        dc.l CTTZ_DictChunk_252,CTTZ_DictChunk_173,CTTZ_DictChunk_59,CTTZ_DictChunk_60
        dc.l CTTZ_DictChunk_175,CTTZ_DictChunk_174,CTTZ_DictChunk_178,CTTZ_DictChunk_46
        dc.l CTTZ_DictChunk_47,CTTZ_DictChunk_48,CTTZ_DictChunk_52,CTTZ_DictChunk_183
        dc.l CTTZ_DictChunk_53,CTTZ_DictChunk_179,CTTZ_DictChunk_180,CTTZ_DictChunk_181
        dc.l CTTZ_DictChunk_61,CTTZ_DictChunk_193,CTTZ_DictChunk_182,CTTZ_DictChunk_200
        dc.l CTTZ_DictChunk_184,CTTZ_DictChunk_135,CTTZ_DictChunk_198,CTTZ_DictChunk_58
        dc.l CTTZ_DictChunk_266,CTTZ_DictChunk_185,CTTZ_DictChunk_186,CTTZ_DictChunk_187
        dc.l CTTZ_DictChunk_63,CTTZ_DictChunk_65,CTTZ_DictChunk_66,CTTZ_DictChunk_188
        dc.l CTTZ_DictChunk_189,CTTZ_DictChunk_272,CTTZ_DictChunk_68,CTTZ_DictChunk_280
        dc.l CTTZ_DictChunk_76,CTTZ_DictChunk_305,CTTZ_DictChunk_81,CTTZ_DictChunk_84
        dc.l CTTZ_DictChunk_85,CTTZ_DictChunk_86,CTTZ_DictChunk_190,CTTZ_DictChunk_89
        dc.l CTTZ_DictChunk_90,CTTZ_DictChunk_91,CTTZ_DictChunk_92,CTTZ_DictChunk_191
        dc.l CTTZ_DictChunk_192,CTTZ_DictChunk_195,CTTZ_DictChunk_196,CTTZ_DictChunk_197
        dc.l CTTZ_DictChunk_199,CTTZ_DictChunk_201,CTTZ_DictChunk_203,CTTZ_DictChunk_204
        dc.l CTTZ_DictChunk_205,CTTZ_DictChunk_73,CTTZ_DictChunk_64,CTTZ_DictChunk_206
        dc.l CTTZ_DictChunk_207,CTTZ_DictChunk_208,CTTZ_DictChunk_103,CTTZ_DictChunk_99
        dc.l CTTZ_DictChunk_214,CTTZ_DictChunk_215,CTTZ_DictChunk_209,CTTZ_DictChunk_210
        dc.l CTTZ_DictChunk_211,CTTZ_DictChunk_212,CTTZ_DictChunk_213
CTTZ4_MD_Blocks: equ 0
        even
CTTZ4_MD_Chunks: incbin "artunc/CTTZ4-MD Runtime Chunks.kos"
        even
CTTZ4_MD_Layout: incbin "artunc/CTTZ4-MD Packed Layout.kos"
        even
CTTZ4_MD_Regions: equ CTTZ1_MD_Regions
CTTZ4_MD_Primary: incbin "collide/CTTZ4-MD Primary.bin"
        even
CTTZ4_MD_Secondary: equ CTTZ4_MD_Primary
CTTZ4_MD_Rows:
        dc.l CTTZ_DictChunk_0,CTTZ_DictChunk_50,CTTZ_DictChunk_1,CTTZ_DictChunk_82
        dc.l CTTZ_DictChunk_133,CTTZ_DictChunk_62,CTTZ_DictChunk_137,CTTZ_DictChunk_216
        dc.l CTTZ_DictChunk_2,CTTZ_DictChunk_16,CTTZ_DictChunk_9,CTTZ_DictChunk_37
        dc.l CTTZ_DictChunk_10,CTTZ_DictChunk_11,CTTZ_DictChunk_292,CTTZ_DictChunk_8
        dc.l CTTZ_DictChunk_217,CTTZ_DictChunk_13,CTTZ_DictChunk_14,CTTZ_DictChunk_15
        dc.l CTTZ_DictChunk_17,CTTZ_DictChunk_18,CTTZ_DictChunk_75,CTTZ_DictChunk_79
        dc.l CTTZ_DictChunk_306,CTTZ_DictChunk_3,CTTZ_DictChunk_19,CTTZ_DictChunk_20
        dc.l CTTZ_DictChunk_21,CTTZ_DictChunk_80,CTTZ_DictChunk_35,CTTZ_DictChunk_307
        dc.l CTTZ_DictChunk_177,CTTZ_DictChunk_218,CTTZ_DictChunk_219,CTTZ_DictChunk_22
        dc.l CTTZ_DictChunk_23,CTTZ_DictChunk_220,CTTZ_DictChunk_221,CTTZ_DictChunk_222
        dc.l CTTZ_DictChunk_298,CTTZ_DictChunk_223,CTTZ_DictChunk_224,CTTZ_DictChunk_27
        dc.l CTTZ_DictChunk_290,CTTZ_DictChunk_249,CTTZ_DictChunk_28,CTTZ_DictChunk_225
        dc.l CTTZ_DictChunk_31,CTTZ_DictChunk_69,CTTZ_DictChunk_70,CTTZ_DictChunk_277
        dc.l CTTZ_DictChunk_291,CTTZ_DictChunk_7,CTTZ_DictChunk_121,CTTZ_DictChunk_32
        dc.l CTTZ_DictChunk_33,CTTZ_DictChunk_77,CTTZ_DictChunk_34,CTTZ_DictChunk_36
        dc.l CTTZ_DictChunk_6,CTTZ_DictChunk_55,CTTZ_DictChunk_57,CTTZ_DictChunk_129
        dc.l CTTZ_DictChunk_170,CTTZ_DictChunk_160,CTTZ_DictChunk_226,CTTZ_DictChunk_123
        dc.l CTTZ_DictChunk_38,CTTZ_DictChunk_39,CTTZ_DictChunk_124,CTTZ_DictChunk_162
        dc.l CTTZ_DictChunk_40,CTTZ_DictChunk_125,CTTZ_DictChunk_41,CTTZ_DictChunk_42
        dc.l CTTZ_DictChunk_227,CTTZ_DictChunk_72,CTTZ_DictChunk_43,CTTZ_DictChunk_288
        dc.l CTTZ_DictChunk_228,CTTZ_DictChunk_128,CTTZ_DictChunk_229,CTTZ_DictChunk_230
        dc.l CTTZ_DictChunk_231,CTTZ_DictChunk_232,CTTZ_DictChunk_309,CTTZ_DictChunk_176
        dc.l CTTZ_DictChunk_169,CTTZ_DictChunk_131,CTTZ_DictChunk_49,CTTZ_DictChunk_132
        dc.l CTTZ_DictChunk_233,CTTZ_DictChunk_234,CTTZ_DictChunk_235,CTTZ_DictChunk_236
        dc.l CTTZ_DictChunk_237,CTTZ_DictChunk_238,CTTZ_DictChunk_239,CTTZ_DictChunk_59
        dc.l CTTZ_DictChunk_60,CTTZ_DictChunk_240,CTTZ_DictChunk_175,CTTZ_DictChunk_241
        dc.l CTTZ_DictChunk_46,CTTZ_DictChunk_47,CTTZ_DictChunk_48,CTTZ_DictChunk_52
        dc.l CTTZ_DictChunk_53,CTTZ_DictChunk_181,CTTZ_DictChunk_54,CTTZ_DictChunk_242
        dc.l CTTZ_DictChunk_61,CTTZ_DictChunk_193,CTTZ_DictChunk_200,CTTZ_DictChunk_184
        dc.l CTTZ_DictChunk_135,CTTZ_DictChunk_198,CTTZ_DictChunk_58,CTTZ_DictChunk_266
        dc.l CTTZ_DictChunk_299,CTTZ_DictChunk_243,CTTZ_DictChunk_244,CTTZ_DictChunk_63
        dc.l CTTZ_DictChunk_65,CTTZ_DictChunk_66,CTTZ_DictChunk_188,CTTZ_DictChunk_67
        dc.l CTTZ_DictChunk_272,CTTZ_DictChunk_68,CTTZ_DictChunk_280,CTTZ_DictChunk_74
        dc.l CTTZ_DictChunk_76,CTTZ_DictChunk_81,CTTZ_DictChunk_84,CTTZ_DictChunk_85
        dc.l CTTZ_DictChunk_86,CTTZ_DictChunk_89,CTTZ_DictChunk_90,CTTZ_DictChunk_91
        dc.l CTTZ_DictChunk_92,CTTZ_DictChunk_245,CTTZ_DictChunk_246,CTTZ_DictChunk_247
        dc.l CTTZ_DictChunk_194,CTTZ_DictChunk_248,CTTZ_DictChunk_251,CTTZ_DictChunk_99
        dc.l CTTZ_DictChunk_100,CTTZ_DictChunk_101,CTTZ_DictChunk_102,CTTZ_DictChunk_253
        dc.l CTTZ_DictChunk_254,CTTZ_DictChunk_255,CTTZ_DictChunk_256,CTTZ_DictChunk_257
CTTZ4_SN_Blocks: equ 0
CTTZ4_SN_Art: equ CTTZ4_MD_Art
        even
CTTZ4_SN_Chunks: equ CTTZ4_MD_Chunks
        even
CTTZ4_SN_Layout: incbin "artunc/CTTZ4-SN Packed Layout.kos"
        even
CTTZ4_SN_Regions: equ CTTZ1_MD_Regions
CTTZ4_SN_Primary: incbin "collide/CTTZ4-SN Primary.bin"
        even
CTTZ4_SN_Secondary: equ CTTZ4_SN_Primary
CTTZ4_SN_Rows:
        dc.l CTTZ_DictChunk_0,CTTZ_DictChunk_50,CTTZ_DictChunk_1,CTTZ_DictChunk_82
        dc.l CTTZ_DictChunk_133,CTTZ_DictChunk_62,CTTZ_DictChunk_137,CTTZ_DictChunk_216
        dc.l CTTZ_DictChunk_2,CTTZ_DictChunk_16,CTTZ_DictChunk_9,CTTZ_DictChunk_37
        dc.l CTTZ_DictChunk_10,CTTZ_DictChunk_11,CTTZ_DictChunk_292,CTTZ_DictChunk_8
        dc.l CTTZ_DictChunk_217,CTTZ_DictChunk_13,CTTZ_DictChunk_14,CTTZ_DictChunk_15
        dc.l CTTZ_DictChunk_17,CTTZ_DictChunk_18,CTTZ_DictChunk_75,CTTZ_DictChunk_79
        dc.l CTTZ_DictChunk_306,CTTZ_DictChunk_3,CTTZ_DictChunk_19,CTTZ_DictChunk_20
        dc.l CTTZ_DictChunk_21,CTTZ_DictChunk_80,CTTZ_DictChunk_35,CTTZ_DictChunk_307
        dc.l CTTZ_DictChunk_177,CTTZ_DictChunk_218,CTTZ_DictChunk_219,CTTZ_DictChunk_22
        dc.l CTTZ_DictChunk_23,CTTZ_DictChunk_220,CTTZ_DictChunk_221,CTTZ_DictChunk_222
        dc.l CTTZ_DictChunk_298,CTTZ_DictChunk_223,CTTZ_DictChunk_224,CTTZ_DictChunk_27
        dc.l CTTZ_DictChunk_290,CTTZ_DictChunk_249,CTTZ_DictChunk_28,CTTZ_DictChunk_225
        dc.l CTTZ_DictChunk_31,CTTZ_DictChunk_69,CTTZ_DictChunk_70,CTTZ_DictChunk_277
        dc.l CTTZ_DictChunk_291,CTTZ_DictChunk_7,CTTZ_DictChunk_121,CTTZ_DictChunk_32
        dc.l CTTZ_DictChunk_33,CTTZ_DictChunk_77,CTTZ_DictChunk_34,CTTZ_DictChunk_36
        dc.l CTTZ_DictChunk_6,CTTZ_DictChunk_55,CTTZ_DictChunk_57,CTTZ_DictChunk_129
        dc.l CTTZ_DictChunk_170,CTTZ_DictChunk_160,CTTZ_DictChunk_226,CTTZ_DictChunk_123
        dc.l CTTZ_DictChunk_38,CTTZ_DictChunk_39,CTTZ_DictChunk_124,CTTZ_DictChunk_162
        dc.l CTTZ_DictChunk_40,CTTZ_DictChunk_125,CTTZ_DictChunk_41,CTTZ_DictChunk_42
        dc.l CTTZ_DictChunk_227,CTTZ_DictChunk_72,CTTZ_DictChunk_43,CTTZ_DictChunk_288
        dc.l CTTZ_DictChunk_228,CTTZ_DictChunk_128,CTTZ_DictChunk_229,CTTZ_DictChunk_230
        dc.l CTTZ_DictChunk_231,CTTZ_DictChunk_232,CTTZ_DictChunk_309,CTTZ_DictChunk_176
        dc.l CTTZ_DictChunk_169,CTTZ_DictChunk_131,CTTZ_DictChunk_49,CTTZ_DictChunk_132
        dc.l CTTZ_DictChunk_233,CTTZ_DictChunk_234,CTTZ_DictChunk_235,CTTZ_DictChunk_236
        dc.l CTTZ_DictChunk_237,CTTZ_DictChunk_238,CTTZ_DictChunk_239,CTTZ_DictChunk_59
        dc.l CTTZ_DictChunk_60,CTTZ_DictChunk_240,CTTZ_DictChunk_175,CTTZ_DictChunk_241
        dc.l CTTZ_DictChunk_46,CTTZ_DictChunk_47,CTTZ_DictChunk_48,CTTZ_DictChunk_52
        dc.l CTTZ_DictChunk_53,CTTZ_DictChunk_181,CTTZ_DictChunk_54,CTTZ_DictChunk_242
        dc.l CTTZ_DictChunk_61,CTTZ_DictChunk_193,CTTZ_DictChunk_200,CTTZ_DictChunk_184
        dc.l CTTZ_DictChunk_135,CTTZ_DictChunk_198,CTTZ_DictChunk_58,CTTZ_DictChunk_266
        dc.l CTTZ_DictChunk_299,CTTZ_DictChunk_243,CTTZ_DictChunk_244,CTTZ_DictChunk_63
        dc.l CTTZ_DictChunk_65,CTTZ_DictChunk_66,CTTZ_DictChunk_188,CTTZ_DictChunk_67
        dc.l CTTZ_DictChunk_272,CTTZ_DictChunk_68,CTTZ_DictChunk_280,CTTZ_DictChunk_74
        dc.l CTTZ_DictChunk_76,CTTZ_DictChunk_81,CTTZ_DictChunk_84,CTTZ_DictChunk_85
        dc.l CTTZ_DictChunk_86,CTTZ_DictChunk_89,CTTZ_DictChunk_90,CTTZ_DictChunk_91
        dc.l CTTZ_DictChunk_92,CTTZ_DictChunk_245,CTTZ_DictChunk_246,CTTZ_DictChunk_247
        dc.l CTTZ_DictChunk_194,CTTZ_DictChunk_248,CTTZ_DictChunk_251,CTTZ_DictChunk_103
        dc.l CTTZ_DictChunk_99,CTTZ_DictChunk_258,CTTZ_DictChunk_259,CTTZ_DictChunk_253
        dc.l CTTZ_DictChunk_254,CTTZ_DictChunk_255,CTTZ_DictChunk_256,CTTZ_DictChunk_257
CTTZ5_MD_Blocks: equ 0
        even
CTTZ5_MD_Chunks: incbin "artunc/CTTZ5-MD Runtime Chunks.kos"
        even
CTTZ5_MD_Layout: incbin "artunc/CTTZ5-MD Packed Layout.kos"
        even
CTTZ5_MD_Regions: equ CTTZ1_MD_Regions
CTTZ5_MD_Primary: incbin "collide/CTTZ5-MD Primary.bin"
        even
CTTZ5_MD_Secondary: equ CTTZ5_MD_Primary
CTTZ5_MD_Rows:
        dc.l CTTZ_DictChunk_0,CTTZ_DictChunk_50,CTTZ_DictChunk_1,CTTZ_DictChunk_82
        dc.l CTTZ_DictChunk_133,CTTZ_DictChunk_62,CTTZ_DictChunk_137,CTTZ_DictChunk_16
        dc.l CTTZ_DictChunk_9,CTTZ_DictChunk_37,CTTZ_DictChunk_11,CTTZ_DictChunk_292
        dc.l CTTZ_DictChunk_8,CTTZ_DictChunk_14,CTTZ_DictChunk_15,CTTZ_DictChunk_17
        dc.l CTTZ_DictChunk_18,CTTZ_DictChunk_75,CTTZ_DictChunk_79,CTTZ_DictChunk_306
        dc.l CTTZ_DictChunk_3,CTTZ_DictChunk_260,CTTZ_DictChunk_19,CTTZ_DictChunk_20
        dc.l CTTZ_DictChunk_21,CTTZ_DictChunk_80,CTTZ_DictChunk_307,CTTZ_DictChunk_177
        dc.l CTTZ_DictChunk_261,CTTZ_DictChunk_262,CTTZ_DictChunk_22,CTTZ_DictChunk_23
        dc.l CTTZ_DictChunk_263,CTTZ_DictChunk_264,CTTZ_DictChunk_298,CTTZ_DictChunk_223
        dc.l CTTZ_DictChunk_265,CTTZ_DictChunk_224,CTTZ_DictChunk_249,CTTZ_DictChunk_267
        dc.l CTTZ_DictChunk_28,CTTZ_DictChunk_31,CTTZ_DictChunk_69,CTTZ_DictChunk_70
        dc.l CTTZ_DictChunk_277,CTTZ_DictChunk_291,CTTZ_DictChunk_7,CTTZ_DictChunk_121
        dc.l CTTZ_DictChunk_122,CTTZ_DictChunk_32,CTTZ_DictChunk_33,CTTZ_DictChunk_77
        dc.l CTTZ_DictChunk_34,CTTZ_DictChunk_36,CTTZ_DictChunk_6,CTTZ_DictChunk_57
        dc.l CTTZ_DictChunk_129,CTTZ_DictChunk_170,CTTZ_DictChunk_160,CTTZ_DictChunk_161
        dc.l CTTZ_DictChunk_226,CTTZ_DictChunk_123,CTTZ_DictChunk_38,CTTZ_DictChunk_39
        dc.l CTTZ_DictChunk_124,CTTZ_DictChunk_40,CTTZ_DictChunk_41,CTTZ_DictChunk_42
        dc.l CTTZ_DictChunk_72,CTTZ_DictChunk_43,CTTZ_DictChunk_288,CTTZ_DictChunk_230
        dc.l CTTZ_DictChunk_268,CTTZ_DictChunk_309,CTTZ_DictChunk_176,CTTZ_DictChunk_169
        dc.l CTTZ_DictChunk_131,CTTZ_DictChunk_49,CTTZ_DictChunk_132,CTTZ_DictChunk_234
        dc.l CTTZ_DictChunk_235,CTTZ_DictChunk_269,CTTZ_DictChunk_237,CTTZ_DictChunk_238
        dc.l CTTZ_DictChunk_270,CTTZ_DictChunk_59,CTTZ_DictChunk_60,CTTZ_DictChunk_240
        dc.l CTTZ_DictChunk_175,CTTZ_DictChunk_174,CTTZ_DictChunk_241,CTTZ_DictChunk_271
        dc.l CTTZ_DictChunk_52,CTTZ_DictChunk_183,CTTZ_DictChunk_53,CTTZ_DictChunk_181
        dc.l CTTZ_DictChunk_273,CTTZ_DictChunk_61,CTTZ_DictChunk_274,CTTZ_DictChunk_193
        dc.l CTTZ_DictChunk_200,CTTZ_DictChunk_135,CTTZ_DictChunk_58,CTTZ_DictChunk_266
        dc.l CTTZ_DictChunk_275,CTTZ_DictChunk_276,CTTZ_DictChunk_299,CTTZ_DictChunk_136
        dc.l CTTZ_DictChunk_279,CTTZ_DictChunk_243,CTTZ_DictChunk_244,CTTZ_DictChunk_187
        dc.l CTTZ_DictChunk_63,CTTZ_DictChunk_281,CTTZ_DictChunk_282,CTTZ_DictChunk_65
        dc.l CTTZ_DictChunk_66,CTTZ_DictChunk_188,CTTZ_DictChunk_189,CTTZ_DictChunk_67
        dc.l CTTZ_DictChunk_272,CTTZ_DictChunk_68,CTTZ_DictChunk_280,CTTZ_DictChunk_74
        dc.l CTTZ_DictChunk_76,CTTZ_DictChunk_305,CTTZ_DictChunk_81,CTTZ_DictChunk_83
        dc.l CTTZ_DictChunk_84,CTTZ_DictChunk_85,CTTZ_DictChunk_86,CTTZ_DictChunk_89
        dc.l CTTZ_DictChunk_90,CTTZ_DictChunk_91,CTTZ_DictChunk_92,CTTZ_DictChunk_51
        dc.l CTTZ_DictChunk_283,CTTZ_DictChunk_284,CTTZ_DictChunk_285,CTTZ_DictChunk_202
        dc.l CTTZ_DictChunk_286,CTTZ_DictChunk_287,CTTZ_DictChunk_289,CTTZ_DictChunk_293
        dc.l CTTZ_DictChunk_294,CTTZ_DictChunk_297,CTTZ_DictChunk_302,CTTZ_DictChunk_301
        dc.l CTTZ_DictChunk_300,CTTZ_DictChunk_303,CTTZ_DictChunk_304,CTTZ_DictChunk_308
        dc.l CTTZ_DictChunk_310,CTTZ_DictChunk_311,CTTZ_DictChunk_250,CTTZ_DictChunk_312
        dc.l CTTZ_DictChunk_99,CTTZ_DictChunk_100,CTTZ_DictChunk_101,CTTZ_DictChunk_102
        dc.l CTTZ_DictChunk_313,CTTZ_DictChunk_314,CTTZ_DictChunk_315,CTTZ_DictChunk_316
        dc.l CTTZ_DictChunk_317,CTTZ_DictChunk_318,CTTZ_DictChunk_319,CTTZ_DictChunk_320
CTTZ5_SN_Blocks: equ 0
CTTZ5_SN_Art: equ CTTZ5_MD_Art
        even
CTTZ5_SN_Chunks: equ CTTZ5_MD_Chunks
        even
CTTZ5_SN_Layout: incbin "artunc/CTTZ5-SN Packed Layout.kos"
        even
CTTZ5_SN_Regions: equ CTTZ1_MD_Regions
CTTZ5_SN_Primary: incbin "collide/CTTZ5-SN Primary.bin"
        even
CTTZ5_SN_Secondary: equ CTTZ5_SN_Primary
CTTZ5_SN_Rows:
        dc.l CTTZ_DictChunk_0,CTTZ_DictChunk_50,CTTZ_DictChunk_1,CTTZ_DictChunk_82
        dc.l CTTZ_DictChunk_133,CTTZ_DictChunk_62,CTTZ_DictChunk_137,CTTZ_DictChunk_16
        dc.l CTTZ_DictChunk_9,CTTZ_DictChunk_37,CTTZ_DictChunk_11,CTTZ_DictChunk_292
        dc.l CTTZ_DictChunk_8,CTTZ_DictChunk_14,CTTZ_DictChunk_15,CTTZ_DictChunk_17
        dc.l CTTZ_DictChunk_18,CTTZ_DictChunk_75,CTTZ_DictChunk_79,CTTZ_DictChunk_306
        dc.l CTTZ_DictChunk_3,CTTZ_DictChunk_260,CTTZ_DictChunk_19,CTTZ_DictChunk_20
        dc.l CTTZ_DictChunk_21,CTTZ_DictChunk_80,CTTZ_DictChunk_307,CTTZ_DictChunk_177
        dc.l CTTZ_DictChunk_261,CTTZ_DictChunk_262,CTTZ_DictChunk_22,CTTZ_DictChunk_23
        dc.l CTTZ_DictChunk_263,CTTZ_DictChunk_264,CTTZ_DictChunk_298,CTTZ_DictChunk_223
        dc.l CTTZ_DictChunk_265,CTTZ_DictChunk_224,CTTZ_DictChunk_249,CTTZ_DictChunk_267
        dc.l CTTZ_DictChunk_28,CTTZ_DictChunk_31,CTTZ_DictChunk_69,CTTZ_DictChunk_70
        dc.l CTTZ_DictChunk_277,CTTZ_DictChunk_291,CTTZ_DictChunk_7,CTTZ_DictChunk_121
        dc.l CTTZ_DictChunk_122,CTTZ_DictChunk_32,CTTZ_DictChunk_33,CTTZ_DictChunk_77
        dc.l CTTZ_DictChunk_34,CTTZ_DictChunk_36,CTTZ_DictChunk_6,CTTZ_DictChunk_57
        dc.l CTTZ_DictChunk_129,CTTZ_DictChunk_170,CTTZ_DictChunk_160,CTTZ_DictChunk_161
        dc.l CTTZ_DictChunk_226,CTTZ_DictChunk_123,CTTZ_DictChunk_38,CTTZ_DictChunk_39
        dc.l CTTZ_DictChunk_124,CTTZ_DictChunk_40,CTTZ_DictChunk_41,CTTZ_DictChunk_42
        dc.l CTTZ_DictChunk_72,CTTZ_DictChunk_43,CTTZ_DictChunk_288,CTTZ_DictChunk_230
        dc.l CTTZ_DictChunk_268,CTTZ_DictChunk_309,CTTZ_DictChunk_176,CTTZ_DictChunk_169
        dc.l CTTZ_DictChunk_131,CTTZ_DictChunk_49,CTTZ_DictChunk_132,CTTZ_DictChunk_234
        dc.l CTTZ_DictChunk_235,CTTZ_DictChunk_269,CTTZ_DictChunk_237,CTTZ_DictChunk_238
        dc.l CTTZ_DictChunk_270,CTTZ_DictChunk_59,CTTZ_DictChunk_60,CTTZ_DictChunk_240
        dc.l CTTZ_DictChunk_175,CTTZ_DictChunk_174,CTTZ_DictChunk_241,CTTZ_DictChunk_271
        dc.l CTTZ_DictChunk_52,CTTZ_DictChunk_183,CTTZ_DictChunk_53,CTTZ_DictChunk_181
        dc.l CTTZ_DictChunk_273,CTTZ_DictChunk_61,CTTZ_DictChunk_274,CTTZ_DictChunk_193
        dc.l CTTZ_DictChunk_200,CTTZ_DictChunk_135,CTTZ_DictChunk_58,CTTZ_DictChunk_266
        dc.l CTTZ_DictChunk_275,CTTZ_DictChunk_276,CTTZ_DictChunk_299,CTTZ_DictChunk_136
        dc.l CTTZ_DictChunk_279,CTTZ_DictChunk_243,CTTZ_DictChunk_244,CTTZ_DictChunk_187
        dc.l CTTZ_DictChunk_63,CTTZ_DictChunk_281,CTTZ_DictChunk_282,CTTZ_DictChunk_65
        dc.l CTTZ_DictChunk_66,CTTZ_DictChunk_188,CTTZ_DictChunk_189,CTTZ_DictChunk_67
        dc.l CTTZ_DictChunk_272,CTTZ_DictChunk_68,CTTZ_DictChunk_280,CTTZ_DictChunk_74
        dc.l CTTZ_DictChunk_76,CTTZ_DictChunk_305,CTTZ_DictChunk_81,CTTZ_DictChunk_83
        dc.l CTTZ_DictChunk_84,CTTZ_DictChunk_85,CTTZ_DictChunk_86,CTTZ_DictChunk_89
        dc.l CTTZ_DictChunk_90,CTTZ_DictChunk_91,CTTZ_DictChunk_92,CTTZ_DictChunk_51
        dc.l CTTZ_DictChunk_283,CTTZ_DictChunk_284,CTTZ_DictChunk_285,CTTZ_DictChunk_202
        dc.l CTTZ_DictChunk_286,CTTZ_DictChunk_287,CTTZ_DictChunk_289,CTTZ_DictChunk_293
        dc.l CTTZ_DictChunk_294,CTTZ_DictChunk_297,CTTZ_DictChunk_302,CTTZ_DictChunk_301
        dc.l CTTZ_DictChunk_300,CTTZ_DictChunk_303,CTTZ_DictChunk_304,CTTZ_DictChunk_308
        dc.l CTTZ_DictChunk_310,CTTZ_DictChunk_311,CTTZ_DictChunk_250,CTTZ_DictChunk_312
        dc.l CTTZ_DictChunk_103,CTTZ_DictChunk_99,CTTZ_DictChunk_321,CTTZ_DictChunk_322
        dc.l CTTZ_DictChunk_313,CTTZ_DictChunk_314,CTTZ_DictChunk_315,CTTZ_DictChunk_316
        dc.l CTTZ_DictChunk_317,CTTZ_DictChunk_318,CTTZ_DictChunk_319,CTTZ_DictChunk_320
CTTZ_Pal1_0: incbin "palette/Chaotix Techno Tower 1 Morning.bin"
        even
CTTZ_Pal1_1: incbin "palette/Chaotix Techno Tower 1 Day.bin"
        even
CTTZ_Pal1_2: incbin "palette/Chaotix Techno Tower 1 Evening.bin"
        even
CTTZ_Pal1_3: incbin "palette/Chaotix Techno Tower 1 Night.bin"
        even
CTTZ_Pal2_0: equ CTTZ_Pal1_0
CTTZ_Pal2_1: equ CTTZ_Pal1_1
CTTZ_Pal2_2: equ CTTZ_Pal1_2
CTTZ_Pal2_3: equ CTTZ_Pal1_3
CTTZ_Pal3_0: incbin "palette/Chaotix Techno Tower 3 Morning.bin"
        even
CTTZ_Pal3_1: incbin "palette/Chaotix Techno Tower 3 Day.bin"
        even
CTTZ_Pal3_2: equ CTTZ_Pal1_2
CTTZ_Pal3_3: incbin "palette/Chaotix Techno Tower 3 Night.bin"
        even
CTTZ_Pal4_0: equ CTTZ_Pal3_0
CTTZ_Pal4_1: equ CTTZ_Pal3_1
CTTZ_Pal4_2: equ CTTZ_Pal1_2
CTTZ_Pal4_3: equ CTTZ_Pal3_3
CTTZ_Pal5_0: incbin "palette/Chaotix Techno Tower 5 Morning.bin"
        even
CTTZ_Pal5_1: incbin "palette/Chaotix Techno Tower 5 Day.bin"
        even
CTTZ_Pal5_2: incbin "palette/Chaotix Techno Tower 5 Evening.bin"
        even
CTTZ_Pal5_3: incbin "palette/Chaotix Techno Tower 5 Night.bin"
        even
CTTZ_Objects1_0: incbin "objpos/cttz1-morning.bin"
        even
CTTZ_Objects1_1: incbin "objpos/cttz1-day.bin"
        even
CTTZ_Objects1_2: incbin "objpos/cttz1-sunset.bin"
        even
CTTZ_Objects1_3: incbin "objpos/cttz1-night.bin"
        even
CTTZ_Objects2_0: incbin "objpos/cttz2-morning.bin"
        even
CTTZ_Objects2_1: incbin "objpos/cttz2-day.bin"
        even
CTTZ_Objects2_2: incbin "objpos/cttz2-sunset.bin"
        even
CTTZ_Objects2_3: incbin "objpos/cttz2-night.bin"
        even
CTTZ_Objects3_0: incbin "objpos/cttz3-morning.bin"
        even
CTTZ_Objects3_1: incbin "objpos/cttz3-day.bin"
        even
CTTZ_Objects3_2: incbin "objpos/cttz3-sunset.bin"
        even
CTTZ_Objects3_3: incbin "objpos/cttz3-night.bin"
        even
CTTZ_Objects4_0: incbin "objpos/cttz4-morning.bin"
        even
CTTZ_Objects4_1: incbin "objpos/cttz4-day.bin"
        even
CTTZ_Objects4_2: incbin "objpos/cttz4-sunset.bin"
        even
CTTZ_Objects4_3: equ CTTZ_Objects4_2
CTTZ_Objects5_0: incbin "objpos/cttz5-morning.bin"
        even
CTTZ_Objects5_1: incbin "objpos/cttz5-day.bin"
        even
CTTZ_Objects5_2: incbin "objpos/cttz5-sunset.bin"
        even
CTTZ_Objects5_3: equ CTTZ_Objects5_2
        align 64,0
CTTZ_RowPairs: incbin "artunc/Terrain Dictionaries/CTTZ Row Pairs.bin"
CTTZ_SharedRows: equ CTTZ_DictChunk_0
        even
CTTZ1_NightArtPatch: incbin "artunc/CTTZ1 Night Art Patch.bin"
        even
CTTZ1_NightChunkPatch: incbin "artunc/CTTZ1 Night Chunk Patch.bin"
        even
CTTZ2_NightArtPatch: incbin "artunc/CTTZ2 Night Art Patch.bin"
        even
CTTZ2_NightChunkPatch: incbin "artunc/CTTZ2 Night Chunk Patch.bin"
        even
CTTZ3_NightArtPatch: incbin "artunc/CTTZ3 Night Art Patch.bin"
        even
CTTZ3_NightChunkPatch: incbin "artunc/CTTZ3 Night Chunk Patch.bin"
        even
CTTZ4_NightArtPatch: incbin "artunc/CTTZ4 Night Art Patch.bin"
        even
CTTZ4_NightChunkPatch: incbin "artunc/CTTZ4 Night Chunk Patch.bin"
        even
CTTZ5_NightArtPatch: incbin "artunc/CTTZ5 Night Art Patch.bin"
        even
CTTZ5_NightChunkPatch: incbin "artunc/CTTZ5 Night Chunk Patch.bin"
        even

CTTZ_DictChunk_0: dc.w 0,0,0,0,0,0,0,0

CTTZ_DictChunk_1: dc.w 1,2,3,4,5,6,7,8

CTTZ_DictChunk_2: dc.w 9,10,11,12,13,14,15,16

CTTZ_DictChunk_3: dc.w 15,16,17,18,19,19,19,19

CTTZ_DictChunk_4: dc.w 19,19,19,19,20,21,22,23

CTTZ_DictChunk_5: dc.w 19,19,20,21,22,23,19,19

CTTZ_DictChunk_6: dc.w 20,21,22,23,19,19,19,19

CTTZ_DictChunk_7: dc.w 22,23,19,19,19,19,19,19

CTTZ_DictChunk_8: dc.w 19,19,19,19,19,19,24,25

CTTZ_DictChunk_9: dc.w 26,27,28,29,30,31,32,33

CTTZ_DictChunk_10: dc.w 34,35,36,37,38,39,40,41

CTTZ_DictChunk_11: dc.w 42,43,44,45,46,47,48,49

CTTZ_DictChunk_12: dc.w 50,51,52,53,54,55,56,57

CTTZ_DictChunk_13: dc.w 58,59,60,61,62,63,64,65

CTTZ_DictChunk_14: dc.w 66,67,68,69,70,71,72,73

CTTZ_DictChunk_15: dc.w 74,75,76,77,78,79,80,81

CTTZ_DictChunk_16: dc.w 82,83,84,85,86,87,88,89

CTTZ_DictChunk_17: dc.w 90,91,92,93,94,95,96,97

CTTZ_DictChunk_18: dc.w 98,99,100,101,102,101,103,104

CTTZ_DictChunk_19: dc.w 105,106,107,108,109,110,111,112

CTTZ_DictChunk_20: dc.w 113,114,115,116,117,118,119,120

CTTZ_DictChunk_21: dc.w 101,121,122,123,124,125,126,127

CTTZ_DictChunk_22: dc.w 128,129,130,131,132,133,134,135

CTTZ_DictChunk_23: dc.w 136,137,138,139,140,141,142,143

CTTZ_DictChunk_24: dc.w 144,145,146,147,148,149,150,151

CTTZ_DictChunk_25: dc.w 152,153,154,155,156,157,158,159

CTTZ_DictChunk_26: dc.w 160,161,162,163,164,165,166,167

CTTZ_DictChunk_27: dc.w 168,169,170,171,172,173,174,175

CTTZ_DictChunk_28: dc.w 176,177,178,179,180,177,181,182

CTTZ_DictChunk_29: dc.w 183,184,185,186,187,188,189,190

CTTZ_DictChunk_30: dc.w 191,192,193,194,195,196,197,198

CTTZ_DictChunk_31: dc.w 199,200,201,202,203,204,205,206

CTTZ_DictChunk_32: dc.w 207,208,209,210,211,212,213,214

CTTZ_DictChunk_33: dc.w 215,216,217,217,218,219,220,221

CTTZ_DictChunk_34: dc.w 222,223,224,225,226,227,228,19

CTTZ_DictChunk_35: dc.w 19,229,230,231,232,233,234,235

CTTZ_DictChunk_36: dc.w 236,237,101,238,99,238,99,98

CTTZ_DictChunk_37: dc.w 98,239,240,241,242,243,244,245

CTTZ_DictChunk_38: dc.w 246,247,248,249,250,251,252,253

CTTZ_DictChunk_39: dc.w 254,255,256,257,258,259,260,261

CTTZ_DictChunk_40: dc.w 262,263,264,265,266,267,268,269

CTTZ_DictChunk_41: dc.w 270,271,272,273,274,275,276,277

CTTZ_DictChunk_42: dc.w 278,279,280,281,282,283,284,285

CTTZ_DictChunk_43: dc.w 286,287,288,289,290,291,292,293

CTTZ_DictChunk_44: dc.w 294,295,296,297,298,299,300,301

CTTZ_DictChunk_45: dc.w 302,303,304,305,306,307,308,309

CTTZ_DictChunk_46: dc.w 310,311,312,313,314,315,316,317

CTTZ_DictChunk_47: dc.w 318,319,320,321,322,323,324,317

CTTZ_DictChunk_48: dc.w 325,326,327,328,329,330,331,332

CTTZ_DictChunk_49: dc.w 331,332,19,19,19,19,19,19

CTTZ_DictChunk_50: dc.w 19,19,19,19,19,19,19,19

CTTZ_DictChunk_51: dc.w 19,19,19,19,19,19,19,333

CTTZ_DictChunk_52: dc.w 334,335,336,337,338,339,340,216

CTTZ_DictChunk_53: dc.w 341,342,343,344,345,346,347,348

CTTZ_DictChunk_54: dc.w 349,350,351,352,19,19,19,19

CTTZ_DictChunk_55: dc.w 19,19,19,19,353,354,355,356

CTTZ_DictChunk_56: dc.w 349,357,358,359,19,19,19,19

CTTZ_DictChunk_57: dc.w 19,19,19,19,360,361,362,363

CTTZ_DictChunk_58: dc.w 349,350,364,365,19,19,19,19

CTTZ_DictChunk_59: dc.w 19,19,19,19,19,19,366,367

CTTZ_DictChunk_60: dc.w 366,367,19,19,19,19,368,369

CTTZ_DictChunk_61: dc.w 368,369,19,19,19,19,19,19

CTTZ_DictChunk_62: dc.w 19,19,19,19,19,19,370,371

CTTZ_DictChunk_63: dc.w 372,373,374,375,376,377,331,332

CTTZ_DictChunk_64: dc.w 331,332,378,379,380,381,382,383

CTTZ_DictChunk_65: dc.w 384,385,386,387,388,387,389,390

CTTZ_DictChunk_66: dc.w 391,392,393,394,395,396,397,398

CTTZ_DictChunk_67: dc.w 399,400,401,402,403,404,405,406

CTTZ_DictChunk_68: dc.w 407,408,409,410,411,412,19,19

CTTZ_DictChunk_69: dc.w 19,19,19,19,413,414,415,416

CTTZ_DictChunk_70: dc.w 19,19,413,414,415,416,19,19

CTTZ_DictChunk_71: dc.w 19,19,417,418,415,416,19,19

CTTZ_DictChunk_72: dc.w 19,19,19,19,19,19,419,420

CTTZ_DictChunk_73: dc.w 419,420,421,422,423,424,425,426

CTTZ_DictChunk_74: dc.w 34,427,428,429,428,427,428,430

CTTZ_DictChunk_75: dc.w 430,431,217,217,428,432,433,434

CTTZ_DictChunk_76: dc.w 435,436,437,438,439,440,441,19

CTTZ_DictChunk_77: dc.w 19,442,443,444,445,446,228,19

CTTZ_DictChunk_78: dc.w 19,447,448,449,450,451,452,233

CTTZ_DictChunk_79: dc.w 452,233,453,454,19,19,19,19

CTTZ_DictChunk_80: dc.w 19,19,19,19,455,456,457,458

CTTZ_DictChunk_81: dc.w 58,59,19,19,19,19,19,19

CTTZ_DictChunk_82: dc.w 19,19,19,19,19,19,459,460

CTTZ_DictChunk_83: dc.w 461,462,463,464,465,466,467,468

CTTZ_DictChunk_84: dc.w 19,469,470,471,472,473,24,25

CTTZ_DictChunk_85: dc.w 325,326,327,328,329,330,467,468

CTTZ_DictChunk_86: dc.w 19,325,326,327,328,474,24,25

CTTZ_DictChunk_87: dc.w 475,476,477,478,479,480,481,482

CTTZ_DictChunk_88: dc.w 483,484,485,486,487,488,489,490

CTTZ_DictChunk_89: dc.w 491,492,493,494,495,496,497,498

CTTZ_DictChunk_90: dc.w 128,129,130,131,499,500,134,135

CTTZ_DictChunk_91: dc.w 136,137,138,139,501,502,142,143

CTTZ_DictChunk_92: dc.w 503,504,505,506,507,508,509,510

CTTZ_DictChunk_93: dc.w 511,512,513,514,22,23,515,516

CTTZ_DictChunk_94: dc.w 517,518,519,520,521,522,523,524

CTTZ_DictChunk_95: dc.w 19,525,526,527,452,233,528,529

CTTZ_DictChunk_96: dc.w 530,531,532,533,15,16,534,535

CTTZ_DictChunk_97: dc.w 536,59,19,19,19,19,331,332

CTTZ_DictChunk_98: dc.w 537,535,19,19,19,19,331,332

CTTZ_DictChunk_99: dc.w 538,539,540,541,541,542,543,544

CTTZ_DictChunk_100: dc.w 538,539,540,545,546,547,548,549

CTTZ_DictChunk_101: dc.w 545,546,541,550,551,552,553,541

CTTZ_DictChunk_102: dc.w 541,554,555,550,551,541,541,541

CTTZ_DictChunk_103: dc.w 541,541,541,541,541,541,541,541

CTTZ_DictChunk_104: dc.w 556,557,558,559,560,561,562,563

CTTZ_DictChunk_105: dc.w 564,564,564,565,566,567,568,569

CTTZ_DictChunk_106: dc.w 570,571,572,573,574,575,576,577

CTTZ_DictChunk_107: dc.w 578,579,580,581,582,583,584,585

CTTZ_DictChunk_108: dc.w 586,587,588,589,590,591,592,593

CTTZ_DictChunk_109: dc.w 594,595,596,597,598,599,600,601

CTTZ_DictChunk_110: dc.w 602,603,596,604,604,605,606,607

CTTZ_DictChunk_111: dc.w 19,608,609,610,611,612,452,233

CTTZ_DictChunk_112: dc.w 613,614,178,179,615,616,617,618

CTTZ_DictChunk_113: dc.w 619,620,621,622,623,624,625,626

CTTZ_DictChunk_114: dc.w 627,628,629,630,631,632,633,634

CTTZ_DictChunk_115: dc.w 19,635,636,637,638,639,640,641

CTTZ_DictChunk_116: dc.w 642,643,644,645,646,647,430,648

CTTZ_DictChunk_117: dc.w 649,650,651,652,195,653,189,654

CTTZ_DictChunk_118: dc.w 160,655,162,656,657,658,659,660

CTTZ_DictChunk_119: dc.w 183,184,185,186,187,188,189,661

CTTZ_DictChunk_120: dc.w 662,192,193,663,195,664,665,666

CTTZ_DictChunk_121: dc.w 667,668,669,267,268,269,670,460

CTTZ_DictChunk_122: dc.w 667,671,672,673,674,675,370,371

CTTZ_DictChunk_123: dc.w 676,677,678,679,680,681,682,683

CTTZ_DictChunk_124: dc.w 684,685,686,687,688,689,690,691

CTTZ_DictChunk_125: dc.w 19,692,693,694,695,696,697,698

CTTZ_DictChunk_126: dc.w 19,699,700,701,702,703,704,705

CTTZ_DictChunk_127: dc.w 706,707,708,709,710,711,712,713

CTTZ_DictChunk_128: dc.w 714,715,716,717,718,719,720,19

CTTZ_DictChunk_129: dc.w 19,721,722,723,724,725,726,727

CTTZ_DictChunk_130: dc.w 728,729,730,731,732,733,734,735

CTTZ_DictChunk_131: dc.w 19,736,737,738,739,740,331,332

CTTZ_DictChunk_132: dc.w 366,367,19,19,19,19,19,19

CTTZ_DictChunk_133: dc.w 19,19,19,19,19,19,670,460

CTTZ_DictChunk_134: dc.w 741,742,743,744,745,746,747,317

CTTZ_DictChunk_135: dc.w 747,317,748,749,750,751,752,753

CTTZ_DictChunk_136: dc.w 754,755,19,19,19,19,19,19

CTTZ_DictChunk_137: dc.w 19,19,19,19,19,19,756,371

CTTZ_DictChunk_138: dc.w 756,371,19,19,19,19,331,332

CTTZ_DictChunk_139: dc.w 349,757,758,759,760,761,762,763

CTTZ_DictChunk_140: dc.w 349,764,765,766,767,768,769,352

CTTZ_DictChunk_141: dc.w 770,430,770,430,771,430,772,773

CTTZ_DictChunk_142: dc.w 238,208,100,208,99,208,774,775

CTTZ_DictChunk_143: dc.w 19,776,777,778,779,780,781,782

CTTZ_DictChunk_144: dc.w 783,784,785,786,787,788,789,790

CTTZ_DictChunk_145: dc.w 754,755,791,792,793,794,670,460

CTTZ_DictChunk_146: dc.w 795,796,797,798,799,800,801,802

CTTZ_DictChunk_147: dc.w 564,564,564,803,804,805,806,807

CTTZ_DictChunk_148: dc.w 808,809,810,811,812,813,814,815

CTTZ_DictChunk_149: dc.w 816,817,818,819,820,821,822,823

CTTZ_DictChunk_150: dc.w 586,587,588,589,590,824,825,826

CTTZ_DictChunk_151: dc.w 556,557,558,559,560,827,828,829

CTTZ_DictChunk_152: dc.w 830,831,832,833,834,835,836,837

CTTZ_DictChunk_153: dc.w 838,839,832,840,840,841,842,843

CTTZ_DictChunk_154: dc.w 19,844,845,846,847,848,452,233

CTTZ_DictChunk_155: dc.w 627,628,849,850,851,852,633,853

CTTZ_DictChunk_156: dc.w 642,643,854,855,856,857,430,858

CTTZ_DictChunk_157: dc.w 649,650,651,652,195,653,189,859

CTTZ_DictChunk_158: dc.w 160,655,162,860,861,862,659,863

CTTZ_DictChunk_159: dc.w 183,184,185,186,187,188,189,864

CTTZ_DictChunk_160: dc.w 865,866,867,868,869,870,871,872

CTTZ_DictChunk_161: dc.w 873,874,875,876,877,878,879,880

CTTZ_DictChunk_162: dc.w 58,59,881,882,883,884,885,886

CTTZ_DictChunk_163: dc.w 887,888,889,890,891,892,893,894

CTTZ_DictChunk_164: dc.w 895,896,897,898,899,900,901,902

CTTZ_DictChunk_165: dc.w 903,904,296,297,298,299,300,905

CTTZ_DictChunk_166: dc.w 728,729,906,907,908,909,910,911

CTTZ_DictChunk_167: dc.w 912,913,914,915,916,917,918,919

CTTZ_DictChunk_168: dc.w 920,921,304,305,306,307,308,922

CTTZ_DictChunk_169: dc.w 923,924,925,926,927,928,929,19

CTTZ_DictChunk_170: dc.w 19,930,931,932,933,934,935,936

CTTZ_DictChunk_171: dc.w 937,938,939,478,940,941,942,943

CTTZ_DictChunk_172: dc.w 944,945,946,947,948,949,950,352

CTTZ_DictChunk_173: dc.w 951,952,953,954,955,956,957,958

CTTZ_DictChunk_174: dc.w 959,960,961,962,19,19,19,19

CTTZ_DictChunk_175: dc.w 19,19,19,19,963,964,965,966

CTTZ_DictChunk_176: dc.w 966,967,968,969,970,971,972,19

CTTZ_DictChunk_177: dc.w 19,930,973,974,975,976,977,978

CTTZ_DictChunk_178: dc.w 979,980,981,982,983,984,985,986

CTTZ_DictChunk_179: dc.w 19,19,19,19,353,354,987,988

CTTZ_DictChunk_180: dc.w 353,354,989,990,991,992,993,994

CTTZ_DictChunk_181: dc.w 995,996,997,998,747,317,999,1000

CTTZ_DictChunk_182: dc.w 1001,1002,1003,238,19,19,19,19

CTTZ_DictChunk_183: dc.w 19,19,19,19,19,19,1004,1005

CTTZ_DictChunk_184: dc.w 19,19,19,19,349,1006,1007,1008

CTTZ_DictChunk_185: dc.w 1009,1010,1011,1012,1013,1014,1015,1016

CTTZ_DictChunk_186: dc.w 19,1017,1018,375,1019,1020,1021,1022

CTTZ_DictChunk_187: dc.w 19,19,19,19,756,1023,1024,1025

CTTZ_DictChunk_188: dc.w 19,19,19,19,19,19,1026,1027

CTTZ_DictChunk_189: dc.w 19,19,19,19,19,19,1028,1029

CTTZ_DictChunk_190: dc.w 475,476,477,478,479,1030,481,482

CTTZ_DictChunk_191: dc.w 19,19,413,414,415,1031,1032,1033

CTTZ_DictChunk_192: dc.w 1034,1035,1036,1037,19,19,19,19

CTTZ_DictChunk_193: dc.w 19,19,19,19,19,19,349,317

CTTZ_DictChunk_194: dc.w 19,19,19,19,349,317,999,1000

CTTZ_DictChunk_195: dc.w 1038,1039,1040,1041,132,133,134,135

CTTZ_DictChunk_196: dc.w 1042,1043,1044,1045,140,141,142,143

CTTZ_DictChunk_197: dc.w 1046,1047,1048,1049,19,19,19,19

CTTZ_DictChunk_198: dc.w 19,19,19,19,232,233,1050,1051

CTTZ_DictChunk_199: dc.w 1052,184,185,186,1053,1054,349,317

CTTZ_DictChunk_200: dc.w 349,317,1055,1056,1057,1058,1059,1060

CTTZ_DictChunk_201: dc.w 662,192,193,663,195,1061,349,317

CTTZ_DictChunk_202: dc.w 349,317,1062,1063,1064,1065,331,332

CTTZ_DictChunk_203: dc.w 1066,1067,1068,1069,423,424,1070,426

CTTZ_DictChunk_204: dc.w 128,129,1071,1072,132,133,134,135

CTTZ_DictChunk_205: dc.w 136,137,1073,1074,140,141,142,143

CTTZ_DictChunk_206: dc.w 1075,966,1076,1077,1078,1079,523,524

CTTZ_DictChunk_207: dc.w 1080,1081,1082,1083,1084,1085,1086,1087

CTTZ_DictChunk_208: dc.w 1088,1089,1090,1091,1092,1093,1094,1087

CTTZ_DictChunk_209: dc.w 564,564,564,1095,1096,1097,1098,1099

CTTZ_DictChunk_210: dc.w 1100,1101,1102,1103,1104,1105,1106,1107

CTTZ_DictChunk_211: dc.w 1108,1109,1110,1111,1112,1113,1114,1111

CTTZ_DictChunk_212: dc.w 586,587,588,589,590,1115,1116,1117

CTTZ_DictChunk_213: dc.w 556,557,558,559,560,1118,1119,1120

CTTZ_DictChunk_214: dc.w 1121,1122,1123,1124,1125,1126,1127,1128

CTTZ_DictChunk_215: dc.w 1129,1130,1123,1131,1131,1132,1133,1134

CTTZ_DictChunk_216: dc.w 19,1135,1136,1137,1138,1139,452,233

CTTZ_DictChunk_217: dc.w 1140,51,52,53,54,55,56,57

CTTZ_DictChunk_218: dc.w 1141,1142,1143,1144,1145,1146,1147,1148

CTTZ_DictChunk_219: dc.w 1149,1150,1151,1152,1153,1154,1155,1156

CTTZ_DictChunk_220: dc.w 1157,1158,1159,1160,1161,1162,1163,1164

CTTZ_DictChunk_221: dc.w 19,19,19,19,1165,1166,1167,1168

CTTZ_DictChunk_222: dc.w 1165,1166,1167,1168,1169,1170,1171,1172

CTTZ_DictChunk_223: dc.w 1173,1174,1175,1176,1177,1178,1179,1180

CTTZ_DictChunk_224: dc.w 642,643,1181,1182,1183,1184,430,1185

CTTZ_DictChunk_225: dc.w 183,184,185,186,187,188,189,1186

CTTZ_DictChunk_226: dc.w 1187,1188,1189,1190,1191,1192,1193,1194

CTTZ_DictChunk_227: dc.w 19,19,19,19,19,19,640,641

CTTZ_DictChunk_228: dc.w 706,707,708,709,710,711,1195,1196

CTTZ_DictChunk_229: dc.w 1197,1198,296,297,298,299,300,1199

CTTZ_DictChunk_230: dc.w 728,729,1200,1201,1202,1203,1204,1205

CTTZ_DictChunk_231: dc.w 912,913,914,1206,1207,1208,1209,1210

CTTZ_DictChunk_232: dc.w 1211,1212,304,305,306,307,308,1213

CTTZ_DictChunk_233: dc.w 1214,1215,939,478,940,941,942,1216

CTTZ_DictChunk_234: dc.w 944,945,946,947,1217,949,950,352

CTTZ_DictChunk_235: dc.w 19,19,19,19,1009,945,1218,1219

CTTZ_DictChunk_236: dc.w 1220,1221,953,954,955,956,957,1222

CTTZ_DictChunk_237: dc.w 310,311,312,313,314,315,1223,1224

CTTZ_DictChunk_238: dc.w 318,319,320,321,322,323,1225,1226

CTTZ_DictChunk_239: dc.w 995,996,997,1227,1228,1229,1230,1231

CTTZ_DictChunk_240: dc.w 1232,1233,1234,1235,1236,1237,1238,1239

CTTZ_DictChunk_241: dc.w 1240,1241,1242,1243,1244,1245,1246,1247

CTTZ_DictChunk_242: dc.w 1248,1249,743,744,745,1250,747,317

CTTZ_DictChunk_243: dc.w 19,1251,1252,1253,1254,1255,1256,1257

CTTZ_DictChunk_244: dc.w 19,1017,1018,375,1258,1259,1260,1022

CTTZ_DictChunk_245: dc.w 1261,1262,1263,1264,1265,992,1266,1267

CTTZ_DictChunk_246: dc.w 1268,1269,1270,1271,1272,1273,1274,1275

CTTZ_DictChunk_247: dc.w 1276,1277,1278,1278,1279,1280,513,514

CTTZ_DictChunk_248: dc.w 19,19,1281,1282,1050,1051,19,19

CTTZ_DictChunk_249: dc.w 19,19,19,19,19,19,1283,1284

CTTZ_DictChunk_250: dc.w 19,19,19,19,1283,1284,1285,1286

CTTZ_DictChunk_251: dc.w 19,19,1287,1288,66,535,19,19

CTTZ_DictChunk_252: dc.w 19,19,19,19,1009,945,1218,1289

CTTZ_DictChunk_253: dc.w 564,564,564,1290,1291,1292,1293,1294

CTTZ_DictChunk_254: dc.w 1295,1296,1297,1298,1299,1300,1301,1302

CTTZ_DictChunk_255: dc.w 1303,1304,1305,1306,1307,1308,1309,1306

CTTZ_DictChunk_256: dc.w 586,587,588,589,590,1310,1311,1312

CTTZ_DictChunk_257: dc.w 556,557,558,559,560,1313,1314,1315

CTTZ_DictChunk_258: dc.w 1316,1317,1318,1319,1320,1321,1322,1323

CTTZ_DictChunk_259: dc.w 1324,1325,1318,1326,1326,1327,1328,1329

CTTZ_DictChunk_260: dc.w 627,628,1330,1331,1332,1333,633,1334

CTTZ_DictChunk_261: dc.w 1335,1142,1143,1144,1145,1146,1147,1148

CTTZ_DictChunk_262: dc.w 1336,1150,1151,1152,1153,1154,1155,1156

CTTZ_DictChunk_263: dc.w 1337,1338,1339,1340,1341,1342,1343,1344

CTTZ_DictChunk_264: dc.w 1345,1346,1347,1348,1169,1170,1171,1172

CTTZ_DictChunk_265: dc.w 19,19,1177,1178,19,19,19,19

CTTZ_DictChunk_266: dc.w 19,19,19,19,19,19,368,369

CTTZ_DictChunk_267: dc.w 1349,1350,1351,1352,1353,1354,513,514

CTTZ_DictChunk_268: dc.w 1355,1356,304,305,306,307,308,1357

CTTZ_DictChunk_269: dc.w 1358,1359,953,954,955,956,957,1360

CTTZ_DictChunk_270: dc.w 995,996,997,1227,1228,1361,1362,1231

CTTZ_DictChunk_271: dc.w 34,216,1363,1364,19,19,19,19

CTTZ_DictChunk_272: dc.w 19,19,19,19,19,19,331,332

CTTZ_DictChunk_273: dc.w 1248,1249,743,744,745,1365,747,317

CTTZ_DictChunk_274: dc.w 1366,1367,736,1368,1369,1370,513,514

CTTZ_DictChunk_275: dc.w 1009,1010,1371,1012,1013,1014,1015,1016

CTTZ_DictChunk_276: dc.w 19,19,19,19,19,19,413,1372

CTTZ_DictChunk_277: dc.w 413,1372,415,416,19,19,19,19

CTTZ_DictChunk_278: dc.w 19,19,19,19,19,19,1373,1374

CTTZ_DictChunk_279: dc.w 1375,1376,66,535,19,19,19,19

CTTZ_DictChunk_280: dc.w 19,19,19,19,19,19,523,524

CTTZ_DictChunk_281: dc.w 238,99,238,208,1377,208,1378,1379

CTTZ_DictChunk_282: dc.w 770,430,770,430,771,430,1380,1381

CTTZ_DictChunk_283: dc.w 19,19,19,19,19,19,19,1382

CTTZ_DictChunk_284: dc.w 1383,1384,1385,1386,1387,1388,523,524

CTTZ_DictChunk_285: dc.w 1389,1390,1391,1392,1393,1394,523,524

CTTZ_DictChunk_286: dc.w 1395,1396,1397,1398,1399,1400,1401,514

CTTZ_DictChunk_287: dc.w 1177,1178,399,1402,1403,1404,1405,19

CTTZ_DictChunk_288: dc.w 19,1406,1407,1408,1409,1410,1411,1054

CTTZ_DictChunk_289: dc.w 1285,1412,19,19,19,19,1283,1284

CTTZ_DictChunk_290: dc.w 1283,1284,1285,1412,19,19,19,19

CTTZ_DictChunk_291: dc.w 1285,1412,19,19,19,19,19,19

CTTZ_DictChunk_292: dc.w 19,19,19,19,19,19,467,468

CTTZ_DictChunk_293: dc.w 58,1413,1414,1415,1416,1333,633,1334

CTTZ_DictChunk_294: dc.w 1417,1418,1419,1420,19,19,19,19

CTTZ_DictChunk_295: dc.w 19,19,19,19,1421,1422,1423,1424

CTTZ_DictChunk_296: dc.w 1421,1422,1423,1424,1169,1170,1171,1172

CTTZ_DictChunk_297: dc.w 1425,1426,1427,1428,19,19,19,19

CTTZ_DictChunk_298: dc.w 19,19,19,19,19,19,1177,1178

CTTZ_DictChunk_299: dc.w 19,19,19,19,1177,1178,1429,1430

CTTZ_DictChunk_300: dc.w 1431,1432,1433,1434,1435,1436,1437,1438

CTTZ_DictChunk_301: dc.w 1435,1436,1437,1438,1439,1440,1441,1442

CTTZ_DictChunk_302: dc.w 1439,1440,1441,1442,1443,1444,1445,1446

CTTZ_DictChunk_303: dc.w 1447,1448,1449,1450,1451,1452,1453,1454

CTTZ_DictChunk_304: dc.w 1455,1456,1457,1458,1459,1460,1461,19

CTTZ_DictChunk_305: dc.w 19,1462,1463,1464,1465,1466,232,233

CTTZ_DictChunk_306: dc.w 232,233,1467,1468,19,19,19,19

CTTZ_DictChunk_307: dc.w 19,19,19,19,1469,1470,22,23

CTTZ_DictChunk_308: dc.w 1471,1383,19,19,19,19,19,19

CTTZ_DictChunk_309: dc.w 19,19,19,19,19,19,1472,1473

CTTZ_DictChunk_310: dc.w 1474,1389,19,19,19,19,419,420

CTTZ_DictChunk_311: dc.w 1475,1476,1477,1478,1479,1479,1480,332

CTTZ_DictChunk_312: dc.w 19,19,19,19,513,514,22,23

CTTZ_DictChunk_313: dc.w 564,564,564,1481,1482,1483,1484,1485

CTTZ_DictChunk_314: dc.w 564,564,564,1481,1486,1487,1488,1489

CTTZ_DictChunk_315: dc.w 1490,1491,1492,1493,1494,1495,1496,1497

CTTZ_DictChunk_316: dc.w 586,587,588,589,590,1498,1499,1500

CTTZ_DictChunk_317: dc.w 556,557,558,559,560,1498,1499,1500

CTTZ_DictChunk_318: dc.w 1501,1491,1492,1493,1494,1502,1503,1504

CTTZ_DictChunk_319: dc.w 1505,1502,1503,1504,1506,1502,1503,1504

CTTZ_DictChunk_320: dc.w 1506,1507,1508,1509,1510,1507,1508,1509

CTTZ_DictChunk_321: dc.w 1511,1512,1513,1514,1515,1516,1517,1518

CTTZ_DictChunk_322: dc.w 1519,1520,1513,1521,1521,1522,1523,1524
