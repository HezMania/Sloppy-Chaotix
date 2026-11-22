 org $FFFFA300
 movem.l d7/a6,-(sp)
 move.b ($FFFF9CB7).w,($FFFFFE05).w
 jsr ($154E58).l
 movem.l (sp)+,d7/a6
 rts
