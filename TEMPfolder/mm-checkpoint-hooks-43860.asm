 org $7FC00
AtlasHook:
 jsr ($2A62E).l
 movem.l d0-d7/a0-a6,-(sp)
 lea ($FFFFFB80).w,a0
 lea ($FFFFA800).w,a1
 moveq #31,d0
copyPal:
 move.l (a0)+,(a1)+
 dbf d0,copyPal
 lea ($FFFF9F20).w,a0
 moveq #7,d0
copyMotion:
 move.l (a0)+,(a1)+
 dbf d0,copyMotion
 move.w ($FFFFFF8E).w,($FFFFA8A0).w
 move.w ($FFFFF708).w,($FFFFA8A2).w
 move.w ($FFFFF70C).w,($FFFFA8A4).w
 move.b #1,($FFFFA8A6).w
 movem.l (sp)+,d0-d7/a0-a6
 rts
 org $7FD80
VBlankHook:
 jsr ($7FF00).l
 tst.b ($FFFFF5C3).w
 beq.s done
 clr.b ($FFFFF5C3).w
 lea ($FFFFF2B0).w,a0
 jsr ($22598).l
 move.b #1,($FFFFA8A7).w
done:
 rts
