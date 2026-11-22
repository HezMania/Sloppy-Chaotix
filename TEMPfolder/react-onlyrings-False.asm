 org $FFA400
 move.l #$1B0D0,(a0)
 movem.l d0-d7/a0-a6,-(sp)
 move.b ($FFFFF5C0).w,($FFFFFE10).w
 jsr ($236DA).l
 move.b ($FFF5A8).l,($FFFFF5E1).w
 move.w ($FFFFA000).l,($FFFFF5E2).w
 move.w ($FFFFA100).l,($FFFFF5E4).w
 movem.l (sp)+,d0-d7/a0-a6
 move.b #4,($FFFFFE10).w
 clr.b ($FFF5A8).l
 move.l a0,-(sp)
 move.l d7,-(sp)
 movea.w ($FFFFF5C6).w,a0
 move.w ($FFFFF5C2).w,d0
 add.w d0,16(a0)
 move.w ($FFFFF5C4).w,d0
 add.w d0,20(a0)
 jsr ($2328C).l
 move.l (sp)+,d7
 movea.l (sp)+,a0
 move.b #1,($FFFFF5F0).w
wait:
 tst.b ($FFFFF5F0).w
 bne.s wait
 rts
