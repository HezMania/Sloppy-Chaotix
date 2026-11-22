 org $7FF00
 tst.b ($FFFFF5DF).w
 bne.s cpu
 jmp ($1B818).l
cpu:
 move.w d2,d0
 andi.w #$3FFF,d0
 ori.w #$4000,d0
 swap d0
 rol.w #2,d2
 andi.w #3,d2
 move.w d2,d0
 move.l d0,($C00004).l
 lea ($C00000).l,a5
 lsr.w #2,d1
 subq.w #1,d1
copy:
 move.l (a0)+,(a5)
 dbf d1,copy
 rts
