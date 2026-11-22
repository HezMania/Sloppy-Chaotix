 org $7F400
Early:
 jsr ($898).l
 cmpi.b #5,($FFFFFE10).w
 bne.s original
 movem.l d0-d7/a0-a6,-(sp)
 movem.l ($FFFFF700).w,d0-d7
 movem.l d0-d7,($FFFFFF10).w
 movem.l ($FFFFF754).w,d0-d1
 movem.l d0-d1,($FFFFFF30).w
 jsr ($16364).l
 movem.l (sp)+,d0-d7/a0-a6
original: rts
 org $7F500
Late:
 cmpi.b #5,($FFFFFE10).w
 beq.s done
 jmp ($16364).l
done:rts
