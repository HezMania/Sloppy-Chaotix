 org $7FE00
 tst.b ($FFFFF5C0).w
 beq.s done
 clr.b ($FFFFF5C0).w
 lea ($FF7420).l,a0
 lea ($FFFFF800).w,a1
 move.w #159,d0
copy:
 move.l (a0)+,(a1)+
 dbf d0,copy
 move.b ($FF7400).l,($FFFFF62C).w
 jsr ($826).l
 move.b #1,($FF7402).l
done:rts
