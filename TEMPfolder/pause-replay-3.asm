 org $FF7E00
 move.w #$2700,sr
 lea ($FF3C00).l,a0
 jsr ($3B00FC).l
 move.w #1,($FF7EFC).l
Stop: bra.s Stop
