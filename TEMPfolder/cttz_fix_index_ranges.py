exec((__import__('pathlib').Path.cwd()/'TEMPfolder/cttz_fix_native_integration.py').read_text().split("edit('sonic.asm'")[0])
edit('sonic.asm',[('        move.l ColPointers2(pc,d0.w),(v_collindex2).w','        lea (ColPointers2).l,a0\n        move.l (a0,d0.w),(v_collindex2).w')])
for name in ('_inc/LevelSizeLoad & BgScrollSpeed (JP1).asm','_inc/LevelSizeLoad & BgScrollSpeed.asm'):
 edit(name,[('lea\tLevelSizeArray(pc,d0.w),a0','lea (LevelSizeArray).l,a0\n        adda.w d0,a0')])
