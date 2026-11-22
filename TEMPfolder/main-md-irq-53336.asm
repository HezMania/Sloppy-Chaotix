 org $FF2000
 move.w #$2700,sr
 lea ($FF3C00).l,a0
 jsr ($3AFEBC).l
 st ($FF7D78).l
 lea ($FF1000).l,a0
 move.w #254,d1
 move.l #$40000000,d2
 moveq #2,d3
 jsr ($3AFFEA).l
 lea ($FF7D00).l,a0
 lea ($FF7E80).l,a1
 moveq #7,d0
CopyGlobals: move.l (a0)+,(a1)+
 dbf d0,CopyGlobals
 pea Returned(pc)
 move.w #$2700,-(sp)
 jmp ($10992).l
Returned:
 lea ($FF7D00).l,a0
 lea ($FF7EA0).l,a1
 moveq #7,d0
AfterGlobals: move.l (a0)+,(a1)+
 dbf d0,AfterGlobals
 lea ($FF1000+254).l,a0
 move.w #2,d1
 move.l #$40000000,d2
 moveq #2,d3
 jsr ($3AFFEA).l
 jsr ($3AFF04).l
 move.w #1,($FF7EFC).l
Stopped: bra.s Stopped
