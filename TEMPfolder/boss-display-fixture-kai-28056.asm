 org $FFFFA300
 movem.l d7/a6,-(sp)
 tst.b ($FFFF9CB5).w
 beq.s fixtureQueue
 clr.b ($FFFF9CB5).w
 jsr ($3ADD86).l
fixtureQueue: lea 8(a0),a6
 jsr ($3AD860).l
 movem.l (sp)+,d7/a6
 rts
