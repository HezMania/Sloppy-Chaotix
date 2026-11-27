 org $FFFFA300
 movem.l d0-d2/a1-a2,-(sp)
 move.w ($A1512A).l,($FFFFA402).w
 move.w ($A15128).l,($FFFFA404).w
 tst.w ($FFFFA400).w
 beq.s done
 clr.w ($FFFFA400).w
 lea ($FFFFA410).w,a1
 lea ($A15120).l,a2
 move.l (a1)+,(a2)+
 move.l (a1)+,(a2)+
 addq.l #4,a1
 addq.l #4,a2
 move.l (a1)+,(a2)+
 move.w ($FFFFA406).w,($A15128).l
 done: movem.l (sp)+,d0-d2/a1-a2
 rts
 org $FFFFA500
 tst.b ($FFFF7FFC).l
 bne.s publish_done
 movem.l d0-d7/a0-a4,-(sp)
 jmp ($880928).l
 publish_done:rts
 org $FFFFA550
 tst.b ($FFFF7FFC).l
 bne.s consume_done
 cmpi.b #12,($FFFFF600).w
 jmp ($8808B6).l
 consume_done:rts
