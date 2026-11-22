 org $7FF00
 tst.b ($FFFFF5DF).w
 beq.s original
 moveq #0,d0
 rts
original:
 dc.b $0C,$38,$00,$0C,$F6,$00
 jmp ($B6E).l
