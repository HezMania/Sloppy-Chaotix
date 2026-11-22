 org $FFFFA300
 movem.l d7/a0/a6,-(sp)
 lea 8(a0),a6
 cmpi.w #$110,6(a6)
 bne.s Queue
 jsr ($3A2AC6).l
 tst.b ($FFFF9CB6).w
 bne.s Queue
 jsr ($3A2B4C).l
 clr.w 6(a6)
 jsr ($3AD890).l
 move.w #$110,6(a6)
 bra.s Done
Queue: jsr ($3AD890).l
Done: movem.l (sp)+,d7/a0/a6
 rts
