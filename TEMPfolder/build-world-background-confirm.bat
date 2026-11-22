@echo off
setlocal
cd /d "%~dp0.."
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
python tools\build_sound.py
if errorlevel 1 exit /b 1
python tools\build_32x.py
if errorlevel 1 exit /b 1
python tools\build_mm_archive_packing.py
if errorlevel 1 exit /b 1
python tools\build_sonlvl_objects.py
if errorlevel 1 exit /b 1
asm68k /k /p /o ae- sonic32x.asm,TEMPfolder\world-background-confirm.32x,,TEMPfolder\world-background-confirm.lst >TEMPfolder\world-background-confirm-errors.txt
if errorlevel 1 goto failed
findstr /B /C:"0 error(s)" TEMPfolder\world-background-confirm-errors.txt >NUL
if errorlevel 1 goto failed
fixheadr.exe TEMPfolder\world-background-confirm.32x
exit /b %errorlevel%
:failed
type TEMPfolder\world-background-confirm-errors.txt
exit /b 1








