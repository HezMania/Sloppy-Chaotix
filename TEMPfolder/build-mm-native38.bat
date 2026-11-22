@echo off
cd /d "F:\SonLVL\Dissasemblies\Sonic Engine"
asm68k /k /p /o ae- sonic.asm,TEMPfolder\mm-native38.bin,,TEMPfolder\mm-native38.lst >TEMPfolder\mm-native38-errors.txt
if errorlevel 1 exit /b 1
findstr /B /C:"0 error(s)" TEMPfolder\mm-native38-errors.txt >NUL
if errorlevel 1 exit /b 1
fixheadr.exe TEMPfolder\mm-native38.bin
