from pathlib import Path
p=Path('TEMPfolder/build-checkpoint-strip63.py');s=p.read_text().replace("z=z.replace('UnmaskedSourceReady:\\n'","z=z.replace('        mov.w #256,r1','        mov #1,r1\\n        shll8 r1').replace('UnmaskedSourceReady:\\n'");p.write_text(s)
