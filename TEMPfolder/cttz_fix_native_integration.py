from pathlib import Path
r=Path.cwd()
def edit(name,pairs):
 p=r/name;s=p.read_bytes().decode('latin1').replace('\r\n','\n')
 for old,new in pairs:
  assert old in s,(name,old);s=s.replace(old,new)
 p.write_bytes(s.replace('\n','\r\n').encode('latin1'))
edit('sonic.asm',[
 ('        include "_inc/MM Config.asm"\n        include "_inc/CTTZ Config.asm"\n        include "_inc/CTTZ Objects.asm"','        include "_inc/MM Config.asm"'),
 ('dc.l Level_Empty128','dc.l Level_BBZ'),
 ('dc.l ObjPos_Empty,ObjPos_Empty','dc.w ObjPos_BBZ-ObjPos_Index,ObjPos_Null-ObjPos_Index'),
 ('blo.s @sszCollisionReady','blo.w @sszCollisionReady'),
 ('blo.s @sszPaletteDone','blo.w @sszPaletteDone')])
edit('_inc/Crackers Frontend.asm',[('blo.s @existing','blo.w @existing')])
for name in ('_inc/LevelSizeLoad & BgScrollSpeed (JP1).asm','_inc/LevelSizeLoad & BgScrollSpeed.asm'):
 edit(name,[('blo.s @boundsReady','blo.w @boundsReady')])
