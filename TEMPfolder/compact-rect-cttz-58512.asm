 org $FFFFA300
 movem.l d7/a6,-(sp)
 lea 8(a0),a6
 tst.b ($FFFF9CB6).w
 bne.s compact
 cmpi.b #3,$12(a6)
 bne.s compact
 moveq #4,d6
 move.w #$2000,d3
 jsr ($3ADB84).l
 bra.s done
compact:
 jsr ($3AD860).l
done: movem.l (sp)+,d7/a6
 rts
