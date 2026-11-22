from pathlib import Path
import re
R=Path.cwd()
def edit(path,old,new,n=1):
 p=R/path;b=p.read_bytes();nl='\r\n'if b'\r\n'in b else'\n';s=b.decode('latin1').replace('\r\n','\n');assert s.count(old)>=n,(path,old);s=s.replace(old,new,n);p.write_bytes(s.replace('\n',nl).encode('latin1'))
def after(path,old,extra):edit(path,old,old+extra)
def table(path,name,lines):
 p=R/path;b=p.read_bytes();nl='\r\n'if b'\r\n'in b else'\n';s=b.decode('latin1').replace('\r\n','\n');pat=r'(?m)^([ \t]*zonewarning '+re.escape(name)+r'[^\n]*\n)';assert len(re.findall(pat,s))==1,(path,name);s=re.sub(pat,lambda m:lines+'\n'+m[1],s);p.write_bytes(s.replace('\n',nl).encode('latin1'))
after('Constants.asm','id_ISL: equ 7','\nid_WORLD: equ 8\nbgm_World: equ $94');edit('Constants.asm','id_SS:\t\tequ 8','id_SS:\t\tequ 9');edit('sonic.asm','ZoneCount:\tequ 8','ZoneCount:\tequ 9')
after('Variables.asm','v_island_time: equ $FFFFFFDE ; fixed original opening scene time','''
v_world_progress: equ $FFFFFFC8 ; five next-act bytes1..5,6 completed
v_world_active: equ $FFFFFFCD ; bit0 attraction visit; bit1 pending hub spawn
v_world_selected: equ $FFFFFFCE ; original attraction index0..4
v_world_menu_time: equ $FFFFFFCF ; independent M/D/E/N menu choice
v_world_time: equ $FFFFFFE8
v_world_return_x: equ $FFFFFFEA
v_world_pending: equ $FFFFFF00 ; deferred zone/act transaction at GM_Level
v_world_scrollstate: equ $FFFF9F20
v_world_scenery: equ v_ssz_scenery
v_world_atlas_ready: equ v_aa_atlas_ready
v_world_effects: equ v_bbz_effects''')
after('sonic.asm','GameInit:','\n        jsr (World_InitProgress).l');after('sonic.asm','GM_Level:','\n        jsr (World_ApplyPending).l')
edit('sonic.asm','bgm_CTTZ,bgm_ISL','bgm_CTTZ,bgm_ISL,bgm_World',2)
after('sonic.asm','Level_LoadPal:','\n        move.w #$8C81,(vdp_control_port).l ; Reset World-only shadow/highlight on every entry.')
# Core transition selectors.
for name in ('VariantOffset','GetHeader','LoadArt','GetObjectList'):
 after('_inc/SSZ Config.asm',f'SSZ_{name}:',f'\n        cmpi.b #id_WORLD,(v_zone).w\n        bne.s @notWorld\n        jmp (World_{name}).l\n@notWorld:')
 p=R/'_inc/SSZ Config.asm';b=p.read_bytes();nl='\r\n'if b'\r\n'in b else'\n';b+=f'\nWorld_{name}:\n        jmp (World_{name}Impl).l\n'.replace('\n',nl).encode();p.write_bytes(b)
after('_inc/BBZ Object Loading.asm','BBZ_GetObjectList:','\n        cmpi.b #id_WORLD,(v_zone).w\n        bne.s @notWorld\n        jmp (World_GetObjectList).l\n@notWorld:')
for p in ('_inc/DeformLayers.asm','_inc/DeformLayers (JP1).asm'):
 after(p,'        dc.w Island_DeformEntry-Deform_Index','\n        dc.w World_DeformEntry-Deform_Index')
 after(p,'Island_DeformEntry:\n        jmp (Island_Deform).l','\nWorld_DeformEntry:\n        jmp (World_Deform).l')
 edit(p,'\t\tbsr.w\tScrollHoriz\n\t\tbsr.w\tScrollVertical','''        cmpi.b #id_WORLD,(v_zone).w
        bne.s @ordinaryCamera
        tst.b (World_CameraActive).w
        beq.s @ordinaryCamera
        jsr (World_ApplyScriptCamera).l
        bra.s @fgCameraReady
@ordinaryCamera:
        bsr.w ScrollHoriz
        bsr.w ScrollVertical
@fgCameraReady:''')
for p in ('_inc/LevelSizeLoad & BgScrollSpeed.asm','_inc/LevelSizeLoad & BgScrollSpeed (JP1).asm'):
 for label,reg in (('Bounds','a0'),('Starts','a1')):
  after(p,f'@island{label}Ready:',f'\n        cmpi.b #id_WORLD,(v_zone).w\n        bne.s @world{label}Ready\n        lea (World_{label}).l,{reg}\n@world{label}Ready:')
 after(p,'dc.w Island_BgScrollEntry-BgScroll_Index','\n        dc.w World_BgScrollEntry-BgScroll_Index')
 after(p,'Island_BgScrollEntry:\n        jmp (Island_Deform).l','\nWorld_BgScrollEntry:\n        jmp (World_Deform).l')
 table(p,'LevelSizeArray','        rept 4\n        dc.w 4,0,$1EC0,0,0,$60\n        endr');table(p,'LoopTileNums','        dc.l 0')
 if 'zonewarning BGScrollBlockSizes' in (R/p).read_text():table(p,'BGScrollBlockSizes','        dc.w 0,0,0,0')
after('_inc/PaletteCycle.asm','        dc.w PCycle_Island-PCycle_Index','\n        dc.w PCycle_World-PCycle_Index');after('_inc/PaletteCycle.asm','PCycle_Island:\n        jmp (Island_PaletteCycle).l','\nPCycle_World:\n        jmp (World_PaletteCycle).l')
for p in ('_inc/DynamicLevelEvents.asm','_inc/DynamicLevelEvents (JP1).asm'):
 if (R/p).exists():table(p,'DLE_Index','        dc.w TTZ_Return-DLE_Index')
for p,t,lines in [('_inc/LevelHeaders.asm','LevelHeaders','        lhead 0,Nem_BBZ,0,0,Blk128_BBZ,bgm_World,palid_BBZ'),('_inc/DebugList.asm','DebugList','        dc.w @BBZ-DebugList'),('_inc/Start Location Array - Levels.asm','StartLocArray','        rept 4\n        dc.w 184,112\n        endr'),('_inc/Pattern Load Cues.asm','PLC_Levels','        dc.w PLC_BBZ2-ArtLoadCues,PLC_BBZ2-ArtLoadCues'),('_inc/Pattern Load Cues.asm','PLC_Animals','        dc.w PLC_GHZAnimals-ArtLoadCues'),('_inc/Palette Pointers.asm','Pal_Levels','ptr_Pal_World: palp Pal_BBZ,v_pal_dry,$40'),('_inc/AnimateLevelGfx.asm','AniArt_Index','        dc.w AniArt_None-AniArt_Index'),('_incObj/3A Got Through Card.asm','LevelOrder','        dc.w 0,0,0,0'),('sonic.asm','ColPointers','        dc.l Col_BBZ'),('sonic.asm','Level_Index','        rept 4\n        dc.l Level_BBZ,Regions_BBZ\n        endr'),('sonic.asm','ObjPos_Index','        rept 4\n        dc.w ObjPos_BBZ-ObjPos_Index,ObjPos_Null-ObjPos_Index\n        endr')]:table(p,t,lines)
# World is not Marina: use ordinary candidates (already >=CTTZ) and its own scenery.
for p,label,target in [('_inc/Botanic Base.asm','BBZ_AnimateEarly','World_AnimateEarly'),('_inc/Techno Tower.asm','TTZ_DrawBackground','BBZ_DrawBackground')]:
 after(p,label+':',f'\n        cmpi.b #id_WORLD,(v_zone).w\n        bne.s @notWorld\n        jmp ({target}).l\n@notWorld:')
for p,label,target in [('_inc/BBZ Coalesced Tile Row.asm','BBZ_StreamPackedRow','World_StreamPackedRow'),('_inc/BBZ Stream Tile Column.asm','BBZ_StreamTileColumn','World_StreamPackedColumn')]:after(p,label+':',f'\n        cmpi.b #id_WORLD,(v_zone).w\n        bne.s @notWorldStream\n        jmp ({target}).l\n@notWorldStream:')
after('sonic.asm','@islandCollisionsReady:','\n        cmpi.b #id_WORLD,(v_zone).w\n        bne.s @worldCollisionsReady\n        lea (World_Collisions).l,a0\n@worldCollisionsReady:')
after('sonic.asm','@islandLayoutsReady:','\n        cmpi.b #id_WORLD,(v_zone).w\n        bne.s @worldLayoutsReady\n        lea (World_Layouts).l,a3\n@worldLayoutsReady:')
after('sonic.asm','@islandPaletteTimeReady:','\n        cmpi.b #id_WORLD,(v_zone).w\n        bne.s @worldPaletteTimeReady\n        move.w (v_world_time).w,d0\n        andi.w #6,d0\n        add.w d0,d0\n        lea (World_Palettes).l,a0\n@worldPaletteTimeReady:')
after('sonic.asm','@islandAtlasReady:','\n        cmpi.b #id_WORLD,(v_zone).w\n        bne.s @worldAtlasReady\n        jsr (World_LoadAnimationAtlas).l\n@worldAtlasReady:')
# World music uses original time-of-day score, including restoration.
for p,label in [('sonic.asm','@levelMusicReady:'),('_incObj/Sonic Display.asm','@musicReady:')]:after(p,label,'\n        cmpi.b #id_WORLD,(v_zone).w\n        bne.s @worldMusicReady\n        jsr (World_GetMusic).l\n@worldMusicReady:')
# Dispatch new two-ID object format, preserving A2 and original empty-ID handling.
after('sonic.asm','        beq.w @empty\n', '''        cmpi.b #id_WORLD,(v_zone).w
        bne.s @notWorld
        cmpi.w #$60,d0
        blo.w @common
        cmpi.w #$61,d0
        bhi.w @common
        subi.w #$60,d0
        lsl.w #2,d0
        move.l a2,-(sp)
        lea (World_ObjectPointers).l,a2
        move.l (a2,d0.w),(a1)
        movea.l (sp)+,a2
        rts
@notWorld:
''')
after('_incObj/3A Got Through Card.asm','Got_NextLevel:\t; Routine $A','\n        jsr (World_OnLevelClear).l\n        tst.b d0\n        bne.w Got_Display2')
print('World core tables/selectors integrated')
