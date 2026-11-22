; Generated exact native arena assets. ROM placement belongs to root allocator.
CB_SSZ_BossArtTile: equ 436
CB_SSZ_SourceBGArt: equ 612
CB_SSZ_Art: incbin "artunc/Chaotix Boss Arenas/SSZ Art.nem"
 even
CB_SSZ_Blocks: incbin "artunc/Chaotix Boss Arenas/SSZ Blocks.kos"
 even
CB_SSZ_Chunks: incbin "artunc/Chaotix Boss Arenas/SSZ Chunks.kos"
 even
CB_SSZ_Layout: incbin "artunc/Chaotix Boss Arenas/SSZ Layout.kos"
 even
CB_SSZ_Primary: incbin "artunc/Chaotix Boss Arenas/SSZ Primary.bin"
 even
CB_SSZ_Secondary: incbin "artunc/Chaotix Boss Arenas/SSZ Secondary.bin"
 even
CB_SSZ_Palette: incbin "artunc/Chaotix Boss Arenas/SSZ Palette.bin"
 even
CB_SSZ_RowIndices: incbin "artunc/Chaotix Boss Arenas/SSZ RowIndices.bin"
 even
CB_SSZ_Rows:
 dc.l CB_SSZ_RowIndices+0,CB_SSZ_RowIndices+16,CB_SSZ_RowIndices+32,CB_SSZ_RowIndices+48
 dc.l CB_SSZ_RowIndices+64,CB_SSZ_RowIndices+80,CB_SSZ_RowIndices+96,CB_SSZ_RowIndices+112
 dc.l CB_SSZ_RowIndices+128,CB_SSZ_RowIndices+144,CB_SSZ_RowIndices+160,CB_SSZ_RowIndices+176
 dc.l CB_SSZ_RowIndices+192,CB_SSZ_RowIndices+208,CB_SSZ_RowIndices+224,CB_SSZ_RowIndices+240
 dc.l CB_SSZ_RowIndices+256
CB_SSZ_ArenaPointers: dc.l CB_SSZ_Art,CB_SSZ_Blocks,CB_SSZ_Chunks,CB_SSZ_Layout,CB_SSZ_Primary,CB_SSZ_Secondary,CB_SSZ_Palette,CB_SSZ_Rows
CB_SSZ_Bounds: dc.w 4,$70,$70,$A0,$A0,$60
CB_SSZ_Start: dc.w $100,$150
CB_SSZ_Camera: dc.w $70,$A0
CB_CTTZ_BossArtTile: equ 526
CB_CTTZ_SourceBGArt: equ 526
CB_CTTZ_Art: incbin "artunc/Chaotix Boss Arenas/CTTZ Art.nem"
 even
CB_CTTZ_Blocks: incbin "artunc/Chaotix Boss Arenas/CTTZ Blocks.kos"
 even
CB_CTTZ_Chunks: incbin "artunc/Chaotix Boss Arenas/CTTZ Chunks.kos"
 even
CB_CTTZ_Layout: incbin "artunc/Chaotix Boss Arenas/CTTZ Layout.kos"
 even
CB_CTTZ_Primary: incbin "artunc/Chaotix Boss Arenas/CTTZ Primary.bin"
 even
CB_CTTZ_Secondary: incbin "artunc/Chaotix Boss Arenas/CTTZ Secondary.bin"
 even
CB_CTTZ_Palette: incbin "artunc/Chaotix Boss Arenas/CTTZ Palette.bin"
 even
CB_CTTZ_RowIndices: incbin "artunc/Chaotix Boss Arenas/CTTZ RowIndices.bin"
 even
CB_CTTZ_Rows:
 dc.l CB_CTTZ_RowIndices+0,CB_CTTZ_RowIndices+16,CB_CTTZ_RowIndices+32,CB_CTTZ_RowIndices+48
 dc.l CB_CTTZ_RowIndices+64,CB_CTTZ_RowIndices+80,CB_CTTZ_RowIndices+96,CB_CTTZ_RowIndices+112
 dc.l CB_CTTZ_RowIndices+128,CB_CTTZ_RowIndices+144,CB_CTTZ_RowIndices+160,CB_CTTZ_RowIndices+176
 dc.l CB_CTTZ_RowIndices+192,CB_CTTZ_RowIndices+208,CB_CTTZ_RowIndices+224,CB_CTTZ_RowIndices+240
 dc.l CB_CTTZ_RowIndices+256,CB_CTTZ_RowIndices+272
CB_CTTZ_ArenaPointers: dc.l CB_CTTZ_Art,CB_CTTZ_Blocks,CB_CTTZ_Chunks,CB_CTTZ_Layout,CB_CTTZ_Primary,CB_CTTZ_Secondary,CB_CTTZ_Palette,CB_CTTZ_Rows
CB_CTTZ_Bounds: dc.w 4,$0,$140,$0,$A0,$60
CB_CTTZ_Start: dc.w $140,$178
CB_CTTZ_Camera: dc.w $A0,$A0
CB_Kai_BossArtTile: equ 928
CB_Kai_SourceBGArt: equ 928
CB_Kai_ArtKos: incbin "artunc/Chaotix Boss Arenas/Kai Art.kos"
 even
CB_Kai_Blocks: incbin "artunc/Chaotix Boss Arenas/Kai Blocks.kos"
 even
CB_Kai_Chunks: incbin "artunc/Chaotix Boss Arenas/Kai Chunks.kos"
 even
CB_Kai_Layout: incbin "artunc/Chaotix Boss Arenas/Kai Layout.kos"
 even
CB_Kai_Primary: incbin "artunc/Chaotix Boss Arenas/Kai Primary.bin"
 even
CB_Kai_Secondary: incbin "artunc/Chaotix Boss Arenas/Kai Secondary.bin"
 even
CB_Kai_Palette: incbin "artunc/Chaotix Boss Arenas/Kai Palette.bin"
 even
CB_Kai_RowIndices: incbin "artunc/Chaotix Boss Arenas/Kai RowIndices.bin"
 even
CB_Kai_Rows:
 dc.l CB_Kai_RowIndices+0,CB_Kai_RowIndices+16,CB_Kai_RowIndices+32,CB_Kai_RowIndices+48
 dc.l CB_Kai_RowIndices+64,CB_Kai_RowIndices+80,CB_Kai_RowIndices+96,CB_Kai_RowIndices+112
 dc.l CB_Kai_RowIndices+128,CB_Kai_RowIndices+144,CB_Kai_RowIndices+160,CB_Kai_RowIndices+176
 dc.l CB_Kai_RowIndices+192,CB_Kai_RowIndices+208,CB_Kai_RowIndices+224,CB_Kai_RowIndices+240
 dc.l CB_Kai_RowIndices+256,CB_Kai_RowIndices+272,CB_Kai_RowIndices+288,CB_Kai_RowIndices+304
 dc.l CB_Kai_RowIndices+320,CB_Kai_RowIndices+336,CB_Kai_RowIndices+352,CB_Kai_RowIndices+368
CB_Kai_ArenaPointers: dc.l CB_Kai_ArtKos,CB_Kai_Blocks,CB_Kai_Chunks,CB_Kai_Layout,CB_Kai_Primary,CB_Kai_Secondary,CB_Kai_Palette,CB_Kai_Rows
CB_Kai_Bounds: dc.w 4,$C8,$1F8,$B0,$258,$60
CB_Kai_Start: dc.w $200,$2D0
CB_Kai_Camera: dc.w $80,$80
CB_Kai_SourceLayout: incbin "artunc/Chaotix Boss Arenas/Kai Source Layout.bin"
 even
CB_Kai_SourceChunks: incbin "artunc/Chaotix Boss Arenas/Kai Source Chunks.kos"
 even
CB_Kai_SourceBlocks: incbin "artunc/Chaotix Boss Arenas/Kai Source Blocks.bin"
 even
CB_Kai_ChunkRemap: incbin "artunc/Chaotix Boss Arenas/Kai ChunkRemap.bin"
 even
CB_Kai_BlockRemap: incbin "artunc/Chaotix Boss Arenas/Kai BlockRemap.bin"
 even
 align 64,0
CB_ArenaRowPairs: incbin "artunc/Chaotix Boss Arenas/Shared Row Pairs.bin"
 even
CB_Selector_SourceLayout: incbin "artunc/Chaotix Boss Arenas/Selector Source Layout.bin"
 even
CB_Selector_SourceChunks: incbin "artunc/Chaotix Boss Arenas/Selector Source Chunks.kos"
 even
CB_Selector_SourceBlocks: incbin "artunc/Chaotix Boss Arenas/Selector Source Blocks.bin"
 even
CB_Selector_ChunkRemap: incbin "artunc/Chaotix Boss Arenas/Selector ChunkRemap.bin"
 even
CB_Selector_BlockRemap: incbin "artunc/Chaotix Boss Arenas/Selector BlockRemap.bin"
 even
CB_BBZ_BridgeArt: incbin "artunc/Chaotix Boss Arenas/BBZ Bridge Art.nem"
 even
CB_BBZ_BridgeMap: incbin "artunc/Chaotix Boss Arenas/BBZ Bridge Mapping.bin"
 even
