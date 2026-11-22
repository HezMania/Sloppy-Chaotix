 org $FF9D00
 move.w sr,-(sp)
 ori.w #$700,sr
 move.b ($A15107).l,($FFFFF5D4).w
 move.b ($FFFFF5D0).w,($A15107).l
 move.b ($A15107).l,($FFFFF5D2).w
 move.w ($FFFFF5C0).w,d4
 moveq #0,d5
 moveq #21,d6
 move.w #$6000,d2
 lea ($FFFFF5C8).w,a3
 lea ($FFFF800A).w,a4
 jsr ($1C9F4).l
 move.b ($A15107).l,($FFFFF5D3).w
 move.b ($FFFFF5D4).w,($A15107).l
 move.l #$1B7DA,(a0)
 move.w (sp)+,sr
 rts
