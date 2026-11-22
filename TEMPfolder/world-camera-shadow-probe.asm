 org $3FCCF2
 cmpi.w #304,($FFFFF700).w
 bhs.w yes
 move.w ($FFFFFFE8).w,d0
 andi.w #6,d0
 cmpi.w #6,d0
 beq.w yes
 andi #$FE,ccr
 rts
yes:ori #1,ccr
 rts
