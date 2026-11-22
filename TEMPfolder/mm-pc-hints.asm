 org $7F000
 movem.l d0/a0,-(sp)
 move.l 10(sp),d0
 lsr.l #7,d0
 andi.w #$7FE,d0
 lea ($FF6C00).l,a0
 addq.w #1,(a0,d0.w)
 movem.l (sp)+,d0/a0
 rte
 org $7F060
 move.w #$8014,($C00004).l
 jsr ($898).l
 jmp ($10B38).l
