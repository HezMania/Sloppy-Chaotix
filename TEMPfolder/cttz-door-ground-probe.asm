 org $FFFFA300
 move.l d7,-(sp)
 move.w $14(a0),d2
 addi.w #19,d2
 move.w $10(a0),d3
 lea ($FFFFF768).w,a4
 clr.b (a4)
 movea.w #16,a3
 moveq #0,d6
 moveq #13,d5
 jsr ($21FD0).l
 move.w d1,($FFFFA3F0).w
 move.b ($FFFFF768).w,($FFFFA3F2).w
 move.l #$1B3DA,(a0)
 move.b #1,($FFFFF5C3).w
 move.l (sp)+,d7
 rts
