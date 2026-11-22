 org $FFFFA300
 movem.l d0-d7/a0-a6,-(sp)
 lea ($FFFFA380).w,a0
 move.w (a0)+,d4
 move.w (a0)+,d5
 move.w (a0)+,d6
 move.w (a0)+,d2
 movea.w (a0)+,a4
 movea.l (a0),a1
 lea ($FFFFA390).w,a3
 jsr (a1)
 movem.l (sp)+,d0-d7/a0-a6
 move.l #$1B882,(a0)
 move.b #1,($FFFFF5C3).w
 rts
