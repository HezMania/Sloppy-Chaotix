 org $FFF5C0
 move.l #$1B072,(a0)
 move.w sr,-(sp)
 ori.w #$700,sr
 movem.l d0-d7/a0-a6,-(sp)
 jsr ($16914).l
 movem.l (sp)+,d0-d7/a0-a6
 move.w (sp)+,sr
 rts
