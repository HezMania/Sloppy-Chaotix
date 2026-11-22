 org $FFFFA300
 movem.l d7/a6,-(sp)
 lea 8(a0),a6
 jsr ($3AD8A0).l
done: movem.l (sp)+,d7/a6
 rts
