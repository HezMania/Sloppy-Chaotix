 org $95000
W0:
 move.w sr,-(sp)
 move.w ($C00008).l,($FF7D50+0).l
 move.w (sp)+,sr
 jsr ($3AFCC8).l
 move.w sr,-(sp)
 move.w ($C00008).l,($FF7D52+0).l
 move.w (sp)+,sr
 rts
W1:
 move.w sr,-(sp)
 move.w ($C00008).l,($FF7D50+4).l
 move.w (sp)+,sr
 jsr ($3AFE76).l
 move.w sr,-(sp)
 move.w ($C00008).l,($FF7D52+4).l
 addq.w #1,($FF7D5C).l
 move.w (sp)+,sr
 rts
W2:
 move.w sr,-(sp)
 move.w ($C00008).l,($FF7D50+8).l
 move.w (sp)+,sr
 jsr ($3AFD2E).l
 move.w sr,-(sp)
 move.w ($C00008).l,($FF7D52+8).l
 move.l ($FF7D50).l,($FF7FF0).l
 move.l ($FF7D54).l,($FF7FF4).l
 move.l ($FF7D58).l,($FF7FF8).l
 move.w ($FF7D5C).l,($FF7FFE).l
 addq.w #1,($FF7FFC).l
 move.w (sp)+,sr
 rts
