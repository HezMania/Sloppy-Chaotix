 org $95000
 moveq #0,d0
 move.b ($FFFFF5C0).w,d0
 beq.s done
 clr.b ($FFFFF5C0).w
 jsr ($111F2).l
done: rts
