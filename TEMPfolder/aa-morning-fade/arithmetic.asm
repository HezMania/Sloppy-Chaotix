 org $7F000
 lea ($FFFFFB00).w,a1
 moveq #63,d6
 moveq #0,d7
color:
 move.w (a0)+,d0
 move.w (a1),d1
 cmp.w d0,d1
 beq.s same
 moveq #1,d7
 lsr.w #1,d0
 lsr.w #1,d1
 move.w d0,d2
 ori.w #$888,d2
 sub.w d1,d2
 andi.w #$888,d2
 lsr.w #3,d2
 move.w d1,d3
 ori.w #$888,d3
 sub.w d0,d3
 andi.w #$888,d3
 lsr.w #3,d3
 add.w d2,d1
 sub.w d3,d1
 add.w d1,d1
 move.w d1,(a1)
same:
 addq.w #2,a1
 dbf d6,color
 rts
