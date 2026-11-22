@echo off
setlocal
cd /d "%~dp0"

python tools\build_ring_loss_velocities.py
if errorlevel 1 exit /b 1
python tools\build_bbz_card_digits.py
if errorlevel 1 exit /b 1
python tools\build_bbz_zone_config.py
if errorlevel 1 exit /b 1
python tools\build_ssz_stage_config.py
if errorlevel 1 exit /b 1
python tools\build_aa_stage_config.py
if errorlevel 1 exit /b 1
python tools\build_mm_collision.py
if errorlevel 1 exit /b 1
python tools\build_mm_stage_config.py
if errorlevel 1 exit /b 1
python tools\build_cttz_stage_config.py
if errorlevel 1 exit /b 1
python tools\build_cttz_scenery.py
if errorlevel 1 exit /b 1
python tools\build_island_stage_config.py
if errorlevel 1 exit /b 1
python tools\build_island_scenery.py
if errorlevel 1 exit /b 1
python tools\build_world_stage_config.py
if errorlevel 1 exit /b 1
python tools\build_world_md_maps.py
if errorlevel 1 exit /b 1
python tools\build_world_scenery.py
if errorlevel 1 exit /b 1
python tools\build_world_archives.py
if errorlevel 1 exit /b 1
python tools\build_bbz_row_dictionary.py
if errorlevel 1 exit /b 1
python tools\build_transition_archives.py
if errorlevel 1 exit /b 1
python tools\build_mm_scenery.py
if errorlevel 1 exit /b 1
python tools\build_aa_full_background.py
if errorlevel 1 exit /b 1
python tools\build_aa_scenery.py
if errorlevel 1 exit /b 1
python tools\build_ssz_scenery.py
if errorlevel 1 exit /b 1
python tools\build_bbz_objects.py
if errorlevel 1 exit /b 1
python tools\build_32x_aa.py
if errorlevel 1 exit /b 1
python tools\build_32x_ssz.py
if errorlevel 1 exit /b 1
python tools\build_32x_cttz.py
if errorlevel 1 exit /b 1
python tools\build_32x_island.py
if errorlevel 1 exit /b 1
python tools\build_32x_world.py
if errorlevel 1 exit /b 1
python tools\build_sound.py
if errorlevel 1 goto soundfailed
python tools\build_mm_archive_packing.py
if errorlevel 1 exit /b 1
python tools\import_chaotix_boss_arenas.py
if errorlevel 1 exit /b 1
python tools\build_cb_layout.py --native
if errorlevel 1 exit /b 1
python tools\build_sonlvl_objects.py
if errorlevel 1 exit /b 1
python tools\build_sonlvl_objects.py
if errorlevel 1 exit /b 1
asm68k /k /p /o ae- sonic.asm,s1built.bin,,sonic.lst >errors.txt
if errorlevel 1 goto failed
findstr /B /C:"0 error(s)" errors.txt >NUL
if errorlevel 1 goto failed
if not exist s1built.bin goto failed
fixheadr.exe s1built.bin
if errorlevel 1 goto failed
exit /b 0

:failed
type errors.txt
exit /b 1

:soundfailed
echo Sound build failed. See sound\s3k\generated for diagnostics.
exit /b 1
