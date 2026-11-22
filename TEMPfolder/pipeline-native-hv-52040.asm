 org $95000
Begin:
 move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,($FFFF7FF0).l
 move.w ($C00008).l,d0
 move.w d0,($FFFF7FF2).l
 move.w (sp)+,d0
 move.w (sp)+,ccr
 jmp ($3B0964).l
Seal:
 move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,($FFFF7FF4).l
 move.w ($C00008).l,d0
 move.w d0,($FFFF7FF6).l
 move.w (sp)+,d0
 move.w (sp)+,ccr
 jmp ($3B064C).l
End:
 move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,($FFFF7FF8).l
 move.w ($C00008).l,d0
 move.w d0,($FFFF7FFA).l
 move.w (sp)+,d0
 move.w (sp)+,ccr
 jsr ($3B09F2).l
 move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,($FFFF7FFC).l
 move.w ($C00008).l,d0
 move.w d0,($FFFF7FFE).l
 move.w (sp)+,d0
 move.w (sp)+,ccr
 rts
