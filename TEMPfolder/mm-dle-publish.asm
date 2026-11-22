 org $7FC00
DLEBefore:
 cmpi.b #5,($FFFFFE10).w
 bne.s original
 cmpi.b #12,($FFFFF600).w
 bne.s original
 rts
original:
 dc.b $70,$00,$10,$38,$FE,$10
 jmp ($16DC4).l
 org $7FD00
EarlyPublish:
 jsr ($8D2).l
 cmpi.b #5,($FFFFFE10).w
 bne.s done
 jsr original
done:rts
