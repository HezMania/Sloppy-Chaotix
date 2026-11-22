from pathlib import Path
R=Path.cwd()
def edit(path,old,new,count=1):
 p=R/path;b=p.read_bytes();old=old.replace('\n','\r\n').encode('latin1');new=new.replace('\n','\r\n').encode('latin1');assert b.count(old)>=count,(path,old[:100],b.count(old));p.write_bytes(b.replace(old,new,count))
def after(path,old,new):edit(path,old,old+new)
after('Constants.asm','id_CTZ: equ 6','\nid_ISL: equ 7\nbgm_ISL: equ bgm_BBZ')
edit('sonic.asm','ZoneCount:\tequ 7','ZoneCount:\tequ 8')
after('Variables.asm','v_cttz_time: equ $FFFFFFD6','\nv_island_time: equ $FFFFFFDE ; fixed original opening scene time\nv_island_scrollstate: equ $FFFF9F20 ; zone7 exclusive192bytes\nv_island_registry: equ $FFFF9FE0 ; zone7 sixteen receiver pointers\nv_island_effects: equ v_bbz_effects\nv_island_scenery: equ v_ssz_scenery\nv_island_atlas_ready: equ v_aa_atlas_ready')
after('sonic.asm','        move.w #2,(v_cttz_time).w','\n        move.w #2,(v_island_time).w')
edit('sonic.asm','bgm_AAOff,bgm_MM,bgm_CTTZ','bgm_AAOff,bgm_MM,bgm_CTTZ,bgm_ISL',2)
# All native transition selectors share SSZ's long-pointer ABI.
for routine in ('VariantOffset','GetHeader','LoadArt','GetObjectList'):
 old=f'SSZ_{routine}:\n'
 new=old+f'        cmpi.b #id_ISL,(v_zone).w\n        bne.s @notIsland\n        jmp (Island_{routine}).l\n@notIsland:\n'
 edit('_inc/SSZ Config.asm',old,new)
for filename in ('_inc/DeformLayers.asm','_inc/DeformLayers (JP1).asm'):
 after(filename,'        dc.w CTTZ_DeformEntry-Deform_Index','\n        dc.w Island_DeformEntry-Deform_Index')
 after(filename,'CTTZ_DeformEntry:\n        jmp (CTTZ_Deform).l','\nIsland_DeformEntry:\n        jmp (Island_Deform).l')
for filename in ('_inc/LevelSizeLoad & BgScrollSpeed.asm','_inc/LevelSizeLoad & BgScrollSpeed (JP1).asm'):
 for label,table,reg in (('Bounds','Bounds','a0'),('Starts','Starts','a1')):
  after(filename,f'@cttz{label}Ready:',f'\n        cmpi.b #id_ISL,(v_zone).w\n        bne.s @island{label}Ready\n        lea (Island_{table}).l,{reg}\n@island{label}Ready:')
 after(filename,'dc.w CTTZ_BgScrollEntry-BgScroll_Index','\n        dc.w Island_BgScrollEntry-BgScroll_Index')
 after(filename,'CTTZ_BgScrollEntry:\n        jmp (CTTZ_Deform).l','\nIsland_BgScrollEntry:\n        jmp (Island_Deform).l')
after('_inc/PaletteCycle.asm','        dc.w PCycle_CTTZ-PCycle_Index','\n        dc.w PCycle_Island-PCycle_Index')
after('_inc/PaletteCycle.asm','PCycle_CTTZ:\n        jmp (CTTZ_PaletteCycle).l','\nPCycle_Island:\n        jmp (Island_PaletteCycle).l')
for filename in ('_inc/DynamicLevelEvents.asm','_inc/DynamicLevelEvents (JP1).asm'):
 p=R/filename
 if p.exists():edit(filename,'        zonewarning DLE_Index,2','        dc.w TTZ_Return-DLE_Index\n        zonewarning DLE_Index,2')
# Candidate builder must not run Marina's zone-private cache in Island.
edit('_incObj/sub BuildCollisionCandidates.asm','        beq.w BuildCollisionCandidatesNormal','        bhs.w BuildCollisionCandidatesNormal')
for fn,label,target in [('_inc/Botanic Base.asm','BBZ_AnimateEarly','Island_AnimateEarly'),('_inc/Botanic Base.asm','BBZSpring','IslandSpring'),('_inc/BBZ Zone Objects.asm','BBZZ_ZoneExit','Island_Exit')]:
 after(fn,label+':',f'\n        cmpi.b #id_ISL,(v_zone).w\n        bne.s @notIsland\n        jmp ({target}).l\n@notIsland:')
after('_inc/Techno Tower.asm','TTZ_DrawBackground:','\n        cmpi.b #id_ISL,(v_zone).w\n        beq.w BBZ_DrawBackground')
# Reuse the exact packed native terrain loader; chunks and rows are resident.
after('sonic.asm','@cttzCollisionsReady:','\n        cmpi.b #id_ISL,(v_zone).w\n        bne.s @islandCollisionsReady\n        lea (Island_Collisions).l,a0\n@islandCollisionsReady:')
after('sonic.asm','@cttzLayoutsReady:','\n        cmpi.b #id_ISL,(v_zone).w\n        bne.s @islandLayoutsReady\n        lea (Island_Layouts).l,a3\n@islandLayoutsReady:')
after('sonic.asm','@cttzPaletteTimeReady:','\n        cmpi.b #id_ISL,(v_zone).w\n        bne.s @islandPaletteTimeReady\n        move.w (v_island_time).w,d1\n        andi.w #6,d1\n        add.w d1,d1\n        andi.w #$FFF0,d0\n        add.w d1,d0\n        lea (Island_Palettes).l,a0\n@islandPaletteTimeReady:')
after('sonic.asm','@cttzAtlasReady:','\n        cmpi.b #id_ISL,(v_zone).w\n        bne.s @islandAtlasReady\n        jsr (Island_LoadAnimationAtlas).l\n@islandAtlasReady:')
# Near stream selection occurs in each row/column variant.
for filename in ('_inc/BBZ Stream Tile Row.asm','_inc/BBZ Stream Tile Column.asm','_inc/BBZ Coalesced Tile Row.asm'):
 after(filename,'@cttzRowSetReady:','\n        cmpi.b #id_ISL,(v_zone).w\n        bne.s @islandRowSetReady\n        jsr (Island_VariantOffset).l\n        lea (Island_RowSets).l,a2\n@islandRowSetReady:')
print('Island base integration complete')
