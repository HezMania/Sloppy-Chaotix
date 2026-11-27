 org $8D7C00
 moveq #0,d0
 move.b ($FFFFF5C0).w,d0
 beq.s done
 clr.b ($FFFFF5C0).w
 jsr ($8852C0).l
done: rts
