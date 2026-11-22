 org $7FC00
 tst.b ($FFFFF5BF).w
 beq.s original
 rts
original:
 dc.b $48,$E7,$FF,$FE,$D8,$6B,$00,$04
 jmp ($1C54E).l
