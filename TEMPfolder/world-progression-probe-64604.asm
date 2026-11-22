 org $FFFFA300
 movem.l d0-d7/a0-a6,-(sp)
 move.w ($FFFFA382).w,d0
 movea.l ($FFFFA384).w,a1
 jsr (a1)
 move.w d0,($FFFFA388).w
 move.w ($FFFFFE02).w,($FFFFA38A).w
 clr.w ($FFFFFE02).w
 movem.l (sp)+,d0-d7/a0-a6
 move.l #$1B74C,(a0)
 move.b #1,($FFFFA380).w
 rts
