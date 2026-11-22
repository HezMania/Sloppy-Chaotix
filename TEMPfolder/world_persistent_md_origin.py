from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text();a=s.index('World_SetMD:\n');b=s.index('\nWorld_Draw:',a);s=s[:a]+'''World_SetMD:
 ; S1 mapping DY is signed8bit. The two original224px curtains require
 ; a persistent render-origin shift: DisplaySprite queues this object pointer,
 ; so a temporary Y adjustment would be lost before BuildSprites reads it.
 sub.w $44(a0),obY(a0)
 add.w d0,d0
 lea (World_MD_YBias).l,a1
 move.w (a1,d0.w),d2
 btst #1,obRender(a0)
 beq.w @biasReady
 neg.w d2
@biasReady:
 move.w d2,$44(a0)
 add.w d2,obY(a0)
 add.w d0,d0
 lea (World_MD_Mappings).l,a1
 move.l (a1,d0.w),obMap(a0)
 move.w d1,obGfx(a0)
 move.b #0,obFrame(a0)
 bclr #6,obRender(a0)
 rts
'''+s[b:];a=s.index('World_DrawMD:\n');b=s.index('\nWorld_Display:',a);s=s[:a]+'''World_DrawMD:
 jmp (DisplaySprite).l
'''+s[b:];s=s.replace(' addq.w #4,obY(a0)\n tst.w obY(a0)\n bmi.w World_Draw',' addq.w #4,obY(a0)\n move.w obY(a0),d0\n cmp.w $44(a0),d0\n blt.w World_Draw',1);p.write_text(s)
