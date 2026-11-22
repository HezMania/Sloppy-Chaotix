 org $95000
 move.w sr,-(sp)
 cmpi.w #$110,14(a0)
 beq.s measured
 move.w (sp)+,ccr
 jmp trampoline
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
 jsr trampoline
 move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,($FFFF7FF4).l
 move.w ($C00008).l,d0
 move.w d0,($FFFF7FF6).l
 move.w (sp)+,d0
 move.w (sp)+,ccr
 rts
trampoline:
 dc.b $48,$E7,$01,$82,$4D,$E8,$00,$08
 jmp ($3A08FA).l

