from pathlib import Path
p=Path('TEMPfolder/mm_wall2_profile31.py');s=p.read_text();start=s.index(" if kind=='adjacent':");end=s.index(" stem=root/",start);s=s[:start]+''' if kind=='adjacent':
  old='        bra.s MM_FastWall1_Raw';assert body.count(old)==1;body=body.replace(old,'        cmpi.w #128,d1\\n        blo.w MM_BlankWallChunk\\n'+old)
  body+=\x27\x27\x27
MM_BlankWallChunk:
 cmpa.w #16,a3
 beq.s @step
 cmpa.w #-16,a3
 bne.w MM_FastWall1_Raw
@step:
 move.w d3,d0
 andi.w #$70,d0
 beq.w MM_FastWall1_Raw
 cmpi.w #$70,d0
 beq.w MM_FastWall1_Raw
 move.w a3,d0
 asr.w #3,d0
 adda.w d0,a1
 clr.w d4
 move.w d3,d0
 andi.w #15,d0
 moveq #31,d1
 sub.w d0,d1
 rts
\x27\x27\x27
''' +s[end:];s=s.replace('mm-wall2-','mm-wallblank-');Path('TEMPfolder/mm_wallblank_profile31.py').write_text(s)
