exec((__import__('pathlib').Path.cwd()/'TEMPfolder/integrate_cttz.py').read_text().split("edit('Constants.asm'")[0])
edit('sonic.asm',[('        dc.l Level_Empty128','        dc.l Level_BBZ'),('        dc.l ObjPos_Empty,ObjPos_Empty','        dc.w ObjPos_BBZ-ObjPos_Index,ObjPos_Null-ObjPos_Index')])
edit('sound/s3k/rom.asm',[('Music8B = Music81','Music8B:\n        include "sound/s3k/music/Mus8B - CTTZ.asm"')])
edit('tools/build_sound.py',[('    # S1 $80 means hold','    from build_cttz_music import main as build_cttz_music\n    build_cttz_music()\n    # S1 $80 means hold')])
edit('tools/build_32x.py',[('    build_mm()','    build_mm()\n    from build_32x_cttz import main as build_cttz\n    build_cttz()')])
for name in ('build.bat','build32x.bat'):
 edit(name,[('python tools\\build_mm_stage_config.py\nif errorlevel 1 exit /b 1','python tools\\build_mm_stage_config.py\nif errorlevel 1 exit /b 1\npython tools\\build_cttz_stage_config.py\nif errorlevel 1 exit /b 1\npython tools\\build_cttz_scenery.py\nif errorlevel 1 exit /b 1\npython tools\\build_transition_archives.py\nif errorlevel 1 exit /b 1')])
