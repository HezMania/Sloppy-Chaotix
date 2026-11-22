from pathlib import Path
r=Path.cwd();s=(r/'TEMPfolder/build-cttz-release1.bat').read_text().replace('cttz-release1','cttz-release5')
(r/'TEMPfolder/build-cttz-release5.bat').write_text(s)
