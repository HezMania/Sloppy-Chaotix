 org $FFFFA700
 move.w ($FFFFA3DC).w,($FFFFF590).w
 move.w ($FFFFA3DE).w,ccr
 movea.l ($FFFFA3E0).w,a1
 jsr (a1)
 rts
