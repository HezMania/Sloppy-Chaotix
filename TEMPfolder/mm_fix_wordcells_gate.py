from pathlib import Path
p=Path('TEMPfolder/mm_wordcells_profile31.py');s=p.read_text();s=s.replace(' return c\nfor kind',' c.word(0xa3ec,0x4d4d)\n return c\nfor kind');s=s.replace("asm=equ+' org $7F000\\n jmp (MM_FindFloorDual).l\\n jmp (MM_FindWallDual).l\\n'+w+src", "asm=equ+f''' org $7F000\n jmp (GateFloor).l\n jmp (GateWall).l\nGateFloor:\n cmpi.w #$4D4D,($FFFFA3EC).w\n beq.s MM_FindFloorDual\n jmp (${t.address('MM_FindFloorDualReference'):X}).l\nGateWall:\n cmpi.w #$4D4D,($FFFFA3EC).w\n beq.w MM_FindWallDual\n jmp (${t.address('MM_FindWallDualReference'):X}).l\n'''+w+src")
s=s.replace("t.core=(lambda *a,**kw:cache(oldcore(*a,**kw)))if kind=='wordcells'else oldcore", "t.core=lambda *a,**kw:cache(oldcore(*a,**kw))")
p.write_text(s)
