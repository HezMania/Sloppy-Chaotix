 org $7FC00
 cmpi.b #4,($FFFFFE10).w
 blo.s lines
 lea ($C00004).l,a5
 move.l #$7C000003,(a5)
 move.l ($FFFFCC00).w,($C00000).l
 rts
lines:jmp ($109FA).l
