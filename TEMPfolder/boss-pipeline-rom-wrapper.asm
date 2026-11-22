 org $3A0902
 tst.b ($FFFF7FFC).l
 bne.s pub_done
 dc.b $48,$E7,$FF,$F8,$0C,$38,$00,$01,$FF,$8D
 jmp ($916).l
pub_done:rts
 org $3A0942
 tst.b ($FFFF7FFC).l
 bne.s con_done
 dc.b $0C,$38,$00,$01,$FF,$8D
 jmp ($8BE).l
con_done:rts
