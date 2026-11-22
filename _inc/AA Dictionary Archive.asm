; Derived lossless row-pair dictionary. Regenerate with build_native_row_dictionaries.py.
; Local AA terrain/placements; no reference reads in normal builds.
AA1_MD_Art: incbin "artnem/AA1-MD Terrain.bin"
        even
AA1_MD_Blocks: incbin "artunc/Transition Packed/AA/AA1_MD_Blocks.kos"
        even
AA1_MD_Chunks: incbin "artunc/Transition Packed/AA/AA1_MD_Chunks.kos"
        even
AA1_MD_Layout: incbin "artunc/Transition Packed/AA/AA1_MD_Layout.kos"
        even
AA1_MD_Regions: incbin "artunc/Transition Packed/AA/AA1_MD_Regions.kos"
        even
AA1_MD_Primary: incbin "collide/AA1-MD Primary.bin"
        even
AA1_MD_Secondary: equ AA1_MD_Primary
AA1_MD_Rows:
        dc.l AA_DictChunk_0,AA_DictChunk_1,AA_DictChunk_55,AA_DictChunk_51,AA_DictChunk_32,AA_DictChunk_2,AA_DictChunk_33,AA_DictChunk_3
        dc.l AA_DictChunk_4,AA_DictChunk_5,AA_DictChunk_6,AA_DictChunk_7,AA_DictChunk_8,AA_DictChunk_9,AA_DictChunk_56,AA_DictChunk_59
        dc.l AA_DictChunk_28,AA_DictChunk_10,AA_DictChunk_72,AA_DictChunk_11,AA_DictChunk_12,AA_DictChunk_13,AA_DictChunk_14,AA_DictChunk_15
        dc.l AA_DictChunk_16,AA_DictChunk_17,AA_DictChunk_19,AA_DictChunk_20,AA_DictChunk_21,AA_DictChunk_27,AA_DictChunk_24,AA_DictChunk_77
        dc.l AA_DictChunk_22,AA_DictChunk_23,AA_DictChunk_29,AA_DictChunk_30,AA_DictChunk_31,AA_DictChunk_36,AA_DictChunk_47,AA_DictChunk_141
        dc.l AA_DictChunk_37,AA_DictChunk_38,AA_DictChunk_39,AA_DictChunk_40,AA_DictChunk_41,AA_DictChunk_42,AA_DictChunk_43,AA_DictChunk_165
        dc.l AA_DictChunk_48,AA_DictChunk_49,AA_DictChunk_50,AA_DictChunk_52,AA_DictChunk_53,AA_DictChunk_54,AA_DictChunk_18,AA_DictChunk_81
        dc.l AA_DictChunk_57,AA_DictChunk_35,AA_DictChunk_406,AA_DictChunk_253,AA_DictChunk_61,AA_DictChunk_147,AA_DictChunk_58,AA_DictChunk_60
        dc.l AA_DictChunk_62,AA_DictChunk_45,AA_DictChunk_63,AA_DictChunk_64,AA_DictChunk_65,AA_DictChunk_66,AA_DictChunk_67,AA_DictChunk_68
        dc.l AA_DictChunk_69,AA_DictChunk_70,AA_DictChunk_71,AA_DictChunk_200,AA_DictChunk_73,AA_DictChunk_366,AA_DictChunk_74,AA_DictChunk_75
        dc.l AA_DictChunk_76,AA_DictChunk_44,AA_DictChunk_78,AA_DictChunk_79,AA_DictChunk_46,AA_DictChunk_82,AA_DictChunk_201,AA_DictChunk_83
        dc.l AA_DictChunk_84,AA_DictChunk_85,AA_DictChunk_80,AA_DictChunk_86,AA_DictChunk_256,AA_DictChunk_87,AA_DictChunk_88,AA_DictChunk_89
        dc.l AA_DictChunk_90,AA_DictChunk_91,AA_DictChunk_92,AA_DictChunk_93,AA_DictChunk_94,AA_DictChunk_95,AA_DictChunk_96,AA_DictChunk_97
AA1_MD_Background0: dc.w 16
        incbin "levels/aa1-md Background 0.bin"
        even
AA1_MD_Background1: dc.w 16
        incbin "levels/aa1-md Background 1.bin"
        even
AA1_SN_Art: equ AA1_MD_Art
AA1_SN_Blocks: equ AA1_MD_Blocks
AA1_SN_Chunks: equ AA1_MD_Chunks
AA1_SN_Layout: equ AA1_MD_Layout
AA1_SN_Regions: equ AA1_MD_Regions
AA1_SN_Primary: equ AA1_MD_Primary
AA1_SN_Secondary: equ AA1_MD_Primary
AA1_SN_Rows:
        dc.l AA_DictChunk_0,AA_DictChunk_1,AA_DictChunk_55,AA_DictChunk_51,AA_DictChunk_32,AA_DictChunk_2,AA_DictChunk_33,AA_DictChunk_3
        dc.l AA_DictChunk_4,AA_DictChunk_5,AA_DictChunk_6,AA_DictChunk_7,AA_DictChunk_8,AA_DictChunk_9,AA_DictChunk_56,AA_DictChunk_59
        dc.l AA_DictChunk_28,AA_DictChunk_10,AA_DictChunk_72,AA_DictChunk_11,AA_DictChunk_12,AA_DictChunk_13,AA_DictChunk_14,AA_DictChunk_15
        dc.l AA_DictChunk_16,AA_DictChunk_17,AA_DictChunk_19,AA_DictChunk_20,AA_DictChunk_21,AA_DictChunk_27,AA_DictChunk_24,AA_DictChunk_77
        dc.l AA_DictChunk_22,AA_DictChunk_23,AA_DictChunk_29,AA_DictChunk_30,AA_DictChunk_31,AA_DictChunk_36,AA_DictChunk_47,AA_DictChunk_141
        dc.l AA_DictChunk_37,AA_DictChunk_38,AA_DictChunk_39,AA_DictChunk_40,AA_DictChunk_41,AA_DictChunk_42,AA_DictChunk_43,AA_DictChunk_165
        dc.l AA_DictChunk_48,AA_DictChunk_49,AA_DictChunk_50,AA_DictChunk_52,AA_DictChunk_53,AA_DictChunk_54,AA_DictChunk_18,AA_DictChunk_81
        dc.l AA_DictChunk_57,AA_DictChunk_35,AA_DictChunk_406,AA_DictChunk_253,AA_DictChunk_61,AA_DictChunk_147,AA_DictChunk_58,AA_DictChunk_60
        dc.l AA_DictChunk_62,AA_DictChunk_45,AA_DictChunk_63,AA_DictChunk_64,AA_DictChunk_65,AA_DictChunk_66,AA_DictChunk_67,AA_DictChunk_68
        dc.l AA_DictChunk_69,AA_DictChunk_70,AA_DictChunk_71,AA_DictChunk_200,AA_DictChunk_73,AA_DictChunk_366,AA_DictChunk_74,AA_DictChunk_75
        dc.l AA_DictChunk_76,AA_DictChunk_44,AA_DictChunk_78,AA_DictChunk_79,AA_DictChunk_46,AA_DictChunk_82,AA_DictChunk_201,AA_DictChunk_83
        dc.l AA_DictChunk_84,AA_DictChunk_85,AA_DictChunk_80,AA_DictChunk_86,AA_DictChunk_256,AA_DictChunk_87,AA_DictChunk_88,AA_DictChunk_89
        dc.l AA_DictChunk_90,AA_DictChunk_91,AA_DictChunk_92,AA_DictChunk_93,AA_DictChunk_94,AA_DictChunk_95,AA_DictChunk_96,AA_DictChunk_97
AA1_SN_Background0: dc.w 16
        incbin "levels/aa1-sn Background 0.bin"
        even
AA1_SN_Background1: dc.w 16
        incbin "levels/aa1-sn Background 1.bin"
        even
AA2_MD_Art: incbin "artnem/AA2-MD Terrain.bin"
        even
AA2_MD_Blocks: incbin "artunc/Transition Packed/AA/AA2_MD_Blocks.kos"
        even
AA2_MD_Chunks: incbin "artunc/Transition Packed/AA/AA2_MD_Chunks.kos"
        even
AA2_MD_Layout: incbin "artunc/Transition Packed/AA/AA2_MD_Layout.kos"
        even
AA2_MD_Regions: equ AA1_MD_Regions
AA2_MD_Primary: incbin "collide/AA2-MD Primary.bin"
        even
AA2_MD_Secondary: equ AA2_MD_Primary
AA2_MD_Rows:
        dc.l AA_DictChunk_0,AA_DictChunk_1,AA_DictChunk_98,AA_DictChunk_100,AA_DictChunk_101,AA_DictChunk_32,AA_DictChunk_102,AA_DictChunk_34
        dc.l AA_DictChunk_33,AA_DictChunk_103,AA_DictChunk_104,AA_DictChunk_105,AA_DictChunk_106,AA_DictChunk_107,AA_DictChunk_108,AA_DictChunk_109
        dc.l AA_DictChunk_99,AA_DictChunk_26,AA_DictChunk_110,AA_DictChunk_160,AA_DictChunk_111,AA_DictChunk_112,AA_DictChunk_113,AA_DictChunk_114
        dc.l AA_DictChunk_115,AA_DictChunk_116,AA_DictChunk_117,AA_DictChunk_118,AA_DictChunk_119,AA_DictChunk_27,AA_DictChunk_25,AA_DictChunk_24
        dc.l AA_DictChunk_120,AA_DictChunk_121,AA_DictChunk_122,AA_DictChunk_123,AA_DictChunk_124,AA_DictChunk_125,AA_DictChunk_126,AA_DictChunk_127
        dc.l AA_DictChunk_128,AA_DictChunk_129,AA_DictChunk_130,AA_DictChunk_131,AA_DictChunk_132,AA_DictChunk_133,AA_DictChunk_134,AA_DictChunk_135
        dc.l AA_DictChunk_136,AA_DictChunk_137,AA_DictChunk_138,AA_DictChunk_139,AA_DictChunk_140,AA_DictChunk_477,AA_DictChunk_142,AA_DictChunk_143
        dc.l AA_DictChunk_144,AA_DictChunk_145,AA_DictChunk_149,AA_DictChunk_146,AA_DictChunk_148,AA_DictChunk_150,AA_DictChunk_45,AA_DictChunk_151
        dc.l AA_DictChunk_152,AA_DictChunk_153,AA_DictChunk_154,AA_DictChunk_155,AA_DictChunk_156,AA_DictChunk_157,AA_DictChunk_158,AA_DictChunk_159
        dc.l AA_DictChunk_384,AA_DictChunk_161,AA_DictChunk_162,AA_DictChunk_163,AA_DictChunk_164,AA_DictChunk_254,AA_DictChunk_166,AA_DictChunk_167
        dc.l AA_DictChunk_46,AA_DictChunk_168,AA_DictChunk_385,AA_DictChunk_170,AA_DictChunk_171,AA_DictChunk_172,AA_DictChunk_80,AA_DictChunk_86
        dc.l AA_DictChunk_173,AA_DictChunk_174,AA_DictChunk_169,AA_DictChunk_175,AA_DictChunk_176,AA_DictChunk_177,AA_DictChunk_178,AA_DictChunk_179
        dc.l AA_DictChunk_180,AA_DictChunk_181,AA_DictChunk_182,AA_DictChunk_183,AA_DictChunk_184,AA_DictChunk_185
AA2_MD_Background0: dc.w 16
        incbin "levels/aa2-md Background 0.bin"
        even
AA2_MD_Background1: dc.w 16
        incbin "levels/aa2-md Background 1.bin"
        even
AA2_SN_Art: equ AA2_MD_Art
AA2_SN_Blocks: equ AA2_MD_Blocks
AA2_SN_Chunks: equ AA2_MD_Chunks
AA2_SN_Layout: equ AA2_MD_Layout
AA2_SN_Regions: equ AA1_MD_Regions
AA2_SN_Primary: equ AA2_MD_Primary
AA2_SN_Secondary: equ AA2_MD_Primary
AA2_SN_Rows:
        dc.l AA_DictChunk_0,AA_DictChunk_1,AA_DictChunk_98,AA_DictChunk_100,AA_DictChunk_101,AA_DictChunk_32,AA_DictChunk_102,AA_DictChunk_34
        dc.l AA_DictChunk_33,AA_DictChunk_103,AA_DictChunk_104,AA_DictChunk_105,AA_DictChunk_106,AA_DictChunk_107,AA_DictChunk_108,AA_DictChunk_109
        dc.l AA_DictChunk_99,AA_DictChunk_26,AA_DictChunk_110,AA_DictChunk_160,AA_DictChunk_111,AA_DictChunk_112,AA_DictChunk_113,AA_DictChunk_114
        dc.l AA_DictChunk_115,AA_DictChunk_116,AA_DictChunk_117,AA_DictChunk_118,AA_DictChunk_119,AA_DictChunk_27,AA_DictChunk_25,AA_DictChunk_24
        dc.l AA_DictChunk_120,AA_DictChunk_121,AA_DictChunk_122,AA_DictChunk_123,AA_DictChunk_124,AA_DictChunk_125,AA_DictChunk_126,AA_DictChunk_127
        dc.l AA_DictChunk_128,AA_DictChunk_129,AA_DictChunk_130,AA_DictChunk_131,AA_DictChunk_132,AA_DictChunk_133,AA_DictChunk_134,AA_DictChunk_135
        dc.l AA_DictChunk_136,AA_DictChunk_137,AA_DictChunk_138,AA_DictChunk_139,AA_DictChunk_140,AA_DictChunk_477,AA_DictChunk_142,AA_DictChunk_143
        dc.l AA_DictChunk_144,AA_DictChunk_145,AA_DictChunk_149,AA_DictChunk_146,AA_DictChunk_148,AA_DictChunk_150,AA_DictChunk_45,AA_DictChunk_151
        dc.l AA_DictChunk_152,AA_DictChunk_153,AA_DictChunk_154,AA_DictChunk_155,AA_DictChunk_156,AA_DictChunk_157,AA_DictChunk_158,AA_DictChunk_159
        dc.l AA_DictChunk_384,AA_DictChunk_161,AA_DictChunk_162,AA_DictChunk_163,AA_DictChunk_164,AA_DictChunk_254,AA_DictChunk_166,AA_DictChunk_167
        dc.l AA_DictChunk_46,AA_DictChunk_168,AA_DictChunk_385,AA_DictChunk_170,AA_DictChunk_171,AA_DictChunk_172,AA_DictChunk_80,AA_DictChunk_86
        dc.l AA_DictChunk_173,AA_DictChunk_174,AA_DictChunk_169,AA_DictChunk_175,AA_DictChunk_176,AA_DictChunk_177,AA_DictChunk_178,AA_DictChunk_179
        dc.l AA_DictChunk_180,AA_DictChunk_181,AA_DictChunk_182,AA_DictChunk_183,AA_DictChunk_184,AA_DictChunk_185
AA2_SN_Background0: dc.w 16
        incbin "levels/aa2-sn Background 0.bin"
        even
AA2_SN_Background1: dc.w 16
        incbin "levels/aa2-sn Background 1.bin"
        even
AA3_MD_Art: incbin "artnem/AA3-MD Terrain.bin"
        even
AA3_MD_Blocks: incbin "artunc/Transition Packed/AA/AA3_MD_Blocks.kos"
        even
AA3_MD_Chunks: incbin "artunc/Transition Packed/AA/AA3_MD_Chunks.kos"
        even
AA3_MD_Layout: incbin "artunc/Transition Packed/AA/AA3_MD_Layout.kos"
        even
AA3_MD_Regions: equ AA1_MD_Regions
AA3_MD_Primary: incbin "collide/AA3-MD Primary.bin"
        even
AA3_MD_Secondary: equ AA3_MD_Primary
AA3_MD_Rows:
        dc.l AA_DictChunk_0,AA_DictChunk_1,AA_DictChunk_205,AA_DictChunk_186,AA_DictChunk_189,AA_DictChunk_208,AA_DictChunk_190,AA_DictChunk_209
        dc.l AA_DictChunk_191,AA_DictChunk_192,AA_DictChunk_193,AA_DictChunk_194,AA_DictChunk_195,AA_DictChunk_196,AA_DictChunk_206,AA_DictChunk_226
        dc.l AA_DictChunk_197,AA_DictChunk_198,AA_DictChunk_199,AA_DictChunk_202,AA_DictChunk_207,AA_DictChunk_240,AA_DictChunk_211,AA_DictChunk_212
        dc.l AA_DictChunk_213,AA_DictChunk_214,AA_DictChunk_215,AA_DictChunk_203,AA_DictChunk_204,AA_DictChunk_281,AA_DictChunk_216,AA_DictChunk_217
        dc.l AA_DictChunk_218,AA_DictChunk_219,AA_DictChunk_227,AA_DictChunk_228,AA_DictChunk_229,AA_DictChunk_230,AA_DictChunk_188,AA_DictChunk_231
        dc.l AA_DictChunk_232,AA_DictChunk_233,AA_DictChunk_234,AA_DictChunk_210,AA_DictChunk_235,AA_DictChunk_271,AA_DictChunk_236,AA_DictChunk_237
        dc.l AA_DictChunk_238,AA_DictChunk_239,AA_DictChunk_241,AA_DictChunk_242,AA_DictChunk_243,AA_DictChunk_244,AA_DictChunk_245,AA_DictChunk_246
        dc.l AA_DictChunk_279,AA_DictChunk_247,AA_DictChunk_249,AA_DictChunk_250,AA_DictChunk_251,AA_DictChunk_280,AA_DictChunk_252,AA_DictChunk_487
        dc.l AA_DictChunk_255,AA_DictChunk_257,AA_DictChunk_258,AA_DictChunk_259,AA_DictChunk_260,AA_DictChunk_261,AA_DictChunk_262,AA_DictChunk_263
        dc.l AA_DictChunk_264,AA_DictChunk_265,AA_DictChunk_266,AA_DictChunk_267,AA_DictChunk_268,AA_DictChunk_269,AA_DictChunk_248,AA_DictChunk_270
        dc.l AA_DictChunk_272,AA_DictChunk_273,AA_DictChunk_275,AA_DictChunk_274,AA_DictChunk_276,AA_DictChunk_277,AA_DictChunk_278,AA_DictChunk_282
        dc.l AA_DictChunk_283,AA_DictChunk_284,AA_DictChunk_285,AA_DictChunk_286,AA_DictChunk_287,AA_DictChunk_288,AA_DictChunk_289,AA_DictChunk_290
        dc.l AA_DictChunk_291,AA_DictChunk_292,AA_DictChunk_187,AA_DictChunk_293,AA_DictChunk_294,AA_DictChunk_295,AA_DictChunk_296,AA_DictChunk_297
        dc.l AA_DictChunk_298,AA_DictChunk_299,AA_DictChunk_300,AA_DictChunk_301,AA_DictChunk_302,AA_DictChunk_303,AA_DictChunk_304,AA_DictChunk_305
        dc.l AA_DictChunk_306,AA_DictChunk_307
AA3_MD_Background0: dc.w 16
        incbin "levels/aa3-md Background 0.bin"
        even
AA3_MD_Background1: dc.w 16
        incbin "levels/aa3-md Background 1.bin"
        even
AA3_SN_Art: equ AA3_MD_Art
AA3_SN_Blocks: equ AA3_MD_Blocks
AA3_SN_Chunks: equ AA3_MD_Chunks
AA3_SN_Layout: equ AA3_MD_Layout
AA3_SN_Regions: equ AA1_MD_Regions
AA3_SN_Primary: equ AA3_MD_Primary
AA3_SN_Secondary: equ AA3_MD_Primary
AA3_SN_Rows:
        dc.l AA_DictChunk_0,AA_DictChunk_1,AA_DictChunk_205,AA_DictChunk_186,AA_DictChunk_189,AA_DictChunk_208,AA_DictChunk_190,AA_DictChunk_209
        dc.l AA_DictChunk_191,AA_DictChunk_192,AA_DictChunk_193,AA_DictChunk_194,AA_DictChunk_195,AA_DictChunk_196,AA_DictChunk_206,AA_DictChunk_226
        dc.l AA_DictChunk_197,AA_DictChunk_198,AA_DictChunk_199,AA_DictChunk_202,AA_DictChunk_207,AA_DictChunk_240,AA_DictChunk_211,AA_DictChunk_212
        dc.l AA_DictChunk_213,AA_DictChunk_214,AA_DictChunk_215,AA_DictChunk_203,AA_DictChunk_204,AA_DictChunk_281,AA_DictChunk_216,AA_DictChunk_217
        dc.l AA_DictChunk_218,AA_DictChunk_219,AA_DictChunk_227,AA_DictChunk_228,AA_DictChunk_229,AA_DictChunk_230,AA_DictChunk_188,AA_DictChunk_231
        dc.l AA_DictChunk_232,AA_DictChunk_233,AA_DictChunk_234,AA_DictChunk_210,AA_DictChunk_235,AA_DictChunk_271,AA_DictChunk_236,AA_DictChunk_237
        dc.l AA_DictChunk_238,AA_DictChunk_239,AA_DictChunk_241,AA_DictChunk_242,AA_DictChunk_243,AA_DictChunk_244,AA_DictChunk_245,AA_DictChunk_246
        dc.l AA_DictChunk_279,AA_DictChunk_247,AA_DictChunk_249,AA_DictChunk_250,AA_DictChunk_251,AA_DictChunk_280,AA_DictChunk_252,AA_DictChunk_487
        dc.l AA_DictChunk_255,AA_DictChunk_257,AA_DictChunk_258,AA_DictChunk_259,AA_DictChunk_260,AA_DictChunk_261,AA_DictChunk_262,AA_DictChunk_263
        dc.l AA_DictChunk_264,AA_DictChunk_265,AA_DictChunk_266,AA_DictChunk_267,AA_DictChunk_268,AA_DictChunk_269,AA_DictChunk_248,AA_DictChunk_270
        dc.l AA_DictChunk_272,AA_DictChunk_273,AA_DictChunk_275,AA_DictChunk_274,AA_DictChunk_276,AA_DictChunk_277,AA_DictChunk_278,AA_DictChunk_282
        dc.l AA_DictChunk_283,AA_DictChunk_284,AA_DictChunk_285,AA_DictChunk_286,AA_DictChunk_287,AA_DictChunk_288,AA_DictChunk_289,AA_DictChunk_290
        dc.l AA_DictChunk_291,AA_DictChunk_292,AA_DictChunk_187,AA_DictChunk_293,AA_DictChunk_294,AA_DictChunk_295,AA_DictChunk_296,AA_DictChunk_297
        dc.l AA_DictChunk_298,AA_DictChunk_299,AA_DictChunk_300,AA_DictChunk_301,AA_DictChunk_302,AA_DictChunk_303,AA_DictChunk_304,AA_DictChunk_305
        dc.l AA_DictChunk_306,AA_DictChunk_307
AA3_SN_Background0: dc.w 16
        incbin "levels/aa3-sn Background 0.bin"
        even
AA3_SN_Background1: dc.w 16
        incbin "levels/aa3-sn Background 1.bin"
        even
AA4_MD_Art: incbin "artnem/AA4-MD Terrain.bin"
        even
AA4_MD_Blocks: incbin "artunc/Transition Packed/AA/AA4_MD_Blocks.kos"
        even
AA4_MD_Chunks: incbin "artunc/Transition Packed/AA/AA4_MD_Chunks.kos"
        even
AA4_MD_Layout: incbin "artunc/Transition Packed/AA/AA4_MD_Layout.kos"
        even
AA4_MD_Regions: equ AA1_MD_Regions
AA4_MD_Primary: incbin "collide/AA4-MD Primary.bin"
        even
AA4_MD_Secondary: equ AA4_MD_Primary
AA4_MD_Rows:
        dc.l AA_DictChunk_0,AA_DictChunk_1,AA_DictChunk_360,AA_DictChunk_443,AA_DictChunk_308,AA_DictChunk_309,AA_DictChunk_310,AA_DictChunk_222
        dc.l AA_DictChunk_311,AA_DictChunk_220,AA_DictChunk_312,AA_DictChunk_313,AA_DictChunk_314,AA_DictChunk_315,AA_DictChunk_316,AA_DictChunk_317
        dc.l AA_DictChunk_361,AA_DictChunk_481,AA_DictChunk_221,AA_DictChunk_318,AA_DictChunk_351,AA_DictChunk_319,AA_DictChunk_320,AA_DictChunk_321
        dc.l AA_DictChunk_322,AA_DictChunk_323,AA_DictChunk_324,AA_DictChunk_325,AA_DictChunk_326,AA_DictChunk_327,AA_DictChunk_328,AA_DictChunk_482
        dc.l AA_DictChunk_480,AA_DictChunk_396,AA_DictChunk_329,AA_DictChunk_330,AA_DictChunk_331,AA_DictChunk_332,AA_DictChunk_333,AA_DictChunk_334
        dc.l AA_DictChunk_340,AA_DictChunk_339,AA_DictChunk_341,AA_DictChunk_342,AA_DictChunk_343,AA_DictChunk_344,AA_DictChunk_345,AA_DictChunk_346
        dc.l AA_DictChunk_347,AA_DictChunk_348,AA_DictChunk_349,AA_DictChunk_350,AA_DictChunk_352,AA_DictChunk_353,AA_DictChunk_354,AA_DictChunk_355
        dc.l AA_DictChunk_356,AA_DictChunk_357,AA_DictChunk_358,AA_DictChunk_362,AA_DictChunk_363,AA_DictChunk_364,AA_DictChunk_359,AA_DictChunk_365
        dc.l AA_DictChunk_367,AA_DictChunk_383,AA_DictChunk_368,AA_DictChunk_369,AA_DictChunk_370,AA_DictChunk_371,AA_DictChunk_372,AA_DictChunk_373
        dc.l AA_DictChunk_374,AA_DictChunk_375,AA_DictChunk_376,AA_DictChunk_377,AA_DictChunk_378,AA_DictChunk_379,AA_DictChunk_380,AA_DictChunk_381
        dc.l AA_DictChunk_382,AA_DictChunk_386,AA_DictChunk_387,AA_DictChunk_389,AA_DictChunk_388,AA_DictChunk_390,AA_DictChunk_391,AA_DictChunk_392
        dc.l AA_DictChunk_393,AA_DictChunk_394,AA_DictChunk_395,AA_DictChunk_397,AA_DictChunk_398,AA_DictChunk_399,AA_DictChunk_400,AA_DictChunk_401
        dc.l AA_DictChunk_402,AA_DictChunk_336,AA_DictChunk_337,AA_DictChunk_338,AA_DictChunk_335,AA_DictChunk_404,AA_DictChunk_403,AA_DictChunk_405
        dc.l AA_DictChunk_407,AA_DictChunk_408,AA_DictChunk_409,AA_DictChunk_410,AA_DictChunk_411,AA_DictChunk_412,AA_DictChunk_413,AA_DictChunk_414
        dc.l AA_DictChunk_415,AA_DictChunk_416,AA_DictChunk_417
AA4_MD_Background0: dc.w 16
        incbin "levels/aa4-md Background 0.bin"
        even
AA4_MD_Background1: dc.w 16
        incbin "levels/aa4-md Background 1.bin"
        even
AA4_SN_Art: equ AA4_MD_Art
AA4_SN_Blocks: equ AA4_MD_Blocks
AA4_SN_Chunks: equ AA4_MD_Chunks
AA4_SN_Layout: equ AA4_MD_Layout
AA4_SN_Regions: equ AA1_MD_Regions
AA4_SN_Primary: equ AA4_MD_Primary
AA4_SN_Secondary: equ AA4_MD_Primary
AA4_SN_Rows:
        dc.l AA_DictChunk_0,AA_DictChunk_1,AA_DictChunk_360,AA_DictChunk_443,AA_DictChunk_308,AA_DictChunk_309,AA_DictChunk_310,AA_DictChunk_222
        dc.l AA_DictChunk_311,AA_DictChunk_220,AA_DictChunk_312,AA_DictChunk_313,AA_DictChunk_314,AA_DictChunk_315,AA_DictChunk_316,AA_DictChunk_317
        dc.l AA_DictChunk_361,AA_DictChunk_481,AA_DictChunk_221,AA_DictChunk_318,AA_DictChunk_351,AA_DictChunk_319,AA_DictChunk_320,AA_DictChunk_321
        dc.l AA_DictChunk_322,AA_DictChunk_323,AA_DictChunk_324,AA_DictChunk_325,AA_DictChunk_326,AA_DictChunk_327,AA_DictChunk_328,AA_DictChunk_482
        dc.l AA_DictChunk_480,AA_DictChunk_396,AA_DictChunk_329,AA_DictChunk_330,AA_DictChunk_331,AA_DictChunk_332,AA_DictChunk_333,AA_DictChunk_334
        dc.l AA_DictChunk_340,AA_DictChunk_339,AA_DictChunk_341,AA_DictChunk_342,AA_DictChunk_343,AA_DictChunk_344,AA_DictChunk_345,AA_DictChunk_346
        dc.l AA_DictChunk_347,AA_DictChunk_348,AA_DictChunk_349,AA_DictChunk_350,AA_DictChunk_352,AA_DictChunk_353,AA_DictChunk_354,AA_DictChunk_355
        dc.l AA_DictChunk_356,AA_DictChunk_357,AA_DictChunk_358,AA_DictChunk_362,AA_DictChunk_363,AA_DictChunk_364,AA_DictChunk_359,AA_DictChunk_365
        dc.l AA_DictChunk_367,AA_DictChunk_383,AA_DictChunk_368,AA_DictChunk_369,AA_DictChunk_370,AA_DictChunk_371,AA_DictChunk_372,AA_DictChunk_373
        dc.l AA_DictChunk_374,AA_DictChunk_375,AA_DictChunk_376,AA_DictChunk_377,AA_DictChunk_378,AA_DictChunk_379,AA_DictChunk_380,AA_DictChunk_381
        dc.l AA_DictChunk_382,AA_DictChunk_386,AA_DictChunk_387,AA_DictChunk_389,AA_DictChunk_388,AA_DictChunk_390,AA_DictChunk_391,AA_DictChunk_392
        dc.l AA_DictChunk_393,AA_DictChunk_394,AA_DictChunk_395,AA_DictChunk_397,AA_DictChunk_398,AA_DictChunk_399,AA_DictChunk_400,AA_DictChunk_401
        dc.l AA_DictChunk_402,AA_DictChunk_336,AA_DictChunk_337,AA_DictChunk_338,AA_DictChunk_335,AA_DictChunk_404,AA_DictChunk_403,AA_DictChunk_405
        dc.l AA_DictChunk_407,AA_DictChunk_408,AA_DictChunk_409,AA_DictChunk_410,AA_DictChunk_411,AA_DictChunk_412,AA_DictChunk_413,AA_DictChunk_414
        dc.l AA_DictChunk_415,AA_DictChunk_416,AA_DictChunk_417
AA4_SN_Background0: dc.w 16
        incbin "levels/aa4-sn Background 0.bin"
        even
AA4_SN_Background1: dc.w 16
        incbin "levels/aa4-sn Background 1.bin"
        even
AA5_MD_Art: incbin "artnem/AA5-MD Terrain.bin"
        even
AA5_MD_Blocks: incbin "artunc/Transition Packed/AA/AA5_MD_Blocks.kos"
        even
AA5_MD_Chunks: incbin "artunc/Transition Packed/AA/AA5_MD_Chunks.kos"
        even
AA5_MD_Layout: incbin "artunc/Transition Packed/AA/AA5_MD_Layout.kos"
        even
AA5_MD_Regions: equ AA1_MD_Regions
AA5_MD_Primary: incbin "collide/AA5-MD Primary.bin"
        even
AA5_MD_Secondary: equ AA5_MD_Primary
AA5_MD_Rows:
        dc.l AA_DictChunk_0,AA_DictChunk_1,AA_DictChunk_466,AA_DictChunk_418,AA_DictChunk_419,AA_DictChunk_420,AA_DictChunk_225,AA_DictChunk_421
        dc.l AA_DictChunk_224,AA_DictChunk_223,AA_DictChunk_422,AA_DictChunk_423,AA_DictChunk_424,AA_DictChunk_425,AA_DictChunk_426,AA_DictChunk_427
        dc.l AA_DictChunk_467,AA_DictChunk_428,AA_DictChunk_429,AA_DictChunk_485,AA_DictChunk_430,AA_DictChunk_456,AA_DictChunk_431,AA_DictChunk_432
        dc.l AA_DictChunk_433,AA_DictChunk_434,AA_DictChunk_435,AA_DictChunk_436,AA_DictChunk_437,AA_DictChunk_438,AA_DictChunk_439,AA_DictChunk_486
        dc.l AA_DictChunk_484,AA_DictChunk_483,AA_DictChunk_528,AA_DictChunk_440,AA_DictChunk_441,AA_DictChunk_442,AA_DictChunk_444,AA_DictChunk_445
        dc.l AA_DictChunk_446,AA_DictChunk_448,AA_DictChunk_449,AA_DictChunk_450,AA_DictChunk_451,AA_DictChunk_452,AA_DictChunk_453,AA_DictChunk_447
        dc.l AA_DictChunk_454,AA_DictChunk_455,AA_DictChunk_457,AA_DictChunk_458,AA_DictChunk_460,AA_DictChunk_461,AA_DictChunk_462,AA_DictChunk_459
        dc.l AA_DictChunk_463,AA_DictChunk_464,AA_DictChunk_465,AA_DictChunk_468,AA_DictChunk_469,AA_DictChunk_470,AA_DictChunk_471,AA_DictChunk_472
        dc.l AA_DictChunk_473,AA_DictChunk_474,AA_DictChunk_478,AA_DictChunk_479,AA_DictChunk_514,AA_DictChunk_488,AA_DictChunk_526,AA_DictChunk_489
        dc.l AA_DictChunk_490,AA_DictChunk_491,AA_DictChunk_492,AA_DictChunk_493,AA_DictChunk_494,AA_DictChunk_495,AA_DictChunk_496,AA_DictChunk_497
        dc.l AA_DictChunk_498,AA_DictChunk_499,AA_DictChunk_500,AA_DictChunk_501,AA_DictChunk_502,AA_DictChunk_504,AA_DictChunk_505,AA_DictChunk_506
        dc.l AA_DictChunk_507,AA_DictChunk_520,AA_DictChunk_508,AA_DictChunk_509,AA_DictChunk_510,AA_DictChunk_511,AA_DictChunk_475,AA_DictChunk_512
        dc.l AA_DictChunk_515,AA_DictChunk_513,AA_DictChunk_516,AA_DictChunk_517,AA_DictChunk_518,AA_DictChunk_519,AA_DictChunk_523,AA_DictChunk_521
        dc.l AA_DictChunk_503,AA_DictChunk_522,AA_DictChunk_524,AA_DictChunk_525,AA_DictChunk_476,AA_DictChunk_527,AA_DictChunk_529,AA_DictChunk_530
        dc.l AA_DictChunk_531,AA_DictChunk_532,AA_DictChunk_533,AA_DictChunk_534,AA_DictChunk_535,AA_DictChunk_536,AA_DictChunk_537,AA_DictChunk_538
AA5_MD_Background0: dc.w 16
        incbin "levels/aa5-md Background 0.bin"
        even
AA5_MD_Background1: dc.w 16
        incbin "levels/aa5-md Background 1.bin"
        even
AA5_SN_Art: equ AA5_MD_Art
AA5_SN_Blocks: equ AA5_MD_Blocks
AA5_SN_Chunks: equ AA5_MD_Chunks
AA5_SN_Layout: equ AA5_MD_Layout
AA5_SN_Regions: equ AA1_MD_Regions
AA5_SN_Primary: equ AA5_MD_Primary
AA5_SN_Secondary: equ AA5_MD_Primary
AA5_SN_Rows:
        dc.l AA_DictChunk_0,AA_DictChunk_1,AA_DictChunk_466,AA_DictChunk_418,AA_DictChunk_419,AA_DictChunk_420,AA_DictChunk_225,AA_DictChunk_421
        dc.l AA_DictChunk_224,AA_DictChunk_223,AA_DictChunk_422,AA_DictChunk_423,AA_DictChunk_424,AA_DictChunk_425,AA_DictChunk_426,AA_DictChunk_427
        dc.l AA_DictChunk_467,AA_DictChunk_428,AA_DictChunk_429,AA_DictChunk_485,AA_DictChunk_430,AA_DictChunk_456,AA_DictChunk_431,AA_DictChunk_432
        dc.l AA_DictChunk_433,AA_DictChunk_434,AA_DictChunk_435,AA_DictChunk_436,AA_DictChunk_437,AA_DictChunk_438,AA_DictChunk_439,AA_DictChunk_486
        dc.l AA_DictChunk_484,AA_DictChunk_483,AA_DictChunk_528,AA_DictChunk_440,AA_DictChunk_441,AA_DictChunk_442,AA_DictChunk_444,AA_DictChunk_445
        dc.l AA_DictChunk_446,AA_DictChunk_448,AA_DictChunk_449,AA_DictChunk_450,AA_DictChunk_451,AA_DictChunk_452,AA_DictChunk_453,AA_DictChunk_447
        dc.l AA_DictChunk_454,AA_DictChunk_455,AA_DictChunk_457,AA_DictChunk_458,AA_DictChunk_460,AA_DictChunk_461,AA_DictChunk_462,AA_DictChunk_459
        dc.l AA_DictChunk_463,AA_DictChunk_464,AA_DictChunk_465,AA_DictChunk_468,AA_DictChunk_469,AA_DictChunk_470,AA_DictChunk_471,AA_DictChunk_472
        dc.l AA_DictChunk_473,AA_DictChunk_474,AA_DictChunk_478,AA_DictChunk_479,AA_DictChunk_514,AA_DictChunk_488,AA_DictChunk_526,AA_DictChunk_489
        dc.l AA_DictChunk_490,AA_DictChunk_491,AA_DictChunk_492,AA_DictChunk_493,AA_DictChunk_494,AA_DictChunk_495,AA_DictChunk_496,AA_DictChunk_497
        dc.l AA_DictChunk_498,AA_DictChunk_499,AA_DictChunk_500,AA_DictChunk_501,AA_DictChunk_502,AA_DictChunk_504,AA_DictChunk_505,AA_DictChunk_506
        dc.l AA_DictChunk_507,AA_DictChunk_520,AA_DictChunk_508,AA_DictChunk_509,AA_DictChunk_510,AA_DictChunk_511,AA_DictChunk_475,AA_DictChunk_512
        dc.l AA_DictChunk_515,AA_DictChunk_513,AA_DictChunk_516,AA_DictChunk_517,AA_DictChunk_518,AA_DictChunk_519,AA_DictChunk_523,AA_DictChunk_521
        dc.l AA_DictChunk_503,AA_DictChunk_522,AA_DictChunk_524,AA_DictChunk_525,AA_DictChunk_476,AA_DictChunk_527,AA_DictChunk_529,AA_DictChunk_530
        dc.l AA_DictChunk_531,AA_DictChunk_532,AA_DictChunk_533,AA_DictChunk_534,AA_DictChunk_535,AA_DictChunk_536,AA_DictChunk_537,AA_DictChunk_538
AA5_SN_Background0: dc.w 16
        incbin "levels/aa5-sn Background 0.bin"
        even
AA5_SN_Background1: dc.w 16
        incbin "levels/aa5-sn Background 1.bin"
        even
AA_Pal1_0: incbin "palette/Amazing Arena 1 Morning.bin"
        even
AA_Pal1_1: equ AA_Pal1_0
        even
AA_Pal1_2: incbin "palette/Amazing Arena 1 Evening.bin"
        even
AA_Pal1_3: equ AA_Pal1_2
        even
AA_Pal2_0: equ AA_Pal1_0
        even
AA_Pal2_1: equ AA_Pal1_0
        even
AA_Pal2_2: equ AA_Pal1_2
        even
AA_Pal2_3: equ AA_Pal1_2
        even
AA_Pal3_0: incbin "palette/Amazing Arena 3 Morning.bin"
        even
AA_Pal3_1: equ AA_Pal3_0
        even
AA_Pal3_2: equ AA_Pal3_0
        even
AA_Pal3_3: equ AA_Pal3_0
        even
AA_Pal4_0: equ AA_Pal3_0
        even
AA_Pal4_1: equ AA_Pal3_0
        even
AA_Pal4_2: equ AA_Pal3_0
        even
AA_Pal4_3: equ AA_Pal3_0
        even
AA_Pal5_0: incbin "palette/Amazing Arena 5 Morning.bin"
        even
AA_Pal5_1: equ AA_Pal5_0
        even
AA_Pal5_2: equ AA_Pal5_0
        even
AA_Pal5_3: equ AA_Pal5_0
        even
AA_Objects1_0: incbin "objpos/aa1-morning.bin"
        even
AA_Objects1_1: incbin "objpos/aa1-day.bin"
        even
AA_Objects1_2: incbin "objpos/aa1-sunset.bin"
        even
AA_Objects1_3: incbin "objpos/aa1-night.bin"
        even
AA_Objects2_0: incbin "objpos/aa2-morning.bin"
        even
AA_Objects2_1: incbin "objpos/aa2-day.bin"
        even
AA_Objects2_2: incbin "objpos/aa2-sunset.bin"
        even
AA_Objects2_3: incbin "objpos/aa2-night.bin"
        even
AA_Objects3_0: incbin "objpos/aa3-morning.bin"
        even
AA_Objects3_1: incbin "objpos/aa3-day.bin"
        even
AA_Objects3_2: incbin "objpos/aa3-sunset.bin"
        even
AA_Objects3_3: incbin "objpos/aa3-night.bin"
        even
AA_Objects4_0: incbin "objpos/aa4-morning.bin"
        even
AA_Objects4_1: incbin "objpos/aa4-day.bin"
        even
AA_Objects4_2: incbin "objpos/aa4-sunset.bin"
        even
AA_Objects4_3: incbin "objpos/aa4-night.bin"
        even
AA_Objects5_0: incbin "objpos/aa5-morning.bin"
        even
AA_Objects5_1: incbin "objpos/aa5-day.bin"
        even
AA_Objects5_2: incbin "objpos/aa5-sunset.bin"
        even
AA_Objects5_3: incbin "objpos/aa5-night.bin"
        even
        align 64,0
AA_RowPairs: incbin "artunc/Terrain Dictionaries/AA Row Pairs.bin"
AA_SharedRows: equ AA_DictChunk_0
        even

AA_DictChunk_0: dc.w 0,0,0,0,0,0,0,0

AA_DictChunk_1: dc.w 1,1,1,1,1,1,1,1

AA_DictChunk_2: dc.w 2,3,4,5,6,7,8,9

AA_DictChunk_3: dc.w 10,11,12,13,14,15,16,17

AA_DictChunk_4: dc.w 18,19,20,21,22,23,24,25

AA_DictChunk_5: dc.w 26,27,27,27,27,27,27,28

AA_DictChunk_6: dc.w 29,30,31,32,29,30,31,32

AA_DictChunk_7: dc.w 33,34,35,36,37,38,39,40

AA_DictChunk_8: dc.w 41,42,43,44,45,46,47,40

AA_DictChunk_9: dc.w 48,49,50,51,52,50,53,54

AA_DictChunk_10: dc.w 55,55,55,55,55,55,56,57

AA_DictChunk_11: dc.w 58,59,60,61,62,63,64,65

AA_DictChunk_12: dc.w 66,67,68,69,70,71,72,73

AA_DictChunk_13: dc.w 74,75,76,77,78,79,80,81

AA_DictChunk_14: dc.w 82,83,84,85,86,87,88,89

AA_DictChunk_15: dc.w 90,91,92,93,94,95,96,97

AA_DictChunk_16: dc.w 98,99,100,101,102,103,104,105

AA_DictChunk_17: dc.w 106,107,108,109,110,111,112,113

AA_DictChunk_18: dc.w 114,106,115,116,117,118,119,120

AA_DictChunk_19: dc.w 55,55,55,55,33,121,122,123

AA_DictChunk_20: dc.w 124,125,126,127,128,129,130,131

AA_DictChunk_21: dc.w 132,133,134,135,136,134,135,136

AA_DictChunk_22: dc.w 137,138,139,140,141,142,143,144

AA_DictChunk_23: dc.w 145,146,147,147,147,147,147,147

AA_DictChunk_24: dc.w 147,147,147,147,147,147,148,149

AA_DictChunk_25: dc.w 147,147,147,147,148,149,147,147

AA_DictChunk_26: dc.w 147,147,148,149,147,147,147,147

AA_DictChunk_27: dc.w 148,149,147,147,147,147,147,147

AA_DictChunk_28: dc.w 147,147,147,147,147,147,150,151

AA_DictChunk_29: dc.w 152,153,154,155,156,157,158,159

AA_DictChunk_30: dc.w 160,161,162,163,164,165,166,165

AA_DictChunk_31: dc.w 167,168,169,170,171,172,173,40

AA_DictChunk_32: dc.w 173,40,147,147,147,147,147,147

AA_DictChunk_33: dc.w 147,147,147,147,147,147,173,40

AA_DictChunk_34: dc.w 147,147,147,147,173,40,147,147

AA_DictChunk_35: dc.w 147,147,147,174,175,176,177,178

AA_DictChunk_36: dc.w 179,180,181,182,183,184,185,186

AA_DictChunk_37: dc.w 187,188,189,190,191,192,193,194

AA_DictChunk_38: dc.w 195,196,197,198,199,200,201,202

AA_DictChunk_39: dc.w 203,204,205,206,207,208,209,210

AA_DictChunk_40: dc.w 211,212,213,214,215,216,217,218

AA_DictChunk_41: dc.w 219,220,221,222,223,220,224,225

AA_DictChunk_42: dc.w 226,227,228,229,230,231,232,233

AA_DictChunk_43: dc.w 234,235,236,237,238,239,173,40

AA_DictChunk_44: dc.w 173,40,240,241,242,243,244,241

AA_DictChunk_45: dc.w 241,242,243,245,243,242,246,241

AA_DictChunk_46: dc.w 241,242,241,246,247,241,148,149

AA_DictChunk_47: dc.w 148,149,248,249,250,251,252,253

AA_DictChunk_48: dc.w 254,255,256,257,258,259,260,261

AA_DictChunk_49: dc.w 262,263,264,265,266,267,268,269

AA_DictChunk_50: dc.w 270,271,272,273,274,275,276,277

AA_DictChunk_51: dc.w 271,272,273,274,275,276,277,278

AA_DictChunk_52: dc.w 279,280,281,282,283,284,285,286

AA_DictChunk_53: dc.w 287,288,289,290,291,292,293,294

AA_DictChunk_54: dc.w 295,296,297,298,299,300,148,149

AA_DictChunk_55: dc.w 148,149,301,302,303,304,305,306

AA_DictChunk_56: dc.w 114,307,308,309,310,311,312,313

AA_DictChunk_57: dc.w 314,315,316,317,318,319,320,321

AA_DictChunk_58: dc.w 322,323,324,159,147,147,147,147

AA_DictChunk_59: dc.w 147,147,147,147,325,34,326,327

AA_DictChunk_60: dc.w 240,240,243,244,247,242,243,241

AA_DictChunk_61: dc.w 241,242,246,241,310,311,312,313

AA_DictChunk_62: dc.w 328,329,330,331,332,333,334,335

AA_DictChunk_63: dc.w 336,337,338,339,340,341,342,343

AA_DictChunk_64: dc.w 344,345,346,347,348,349,350,351

AA_DictChunk_65: dc.w 352,353,354,355,356,357,358,159

AA_DictChunk_66: dc.w 359,360,361,362,363,364,365,366

AA_DictChunk_67: dc.w 367,368,369,370,371,372,373,374

AA_DictChunk_68: dc.w 375,376,377,378,379,380,381,382

AA_DictChunk_69: dc.w 383,384,385,386,387,388,389,390

AA_DictChunk_70: dc.w 391,392,393,394,395,396,397,398

AA_DictChunk_71: dc.w 399,400,401,402,403,404,399,301

AA_DictChunk_72: dc.w 301,405,406,407,408,409,410,411

AA_DictChunk_73: dc.w 412,413,414,415,148,149,416,417

AA_DictChunk_74: dc.w 301,418,419,420,421,422,423,424

AA_DictChunk_75: dc.w 425,426,427,281,428,429,430,431

AA_DictChunk_76: dc.w 432,433,434,435,436,437,148,149

AA_DictChunk_77: dc.w 148,149,438,439,440,441,442,443

AA_DictChunk_78: dc.w 444,445,446,447,448,437,173,40

AA_DictChunk_79: dc.w 148,149,240,240,243,244,247,241

AA_DictChunk_80: dc.w 241,242,243,241,148,149,147,147

AA_DictChunk_81: dc.w 147,147,147,449,450,451,452,453

AA_DictChunk_82: dc.w 454,455,456,457,458,459,460,351

AA_DictChunk_83: dc.w 461,461,451,461,451,451,451,461

AA_DictChunk_84: dc.w 462,433,463,432,444,445,436,437

AA_DictChunk_85: dc.w 322,323,324,159,240,240,246,241

AA_DictChunk_86: dc.w 241,242,243,244,247,241,173,40

AA_DictChunk_87: dc.w 464,465,466,467,468,469,470,471

AA_DictChunk_88: dc.w 472,473,474,475,476,477,478,479

AA_DictChunk_89: dc.w 480,481,482,483,484,485,486,487

AA_DictChunk_90: dc.w 488,489,490,491,492,493,494,495

AA_DictChunk_91: dc.w 496,497,498,499,500,501,502,503

AA_DictChunk_92: dc.w 504,505,506,507,508,509,510,511

AA_DictChunk_93: dc.w 512,513,514,515,516,517,518,519

AA_DictChunk_94: dc.w 520,521,522,523,524,525,526,527

AA_DictChunk_95: dc.w 528,529,530,531,532,533,534,535

AA_DictChunk_96: dc.w 536,537,538,539,540,541,542,543

AA_DictChunk_97: dc.w 544,545,545,545,546,547,548,549

AA_DictChunk_98: dc.w 148,149,550,551,552,553,554,555

AA_DictChunk_99: dc.w 556,557,558,559,560,561,562,563

AA_DictChunk_100: dc.w 564,565,566,567,568,569,570,571

AA_DictChunk_101: dc.w 572,573,574,575,576,577,578,579

AA_DictChunk_102: dc.w 580,581,582,583,584,585,586,587

AA_DictChunk_103: dc.w 588,589,590,591,592,593,594,595

AA_DictChunk_104: dc.w 596,597,598,599,600,601,602,603

AA_DictChunk_105: dc.w 604,605,605,605,605,605,605,606

AA_DictChunk_106: dc.w 607,608,609,610,607,608,609,610

AA_DictChunk_107: dc.w 611,34,35,36,612,613,614,40

AA_DictChunk_108: dc.w 615,616,617,618,619,617,620,621

AA_DictChunk_109: dc.w 55,55,611,34,35,622,173,40

AA_DictChunk_110: dc.w 55,55,55,55,55,55,623,57

AA_DictChunk_111: dc.w 624,625,626,627,628,629,630,631

AA_DictChunk_112: dc.w 632,633,634,635,636,637,638,639

AA_DictChunk_113: dc.w 640,641,642,643,644,645,646,647

AA_DictChunk_114: dc.w 648,649,650,651,652,653,654,655

AA_DictChunk_115: dc.w 656,657,658,659,660,661,662,663

AA_DictChunk_116: dc.w 664,665,666,667,668,669,670,671

AA_DictChunk_117: dc.w 55,55,55,55,611,121,672,673

AA_DictChunk_118: dc.w 674,675,676,677,678,679,680,681

AA_DictChunk_119: dc.w 682,683,684,685,686,684,685,686

AA_DictChunk_120: dc.w 148,149,687,688,689,690,691,692

AA_DictChunk_121: dc.w 693,694,695,696,697,698,699,700

AA_DictChunk_122: dc.w 701,702,703,704,705,706,707,708

AA_DictChunk_123: dc.w 709,710,711,712,713,714,715,716

AA_DictChunk_124: dc.w 717,718,719,720,721,720,718,722

AA_DictChunk_125: dc.w 723,724,725,726,727,728,729,728

AA_DictChunk_126: dc.w 730,731,732,733,734,735,173,40

AA_DictChunk_127: dc.w 736,737,738,739,740,741,742,743

AA_DictChunk_128: dc.w 148,149,744,745,746,747,748,749

AA_DictChunk_129: dc.w 148,149,750,751,752,753,754,755

AA_DictChunk_130: dc.w 756,757,758,759,760,761,762,763

AA_DictChunk_131: dc.w 764,765,766,767,768,769,770,771

AA_DictChunk_132: dc.w 772,773,774,775,776,777,778,779

AA_DictChunk_133: dc.w 780,781,782,783,784,785,786,787

AA_DictChunk_134: dc.w 788,789,790,791,792,789,793,794

AA_DictChunk_135: dc.w 795,796,797,798,799,800,801,802

AA_DictChunk_136: dc.w 803,804,805,806,807,808,809,810

AA_DictChunk_137: dc.w 148,149,811,812,813,814,815,816

AA_DictChunk_138: dc.w 817,818,819,820,821,822,823,824

AA_DictChunk_139: dc.w 825,826,827,828,829,830,831,832

AA_DictChunk_140: dc.w 833,834,835,836,837,838,148,149

AA_DictChunk_141: dc.w 148,149,839,840,841,842,843,844

AA_DictChunk_142: dc.w 845,846,847,848,849,850,851,852

AA_DictChunk_143: dc.w 147,147,147,853,854,855,856,857

AA_DictChunk_144: dc.w 147,147,147,858,859,860,861,862

AA_DictChunk_145: dc.w 147,863,864,865,866,867,173,40

AA_DictChunk_146: dc.w 868,869,870,716,147,147,147,147

AA_DictChunk_147: dc.w 147,147,147,147,458,459,460,351

AA_DictChunk_148: dc.w 871,871,243,244,247,242,243,241

AA_DictChunk_149: dc.w 241,242,246,241,560,561,562,563

AA_DictChunk_150: dc.w 872,873,874,875,876,877,878,879

AA_DictChunk_151: dc.w 880,881,882,883,884,885,886,887

AA_DictChunk_152: dc.w 888,889,890,891,892,893,894,895

AA_DictChunk_153: dc.w 896,897,898,899,900,901,902,716

AA_DictChunk_154: dc.w 903,904,905,906,907,908,909,910

AA_DictChunk_155: dc.w 911,912,913,914,915,916,917,918

AA_DictChunk_156: dc.w 919,920,921,922,923,924,925,926

AA_DictChunk_157: dc.w 927,928,929,930,931,932,933,934

AA_DictChunk_158: dc.w 935,936,937,938,939,940,941,942

AA_DictChunk_159: dc.w 943,944,945,946,947,948,943,550

AA_DictChunk_160: dc.w 550,949,950,951,952,953,954,955

AA_DictChunk_161: dc.w 147,956,957,958,959,960,961,962

AA_DictChunk_162: dc.w 550,963,964,965,966,967,968,969

AA_DictChunk_163: dc.w 970,971,972,827,973,974,975,571

AA_DictChunk_164: dc.w 976,977,978,979,980,962,148,149

AA_DictChunk_165: dc.w 148,149,981,982,983,984,985,986

AA_DictChunk_166: dc.w 987,988,989,990,961,962,173,40

AA_DictChunk_167: dc.w 148,149,871,871,243,244,247,241

AA_DictChunk_168: dc.w 991,992,993,994,995,996,997,895

AA_DictChunk_169: dc.w 995,996,997,895,998,999,1000,1001

AA_DictChunk_170: dc.w 1002,1002,1003,1002,1003,1003,1003,1002

AA_DictChunk_171: dc.w 1004,977,1005,976,987,988,980,962

AA_DictChunk_172: dc.w 868,869,870,716,871,871,246,241

AA_DictChunk_173: dc.w 1006,1007,1008,1009,1010,1011,1012,1013

AA_DictChunk_174: dc.w 701,702,703,704,705,706,1014,1015

AA_DictChunk_175: dc.w 1016,1017,1018,1019,1020,1021,1022,1023

AA_DictChunk_176: dc.w 1024,1025,1026,1027,1028,1029,1030,1031

AA_DictChunk_177: dc.w 1032,1033,1034,1035,1036,1037,1038,1039

AA_DictChunk_178: dc.w 1040,1041,1042,1043,1044,1045,1046,1047

AA_DictChunk_179: dc.w 1048,1049,1050,1051,1052,1053,1054,1055

AA_DictChunk_180: dc.w 1056,1057,1058,1059,1060,1061,1062,1063

AA_DictChunk_181: dc.w 1064,1065,1066,1067,1068,1069,1070,1071

AA_DictChunk_182: dc.w 1072,1073,1074,1075,1076,1077,1078,1079

AA_DictChunk_183: dc.w 1080,1081,1082,1083,1084,1085,1086,1087

AA_DictChunk_184: dc.w 1088,1089,1090,1091,1092,1093,1094,1095

AA_DictChunk_185: dc.w 1096,1097,1097,1097,1098,1099,1100,1101

AA_DictChunk_186: dc.w 1102,1103,1104,1105,1106,1107,1108,1109

AA_DictChunk_187: dc.w 1110,1111,1112,1113,1114,1115,1116,1117

AA_DictChunk_188: dc.w 1116,1117,1118,1119,1120,1121,1122,1123

AA_DictChunk_189: dc.w 1124,1125,1126,1127,1128,1129,1130,1131

AA_DictChunk_190: dc.w 1132,1133,1134,1135,1136,1137,1138,1139

AA_DictChunk_191: dc.w 1140,1141,1142,1143,1144,1145,1146,1147

AA_DictChunk_192: dc.w 1148,1149,1150,1151,1152,1153,1154,1155

AA_DictChunk_193: dc.w 1156,1157,1157,1157,1157,1157,1157,1158

AA_DictChunk_194: dc.w 1159,1160,1161,1162,1159,1160,1161,1162

AA_DictChunk_195: dc.w 1163,1164,1165,1166,1167,1168,1169,1170

AA_DictChunk_196: dc.w 1171,1172,1173,1174,1175,1173,1176,1177

AA_DictChunk_197: dc.w 1178,1179,1180,1181,1182,1183,1184,1185

AA_DictChunk_198: dc.w 1186,1187,1188,1189,1190,1191,1192,1193

AA_DictChunk_199: dc.w 1194,1195,1196,1197,147,147,147,147

AA_DictChunk_200: dc.w 147,147,147,147,449,450,461,451

AA_DictChunk_201: dc.w 461,451,461,1198,453,463,432,463

AA_DictChunk_202: dc.w 147,147,1116,1117,147,147,147,147

AA_DictChunk_203: dc.w 1116,1117,147,147,147,147,147,147

AA_DictChunk_204: dc.w 147,147,147,147,147,147,1116,1117

AA_DictChunk_205: dc.w 1116,1117,1199,1200,1201,1202,1203,1204

AA_DictChunk_206: dc.w 1110,1205,1206,1207,1208,1209,1210,1211

AA_DictChunk_207: dc.w 147,147,1212,1170,147,147,147,147

AA_DictChunk_208: dc.w 1212,1170,147,147,147,147,147,147

AA_DictChunk_209: dc.w 147,147,147,147,147,147,1212,1170

AA_DictChunk_210: dc.w 1212,1170,1213,1214,1215,1216,1196,1217

AA_DictChunk_211: dc.w 1218,1219,1220,1221,1116,1117,1222,1223

AA_DictChunk_212: dc.w 1224,1225,1226,1227,1228,1229,1230,1231

AA_DictChunk_213: dc.w 1232,1233,1234,1235,1236,1237,1238,1239

AA_DictChunk_214: dc.w 1111,1240,1241,1242,1243,1244,1245,1246

AA_DictChunk_215: dc.w 1247,1248,1249,1250,1251,1249,1250,1251

AA_DictChunk_216: dc.w 1252,1253,1254,1255,1256,1257,1258,1259

AA_DictChunk_217: dc.w 1260,1261,1262,1263,1264,1265,1266,1267

AA_DictChunk_218: dc.w 1268,1269,1270,1271,1272,1273,1274,1275

AA_DictChunk_219: dc.w 1276,1277,147,147,147,147,147,147

AA_DictChunk_220: dc.w 147,147,147,147,147,147,1278,1279

AA_DictChunk_221: dc.w 147,147,1278,1279,147,147,147,147

AA_DictChunk_222: dc.w 1278,1279,147,147,147,147,147,147

AA_DictChunk_223: dc.w 147,147,147,147,147,147,1280,1281

AA_DictChunk_224: dc.w 147,147,147,147,1280,1281,147,147

AA_DictChunk_225: dc.w 1280,1281,147,147,147,147,147,147

AA_DictChunk_226: dc.w 147,147,147,147,1282,1164,1283,1284

AA_DictChunk_227: dc.w 1285,1286,1287,1288,1289,1290,1291,1292

AA_DictChunk_228: dc.w 1293,1294,1295,1296,1297,1296,1294,1298

AA_DictChunk_229: dc.w 1299,1300,1301,1302,1303,1304,1305,1304

AA_DictChunk_230: dc.w 1306,1307,1308,1309,1310,1311,1312,1313

AA_DictChunk_231: dc.w 1116,1117,1314,1315,1316,1317,1318,1319

AA_DictChunk_232: dc.w 1320,1321,1322,1323,1324,1325,1326,1327

AA_DictChunk_233: dc.w 1328,1329,1330,1331,1332,1333,1334,1335

AA_DictChunk_234: dc.w 1336,1337,1338,1339,1340,1341,1342,1343

AA_DictChunk_235: dc.w 1344,1345,1346,1347,1348,1349,1350,1351

AA_DictChunk_236: dc.w 1116,1117,1352,1353,1354,1355,1356,1357

AA_DictChunk_237: dc.w 1358,1359,1360,1361,1362,1363,1364,1365

AA_DictChunk_238: dc.w 1366,1367,1368,1369,1370,1371,1372,1373

AA_DictChunk_239: dc.w 1374,1375,1376,1377,1378,1379,1374,1199

AA_DictChunk_240: dc.w 1199,1380,1381,1382,1383,1384,1385,1386

AA_DictChunk_241: dc.w 1387,1388,1387,1389,1390,1387,1389,1390

AA_DictChunk_242: dc.w 1199,1391,1392,1393,1394,1395,1396,1397

AA_DictChunk_243: dc.w 1398,1399,1400,1401,1402,1403,1404,1405

AA_DictChunk_244: dc.w 1406,1407,1408,1409,1410,1411,1412,1413

AA_DictChunk_245: dc.w 1414,1415,1416,1417,1418,1419,1420,1421

AA_DictChunk_246: dc.w 1422,1423,1424,1425,1426,1427,1428,1429

AA_DictChunk_247: dc.w 1430,1431,1432,1433,1208,1434,1435,1211

AA_DictChunk_248: dc.w 1208,1434,1435,1211,1436,1436,1437,1390

AA_DictChunk_249: dc.w 1438,1439,1440,1441,1442,1443,1444,1445

AA_DictChunk_250: dc.w 147,147,1446,1447,1448,1449,1450,1451

AA_DictChunk_251: dc.w 147,1452,1453,1454,1455,1456,1457,1458

AA_DictChunk_252: dc.w 1387,1390,1387,1437,1459,1460,1461,147

AA_DictChunk_253: dc.w 147,863,1462,1463,1464,1465,173,40

AA_DictChunk_254: dc.w 173,40,871,241,242,243,244,241

AA_DictChunk_255: dc.w 1466,1467,1468,1292,147,147,147,147

AA_DictChunk_256: dc.w 147,147,147,147,41,42,43,1469

AA_DictChunk_257: dc.w 1470,1471,1472,1473,1474,1475,1476,1477

AA_DictChunk_258: dc.w 1478,1479,1480,1481,1482,1483,1484,1485

AA_DictChunk_259: dc.w 1486,1487,1488,1489,1490,1491,1492,1493

AA_DictChunk_260: dc.w 1494,1495,1496,1497,1498,1499,1500,1501

AA_DictChunk_261: dc.w 1287,1502,1503,1504,1505,1506,1507,1292

AA_DictChunk_262: dc.w 1508,1509,1510,1511,1512,1513,1514,1292

AA_DictChunk_263: dc.w 1515,1516,1517,1518,1519,1520,1521,1522

AA_DictChunk_264: dc.w 1523,1524,1525,1526,1527,1528,1529,1530

AA_DictChunk_265: dc.w 1531,1532,1533,1534,1535,1536,1537,1538

AA_DictChunk_266: dc.w 1539,1540,1541,1542,1543,1544,1545,1546

AA_DictChunk_267: dc.w 1547,1548,1549,1550,1551,1552,1553,1554

AA_DictChunk_268: dc.w 1555,1556,1557,1558,1559,1560,1561,1562

AA_DictChunk_269: dc.w 1563,1564,1565,1566,1567,1568,1569,1570

AA_DictChunk_270: dc.w 1387,1390,1459,1387,1466,1467,1468,1292

AA_DictChunk_271: dc.w 1466,1467,1468,1292,1571,1572,1573,1574

AA_DictChunk_272: dc.w 1575,1576,1577,1578,1579,1580,1581,1582

AA_DictChunk_273: dc.w 147,147,147,1583,1584,1585,1586,1587

AA_DictChunk_274: dc.w 147,147,1583,1584,1585,1585,1585,1585

AA_DictChunk_275: dc.w 1585,1585,1586,1587,1588,1588,1588,1588

AA_DictChunk_276: dc.w 1585,1585,1586,1587,1588,1588,1588,1589

AA_DictChunk_277: dc.w 1590,1575,1576,1577,1577,1578,1212,1170

AA_DictChunk_278: dc.w 1212,1170,1591,1591,1437,1390,1459,1387

AA_DictChunk_279: dc.w 1591,1591,1437,1390,1459,1387,1437,1387

AA_DictChunk_280: dc.w 1387,1437,1387,1459,1592,1387,1116,1117

AA_DictChunk_281: dc.w 1116,1117,1593,1594,1595,1596,1597,1598

AA_DictChunk_282: dc.w 1599,1108,1600,1601,1602,1603,1604,1605

AA_DictChunk_283: dc.w 1606,1607,1608,1609,1610,1611,1612,1613

AA_DictChunk_284: dc.w 1614,1615,1616,1617,1618,1619,1620,1621

AA_DictChunk_285: dc.w 1622,1623,1624,1625,1626,1627,1628,1629

AA_DictChunk_286: dc.w 1630,1631,1632,1633,1634,1635,1636,1637

AA_DictChunk_287: dc.w 1638,1639,1640,1641,1642,1643,1644,1645

AA_DictChunk_288: dc.w 1116,1117,1646,1647,1648,1649,1650,1651

AA_DictChunk_289: dc.w 1336,1652,1653,1654,1655,1656,1657,1658

AA_DictChunk_290: dc.w 147,147,147,1659,1660,1661,1662,1663

AA_DictChunk_291: dc.w 1212,1170,1199,1664,1665,1666,1667,1668

AA_DictChunk_292: dc.w 1212,1170,1199,1669,1670,1671,1672,1673

AA_DictChunk_293: dc.w 1116,1117,1674,1675,1676,1677,1678,1679

AA_DictChunk_294: dc.w 1260,1261,1262,1263,1680,1681,1682,1683

AA_DictChunk_295: dc.w 1199,1684,1685,1686,1687,1688,1689,1690

AA_DictChunk_296: dc.w 147,147,147,1691,1692,1693,1694,1695

AA_DictChunk_297: dc.w 1696,1697,1698,1699,1700,1701,1702,1703

AA_DictChunk_298: dc.w 1704,1705,1706,1707,1708,1709,1710,1711

AA_DictChunk_299: dc.w 1712,1713,1714,1715,1716,1717,1718,1719

AA_DictChunk_300: dc.w 1720,1721,1722,1723,1724,1725,1726,1727

AA_DictChunk_301: dc.w 1728,1729,1730,1731,1732,1733,1734,1735

AA_DictChunk_302: dc.w 1736,1737,1738,1739,1740,1741,1742,1743

AA_DictChunk_303: dc.w 1744,1745,1746,1747,1748,1749,1750,1751

AA_DictChunk_304: dc.w 1752,1753,1754,1755,1756,1757,1758,1759

AA_DictChunk_305: dc.w 1760,1761,1762,1763,1764,1765,1766,1767

AA_DictChunk_306: dc.w 1768,1769,1770,1771,1772,1773,1774,1775

AA_DictChunk_307: dc.w 1776,1777,1778,1779,1780,1781,1782,1783

AA_DictChunk_308: dc.w 1784,1785,1786,1787,1788,1789,1790,1791

AA_DictChunk_309: dc.w 1102,1103,1792,1793,1794,1795,1796,1797

AA_DictChunk_310: dc.w 1798,1799,1800,1801,1802,1803,1804,1805

AA_DictChunk_311: dc.w 1806,1807,1808,1809,1810,1811,1812,1813

AA_DictChunk_312: dc.w 1814,1815,1816,1817,1818,1819,1820,1821

AA_DictChunk_313: dc.w 1822,1823,1824,1825,1826,1827,1828,1829

AA_DictChunk_314: dc.w 1830,1831,1831,1831,1831,1831,1831,1832

AA_DictChunk_315: dc.w 1833,1834,1835,1836,1833,1834,1835,1836

AA_DictChunk_316: dc.w 1837,1838,1839,1840,1841,1842,1843,1279

AA_DictChunk_317: dc.w 1844,1845,1846,1847,1848,1846,1849,1850

AA_DictChunk_318: dc.w 55,55,55,55,55,55,1851,1852

AA_DictChunk_319: dc.w 1853,1854,1855,1856,1857,1858,1222,1859

AA_DictChunk_320: dc.w 1860,1861,1862,1863,1864,1865,1866,1867

AA_DictChunk_321: dc.w 1868,1869,1870,1871,1872,1873,1874,1875

AA_DictChunk_322: dc.w 1876,1877,1878,1879,1880,1881,1882,1883

AA_DictChunk_323: dc.w 1884,1885,1886,1887,1888,1889,1890,1891

AA_DictChunk_324: dc.w 1232,1892,1893,1894,1895,1896,1897,1898

AA_DictChunk_325: dc.w 1899,1900,1901,1902,1903,1904,1905,1906

AA_DictChunk_326: dc.w 55,55,55,55,1907,1908,1909,1910

AA_DictChunk_327: dc.w 1911,1912,1913,1914,1915,1916,1917,1918

AA_DictChunk_328: dc.w 1919,1920,1921,1922,1923,1921,1922,1923

AA_DictChunk_329: dc.w 1924,1925,1926,1927,1928,1929,1930,1931

AA_DictChunk_330: dc.w 1932,1933,1934,1935,1936,1937,1938,1939

AA_DictChunk_331: dc.w 1940,1941,1942,1943,1944,1945,1946,1947

AA_DictChunk_332: dc.w 1948,1949,1950,1951,1952,1951,1949,1953

AA_DictChunk_333: dc.w 1954,1955,1956,1957,1958,1959,1960,1959

AA_DictChunk_334: dc.w 1961,1962,1963,1964,1965,1966,1278,1279

AA_DictChunk_335: dc.w 1278,1279,1967,1967,1968,1968,1968,1968

AA_DictChunk_336: dc.w 1967,1967,1968,1968,1968,1968,1968,1968

AA_DictChunk_337: dc.w 1968,1968,1968,1968,1968,1968,1968,1968

AA_DictChunk_338: dc.w 1968,1968,1968,1968,1968,1968,1857,1858

AA_DictChunk_339: dc.w 1857,1858,1969,1970,1971,1972,1973,1974

AA_DictChunk_340: dc.w 1975,1976,1977,1978,1979,1980,1981,1982

AA_DictChunk_341: dc.w 1857,1858,1983,1984,1985,1986,1987,1988

AA_DictChunk_342: dc.w 1989,1990,1991,1992,1993,1994,1995,1996

AA_DictChunk_343: dc.w 1997,1998,1999,2000,2001,2002,2003,2004

AA_DictChunk_344: dc.w 2005,2006,2007,2008,2009,2010,2011,2012

AA_DictChunk_345: dc.w 2013,2014,2015,2016,2017,2018,2019,2020

AA_DictChunk_346: dc.w 2021,2022,2023,2024,2025,2022,2026,2027

AA_DictChunk_347: dc.w 1857,1858,2028,2029,2030,2031,2032,2033

AA_DictChunk_348: dc.w 2034,2035,2036,2037,2038,2039,2040,2041

AA_DictChunk_349: dc.w 2042,2043,2044,2045,2046,2047,2048,2049

AA_DictChunk_350: dc.w 2050,2051,2052,2053,2054,2055,2050,2056

AA_DictChunk_351: dc.w 2056,2057,2058,2059,2060,2061,2062,2063

AA_DictChunk_352: dc.w 2064,2065,2064,2066,2067,2064,2066,2067

AA_DictChunk_353: dc.w 2056,2068,2069,2070,2071,2072,2073,2074

AA_DictChunk_354: dc.w 2075,2076,2077,2078,2079,2080,2081,2082

AA_DictChunk_355: dc.w 2083,2084,2085,2086,2087,2088,2089,2090

AA_DictChunk_356: dc.w 2091,2092,2093,2094,2095,2096,2097,2098

AA_DictChunk_357: dc.w 2099,2100,2101,2102,2103,2104,2105,2106

AA_DictChunk_358: dc.w 2107,2107,2108,2067,2109,2064,2108,2064

AA_DictChunk_359: dc.w 2064,2108,2064,2109,2110,2064,1857,1858

AA_DictChunk_360: dc.w 1857,1858,2056,2111,2112,2113,2114,2115

AA_DictChunk_361: dc.w 2116,2117,2118,2119,1788,1789,1790,1791

AA_DictChunk_362: dc.w 2120,2121,2122,2123,2124,2125,2126,2127

AA_DictChunk_363: dc.w 147,147,2128,2129,2130,2131,2132,2133

AA_DictChunk_364: dc.w 147,2134,2135,2136,2137,2138,2139,2140

AA_DictChunk_365: dc.w 2064,2067,2064,2108,2109,2141,2142,147

AA_DictChunk_366: dc.w 147,2143,2144,2145,2146,2147,448,437

AA_DictChunk_367: dc.w 147,147,147,147,2148,2149,2150,2151

AA_DictChunk_368: dc.w 2152,2153,2154,2155,2156,2157,2158,2159

AA_DictChunk_369: dc.w 2160,2161,2162,2163,2164,2165,2166,2167

AA_DictChunk_370: dc.w 2168,2169,2170,2171,2172,2173,2174,2175

AA_DictChunk_371: dc.w 2176,2177,2178,2179,2180,2181,2182,2183

AA_DictChunk_372: dc.w 1942,2184,2185,2186,2187,2188,2189,1947

AA_DictChunk_373: dc.w 2190,2191,2192,2193,2194,2195,2196,1947

AA_DictChunk_374: dc.w 2197,2198,2199,2200,2201,2202,2203,2204

AA_DictChunk_375: dc.w 2205,2206,2207,2208,2209,2210,2211,2212

AA_DictChunk_376: dc.w 2213,2214,2215,2216,2217,2218,2219,2220

AA_DictChunk_377: dc.w 2221,2222,2223,2224,2225,2226,2227,2228

AA_DictChunk_378: dc.w 2229,2230,2231,2232,2233,2234,2235,2236

AA_DictChunk_379: dc.w 2237,2238,2239,2240,2241,2242,2243,2244

AA_DictChunk_380: dc.w 2245,2246,2247,2248,2249,2250,2251,2252

AA_DictChunk_381: dc.w 1788,2253,2254,1791,2255,2255,2108,2067

AA_DictChunk_382: dc.w 2064,2067,2109,2064,2256,2257,2258,1947

AA_DictChunk_383: dc.w 2256,2257,2258,1947,147,147,147,147

AA_DictChunk_384: dc.w 147,147,147,147,2259,2260,1002,1003

AA_DictChunk_385: dc.w 1002,1003,1002,2261,2262,1005,976,1005

AA_DictChunk_386: dc.w 2263,2264,2265,2266,2148,2149,2150,2151

AA_DictChunk_387: dc.w 147,147,147,2267,2268,2269,2270,2271

AA_DictChunk_388: dc.w 147,147,2267,2268,2269,2269,2269,2269

AA_DictChunk_389: dc.w 2269,2269,2270,2271,2272,2272,2272,2272

AA_DictChunk_390: dc.w 2269,2269,2270,2271,2272,2272,2272,2273

AA_DictChunk_391: dc.w 2274,2263,2264,2265,2265,2266,1278,1279

AA_DictChunk_392: dc.w 1788,2253,2254,1791,2275,2276,2277,2278

AA_DictChunk_393: dc.w 2279,2280,2281,2282,2283,2284,2285,2286

AA_DictChunk_394: dc.w 2287,2288,2289,2290,2291,2292,2293,2294

AA_DictChunk_395: dc.w 2295,2296,2297,2298,2299,2300,1857,1858

AA_DictChunk_396: dc.w 1857,1858,2301,2302,2303,2304,2305,2306

AA_DictChunk_397: dc.w 2307,2308,2309,2310,2311,2312,2313,2314

AA_DictChunk_398: dc.w 2315,2316,2317,1801,1802,1803,1804,1805

AA_DictChunk_399: dc.w 2318,2316,2317,1801,1802,1803,1804,1805

AA_DictChunk_400: dc.w 2319,2043,2044,2045,2046,2047,2048,2049

AA_DictChunk_401: dc.w 2320,2321,2322,2323,2256,2257,2258,1947

AA_DictChunk_402: dc.w 2083,2084,2085,2086,2324,2325,2326,2327

AA_DictChunk_403: dc.w 1788,2253,2254,1791,1967,1967,1968,1968

AA_DictChunk_404: dc.w 1968,1968,1968,1968,2256,2257,2258,1947

AA_DictChunk_405: dc.w 1968,1968,1968,1968,1278,1279,147,147

AA_DictChunk_406: dc.w 147,147,147,858,859,2328,2329,2330

AA_DictChunk_407: dc.w 2331,2332,2333,2334,2335,2336,2337,2338

AA_DictChunk_408: dc.w 2339,2340,2341,2342,2343,2344,2345,2346

AA_DictChunk_409: dc.w 2347,2348,2349,2350,2351,2352,2353,2354

AA_DictChunk_410: dc.w 2355,2356,2357,2358,2359,2360,2361,2362

AA_DictChunk_411: dc.w 2363,2364,2365,2366,2367,2368,2369,2370

AA_DictChunk_412: dc.w 2371,2372,2373,2374,2375,2376,2377,2378

AA_DictChunk_413: dc.w 2379,2380,2381,2382,2383,2384,2385,2386

AA_DictChunk_414: dc.w 2387,2388,2389,2390,2391,2392,2393,2394

AA_DictChunk_415: dc.w 2395,2396,2397,2398,2399,2400,2401,2402

AA_DictChunk_416: dc.w 2403,2404,2405,2406,2407,2408,2409,2410

AA_DictChunk_417: dc.w 2411,2412,2413,2414,2415,2416,2417,2418

AA_DictChunk_418: dc.w 147,147,147,147,2419,2420,2421,2422

AA_DictChunk_419: dc.w 2423,2424,2425,2426,2427,2428,2429,2430

AA_DictChunk_420: dc.w 2431,2432,2433,2434,2435,2436,2437,2438

AA_DictChunk_421: dc.w 2439,2440,2441,2442,2443,2444,2445,2446

AA_DictChunk_422: dc.w 2447,2448,2449,2450,2451,2452,2453,2454

AA_DictChunk_423: dc.w 2455,2456,2457,2458,2459,2460,2461,2462

AA_DictChunk_424: dc.w 2463,1157,1157,1157,1157,1157,1157,2464

AA_DictChunk_425: dc.w 2465,2466,2467,2468,2465,2466,2467,2468

AA_DictChunk_426: dc.w 2469,2470,2471,2472,2473,2474,2475,1281

AA_DictChunk_427: dc.w 2419,2476,2477,2478,2479,2480,2481,1281

AA_DictChunk_428: dc.w 147,147,147,147,2482,2470,2483,2484

AA_DictChunk_429: dc.w 2485,2486,2487,2488,2489,2490,2491,2492

AA_DictChunk_430: dc.w 55,55,55,55,55,55,2493,2494

AA_DictChunk_431: dc.w 2495,2496,2497,2498,2499,2500,2501,2502

AA_DictChunk_432: dc.w 2503,2504,2505,2506,2507,2508,2509,2510

AA_DictChunk_433: dc.w 2511,2512,2513,2514,2515,2516,2517,2518

AA_DictChunk_434: dc.w 2519,2520,2521,2522,2523,2524,2525,2526

AA_DictChunk_435: dc.w 2527,2528,2529,2530,2531,2532,2533,2534

AA_DictChunk_436: dc.w 2535,2536,2537,2538,2539,2540,2541,2542

AA_DictChunk_437: dc.w 2543,2544,2545,2546,2547,2548,2549,2550

AA_DictChunk_438: dc.w 2551,2552,2553,2554,2555,2556,2557,2558

AA_DictChunk_439: dc.w 2559,2560,2561,2562,2563,2561,2562,2563

AA_DictChunk_440: dc.w 2564,2565,2566,2567,2568,2569,2570,2571

AA_DictChunk_441: dc.w 2572,2573,2574,2575,2576,2577,2578,1275

AA_DictChunk_442: dc.w 2579,2580,147,147,147,147,147,147

AA_DictChunk_443: dc.w 147,147,147,147,1837,2581,2582,2583

AA_DictChunk_444: dc.w 2584,2585,2586,2587,2588,2589,2590,2591

AA_DictChunk_445: dc.w 2592,2593,2594,2595,2596,2597,2598,2597

AA_DictChunk_446: dc.w 2599,2600,2601,2602,2603,2604,1280,1281

AA_DictChunk_447: dc.w 1280,1281,2605,2606,2607,2608,2609,2610

AA_DictChunk_448: dc.w 2611,2612,2613,2614,2615,2616,2617,2618

AA_DictChunk_449: dc.w 2619,2620,2621,2622,2623,2624,2625,2626

AA_DictChunk_450: dc.w 2627,2628,2629,2630,2631,2632,2633,2634

AA_DictChunk_451: dc.w 2635,2636,2637,2638,2639,2640,2641,2642

AA_DictChunk_452: dc.w 2643,2644,2645,2646,2647,2648,2649,2650

AA_DictChunk_453: dc.w 2651,2652,2653,2654,2655,2656,2657,2658

AA_DictChunk_454: dc.w 2659,2660,2661,2662,2663,2664,2665,2666

AA_DictChunk_455: dc.w 2667,2668,2669,2669,2670,2671,2667,2672

AA_DictChunk_456: dc.w 2672,2673,2674,2675,2676,2677,2678,2679

AA_DictChunk_457: dc.w 2680,2681,2682,2683,2684,2685,2686,2687

AA_DictChunk_458: dc.w 2688,2688,2688,2689,2690,2691,2692,2692

AA_DictChunk_459: dc.w 2692,2692,2691,2693,2694,2695,2695,2695

AA_DictChunk_460: dc.w 2627,2628,2696,2697,2698,2699,2700,2701

AA_DictChunk_461: dc.w 2702,2702,2702,2703,2704,2705,2706,2706

AA_DictChunk_462: dc.w 2706,2706,2705,2707,2708,2709,2709,2709

AA_DictChunk_463: dc.w 2710,2711,2712,2713,2714,2715,2716,2717

AA_DictChunk_464: dc.w 2718,2719,2720,2721,2722,2723,2724,2725

AA_DictChunk_465: dc.w 2726,2727,2728,2729,2730,2731,2627,2628

AA_DictChunk_466: dc.w 2627,2628,2672,2732,2733,2734,2735,2736

AA_DictChunk_467: dc.w 2737,2738,2739,2740,2427,2428,2429,2430

AA_DictChunk_468: dc.w 2672,2741,2742,2743,2744,2745,2746,2747

AA_DictChunk_469: dc.w 2672,2748,2749,2750,2751,2752,2753,2754

AA_DictChunk_470: dc.w 2755,2756,2757,2758,2759,2760,2761,2762

AA_DictChunk_471: dc.w 2763,2764,2765,2766,2767,2768,2769,2770

AA_DictChunk_472: dc.w 2771,2772,2773,2774,2775,2776,2777,2778

AA_DictChunk_473: dc.w 2779,2780,2781,2782,2783,2784,2785,2786

AA_DictChunk_474: dc.w 2787,2788,2789,2591,2790,2790,2791,2792

AA_DictChunk_475: dc.w 2792,2793,2794,2792,2795,2793,2794,2792

AA_DictChunk_476: dc.w 2792,2793,2795,2792,2627,2628,147,147

AA_DictChunk_477: dc.w 147,147,147,2259,2260,1003,2796,2262

AA_DictChunk_478: dc.w 147,147,147,147,2797,2798,2799,2800

AA_DictChunk_479: dc.w 2787,2788,2789,2591,147,147,147,147

AA_DictChunk_480: dc.w 147,147,147,147,1857,1858,147,147

AA_DictChunk_481: dc.w 147,147,1857,1858,147,147,147,147

AA_DictChunk_482: dc.w 1857,1858,147,147,147,147,147,147

AA_DictChunk_483: dc.w 147,147,147,147,147,147,2627,2628

AA_DictChunk_484: dc.w 147,147,147,147,2627,2628,147,147

AA_DictChunk_485: dc.w 147,147,2627,2628,147,147,147,147

AA_DictChunk_486: dc.w 2627,2628,147,147,147,147,147,147

AA_DictChunk_487: dc.w 147,147,147,147,1579,1580,1581,1582

AA_DictChunk_488: dc.w 2627,2628,2801,2802,2803,2804,2805,2806

AA_DictChunk_489: dc.w 2807,2808,2809,2810,2811,2812,2813,2814

AA_DictChunk_490: dc.w 2586,2815,2816,2817,2818,2819,2820,2800

AA_DictChunk_491: dc.w 2821,2822,2823,2824,2825,2826,2827,2591

AA_DictChunk_492: dc.w 2828,2829,2830,2831,2832,2833,2834,2835

AA_DictChunk_493: dc.w 2836,2837,2838,2839,2840,2841,2842,2843

AA_DictChunk_494: dc.w 2844,2845,2846,2847,2848,2849,2850,2851

AA_DictChunk_495: dc.w 2852,2853,2854,2855,2856,2857,2858,2859

AA_DictChunk_496: dc.w 2860,2861,2862,2863,2864,2865,2866,2867

AA_DictChunk_497: dc.w 2868,2869,2870,2871,2872,2873,2874,2875

AA_DictChunk_498: dc.w 2876,2877,2878,2879,2880,2881,2882,2883

AA_DictChunk_499: dc.w 2884,2885,2886,2887,2888,2889,2890,2891

AA_DictChunk_500: dc.w 2892,2893,2894,2895,2896,2897,2898,2899

AA_DictChunk_501: dc.w 2900,2901,2902,2903,2904,2905,2906,2907

AA_DictChunk_502: dc.w 2790,2790,2794,2795,2792,2793,2792,2792

AA_DictChunk_503: dc.w 2792,2795,2792,2792,2427,2908,2909,2430

AA_DictChunk_504: dc.w 2910,2911,2912,2913,2914,2915,2916,2917

AA_DictChunk_505: dc.w 2918,2919,2920,2921,2922,2923,2924,2925

AA_DictChunk_506: dc.w 2926,2927,2928,2929,2930,2931,2932,2933

AA_DictChunk_507: dc.w 2934,2935,2936,2937,2938,2939,2940,2941

AA_DictChunk_508: dc.w 2942,2943,2944,2945,2946,2947,2948,2949

AA_DictChunk_509: dc.w 2627,2628,2950,2951,2952,2953,2954,2955

AA_DictChunk_510: dc.w 147,2956,2957,2958,2959,2960,2961,2962

AA_DictChunk_511: dc.w 147,2963,2964,2965,2966,2967,2968,2969

AA_DictChunk_512: dc.w 147,2970,2971,2972,2972,2973,2974,2975

AA_DictChunk_513: dc.w 2975,2976,2977,2978,2978,2979,1280,1281

AA_DictChunk_514: dc.w 1280,1281,2672,2980,2981,2982,2983,2984

AA_DictChunk_515: dc.w 2985,2985,2692,2692,2692,2692,2692,2692

AA_DictChunk_516: dc.w 147,2986,2987,2988,2989,2990,2791,2792

AA_DictChunk_517: dc.w 2975,2976,2977,2978,2978,2978,2978,2979

AA_DictChunk_518: dc.w 147,2991,2992,2992,2993,2994,2995,2996

AA_DictChunk_519: dc.w 2997,2998,2999,3000,2427,2908,2909,2430

AA_DictChunk_520: dc.w 2427,2908,2909,2430,3001,3002,3003,3004

AA_DictChunk_521: dc.w 3005,3005,3006,3007,3008,3009,3010,3011

AA_DictChunk_522: dc.w 3012,3013,3012,3012,3013,3012,3013,3012

AA_DictChunk_523: dc.w 3012,3013,3012,3014,2427,2908,2909,2430

AA_DictChunk_524: dc.w 3015,3015,2706,2706,2706,2706,2706,2706

AA_DictChunk_525: dc.w 147,3016,3017,3018,3019,3020,1280,1281

AA_DictChunk_526: dc.w 1280,1281,2439,3021,2441,2442,3022,3023

AA_DictChunk_527: dc.w 2975,2975,2976,2977,2978,2979,2627,2628

AA_DictChunk_528: dc.w 2627,2628,3024,3025,3026,3027,3028,3029

AA_DictChunk_529: dc.w 3030,3031,3032,3033,3034,3035,3036,3037

AA_DictChunk_530: dc.w 2469,2470,3038,3039,3040,3041,2475,1281

AA_DictChunk_531: dc.w 3042,3043,3044,3045,3046,3047,3048,3049

AA_DictChunk_532: dc.w 3050,3051,3052,3053,3054,3055,3056,3057

AA_DictChunk_533: dc.w 3058,3059,3060,3061,3062,3063,3064,3065

AA_DictChunk_534: dc.w 3066,3067,3068,3069,3070,3071,3072,3073

AA_DictChunk_535: dc.w 3074,3075,3076,3077,3078,3079,3080,3081

AA_DictChunk_536: dc.w 3082,3083,3084,3085,3086,3087,3088,3089

AA_DictChunk_537: dc.w 3090,3091,3092,3093,3094,3095,3096,3097

AA_DictChunk_538: dc.w 3098,3099,3100,3101,3102,3103,3104,3105
