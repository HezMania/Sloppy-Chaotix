 org $7F000
H:
 move.w $18(a0),d0
 ext.l d0
 asl.l #8,d0
 add.l d0,$10(a0)
 rts
V:
 move.w $1A(a0),d0
 ext.l d0
 asl.l #8,d0
 add.l d0,$14(a0)
 rts
