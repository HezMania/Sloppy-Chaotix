 org $95000
ReadyStamp:
 move.l #$FFFFFFFF,$34(a0)
 move.l #$FFFFFFFF,$38(a0)
 move.l #$FFFFFFFF,$3C(a0)
 move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,$30(a0)
 move.w ($C00008).l,d0
 move.w d0,$32(a0)
 move.w (sp)+,d0
 move.w (sp)+,ccr
 dc.b $00,$68,$00,$08,$00,$00,$42,$B9,$FF,$FF,$7B,$8A
 jmp ($3B080C).l
MDStamp:
 move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,$3C(a0)
 move.w ($C00008).l,d0
 move.w d0,$3E(a0)
 move.w (sp)+,d0
 move.w (sp)+,ccr
 ori.w #$10,(a0)
 rts
ArmStamp:
 move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,$34(a0)
 move.w ($C00008).l,d0
 move.w d0,$36(a0)
 move.w (sp)+,d0
 move.w (sp)+,ccr
 jsr ($3B056C).l
 dc.b $4A,$79,$FF,$FF,$7B,$AC
 jmp ($3B06E4).l
CommitStamp:
 move.w sr,-(sp)
 move.w d0,-(sp)
 move.w ($FFFFFE0E).w,d0
 move.w d0,$38(a0)
 move.w ($C00008).l,d0
 move.w d0,$3A(a0)
 move.w (sp)+,d0
 move.w (sp)+,ccr
 jmp ($3AFE3A).l
