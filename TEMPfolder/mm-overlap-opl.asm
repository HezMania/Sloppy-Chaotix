 org $7FC00
EarlyPublish:
 cmpi.b #5,($FFFFFE10).w
 bne.s publish
 cmpi.b #12,($FFFFF600).w
 bne.s publish
 movem.l d0-d7/a0-a6,-(sp)
 jsr ($1DD1A).l
 movem.l (sp)+,d0-d7/a0-a6
publish:jmp ($8A8).l
 org $7FD00
LateOPL:
 cmpi.b #5,($FFFFFE10).w
 bne.s original
 cmpi.b #12,($FFFFF600).w
 bne.s original
 rts
original:jmp ($1DD1A).l
