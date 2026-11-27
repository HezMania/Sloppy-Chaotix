 org $FFFFA300
 movem.l d0-d7/a0-a6,-(sp)
 tst.b ($FFFF9CB6).w
 beq.s done
 clr.b ($FFFF9CB6).w
 lea 8(a0),a6
 moveq #34,d2
 moveq #0,d3
 jsr ($3ADD4C).l
done: movem.l (sp)+,d0-d7/a0-a6
 rts
