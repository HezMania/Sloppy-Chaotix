 org $7F000
 move.w #$2700,sr
wait:
 move.w ($FFFFA3D0).w,d5
 cmp.w ($FFFFA3D2).w,d5
 beq.s wait
 move.w d5,($FFFFA3DA).w
 movea.w #$D940,a0
 move.w #53,d7
 movea.l ($FFFFA3DC).w,a5
 jsr (a5)
 move.w d7,($FFFFA3E0).w
 move.l a0,($FFFFA3E2).w
 move.w ($FFFFA3DA).w,($FFFFA3D2).w
 bra.s wait
