 org $FFFFA300
 movem.l d7/a6,-(sp)
 tst.b ($FFFF9CB5).w
 beq.s fixtureQueue
 clr.b ($FFFF9CB5).w
 jsr ($3ADE26).l
fixtureQueue: lea 8(a0),a6
 moveq #0,d3
 jsr ($3AC178).l
 movem.l (sp)+,d7/a6
 rts
