 org $8FF000
 move.w #$2700,sr
 move.w a6,($FFFFA3D8).w
wait:
 move.w ($FFFFA3D0).w,d0
 cmp.w ($FFFFA3D2).w,d0
 beq.s wait
 move.w d0,($FFFFA3DA).w
 movea.w ($FFFFA3D8).w,a6
 jsr ($8A831E).l
 movea.l a6,a0
 movea.l #$FFFFA3C0,a5
 move.w #$025D,d1
 move.w #$1234,d2
 move.w #$5678,d3
 jsr ($8810DA).l
 move.w ($FFFFA3DA).w,($FFFFA3D2).w
 bra.s wait
