 org $FFA400
 move.l #$1B778,(a0)
 movem.l d0-d7/a0-a6,-(sp)
 lea ($FFFFD000).w,a0
 lea ($FFE158).l,a1
 jsr ($23B30).l
 movem.l (sp)+,d0-d7/a0-a6
 rts
