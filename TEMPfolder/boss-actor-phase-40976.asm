 org $95000
 move.w sr,-(sp)
 cmpa.l #$FFFFD4A0,a0
 beq.s measured
 move.w (sp)+,ccr
 movea.l d0,a1
 jmp (a1)
measured:
 move.w (sp)+,ccr
 move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,($FFFF7FF0).l
 move.w ($C00008).l,d0
 move.w d0,($FFFF7FF2).l
 move.w (sp)+,d0
 move.w (sp)+,ccr
 movea.l d0,a1
 jsr (a1)
 move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,($FFFF7FF4).l
 move.w ($C00008).l,d0
 move.w d0,($FFFF7FF6).l
 move.w (sp)+,d0
 move.w (sp)+,ccr
 rts
