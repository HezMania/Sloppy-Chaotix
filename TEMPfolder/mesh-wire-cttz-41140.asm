 org $95000
Hook:
 movem.l d7/a6,-(sp)
 lea 8(a0),a6
 move.l a6,-(sp)
 lea -64(sp),sp
 movea.l sp,a6
 clr.w $38(a6)
 clr.w $3A(a6)
 move.w #319,$3C(a6)
 move.w #223,$3E(a6)
 move.b #1,$13(a6)
 move.w #$3800,d3
 jsr ($3ADC74).l
 lea 64(sp),sp
 movea.l (sp)+,a6
 tst.b ($FFFF9CB7).w
 beq.s Done
 move.w #$2000,d3
 tst.b ($FFFF9CB6).w
 beq.s Legacy
 jsr ($3ADD20).l
 bra.s Done
Legacy:
 moveq #0,d0
 move.b $36(a6),d0
 lea ($FFFF9C80).w,a3
 move.b (a3,d0.w),d0
 subq.b #1,d0
 move.w $37(a6),d4
 moveq #0,d5
 move.b $39(a6),d5
 lsl.w #8,d5
 move.b d0,d5
 move.w #$C001,d2
 jsr ($154E10).l
 moveq #0,d2
 move.b $20(a6),d2
 ori.w #$C700,d2
 or.w d3,d2
 move.w 8(a6),d4
 move.w $C(a6),d5
 jsr ($154E10).l
Done:
 movem.l (sp)+,d7/a6
 rts
