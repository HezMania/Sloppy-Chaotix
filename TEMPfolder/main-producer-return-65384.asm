 org $95000
 tst.b ($FF7EFB).l
 beq.s Original
 rts
Original:
 jsr ($3AFF04).l
 movea.l ($FF7D0C).l,a0
 jmp ($3B0828).l
