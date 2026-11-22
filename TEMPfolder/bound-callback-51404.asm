 org $FFFFA700
 move.w sr,-(sp)
 movem.l d0-d1/a1,-(sp)
 moveq #127,d0
 sub.w d7,d0
 lsl.w #2,d0
 lea ($FFFFA800).w,a1
 adda.w d0,a1
 move.w 12(sp),(a1)
 movem.w d7,2(a1)
 cmpi.b #2,$2C(a0)
 bne.s Returned
 movea.l $38(a0),a1
 move.l #$FFFFA700,(a1)
 move.b #$80,4(a1)
 move.b #$47,$28(a1)
 move.w #160,$10(a1)
 move.w #100,$14(a1)
Returned:
 movem.l (sp)+,d0-d1/a1
 move.w (sp)+,ccr
 cmpi.b #1,$2C(a0)
 beq.w Deleted
 rts
Deleted:jmp ($1BB50).l
