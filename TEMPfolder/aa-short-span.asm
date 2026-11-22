 org $7FF00
 tst.b ($FFFFF5DF).w
 beq.s large
 cmpi.w #8,d1
 bhi.s large
 move.l a0,d3
 move.w d2,d0
 andi.w #$3FFF,d0
 ori.w #$4000,d0
 swap d0
 rol.w #2,d2
 andi.w #3,d2
 move.w d2,d0
 ori.w #$80,d2
 move.w d2,($FFFFF640).l
 move.l d0,($C00004).l
 lea ($C00000).l,a5
 move.l (a0)+,(a5)
 cmpi.w #8,d1
 blo.s done
 move.l (a0)+,(a5)
done:
 movea.l d3,a0
 rts
large:
 jmp ($1B818).l
