from pathlib import Path
r=Path.cwd();s=(r/'build32x.bat').read_text()
s=s.replace('cd /d "%~dp0"',f'cd /d "{r}"').replace('sonic-engine.32x','TEMPfolder\\cttz-release1.32x').replace('sonic32x.lst','TEMPfolder\\cttz-release1.lst').replace('errors32x.txt','TEMPfolder\\cttz-release1-errors.txt')
(r/'TEMPfolder/build-cttz-release1.bat').write_text(s)
