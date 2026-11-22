from pathlib import Path
p=Path('TEMPfolder/mm_wordcells_profile31.py');s=p.read_text();a=s.index("for kind in('base','wordcells'):");z=s.index(" stem=root/",a);s=s[:a]+'''for kind in('blankchunks',):
 w=wrappers;src=sensors
 for dimension,pos,adjust in(('Floor','d2','adda.w a3,a1'),('Wall','d3','move.w a3,d0\\n asr.w #3,d0\\n adda.w d0,a1')):
  prefix='MM_Fast'+dimension+'1';old='        bra.s '+prefix+'_Raw';assert src.count(old)==1;src=src.replace(old,'        cmpi.w #128,d1\\n        blo.w MM_Blank'+dimension+'Chunk\\n'+old)
  src+=f\x27\x27\x27
MM_Blank{dimension}Chunk:
 cmpa.w #16,a3
 beq.s @step
 cmpa.w #-16,a3
 bne.w {prefix}_Raw
@step:
 move.w {pos},d0
 andi.w #$70,d0
 beq.w {prefix}_Raw
 cmpi.w #$70,d0
 beq.w {prefix}_Raw
 {adjust}
 clr.w d4
 move.w {pos},d0
 andi.w #15,d0
 moveq #31,d1
 sub.w d0,d1
 rts
\x27\x27\x27
''' +s[z:]
# Source31stage load needs no newRAM/helper readiness guard.
a=s.index("asm=equ+f''' org $7F000");z=s.index(";stem.with_suffix('.asm').write_text(asm)",a);s=s[:a]+"asm=equ+' org $7F000\\n jmp (MM_FindFloorDual).l\\n jmp (MM_FindWallDual).l\\n'+w+src"+s[z:];s=s.replace('t.core=lambda *a,**kw:cache(oldcore(*a,**kw))','t.core=oldcore').replace('mm-wordcells-','mm-blankchunks-');Path('TEMPfolder/mm_blankchunks_profile31.py').write_text(s)
