from pathlib import Path
p=Path('TEMPfolder/mm_wordpixels_profile31.py');s=p.read_text();s=s.replace("for kind in('wordpixels',):","for kind in('wordpixelsnative',):").replace("if kind=='wordpixels':","if kind=='wordpixelsnative':");a=s.index("asm=equ+f''' org $7F000");z=s.index(";stem.with_suffix('.asm').write_text(asm)",a)
s=s[:a]+'''asm=equ+f\x27\x27\x27 org $7F000
 jmp (MM_FindFloorDual).l
 jmp (MM_FindWallDual).l
 jmp (NativeLoadLayouts).l
\x27\x27\x27+w+src+f\x27\x27\x27
NativeLoadLayouts:
 movea.l (a3)+,a0
 lea (v_lvllayout).w,a1
 jsr (${t.address('MM_UnpackWords'):X}).l
 movea.l (a3),a0
 lea (v_loopregions).w,a1
 jsr (${t.address('MM_UnpackWords'):X}).l
 movem.l d0-d7/a0-a6,-(sp)
 lea ($FFFFBB40).w,a1
 move.w (v_lvllayout).w,d0
 add.w d0,d0
 move.w d0,(a1)+
 move.w (v_lvllayout+2).w,d0
 add.w d0,d0
 move.w d0,(a1)+
 move.w (v_lvllayout+2).w,d0
 lsl.w #7,d0
 move.w d0,(a1)+
 move.w (v_lvllayout+6).w,d0
 lsl.w #7,d0
 move.w d0,(a1)+
 lea ($FFFFBBC8).w,a2
 movea.l a2,a6
 move.w (v_lvllayout+4).w,d0
 add.w (v_lvllayout+6).w,d0
 lsl.w #6,d0
 adda.w d0,a6
 moveq #0,d7
plane:
 lea (v_lvllayout+8).w,a3
 adda.w d7,a3
 lea ($FFFFBB48).w,a4
 adda.w d7,a4
 move.w (v_lvllayout+4).w,d6
 tst.w d7
 beq.s planeHeight
 move.w (v_lvllayout+6).w,d6
planeHeight:
 moveq #0,d5
row:
 cmp.w d6,d5
 bhs.s nullRow
 move.w (a3),d0
 beq.s nullRow
 move.w a2,(a4)
 movea.w d0,a5
 moveq #31,d4
cell:
 moveq #0,d0
 move.b (a5)+,d0
 lsl.w #7,d0
 move.w d0,(a2)+
 dbf d4,cell
 bra.s nextRow
nullRow:
 move.w a6,(a4)
nextRow:
 addq.w #4,a3
 addq.w #4,a4
 addq.w #1,d5
 cmpi.w #32,d5
 blo.s row
 addq.w #2,d7
 cmpi.w #4,d7
 blo.s plane
 movea.l a6,a2
 suba.l a5,a5
 moveq #31,d4
vectorCell:
 moveq #0,d0
 move.b (a5)+,d0
 lsl.w #7,d0
 move.w d0,(a2)+
 dbf d4,vectorCell
 movem.l (sp)+,d0-d7/a0-a6
 rts
\x27\x27\x27''' +s[z:]
s=s.replace("struct.pack_into('>HI',b,t.address('MM_FindWallDual'),0x4ef9,0x7f006);","struct.pack_into('>HI',b,t.address('MM_FindWallDual'),0x4ef9,0x7f006);struct.pack_into('>HI',b,t.address('MM_LoadLayouts'),0x4ef9,0x7f00c);")
s=s.replace("t.core=lambda *a,**kw:cache(oldcore(*a,**kw))","t.core=oldcore").replace('mm-wordpixels-','mm-wordpixels-native-');Path('TEMPfolder/mm_wordpixels_native31.py').write_text(s)
