 org $FFA400
 movem.l d0-d7/a0-a6,-(sp)
 move.l #$1B962,(a0)
 movea.w ($FFFFA3F0).w,a0
 jsr ($2D494).l
 addq.w #1,($FFFFA3F2).w
 movem.l (sp)+,d0-d7/a0-a6
 rts
