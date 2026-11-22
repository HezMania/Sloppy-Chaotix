 org $95000
 move.w ($C00008).l,($FFFF7FF4).l
 jsr ($3AD872).l
 movem.l d0/a0,-(sp)
 movea.l ($FFFF7FF0).l,a0
 move.l a0,d0
 beq.s Done
 move.w ($FFFF7FF4).l,(a0)+
 move.w ($C00008).l,(a0)+
 move.w $12(a6),(a0)+
 move.w $24(a6),(a0)+
 cmpa.l #$FFFF7FD0,a0
 blo.s Save
 lea ($FFFF7C00).l,a0
Save:
 move.l a0,($FFFF7FF0).l
Done:
 movem.l (sp)+,d0/a0
 rts
