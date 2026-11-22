 org $95000
W0:
 move.w sr,-(sp)
 move.w ($C00008).l,($FF7FF0+0).l
 move.w (sp)+,sr
 jsr ($3AFCC8).l
 move.w sr,-(sp)
 move.w ($C00008).l,($FF7FF2+0).l
 move.w (sp)+,sr
 rts
W1:
 move.w sr,-(sp)
 move.w ($C00008).l,($FF7FF0+4).l
 move.w (sp)+,sr
 jsr ($3AFE40).l
 move.w sr,-(sp)
 move.w ($C00008).l,($FF7FF2+4).l
 addq.w #1,($FF7FFE).l
 move.w (sp)+,sr
 rts
W2:
 move.w sr,-(sp)
 move.w ($C00008).l,($FF7FF0+8).l
 move.w (sp)+,sr
 jsr ($3AFD20).l
 move.w sr,-(sp)
 move.w ($C00008).l,($FF7FF2+8).l
 addq.w #1,($FF7FFC).l
 move.w (sp)+,sr
 rts
