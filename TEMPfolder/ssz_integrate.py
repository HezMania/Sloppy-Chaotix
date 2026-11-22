from pathlib import Path

def edit(path,old,new):
 p=Path(path);s=p.read_bytes().decode('latin1').replace('\r\n','\n');assert old in s,(path,old);p.write_bytes(s.replace(old,new).encode('latin1'))
edit('sonic.asm','@sharedTerrainReady:\n','@sharedTerrainReady:\n        cmpi.b #id_SSZ,(v_zone).w\n        bne.s @sszArtReady\n        disable_ints\n        jsr (SSZ_LoadArt).l\n        enable_ints\n@sszArtReady:\n')
edit('sonic.asm','@headerSelected:\n','@headerSelected:\n        cmpi.b #id_SSZ,(v_zone).w\n        bne.s @sszHeaderReady\n        jsr (SSZ_GetHeader).l\n@sszHeaderReady:\n')
edit('sonic.asm','        cmpi.b #id_TTZ,(v_zone).w\n        beq.s @ttzblocks','        cmpi.b #id_SSZ,(v_zone).w\n        bne.s @sszBlocksReady\n        jsr (SSZ_VariantOffset).l\n        lea (SSZ_BlockSizes).l,a3\n        move.l (a3,d0.w),d0\n        bra.s @rawblocks\n@sszBlocksReady:\n        cmpi.b #id_TTZ,(v_zone).w\n        beq.s @ttzblocks')
edit('sonic.asm','@nativePalette:\n','@nativePalette:\n        cmpi.b #id_SSZ,(v_zone).w\n        bne.s @sszPaletteDone\n        moveq #0,d0\n        move.b (v_act).w,d0\n        lsl.w #4,d0\n        move.w (v_ssz_time).w,d1\n        andi.w #6,d1\n        add.w d1,d1\n        add.w d1,d0\n        lea (SSZ_Palettes).l,a0\n        movea.l (a0,d0.w),a0\n        lea (v_pal_dry_dup).w,a1\n        moveq #31,d0\n@sszPalette:\n        move.l (a0)+,(a1)+\n        dbf d0,@sszPalette\n@sszPaletteDone:\n')
edit('sonic.asm','@collisionReady:\n','@collisionReady:\n        cmpi.b #id_SSZ,(v_zone).w\n        bne.s @sszCollisionReady\n        jsr (SSZ_VariantOffset).l\n        add.w d0,d0\n        lea (SSZ_Collisions).l,a0\n        move.l (a0,d0.w),(v_collindex).w\n        move.l 4(a0,d0.w),(v_collindex2).w\n@sszCollisionReady:\n')
edit('sonic.asm','lea (Level_Index).l,a3\n\t\tadda.w d0,a3','lea (Level_Index).l,a3\n\t\tadda.w d0,a3\n        cmpi.b #id_SSZ,(v_zone).w\n        bne.s @sszLayoutReady\n        jsr (SSZ_VariantOffset).l\n        add.w d0,d0\n        lea (SSZ_Layouts).l,a3\n        adda.w d0,a3\n@sszLayoutReady:\n        cmpi.w #$0204,(v_zone).w\n        bne.s @layoutSelected\n        lea (Level_Index+ZoneCount*32).l,a3\n@layoutSelected:')
edit('sonic.asm','ColPointers:\tdc.l Col_TTZ,Col_GHZ,Col_BBZ','ColPointers:\tdc.l Col_TTZ,Col_GHZ,Col_BBZ,Col_BBZ')
edit('sonic.asm','ColPointers2: dc.l Col_TTZ_Secondary,Col_GHZ,Col_BBZ_Secondary','ColPointers2: dc.l Col_TTZ_Secondary,Col_GHZ,Col_BBZ_Secondary,Col_BBZ_Secondary')
edit('sonic.asm','MusicList: dc.b bgm_TTZ,bgm_GHZ,bgm_BBZ','MusicList: dc.b bgm_TTZ,bgm_GHZ,bgm_BBZ,bgm_BBZ')
for label,size,extra in [('Level_Index','32','        rept 4\n        dc.l Level_BBZ,Regions_BBZ\n        endr\n'),('ObjPos_Index','$10','        rept 4\n        dc.w ObjPos_BBZ-ObjPos_Index,ObjPos_Null-ObjPos_Index\n        endr\n')]:
 edit('sonic.asm','\t\tzonewarning '+label+','+size,extra+'\t\tzonewarning '+label+','+size)
edit('sonic.asm','        dcb.b $200000-*,$FF','        dcb.b $200000-*,$FF\n        include "_inc/SSZ Archive.asm"\n        if *>$400000\n        inform 3,"Stage archive exceeds 4 MB"\n        endc\n        dcb.b $400000-*,$FF')
edit('sonic.asm','ColIndexLoad:\n','        include "_inc/SSZ Config.asm"\n\nColIndexLoad:\n')
edit('sonic.asm','        cmpi.b #id_BBZ,(v_zone).w\n        beq.w BBZ_LoadObjects','        cmpi.b #id_BBZ,(v_zone).w\n        bhs.w BBZ_LoadObjects')
edit('_inc/BBZ Object Loading.asm','BBZ_GetObjectList:\n','BBZ_GetObjectList:\n        cmpi.b #id_SSZ,(v_zone).w\n        beq.w SSZ_GetObjectList\n')
for path in ('_inc/BBZ Stream Tile Row.asm','_inc/BBZ Stream Tile Column.asm'):
 edit(path,'        movea.l (a2,d0.w),a2','        cmpi.b #id_SSZ,(v_zone).w\n        bne.s @rowSetReady\n        jsr (SSZ_VariantOffset).l\n        lea (SSZ_RowSets).l,a2\n@rowSetReady:\n        movea.l (a2,d0.w),a2')
for name in ('BBZ_StreamTileRow','BBZ_StreamTileColumn'):
 edit('sonic.asm','cmpi.b #id_BBZ,(v_zone).w\n        beq.w '+name,'cmpi.b #id_BBZ,(v_zone).w\n        bhs.w '+name)
for path,label,entry in [('_inc/DeformLayers.asm','Deform_Index','SSZ_Deform'),('_inc/AnimateLevelGfx.asm','AniArt_Index','TTZ_Return'),('_inc/PaletteCycle.asm','PCycle_Index','PCycle_TTZ'),('_inc/DynamicLevelEvents.asm','DLE_Index','TTZ_Return'),('_inc/LevelSizeLoad & BgScrollSpeed.asm','BgScroll_Index','SSZ_Deform')]:
 edit(path,'\t\tzonewarning '+label+',2','        dc.w '+entry+'-'+label+'\n\t\tzonewarning '+label+',2')
edit('_inc/LevelHeaders.asm','\tzonewarning LevelHeaders,$10','        lhead 0,Nem_BBZ,0,Blk16_BBZ,Blk128_BBZ,bgm_BBZ,palid_BBZ\n\tzonewarning LevelHeaders,$10')
path='_inc/LevelSizeLoad & BgScrollSpeed.asm'
edit(path,'\t\tmove.w\t(a0)+,d0\n\t\tmove.w\td0,($FFFFF730).w','        cmpi.b #id_SSZ,(v_zone).w\n        bne.s @boundsReady\n        moveq #0,d0\n        move.b (v_act).w,d0\n        lsl.w #2,d0\n        lea (SSZ_Bounds).l,a0\n        movea.l (a0,d0.w),a0\n@boundsReady:\n        cmpi.w #$0204,(v_zone).w\n        bne.s @boundsSelected\n        lea (BBZ_FifthBounds).l,a0\n@boundsSelected:\n\t\tmove.w\t(a0)+,d0\n\t\tmove.w\td0,($FFFFF730).w')
edit(path,'LevSz_SonicPos:\n','        cmpi.b #id_SSZ,(v_zone).w\n        bne.s LevSz_SonicPos\n        moveq #0,d0\n        move.b (v_act).w,d0\n        lsl.w #2,d0\n        lea (SSZ_Starts).l,a1\n        movea.l (a1,d0.w),a1\nLevSz_SonicPos:\n        cmpi.w #$0204,(v_zone).w\n        bne.s @startSelected\n        lea (StartLocArray+ZoneCount*$10).l,a1\n@startSelected:\n')
edit(path,'\t\tzonewarning LevelSizeArray,$30','        rept 4\n        dc.w 4,0,$1BC0,0,$A20,$60\n        endr\n\t\tzonewarning LevelSizeArray,$30')
edit(path,'\tzonewarning LoopTileNums,4','        dc.b 0,0,0,0\n\tzonewarning LoopTileNums,4')
edit(path,'\t\tzonewarning BGScrollBlockSizes,8','        dc.w $1000,$1000,$1000,$1000\n\t\tzonewarning BGScrollBlockSizes,8')
edit(path,'        dc.w $0004,$0000,$0FC0,$0000,$0C80,$0060\n\nLevSz_ChkLamp:','BBZ_FifthBounds: dc.w $0004,$0000,$0FC0,$0000,$0C80,$0060\n\nLevSz_ChkLamp:')
edit('_inc/Start Location Array - Levels.asm','\t\tzonewarning StartLocArray,$10','        rept 4\n        dc.w $B8,$800\n        endr\n\t\tzonewarning StartLocArray,$10')
edit('_incObj/3A Got Through Card.asm','cmpi.b #id_BBZ,(v_zone).w\n\t\tbne.s Got_NextLegacy','cmpi.b #id_BBZ,(v_zone).w\n\t\tblo.s Got_NextLegacy')
print('SSZ core runtime selectors integrated.')
