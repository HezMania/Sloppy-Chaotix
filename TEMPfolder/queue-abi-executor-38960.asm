 org $FFFFA600
 move.w #$2700,sr
wait:
 move.w ($FFFFA3D0).w,d0
 cmp.w ($FFFFA3D2).w,d0
 beq.s wait
 move.w d0,($FFFFA3DA).w
 movem.l ($FFFFA400).w,d0-d7/a0-a6
 move.w ($FFFFA3DC).w,ccr
 jsr (a5)
 movem.l d0-d7/a0-a6,($FFFFA500).w
 move.w sr,($FFFFA53C).w
 move.w ($FFFFA3DA).w,($FFFFA3D2).w
 bra.s wait
