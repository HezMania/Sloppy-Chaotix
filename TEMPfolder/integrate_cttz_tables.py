exec((__import__('pathlib').Path.cwd()/'TEMPfolder/integrate_cttz.py').read_text().split("edit('Constants.asm'")[0])
edit('Constants.asm',[('bgm_CTTZ: equ $8A','bgm_CTTZ: equ $8B')])
for name in ('_inc/LevelSizeLoad & BgScrollSpeed.asm','_inc/LevelSizeLoad & BgScrollSpeed (JP1).asm'):
 edit(name,[('zonewarning LevelSizeArray,$30','rept 4\n        dc.w 4,0,$FC0,0,$1000,$60\n        endr\n        zonewarning LevelSizeArray,$30'),('zonewarning LoopTileNums,4','dc.b 0,0,0,0\n        zonewarning LoopTileNums,4'),('zonewarning BgScroll_Index,2','dc.w CTTZ_BgScrollEntry-BgScroll_Index\n        zonewarning BgScroll_Index,2')])
 p=r/name;s=p.read_bytes().decode('latin1');s+='\r\nCTTZ_BgScrollEntry:\r\n        jmp (CTTZ_Deform).l\r\n';p.write_bytes(s.encode('latin1'))
edit('_inc/LevelSizeLoad & BgScrollSpeed.asm',[('zonewarning BGScrollBlockSizes,8','dc.w 0,0,0,0\n        zonewarning BGScrollBlockSizes,8')])
edit('sonic.asm',[
 ('zonewarning Level_Index,32','rept 8\n        dc.l Level_Empty128\n        endr\n        zonewarning Level_Index,32'),
 ('zonewarning ObjPos_Index,$10','rept 4\n        dc.l ObjPos_Empty,ObjPos_Empty\n        endr\n        zonewarning ObjPos_Index,$10'),
 ('        include "_inc/AA Full Background High.asm"','        include "_inc/AA Full Background High.asm"\n        include "_inc/CTTZ Archive.asm"\n        include "_inc/CTTZ Scenery Archive.asm"\n        if Hybrid32X\nCTTZ_32XBank: incbin "32x/generated/cttz-object-bank-packed.bin"\n        endc'),
 ])
