from pathlib import Path
r=Path.cwd();s=(r/'TEMPfolder/build-cttz-release1.bat').read_text().replace('cttz-release1','cttz-release3')
(r/'TEMPfolder/build-cttz-release3.bat').write_text(s)
