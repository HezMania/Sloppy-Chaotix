 org $FFFFA700
RefStub:
 move.l ($FFFFA3E0).w,d0
 move.l ($FFFFA3E4).w,d2
 move.l ($FFFFA3E8).w,d7
 lea ($FFFFA240).w,a5
 lea ($FFFFA244).w,a6
 move.w ($FFFFA3DC).w,ccr
 jmp ($1701C).l
CapStub:
 move.l ($FFFFA3E0).w,d0
 move.l ($FFFFA3E4).w,d2
 move.l ($FFFFA3E8).w,d7
 lea ($FFFFA240).w,a5
 lea ($FFFFA244).w,a6
 move.w ($FFFFA3DC).w,ccr
 jmp ($3B0950).l
