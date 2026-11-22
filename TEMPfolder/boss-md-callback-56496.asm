 org $FF7E00
 move.w #$2700,sr
 lea ($FF3C00).l,a0
 jsr ($3AFEBC).l
 jsr ($3B1800).l
 jsr ($3B07CA).l
 jsr ($3AFF04).l
 lea ($FF3C00).l,a0
 jsr ($3B00FC).l
 move.w #1,($FF7EFC).l
Stopped: bra.s Stopped
