 org $95000
 movem.l d0-d1/a0,-(sp)
 moveq #0,d1
 move.b ($FFFFFE05).w,d1
 andi.w #31,d1
 lsl.w #3,d1
 lea ($FFFFA400).w,a0
 adda.w d1,a0
 move.w ($C00008).l,2(a0)
 jsr ($8D2).l
 move.w ($C00008).l,4(a0)
 move.w ($FFFFF59E).w,6(a0)
 movem.l (sp)+,d0-d1/a0
 rts
 org $95080
 jsr ($3A09E4).l
 movem.l d0-d1/a0,-(sp)
 moveq #0,d1
 move.b ($FFFFFE05).w,d1
 andi.w #31,d1
 lsl.w #3,d1
 lea ($FFFFA400).w,a0
 adda.w d1,a0
 move.w ($C00008).l,(a0)
 movem.l (sp)+,d0-d1/a0
 rts
