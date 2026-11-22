 org $FFFFA700
 move.w ($FFFFA3DC).w,($FFFFF590).w
 move.l a1,-(sp)
 movea.l ($FFFFA3E0).w,a1
 pea Returned(pc)
 move.l a1,-(sp)
 movea.l 8(sp),a1
 move.w ($FFFFA3DE).w,ccr
 rts
Returned:
 addq.l #4,sp
 rts
