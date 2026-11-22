exec((__import__('pathlib').Path.cwd()/'TEMPfolder/integrate_cttz.py').read_text().split("edit('Constants.asm'")[0])
edit('sonic.asm',[
 ('        lea (CTTZ_ObjectPointers).l,a2\n        move.l (a2,d0.w),(a1)','        move.l a2,-(sp)\n        lea (CTTZ_ObjectPointers).l,a2\n        move.l (a2,d0.w),(a1)\n        movea.l (sp)+,a2'),
 ('@mmAtlasReady:\n','@mmAtlasReady:\n        cmpi.b #id_CTZ,(v_zone).w\n        bne.s @cttzAtlasReady\n        jsr (CTTZ_LoadAnimationAtlas).l\n@cttzAtlasReady:\n'),
 ('bgm_TTZ,bgm_GHZ,bgm_BBZ,bgm_SSZ,bgm_AAOff,bgm_MM','bgm_TTZ,bgm_GHZ,bgm_BBZ,bgm_SSZ,bgm_AAOff,bgm_MM,bgm_CTTZ'),
 ('        cmpi.b #id_MM,(v_zone).w\n        bne.s @notMMDraw','        cmpi.b #id_MM,(v_zone).w\n        blo.s @notMMDraw')
]if '@notMMDraw' in (r/'sonic.asm').read_text(errors='replace') else [
 ('        lea (CTTZ_ObjectPointers).l,a2\n        move.l (a2,d0.w),(a1)','        move.l a2,-(sp)\n        lea (CTTZ_ObjectPointers).l,a2\n        move.l (a2,d0.w),(a1)\n        movea.l (sp)+,a2'),
 ('@mmAtlasReady:\n','@mmAtlasReady:\n        cmpi.b #id_CTZ,(v_zone).w\n        bne.s @cttzAtlasReady\n        jsr (CTTZ_LoadAnimationAtlas).l\n@cttzAtlasReady:\n'),
 ('bgm_TTZ,bgm_GHZ,bgm_BBZ,bgm_SSZ,bgm_AAOff,bgm_MM','bgm_TTZ,bgm_GHZ,bgm_BBZ,bgm_SSZ,bgm_AAOff,bgm_MM,bgm_CTTZ')])
for name in ('_inc/LevelSizeLoad & BgScrollSpeed.asm','_inc/LevelSizeLoad & BgScrollSpeed (JP1).asm'):
 edit(name,[('@mma0Ready:\n','@mma0Ready:\n        cmpi.b #id_CTZ,(v_zone).w\n        bne.s @cttzBoundsReady\n        lea (CTTZ_Bounds).l,a0\n@cttzBoundsReady:\n'),('@mma1Ready:\n','@mma1Ready:\n        cmpi.b #id_CTZ,(v_zone).w\n        bne.s @cttzStartsReady\n        lea (CTTZ_Starts).l,a1\n@cttzStartsReady:\n')])
for name in ('_inc/BBZ Stream Tile Row.asm','_inc/BBZ Stream Tile Column.asm','_inc/BBZ Coalesced Tile Row.asm'):
 edit(name,[('@rowSetReady:\n','@rowSetReady:\n        cmpi.b #id_CTZ,(v_zone).w\n        bne.s @cttzRowSetReady\n        jsr (CTTZ_VariantOffset).l\n        lea (CTTZ_RowSets).l,a2\n@cttzRowSetReady:\n')])
edit('_inc/Botanic Base.asm',[('BBZ_AnimateEarly:\n','BBZ_AnimateEarly:\n        cmpi.b #id_CTZ,(v_zone).w\n        bne.s @notCTTZ\n        jmp (CTTZ_AnimateEarly).l\n@notCTTZ:\n')])
edit('_inc/BBZ Object Loading.asm',[('BBZ_GetObjectList:\n','BBZ_GetObjectList:\n        cmpi.b #id_CTZ,(v_zone).w\n        bne.s @notCTTZ\n        jmp (CTTZ_GetObjectList).l\n@notCTTZ:\n')])
entries={
 '_inc/LevelHeaders.asm':('LevelHeaders,$10','        lhead 0,Nem_BBZ,0,0,Blk128_BBZ,bgm_CTTZ,palid_BBZ'),
 '_inc/AnimateLevelGfx.asm':('AniArt_Index,2','        dc.w AniArt_None-AniArt_Index'),
 '_inc/DebugList.asm':('DebugList,2','        dc.w @BBZ-DebugList'),
 '_inc/DynamicLevelEvents.asm':('DLE_Index,2','        dc.w TTZ_Return-DLE_Index'),
 '_inc/Palette Pointers.asm':('Pal_Levels,8','ptr_Pal_CTTZ: palp Pal_BBZ,v_pal_dry,$40'),
 '_inc/Pattern Load Cues.asm':('PLC_Levels,4','        dc.w PLC_BBZ2-ArtLoadCues,PLC_BBZ2-ArtLoadCues'),
 '_inc/Start Location Array - Levels.asm':('StartLocArray,$10','        rept 4\n        dc.w $B8,$800\n        endr'),
}
for name,(marker,line)in entries.items():
 p=r/name;s=p.read_bytes().decode('latin1').replace('\r\n','\n');s=s.replace('zonewarning '+marker,line+'\n        zonewarning '+marker);p.write_bytes(s.replace('\n','\r\n').encode('latin1'))
edit('_inc/Pattern Load Cues.asm',[('zonewarning PLC_Animals,2','dc.w PLC_GHZAnimals-ArtLoadCues\n        zonewarning PLC_Animals,2')])
