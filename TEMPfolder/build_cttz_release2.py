from pathlib import Path
r=Path.cwd();s=(r/'TEMPfolder/build-cttz-release1.bat').read_text().replace('cttz-release1','cttz-release2')
(r/'TEMPfolder/build-cttz-release2.bat').write_text(s)
