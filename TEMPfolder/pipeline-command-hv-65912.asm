 org $95000
 cmpi.w #$6025,d0
 bne.s BeforeDone
 move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,($FFFF7FF0).l
 move.w ($C00008).l,d0
 move.w d0,($FFFF7FF2).l
 addq.l #1,($FFFF7FFC).l
 move.w (sp)+,d0
 move.w (sp)+,ccr

BeforeDone:
 jsr ($95100).l
 move.w sr,-(sp)
 cmpi.w #$6025,d0
 bne.s AfterDone
 move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,($FFFF7FF4).l
 move.w ($C00008).l,d0
 move.w d0,($FFFF7FF6).l

 move.w (sp)+,d0
 move.w (sp)+,ccr

AfterDone:
 move.w (sp)+,ccr
 rts
