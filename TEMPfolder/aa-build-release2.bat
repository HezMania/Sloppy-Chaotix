@echo off
setlocal
cd /d "F:\SonLVL\Dissasemblies\Sonic Engine"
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
asm68k /k /p /o ae- sonic32x.asm,TEMPfolder\aa-release2.32x,,TEMPfolder\aa-release2.lst >TEMPfolder\aa-release2-errors.txt
if errorlevel 1 goto failed
findstr /B /C:"0 error(s)" TEMPfolder\aa-release2-errors.txt >NUL
if errorlevel 1 goto failed
fixheadr.exe TEMPfolder\aa-release2.32x
exit /b %errorlevel%
:failed
type TEMPfolder\aa-release2-errors.txt
exit /b 1
