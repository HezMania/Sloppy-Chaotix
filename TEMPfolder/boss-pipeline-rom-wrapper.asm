 org $8ACC62
 tst.b ($FFFF7FFC).l
 bne.s pub_done
 dc.b $48,$E7,$FF,$F8,$0C,$38,$00,$01,$FF,$8D
 jmp ($88092E).l
pub_done:rts
 org $8ACCA2
 tst.b ($FFFF7FFC).l
 bne.s con_done
 dc.b $0C,$38,$00,$01,$FF,$8D
 jmp ($8808B6).l
con_done:rts
