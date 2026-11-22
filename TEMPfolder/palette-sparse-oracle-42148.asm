 include "Constants.asm"
 include "Variables.asm"
 org $95000
OldFlush:
 movem.l d0-d7/a0-a3,-(sp)
 lea ($FFFF9CA0).w,a0
 moveq #0,d0
 move.b (v_egg_encounter).w,d0
 subq.w #2,d0
 lsl.w #2,d0
 lea ($3AEC82).l,a1
 movea.l (a1,d0.w),a1
 moveq #4,d1
Mask:
 move.l (a1)+,d0
 and.l d0,(a0)+
 dbf d1,Mask
 lea ($FFFF9CA0).w,a0
 move.l (a0),d0
 or.l 4(a0),d0
 or.l 8(a0),d0
 or.l 12(a0),d0
 or.l 16(a0),d0
 beq.s Done
 moveq #0,d4
Pending:
 move.w d4,d0
 lsr.w #3,d0
 move.w d4,d1
 andi.w #7,d1
 btst d1,(a0,d0.w)
 beq.s Next
 cmpi.w #128,(v_mars_objectcount).w
 bhs.s Done
 bclr d1,(a0,d0.w)
 move.w d4,d0
 jsr ($3ADF8E).l
 move.w (a3),d5
 move.w #$C021,d2
 jsr ($154E10).l
Next:
 addq.w #1,d4
 cmpi.w #160,d4
 blo.s Pending
Done:
 movem.l (sp)+,d0-d7/a0-a3
 rts
