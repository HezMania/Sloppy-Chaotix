 org $FF7E00
 move.w #$2700,sr
 lea ($FF3C00).l,a0
 jsr ($3AFC12).l
 lea ($FF1000).l,a0
 move.w #4536,d1
 move.l #$40000000,d2
 moveq #2,d3
 jsr ($3AFD12).l
 moveq #0,d1
 jsr ($3AFD12).l
 jsr ($3AFC56).l
 move.w #1,($FF7EFC).l
Stopped: bra.s Stopped
