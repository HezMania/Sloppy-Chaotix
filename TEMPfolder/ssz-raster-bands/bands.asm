 org $7FC00
 lea ($FFFFCC00).w,a1
 move.w ($FFFFF700).w,d0
 neg.w d0
 swap d0
 move.w d3,d4
 beq.s noFirst
 moveq #8,d6
 sub.w d4,d6
 bsr.w partial
 addq.w #2,a0
 moveq #26,d7
 bra.s full
noFirst:
 moveq #27,d7
full:
 move.w (a0)+,d2
 bmi.s fineFull
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 move.l d0,(a1)+
 bra.s next
fineFull:
 andi.w #$7FFF,d2
 lea ($3BEF9C).l,a2
 adda.w d2,a2
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
next:
 dbf d7,full
 tst.w d4
 beq.s done
 moveq #0,d3
 move.w d4,d6
 bsr.s partial
done:
 rts
partial:
 subq.w #1,d6
 move.w (a0),d2
 bmi.s finePartial
 move.w (a3,d2.w),d0
partialRow:
 move.l d0,(a1)+
 dbf d6,partialRow
 rts
finePartial:
 andi.w #$7FFF,d2
 add.w d3,d2
 lea ($3BEF9C).l,a2
 adda.w d2,a2
fineRow:
 moveq #0,d2
 move.b (a2)+,d2
 move.w (a3,d2.w),d0
 move.l d0,(a1)+
 dbf d6,fineRow
 rts
