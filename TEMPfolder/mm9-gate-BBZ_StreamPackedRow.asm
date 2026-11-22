 org $7FC00
 tst.b ($FFFFF5BF).w
 beq.s original
 rts
original:
 dc.b $48,$E7,$FF,$FE,$0C,$38,$00,$04,$FE,$10
 jmp ($1C2BC).l
