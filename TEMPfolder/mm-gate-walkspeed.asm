 org $7F000
 pea after(pc)
 move.l $10(a0),d3
 move.l $14(a0),d2
 jmp ($21D20).l
after:
 cmpa.w #$D4A0,a0
 bne.s done
 tst.w d1
 bpl.s done
 movem.l d0/a1,-(sp)
 addq.w #1,($FFFFA3C0).w
 move.w d1,($FFFFA3C2).w
 move.w $10(a0),($FFFFA3C4).w
 move.w $14(a0),($FFFFA3C6).w
 move.w $18(a0),($FFFFA3C8).w
 move.w $1C(a0),($FFFFA3CA).w
 move.w $26(a0),($FFFFA3CC).w
 move.w $2A(a0),($FFFFA3CE).w
 movem.l (sp)+,d0/a1
done:rts
