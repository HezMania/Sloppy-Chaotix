 org $FFFFA300
 move.l #$1F68E,(a0)
 movem.l d0-d3/d7/a0-a2,-(sp)
 lea ($FFFFD000).w,a1
 moveq #1,d7
actor:
 move.w #376,$10(a1)
 clr.w $12(a1)
 move.w #3920,$14(a1)
 cmpa.w #$D000,a1
 beq.s sameFoot
 addi.w #-4,$14(a1)
sameFoot:
 clr.w $16(a1)
 clr.l $18(a1)
 clr.w $1C(a1)
 move.b #2,$2A(a1)
 lea 1184(a1),a1
 dbf d7,actor
 lea ($FFFFF500).w,a1
 moveq #15,d7
ai:
 clr.l (a1)+
 dbf d7,ai
 lea ($FFFFCB00).w,a1
 lea ($FFFFA600).w,a2
 move.l #$1780F50,d0
 moveq #63,d7
history:
 move.l d0,(a1)+
 clr.l (a2)+
 dbf d7,history
 clr.w ($FFFFF7A8).w
 movem.l (sp)+,d0-d3/d7/a0-a2
 jmp ($1F68E).l
