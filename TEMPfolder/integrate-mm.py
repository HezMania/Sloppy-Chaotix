from pathlib import Path

def edit(name, pairs):
 p=Path(name);s=p.read_bytes().decode('latin1').replace('\r\n','\n')
 for a,b in pairs:
  assert a in s,(name,a[:90]);s=s.replace(a,b)
 p.write_bytes(s.replace('\n','\r\n').encode('latin1'))
def before(name,marker,line):edit(name,[(marker,line+'\n'+marker)])
edit('Constants.asm',[('id_AA: equ 4','id_AA: equ 4\nid_MM: equ 5')])
edit('sonic.asm',[('ZoneCount:\tequ 5','ZoneCount:\tequ 6'),('bgm_TTZ,bgm_GHZ,bgm_BBZ,bgm_SSZ,bgm_AAOff','bgm_TTZ,bgm_GHZ,bgm_BBZ,bgm_SSZ,bgm_AAOff,bgm_MM'),('ColPointers:\tdc.l Col_TTZ,Col_GHZ,Col_BBZ,Col_BBZ,Col_BBZ','ColPointers:\tdc.l Col_TTZ,Col_GHZ,Col_BBZ,Col_BBZ,Col_BBZ,Col_BBZ'),('include "_inc/AA Objects.asm"','include "_inc/AA Objects.asm"\n        include "_inc/MM Config.asm"\n        include "_inc/MM Objects.asm"')])
# Extend each legacy zone table, preserving the special BBZ act5 trailers.
for name,marker,line in [
 ('_inc/AnimateLevelGfx.asm','zonewarning AniArt_Index,2','        dc.w AniArt_None-AniArt_Index'),
 ('_inc/DebugList.asm','zonewarning DebugList,2','        dc.w @BBZ-DebugList'),
 ('_inc/DynamicLevelEvents.asm','zonewarning DLE_Index,2','        dc.w TTZ_Return-DLE_Index'),
 ('_inc/LevelHeaders.asm','zonewarning LevelHeaders,$10','        lhead 0,Nem_BBZ,0,0,Blk128_BBZ,bgm_MM,palid_BBZ'),
 ('_inc/Palette Pointers.asm','zonewarning Pal_Levels,8','ptr_Pal_MM: palp Pal_BBZ,v_pal_dry,$40'),
 ('_inc/Pattern Load Cues.asm','zonewarning PLC_Levels,4','        dc.w PLC_BBZ2-ArtLoadCues,PLC_BBZ2-ArtLoadCues'),
 ('_inc/Pattern Load Cues.asm','zonewarning PLC_Animals,2','        dc.w PLC_GHZAnimals-ArtLoadCues'),
 ('_inc/PaletteCycle.asm','zonewarning PCycle_Index,2','        dc.w PCycle_MM-PCycle_Index'),
 ('_inc/Start Location Array - Levels.asm','zonewarning StartLocArray,$10','        rept 4\n        dc.w $F8,$C50\n        endr'),
 ('sonic.asm','zonewarning Level_Index,32','        rept 4\n        dc.l Level_BBZ,Regions_BBZ\n        endr'),
 ('sonic.asm','zonewarning ObjPos_Index,$10','        rept 4\n        dc.w ObjPos_BBZ-ObjPos_Index,ObjPos_Null-ObjPos_Index\n        endr')]:
 p=Path(name);s=p.read_bytes().decode('latin1').replace('\r\n','\n');pos=s.index(marker);pos=s.rfind('\n',0,pos)+1;s=s[:pos]+line+'\n'+s[pos:];p.write_bytes(s.replace('\n','\r\n').encode('latin1'))
for name in ('_inc/DeformLayers.asm','_inc/DeformLayers (JP1).asm'):
 before(name,'AA_DeformEntry:', 'MM_DeformEntry:\n        jmp (MM_Deform).l')
 edit(name,[('        dc.w AA_DeformEntry-Deform_Index','        dc.w AA_DeformEntry-Deform_Index\n        dc.w MM_DeformEntry-Deform_Index')])
for name in ('_inc/LevelSizeLoad & BgScrollSpeed.asm','_inc/LevelSizeLoad & BgScrollSpeed (JP1).asm'):
 for old,new in [('AA_Bounds','MM_Bounds'),('AA_Starts','MM_Starts')]:
  reg='a0' if old.endswith('Bounds') else 'a1'
  label='@aaBoundsReady:' if reg=='a0' else '@aaStartsReady:'
  before(name,label,f'        cmpi.b #id_MM,(v_zone).w\n        bne.s @mm{reg}Ready\n        lea ({new}).l,{reg}\n@mm{reg}Ready:')
  # Branch to the new selector instead of skipping it.
  edit(name,[(f'bne.s {label[:-1]}',f'bne.s @selectMM{reg}'),(f'        cmpi.b #id_MM,(v_zone).w',f'@selectMM{reg}:\n        cmpi.b #id_MM,(v_zone).w')])
 # Additional placeholder boundaries/loop flags, and MM deformation jump.
 s=Path(name).read_bytes().decode('latin1').replace('\r\n','\n')
 for marker,line in [('zonewarning LevelSizeArray,$30','        rept 4\n        dc.w 4,0,$EC0,0,$F00,$60\n        endr'),('zonewarning LoopTileNums,4','        dc.w 0,0'),('zonewarning BgScroll_Index,2','        dc.w MM_BgScrollEntry-BgScroll_Index')]:
  pos=s.index(marker);pos=s.rfind('\n',0,pos)+1;s=s[:pos]+line+'\n'+s[pos:]
 if 'zonewarning BGScrollBlockSizes,8' in s:
  pos=s.index('zonewarning BGScrollBlockSizes,8');pos=s.rfind('\n',0,pos)+1;s=s[:pos]+'        dc.w 0,0,0,0\n'+s[pos:]
 s=s.replace('AA_BgScrollEntry:', 'MM_BgScrollEntry:\n        jmp (MM_Deform).l\nAA_BgScrollEntry:')
 Path(name).write_bytes(s.replace('\n','\r\n').encode('latin1'))
before('_inc/PaletteCycle.asm','PCycle_AA:','PCycle_MM:\n        jmp (MM_PaletteCycle).l')
# MM selectors share the existing stage dispatcher ABI.
for label,target in [('SSZ_VariantOffset','MM_VariantOffset'),('SSZ_GetHeader','MM_GetHeader'),('SSZ_LoadArt','MM_LoadArt'),('SSZ_GetObjectList','MM_GetObjectList')]:
 edit('_inc/SSZ Config.asm',[(label+':',label+':\n        cmpi.b #id_MM,(v_zone).w\n        beq.w '+target)])
# MM early-animation and object-list dispatch.
for name,label,target in [('_inc/Botanic Base.asm','BBZ_AnimateEarly','MM_AnimateEarly'),('_inc/BBZ Object Loading.asm','BBZ_GetObjectList','MM_GetObjectList'),('_inc/BBZ Zone Objects.asm','BBZZ_ZoneExit','MM_Exit')]:
 edit(name,[(label+':',label+':\n        cmpi.b #id_MM,(v_zone).w\n        bne.s @notMarina\n        jmp ('+target+').l\n@notMarina:')])
edit('_inc/Techno Tower.asm',[('TTZ_DrawBackground:','TTZ_DrawBackground:\n        cmpi.b #id_MM,(v_zone).w\n        beq.w BBZ_DrawBackground')])
# Native block-copy is unnecessary: both row/column streamers consume compiled rows.
edit('sonic.asm',[('        lea\t(v_16x16).w,a1\t; RAM address for 16x16 mappings','        lea\t(v_16x16).w,a1\t; RAM address for 16x16 mappings')]) if False else None
edit('sonic.asm',[('\t\tlea\t(v_16x16).w,a1\t; RAM address for 16x16 mappings','\t\tlea\t(v_16x16).w,a1\t; RAM address for 16x16 mappings\n        cmpi.b #id_MM,(v_zone).w\n        beq.w @chunks')])
# Add MM to each selected array without touching AA-only power/palette behavior.
for marker,reg,table in [('@aaCollisionsReady:','a0','MM_Collisions'),('@aaLayoutsReady:','a3','MM_Layouts')]:
 edit('sonic.asm',[(f'        bne.s {marker[:-1]}',f'        bne.s @select{table}'),(marker,f'@select{table}:\n        cmpi.b #id_MM,(v_zone).w\n        bne.s {marker[:-1]}\n        lea ({table}).l,{reg}\n'+marker)])
# Palette time has an independent word.
edit('sonic.asm',[('        bne.s @aaPaletteTimeReady','        bne.s @selectMMPalette'),('@aaPaletteTimeReady:','@selectMMPalette:\n        cmpi.b #id_MM,(v_zone).w\n        bne.s @aaPaletteTimeReady\n        move.w (v_mm_time).w,d1\n        andi.w #6,d1\n        add.w d1,d1\n        andi.w #$FFF0,d0\n        add.w d1,d0\n        lea (MM_Palettes).l,a0\n@aaPaletteTimeReady:')])
# Invalidate shared atlas on both supported zones, initialize MM after camera/data.
edit('sonic.asm',[('bne.s @aaEarlyReady','blo.s @aaEarlyReady'),('bne.s @initialSceneryReady','blo.s @initialSceneryReady'),('@aaAtlasReady:','@aaAtlasReady:\n        cmpi.b #id_MM,(v_zone).w\n        bne.s @mmAtlasReady\n        jsr (MM_LoadAnimationAtlas).l\n@mmAtlasReady:')])
# Define MM menu storage outside active gameplay variables.
p=Path('Variables.asm');p.write_bytes(p.read_bytes()+b'\r\nv_mm_menu_times: equ $FFFFFFD0 ; five independent Marina Madness choices\r\n')
print('MM main selectors and zone tables integrated')
