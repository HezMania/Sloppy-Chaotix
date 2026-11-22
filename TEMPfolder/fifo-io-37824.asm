 org $FFFFA680
 lea ($FFFFA700).w,a0
 lea ($A15120).l,a1
 move.l (a0)+,(a1)+
 move.l (a0)+,(a1)+
 addq.w #4,a1
 move.l (a0)+,(a1)
 move.w ($FFFFA70C).w,d0
 move.w d0,($A15128).l
 move.w #$7FFF,d1
wait:
 cmp.w ($A1512A).l,d0
 beq.s done
 dbf d1,wait
 moveq #-1,d0
 rts
done:moveq #0,d0
 rts
 org $FFFFA6D0
 move.w ($FFFFA712).w,($FFFFF590).w
 clr.w ($FFFFF596).w
 lea ($FFFF3C00).l,a0
 jsr ($3B0D00).l
 rts
