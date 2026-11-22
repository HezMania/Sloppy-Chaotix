 org $FFFFA300
 movem.l d0-d7/a0-a6,-(sp)
 moveq #1,d0
 jsr ($7F55E).l
 movem.l (sp)+,d0-d7/a0-a6
 clr.l (a0)
 rts
