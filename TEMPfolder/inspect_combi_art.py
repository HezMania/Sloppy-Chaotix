import json,sys,struct
from pathlib import Path
sys.path.insert(0,'tools');from export_sonic_sprites import png
s=json.load(open('exports/World Entrance/sprites.json'));p=json.load(open('exports/World Entrance/palette-program-audit.json'))['states'][0]['words'];data=bytearray(320*100*4)
for bank in (88,90):
 for i,f in enumerate(s['banks'][str(bank)]):
  x=i*34;y=0 if bank==88 else 50
  for n,v in enumerate(bytes.fromhex(f['pixels'])):
   if not v:continue
   xx=x+n%f['width'];yy=y+n//f['width']
   if xx>=320 or yy>=100:continue
   c=p[v];r=c&31;g=(c>>5)&31;b=(c>>10)&31
   data[(yy*320+xx)*4:(yy*320+xx)*4+4]=bytes((r*255//31,g*255//31,b*255//31,255))
png(Path('TEMPfolder/combi-source-parts.png'),320,100,data)
