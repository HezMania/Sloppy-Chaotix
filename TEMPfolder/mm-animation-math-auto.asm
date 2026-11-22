 org $FFFFA300
 movem.l d1-d7,-(sp)
 moveq #0,d4
 move.w #$FFFF,d7
loop:
 moveq #0,d0
 move.w d4,d0
 divu.w #20,d0
 swap d0
 andi.l #$FFFF,d0
 divu.w #5,d0
 move.w d0,d2
 move.w d4,d0
 mulu.w #$CCCD,d0
 swap d0
 lsr.w #2,d0
 andi.w #3,d0
 cmp.w d2,d0
 bne.s failed
 addq.w #1,d4
 dbf d7,loop
 move.l #65536,($FFFFA3E0).w
 move.b #1,($FFFFF5C3).w
 bra.s done
failed:
 move.w d4,($FFFFA3E4).w
 move.w d2,($FFFFA3E6).w
 move.w d0,($FFFFA3E8).w
 move.b #2,($FFFFF5C3).w
done:
 move.l #$1B0D0,(a0)
 movem.l (sp)+,d1-d7
 rts
