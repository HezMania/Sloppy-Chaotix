from pathlib import Path
R=Path.cwd()
def edit(name,old,new):
 p=R/name;b=p.read_bytes();cr=b'\r\n' in b;s=b.decode('latin1').replace('\r\n','\n');assert old in s,(name,old[:90]);s=s.replace(old,new,1);p.write_bytes(s.replace('\n','\r\n' if cr else '\n').encode('latin1'))
edit('sonic.asm','ptr_GM_Level:\n        jsr (World_ApplyPending).l\tbra.w\tGM_Level\t; Normal Level ($0C)','ptr_GM_Level:\tbra.w\tGM_Level\t; Normal Level ($0C)')
edit('sonic.asm','\nGM_Level:\n','\nGM_Level:\n        jsr (World_ApplyPending).l\n')
for p in ('_inc/LevelSizeLoad & BgScrollSpeed.asm','_inc/LevelSizeLoad & BgScrollSpeed (JP1).asm'):
 edit(p,'\nSetScreen:\n','\n        jsr (World_ApplyReturnSpawn).l\nSetScreen:\n')
edit('sonic.asm','Sonic_Control:\t; Routine 2\n','Sonic_Control:\t; Routine 2\n        cmpi.b #id_WORLD,(v_zone).w\n        bne.s @worldDebugReady\n        tst.w (v_bbz_effects+8).w\n        bne.s loc_12C58\n@worldDebugReady:\n')
edit('_inc/World Hub.asm',' eor.b (v_fg_xblock).w,d3',' move.b (v_fg_xblock).w,d4\n eor.b d4,d3')
edit('_inc/World Hub.asm',' eor.b (v_fg_yblock).w,d3',' move.b (v_fg_yblock).w,d4\n eor.b d4,d3')
edit('32x/objects68k.asm','        cmpi.l #Map_IslandObjects,d0','        cmpi.l #Map_WorldObjects,d0\n        beq.w Mars_WorldObjectModel\n        cmpi.l #Map_IslandObjects,d0')
edit('32x/objects68k.asm','        include "32x/island-models68k.asm"','        include "32x/island-models68k.asm"\n        include "32x/world-queue68k.asm"\n        include "32x/world-models68k.asm"')
edit('tools/test_cttz_terrain.py',"path.name.startswith('Island')", "path.name.startswith(('Island','World'))")
edit('tools/build_32x.py',"    (OUT/'ttz-palette.bin').write_bytes(struct.pack('>256H',*cram))", "    (OUT/'ttz-palette.bin').write_bytes(struct.pack('>256H',*cram))\n    from build_32x_world import main as build_world\n    build_world()")
# New archive placement stays inside the existing fixed 4 MB image.
edit('sonic.asm','        include "_inc/Island Config.asm"','        include "_inc/World Archive Low.asm"\n        include "_inc/Island Config.asm"')
edit('sonic.asm','        include "_inc/BBZ Dictionary Stream.asm"','        include "_inc/BBZ Dictionary Stream.asm"\n        include "_inc/World Config.asm"\n        include "_inc/World Archive High.asm"\n        include "_inc/World Scenery Archive.asm"\n        if Hybrid32X\n        align 4,0\nWorld_32XBank: incbin "32x/generated/world-object-bank-packed.bin"\n        endc')
edit('sonic.asm','        include "_inc/MM Packed 6.asm"','        include "_inc/MM Packed 6.asm"\n        include "_inc/World Objects.asm"\n        include "_inc/World Hub.asm"')
for f in ('build.bat','build32x.bat'):
 edit(f,'python tools\\build_transition_archives.py','python tools\\build_world_stage_config.py\nif errorlevel 1 exit /b 1\npython tools\\build_world_md_maps.py\nif errorlevel 1 exit /b 1\npython tools\\build_world_scenery.py\nif errorlevel 1 exit /b 1\npython tools\\build_world_archives.py\nif errorlevel 1 exit /b 1\npython tools\\build_bbz_row_dictionary.py\nif errorlevel 1 exit /b 1\npython tools\\build_transition_archives.py')
edit('build.bat','python tools\\build_sound.py','python tools\\build_32x_world.py\nif errorlevel 1 exit /b 1\npython tools\\build_sound.py')
