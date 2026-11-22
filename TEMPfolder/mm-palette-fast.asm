 org $7F400
Fast:
 move.l a4,-(sp)
 subq.b #1,($FFFFF651).w
 ble.s slow0
 move.w ($FFFFF660).w,($FFFFFB06).w
 bra.s next0
slow0:
 lea ($FFFFF650).w,a3
 lea ($FFFFF660).w,a4
 lea ($FFFFFB06).w,a1
 lea ($FFFAC).l,a2
 bsr.w Advance
next0:
 subq.b #1,($FFFFF654).w
 ble.s slow1
 move.w ($FFFFF662).w,($FFFFFB3A).w
 bra.s next1
slow1:
 lea ($FFFFF653).w,a3
 lea ($FFFFF662).w,a4
 lea ($FFFFFB3A).w,a1
 lea ($1FFFB4).l,a2
 bsr.w Advance
next1:
 subq.b #1,($FFFFF657).w
 ble.s slow2
 move.w ($FFFFF664).w,($FFFFFB3C).w
 bra.s next2
slow2:
 lea ($FFFFF656).w,a3
 lea ($FFFFF664).w,a4
 lea ($FFFFFB3C).w,a1
 lea ($17FFA8).l,a2
 bsr.w Advance
next2:
 subq.b #1,($FFFFF65A).w
 ble.s slow3
 move.w ($FFFFF666).w,($FFFFFB3E).w
 bra.s next3
slow3:
 lea ($FFFFF659).w,a3
 lea ($FFFFF666).w,a4
 lea ($FFFFFB3E).w,a1
 lea ($17FFD4).l,a2
 bsr.w Advance
next3:
 movea.l (sp)+,a4
 rts
Advance:
 tst.b 1(a3)
 beq.s cursor
 moveq #0,d1
 move.w 2(a2),d0
 move.b #4,2(a3)
 bra.s write
cursor:
 moveq #0,d1
 move.b (a3),d1
 lsl.w #2,d1
 moveq #0,d2
 move.b 2(a3),d2
 ext.w d2
 add.w d2,d1
 bge.s read
 move.b #4,2(a3)
 addq.w #8,d1
read:
 move.w 2(a2,d1.w),d0
 move.w (a2,d1.w),d2
 cmpi.w #$FFFF,d2
 bne.s pingpong
 moveq #0,d1
 move.w 2(a2),d0
 bra.s write
pingpong:
 cmpi.w #$FFFE,d2
 bne.s write
 move.b #$FC,2(a3)
 subq.w #8,d1
 move.w 2(a2,d1.w),d0
write:
 move.w (a2,d1.w),d2
 move.w d2,(a4)
 move.w d2,(a1)
 move.b d0,1(a3)
 asr.w #2,d1
 move.b d1,(a3)
 rts
