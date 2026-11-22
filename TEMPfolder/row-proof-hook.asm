 org $FF9D00
 move.w sr,-(sp)
 ori.w #$700,sr
 move.w ($FFFFF5C0).w,d4
 move.w ($FFFFF5C2).w,d5
 move.w ($FFFFF5C4).w,d6
 move.w ($FFFFF5C6).w,d2
 lea ($FFFFF5C8).w,a3
 movea.w ($FFFFF5CE).w,a4
 jsr ($1C9F4).l
 move.l #$1B7DA,(a0)
 move.w (sp)+,sr
 rts
