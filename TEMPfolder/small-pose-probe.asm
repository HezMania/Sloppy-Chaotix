 org $3FFF00
 tst.w ($FFFFA30C).w
 beq.w done
 clr.w ($FFFFF590).w
 clr.w ($FFFFF594).w
 clr.l ($FFFFCFD0).w
 clr.l ($FFFFCFD4).w
 jsr ($1346).l
 move.l ($FFFFC800).w,($FFFFA300).w
 move.w ($FFFFC804).w,($FFFFA304).w
 move.w ($FFFFF594).w,($FFFFA306).w
 move.w ($FFFFCFD0).w,($FFFFA308).w
 move.w ($FFFFF590).w,($FFFFA30A).w
 clr.w ($FFFFA30C).w
done:
 rts
