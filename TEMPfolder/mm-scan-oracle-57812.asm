 org $7FE00
 tst.b ($FFFFF5C0).w
 beq.s done
 clr.b ($FFFFF5C0).w
 jsr ($295BA).l
 tst.b ($FF7401).l
 beq.s useList
 lea ($FF7600).l,a0
useList:
 lea ($FFFFFC00).w,a2
 lea ($FFFF9F00).w,a4
 moveq #1,d2
 move.w ($FFFFF700).w,d4
 subi.w #128,d4
 move.w ($FFFFF704).w,d5
 subi.w #128,d5
 jsr ($2A8E8).l
 move.b #1,($FF7400).l
done:rts
