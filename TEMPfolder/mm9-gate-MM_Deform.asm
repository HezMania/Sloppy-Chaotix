 org $7FC00
 tst.b ($FFFFF5BF).w
 beq.s original
 rts
original:
 jsr ($29C82).l
 jsr ($29CA0).l
 jmp ($29D76).l
