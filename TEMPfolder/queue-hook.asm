 org $FFC780
 move.w $FFFFF5DE.w,$FFFFF590.l
 jsr ($16EA).l
 lea ($FFFFF5E0).w,a1
 move.w ($FFFFF590).l,(a1)+
 move.w ($FFFFF594).l,(a1)+
 move.l ($FFFFCFD0).l,(a1)+
 move.l ($FFFFCFD4).l,(a1)+
 move.b 4(a0),(a1)+
 move.l #$1AC76,(a0)
 rts
