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
 tst.b ($FFFFF5C5).w
 beq.s capture
 move.w #$100,($A11100).l
waitBus:
 btst #0,($A11100).l
 bne.s waitBus
capture:
 move.w ($A11100).l,($FF7404).l
 jsr ($826).l
 move.w ($A11100).l,($FF7406).l
 tst.b ($FFFFF5C5).w
 beq.s busDone
 move.w #0,($A11100).l
busDone:
 move.b #1,($FF7402).l
done:rts
