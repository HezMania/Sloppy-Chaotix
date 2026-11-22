from pathlib import Path
p=Path('_inc/MM Config.asm')
p.write_text('''; MM graphics are streamed from pre-expanded ROM rows. Collision block IDs
; remain ten-bit and use the common collision tables; no block RAM copy.
MM_VariantOffset:
        moveq #0,d0
        move.b (v_act).w,d0
        lsl.w #3,d0
        rts
        include "_inc/MM Tables.asm"
MM_GetHeader:
        bsr.w MM_VariantOffset
        lsl.w #2,d0
        lea (MM_Headers).l,a2
        adda.w d0,a2
        rts
MM_LoadArt:
        movem.l d0-d7/a0-a6,-(sp)
        lea (MM_SharedArt).l,a0
        locVRAM 0
        jsr (NemDec).l
        bsr.w MM_VariantOffset
        lea (MM_Art).l,a0
        movea.l (a0,d0.w),a0
        locVRAM MM_SharedArtTiles*32
        jsr (NemDec).l
        movem.l (sp)+,d0-d7/a0-a6
        rts
MM_GetObjectList:
        moveq #0,d0
        move.b (v_act).w,d0
        lsl.w #4,d0
        move.w (v_mm_time).w,d1
        andi.w #6,d1
        add.w d1,d1
        add.w d1,d0
        lea (MM_ObjectLists).l,a0
        movea.l (a0,d0.w),a0
        rts
; Stage-transition-only word-RLE decoding. The destination was cleared by
; LoadLevelChunks128. Positive counts are literals; negative counts repeat.
MM_UnpackChunks:
        lea (v_128x128).l,a1
@next:
        move.w (a0)+,d0
        beq.s @done
        bmi.s @repeat
        subq.w #1,d0
@literal:
        move.w (a0)+,(a1)+
        dbf d0,@literal
        bra.s @next
@repeat:
        neg.w d0
        subq.w #1,d0
        move.w (a0)+,d1
@fill:
        move.w d1,(a1)+
        dbf d0,@fill
        bra.s @next
@done:
        rts
        include "_inc/MM Scenery.asm"
''')
def edit(n,a,b):
 p=Path(n);s=p.read_bytes().decode('latin1').replace('\r\n','\n');assert a in s,(n,a);s=s.replace(a,b);p.write_bytes(s.replace('\n','\r\n').encode('latin1'))
edit('_inc/Terrain128.asm','        movem.l a0/a2,-(sp)','        cmpi.b #id_MM,(v_zone).w\n        beq.w MM_UnpackChunks\n        movem.l a0/a2,-(sp)')
for n in ('_inc/BBZ Stream Tile Row.asm','_inc/BBZ Stream Tile Column.asm'):
 edit(n,'        lea (BBZ_TileRows).l,a2','        lea (BBZ_TileRows).l,a2\n        cmpi.b #id_MM,(v_zone).w\n        bne.s @notMM\n        jsr (MM_VariantOffset).l\n        lea (MM_RowSets).l,a2\n        bra.s @rowSetReady\n@notMM:')
edit('_inc/BBZ Coalesced Tile Row.asm','        cmpi.b #id_AA,(v_zone).w\n        beq.s @aaRowSet','        cmpi.b #id_MM,(v_zone).w\n        bne.s @notMM\n        jsr (MM_VariantOffset).l\n        lea (MM_RowSets).l,a2\n        bra.s @rowSetReady\n@notMM:\n        cmpi.b #id_AA,(v_zone).w\n        beq.s @aaRowSet')
edit('sonic.asm','        move.b #2,(v_aa_menu_times+4).w','        move.b #2,(v_aa_menu_times+4).w\n        move.w #2,(v_mm_time).w\n        move.l #$02020202,(v_mm_menu_times).w\n        move.b #2,(v_mm_menu_times+4).w')
for n in ('_inc/LevelSizeLoad & BgScrollSpeed.asm','_inc/LevelSizeLoad & BgScrollSpeed (JP1).asm'):
 edit(n,'@selectMMa0:\n@selectMMa1:','@selectMMa0:')
# MM reuses the exact AA size monitor effects; keep other zones' behavior.
p=Path('_inc/Botanic Base.asm');s=p.read_bytes().decode('latin1').replace('\r\n','\n')
for label,end in [('BBZ_ShrinkEffect:','BBZ_GrowEffect:'),('BBZ_GrowEffect:','BBZ_'),('BBZ_PlayerEffects:','@legacyEffects:'),('BBZ_ScaleNewRadius:','ZZZ')]:
 if label not in s:continue
 a=s.index(label);b=s.find(end,a+len(label));b=len(s) if b<0 else b
 part=s[a:b].replace('bne.w @legacyEffects','blo.w @legacyEffects').replace('bne.s','blo.s',1) if label=='BBZ_PlayerEffects:' else s[a:b]
 s=s[:a]+part+s[b:]
# Specific single-branch AA monitor dispatches.
s=s.replace('cmpi.b #id_AA,(v_zone).w\n        beq.w AA_ShrinkEffect','cmpi.b #id_AA,(v_zone).w\n        bhs.w AA_ShrinkEffect')
s=s.replace('cmpi.b #id_AA,(v_zone).w\n        beq.w AA_GrowEffect','cmpi.b #id_AA,(v_zone).w\n        bhs.w AA_GrowEffect')
p.write_bytes(s.replace('\n','\r\n').encode('latin1'))
print('MM native terrain and art loaders integrated')
