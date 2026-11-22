 org $FFFFA300
 movem.l d0-d7/a0-a6,-(sp)
 moveq #0,d0
 jsr ($7F030).l
 movem.l (sp)+,d0-d7/a0-a6
 clr.l (a0)
 rts
