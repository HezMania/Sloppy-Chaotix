from pathlib import Path
r=Path.cwd()
def edit(name,pairs):
 p=r/name;s=p.read_bytes().decode('latin1').replace('\r\n','\n')
 for old,new in pairs:
  if new in s:continue
  assert old in s,(name,old[:70]);s=s.replace(old,new)
 p.write_bytes(s.replace('\n','\r\n').encode('latin1'))
edit('Constants.asm',[('id_MM: equ 5','id_MM: equ 5\nid_CTZ: equ 6\nbgm_CTTZ: equ $8A')])
edit('Variables.asm',[('v_mm_menu_times: equ $FFFFFFD0','v_cttz_time: equ $FFFFFFD6\nv_cttz_menu_times: equ $FFFFFFD8 ; five M/D/E/N choices\nv_cttz_effects: equ v_bbz_effects\nv_cttz_scenery: equ v_ssz_scenery\nv_cttz_scrollstate: equ $FFFF9F20\nv_cttz_atlas_ready: equ v_aa_atlas_ready\n\nv_mm_menu_times: equ $FFFFFFD0')])
edit('_inc/SSZ Config.asm',[(f'SSZ_{name}:\n',f'SSZ_{name}:\n        cmpi.b #id_CTZ,(v_zone).w\n        beq.w CTTZ_{name}\n')for name in ('VariantOffset','GetHeader','LoadArt','GetObjectList')])
edit('_inc/Terrain128.asm',[('@ordinaryChunks:\n','@ordinaryChunks:\n        lea (v_128x128).l,a1\n        jmp (KosDec).l\n')])
edit('_inc/DeformLayers.asm',[('        dc.w MM_DeformEntry-Deform_Index','        dc.w MM_DeformEntry-Deform_Index\n        dc.w CTTZ_DeformEntry-Deform_Index'),('MM_DeformEntry:\n','CTTZ_DeformEntry:\n        jmp (CTTZ_Deform).l\nMM_DeformEntry:\n')])
edit('_inc/PaletteCycle.asm',[('        dc.w PCycle_MM-PCycle_Index','        dc.w PCycle_MM-PCycle_Index\n        dc.w PCycle_CTTZ-PCycle_Index'),('PCycle_MM:\n','PCycle_CTTZ:\n        jmp (CTTZ_PaletteCycle).l\nPCycle_MM:\n')])
edit('sonic.asm',[
 ('ZoneCount:\tequ 6','ZoneCount:\tequ 7'),
 ('ColPointers:\tdc.l Col_TTZ,Col_GHZ,Col_BBZ,Col_BBZ,Col_BBZ,Col_BBZ','ColPointers:\tdc.l Col_TTZ,Col_GHZ,Col_BBZ,Col_BBZ,Col_BBZ,Col_BBZ,Col_BBZ'),
 ('ColPointers2: dc.l Col_TTZ_Secondary,Col_GHZ,Col_BBZ_Secondary,Col_BBZ_Secondary,Col_BBZ_Secondary,Col_BBZ_Secondary','ColPointers2: dc.l Col_TTZ_Secondary,Col_GHZ,Col_BBZ_Secondary,Col_BBZ_Secondary,Col_BBZ_Secondary,Col_BBZ_Secondary,Col_BBZ_Secondary'),
 ('@aaCollisionsReady:\n','@aaCollisionsReady:\n        cmpi.b #id_CTZ,(v_zone).w\n        bne.s @cttzCollisionsReady\n        lea (CTTZ_Collisions).l,a0\n@cttzCollisionsReady:\n'),
 ('        cmpi.b #id_MM,(v_zone).w\n        beq.w @chunks','        cmpi.b #id_MM,(v_zone).w\n        bhs.w @chunks'),
 ('@aaLayoutsReady:\n','@aaLayoutsReady:\n        cmpi.b #id_CTZ,(v_zone).w\n        bne.s @cttzLayoutsReady\n        lea (CTTZ_Layouts).l,a3\n@cttzLayoutsReady:\n'),
 ('@rawPlanes:\n','@rawPlanes:\n        cmpi.b #id_SSZ,(v_zone).w\n        blo.s @rawLegacyPlanes\n        jsr (Transition_LoadLayouts).l\n        bra.s @planesLoaded\n@rawLegacyPlanes:\n'),
 ('@aaPaletteTimeReady:\n','@aaPaletteTimeReady:\n        cmpi.b #id_CTZ,(v_zone).w\n        bne.s @cttzPaletteTimeReady\n        move.w (v_cttz_time).w,d1\n        andi.w #6,d1\n        add.w d1,d1\n        andi.w #$FFF0,d0\n        add.w d1,d0\n        lea (CTTZ_Palettes).l,a0\n@cttzPaletteTimeReady:\n'),
 ('SetObjectID:\n','SetObjectID:\n        cmpi.b #id_CTZ,(v_zone).w\n        bne.s @common\n        cmpi.w #$60,d0\n        blo.s @common\n        cmpi.w #$71,d0\n        bhi.s @common\n        subi.w #$60,d0\n        lsl.w #2,d0\n        lea (CTTZ_ObjectPointers).l,a2\n        move.l (a2,d0.w),(a1)\n        rts\n@common:\n'),
 ('        include "_inc/MM Config.asm"','        include "_inc/MM Config.asm"\n        include "_inc/CTTZ Config.asm"\n        include "_inc/CTTZ Objects.asm"'),
 ('include "_inc/SSZ Archive.asm"','include "_inc/SSZ Compressed Archive.asm"'),
 ('include "_inc/AA Archive.asm"','include "_inc/AA Compressed Archive.asm"'),
 ])
