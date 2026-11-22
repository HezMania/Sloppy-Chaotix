 org $FFFFA380
 movem.l d0-d7/a0-a6,-(sp)
 move.w ($FFFFA35C).w,d5
 cmp.w ($FFFFA35E).w,d5
 beq.s done
 move.w d5,($FFFFA35E).w
 movea.l ($FFFFA30E).w,a0
 movea.l ($FFFFA30A).w,a5
 move.w #$1357,d2
 move.w #$2468,d4
 moveq #0,d6
 move.w #$BEEF,d7
 jsr (a5)
 move.w d6,($FFFFA350).w
 move.w d7,($FFFFA352).w
 move.l a0,($FFFFA354).w
 move.w d0,($FFFFA358).w
 move.w d2,($FFFFA360).w
 move.w d4,($FFFFA362).w
 move.w d5,($FFFFA35A).w
done:
 movem.l (sp)+,d0-d7/a0-a6
 rts
