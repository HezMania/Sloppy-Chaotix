 org $7FC00
 cmpi.b #5,($FFFFFE10).w
 bne.s original
 cmpi.b #12,($FFFFF600).w
 bne.s invalid
 tst.b ($FFFFF62C).w
 bne.s invalid
 tst.b ($FFFFFFBD).w
 bne.s done
 move.b #1,($FFFFFFBD).w
 bra.s original
invalid:clr.b ($FFFFFFBD).w
original:
 dc.b $72,$00,$12,$38,$F6,$2C
 jmp ($82C).l
done:rts
