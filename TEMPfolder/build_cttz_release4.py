from pathlib import Path
r=Path.cwd();s=(r/'TEMPfolder/build-cttz-release1.bat').read_text().replace('cttz-release1','cttz-release4')
(r/'TEMPfolder/build-cttz-release4.bat').write_text(s)
