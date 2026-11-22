 org $7FC00
 tst.b ($FFFFF5BF).w
 beq.s original
 rts
original:
 dc.b $30,$38,$FE,$04,$B0,$78,$FF,$A4
 jmp ($29EEE).l
