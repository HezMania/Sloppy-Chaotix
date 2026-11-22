from pathlib import Path
r=Path.cwd();s=(r/'build.bat').read_text().replace('cd /d "%~dp0"',f'cd /d "{r}"').replace('s1built.bin','TEMPfolder\\cttz-native5.bin').replace('sonic.lst','TEMPfolder\\cttz-native5.lst').replace('errors.txt','TEMPfolder\\cttz-native5-errors.txt')
(r/'TEMPfolder/build-cttz-native5.bat').write_text(s)
