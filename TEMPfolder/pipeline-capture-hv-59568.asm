 org $95000
 btst #2,1(a0)
 bne.s AlreadyCaptured
 movem.l d0-d1,-(sp)
 move.w 4(a0),d0
 cmp.w ($FFFF7FF8).l,d0
 beq.s SameTicket
 move.w d0,($FFFF7FF8).l
 move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,($FFFF7FF0).l
 move.w ($C00008).l,d0
 move.w d0,($FFFF7FF2).l
 move.w (sp)+,d0
 move.w (sp)+,ccr

SameTicket:
 movem.l (sp)+,d0-d1
 jsr ($95100).l
 move.w sr,-(sp)
 btst #2,1(a0)
 beq.s NoCapture
 move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,($FFFF7FF4).l
 move.w ($C00008).l,d0
 move.w d0,($FFFF7FF6).l
 move.w (sp)+,d0
 move.w (sp)+,ccr

NoCapture:
 move.w (sp)+,ccr
 rts
AlreadyCaptured:
 jmp ($95100).l
