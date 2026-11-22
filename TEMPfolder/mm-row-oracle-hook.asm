 org $7FE00
 tst.b ($FFFFF5C0).w
 beq.s done
 clr.b ($FFFFF5C0).w
 move.w ($FFFF7100).l,d4
 move.w ($FFFF7102).l,d5
 move.w ($FFFF7104).l,d6
 move.w ($FFFF7106).l,d2
 lea ($FFFF7110).l,a3
 lea ($FFFF0000).l,a4
 moveq #0,d0
 move.w ($FFFF7108).l,d0
 adda.l d0,a4
 jsr ($1CD32).l
 move.b #1,($FFFF710A).l
done:rts
