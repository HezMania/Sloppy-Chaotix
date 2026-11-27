 org $FFF5C0
 movem.l d0-d1/a0-a1,-(sp)
 lea ($FF3C00).l,a0
 move.w ($FF7BA4).l,d0
 cmp.w 4(a0),d0
 beq.s Found
 lea ($FF4E00).l,a0
Found:
 move.l a0,($FF7EC0).l
 lea ($FF7E80).l,a1
 moveq #15,d1
Copy: move.l (a0)+,(a1)+
 dbf d1,Copy
 movem.l (sp)+,d0-d1/a0-a1
 jmp ($3B1506).l
