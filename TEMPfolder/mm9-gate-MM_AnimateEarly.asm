 org $7FC00
 tst.b ($FFFFF5BF).w
 beq.s original
 rts
original:
 tst.b ($FFFFFF9F).w
 bne.s ready
 jmp ($29FE8).l
ready:
 jmp ($29F34).l
