 org $FFFFA300
 move.w #$2700,sr
wait:
 move.w ($FFFFA3D0).w,d0
 cmp.w ($FFFFA3D2).w,d0
 beq.s wait
 move.w d0,($FFFFA3DA).w
 movem.l ($FFFFA400).w,d0-d7/a0-a6
 jsr (a5)
 move.w ($FFFFA3DA).w,($FFFFA3D2).w
 bra.s wait
 org $FFFFA340
 jsr ($7DFEE).l
 jsr ($7E046).l
 move.l d7,($FFFFA3B0).w
 jsr ($1E44E).l
 rts
