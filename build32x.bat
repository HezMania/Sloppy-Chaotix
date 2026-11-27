@echo off
setlocal
cd /d "%~dp0"
rem Preserve the published ROM/listing throughout this review-only RV0 build.
if defined SONIC_RV0_PRESERVED_BUILD goto rv0_build
set SONIC_RV0_PRESERVED_BUILD=1
python tools\preserve_primary_build_outputs.py -- cmd /d /c build32x.bat
exit /b %errorlevel%
:rv0_build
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
python tools\import_chaotix_boss_arenas.py
if errorlevel 1 exit /b 1
python tools\build_sonlvl_objects.py
if errorlevel 1 exit /b 1
rem Code executes only from the fixed 880000 window; banked 900000 is data.
python tools\build_32x_rv0_rom.py --refresh-archives --stem TEMPfolder/sonic-engine-rv0 >errors32x.txt 2>&1
if errorlevel 1 goto failed
python tools\test_rv0_asset_manifest.py --manifest TEMPfolder/sonic-engine-rv0-manifest.json --stage TEMPfolder/sonic-engine-rv0-assets.bin --rom TEMPfolder/sonic-engine-rv0.32x --output TEMPfolder/sonic-engine-rv0-resource-proof.json
if errorlevel 1 goto failed
echo Review candidate: TEMPfolder\sonic-engine-rv0.32x
echo Published sonic-engine.32x and sonic32x.lst remain unchanged.
exit /b 0
:failed
type errors32x.txt
exit /b 1
