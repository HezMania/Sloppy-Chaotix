 org $FFFFA300
 movem.l d7/a0/a6,-(sp)
 lea 8(a0),a6
 jsr ($3A2ACC).l
 tst.b ($FFFF9CB6).w
 bne.s New
 jsr ($3A2B52).l
 clr.w 6(a6)
 jsr ($3AD896).l
 move.w #$110,6(a6)
 bra.s Done
New: jsr ($3AD896).l
Done: movem.l (sp)+,d7/a0/a6
 rts
