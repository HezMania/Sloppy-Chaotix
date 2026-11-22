 org $95000
 subq.l #4,sp
 move.w sr,-(sp)
 movem.l d0-d4/a1,-(sp)
 move.w ($FFFFFE04).w,d0
 cmp.w ($FFFF7FF0).l,d0
 beq.s SameFrame
 move.w d0,($FFFF7FF0).l
 clr.l ($FFFF7FF2).l
 clr.l ($FFFF7FF6).l
 clr.l ($FFFF7FFA).l
SameFrame:
 move.w ($FFFFFE0E).w,26(sp)
 move.w ($C00008).l,28(sp)
 movem.l (sp)+,d0-d4/a1
 move.w (sp)+,ccr
 jsr Trampoline
 move.w sr,-(sp)
 movem.l d0-d4/a1,-(sp)
 move.w ($C00008).l,d0
 addq.w #1,($FFFF7FFA).l
 move.w ($FFFFFE0E).w,d4
 cmp.w 26(sp),d4
 bne.s Skip
 move.w 28(sp),d1
 move.w d0,d2
 move.w d1,d3
 andi.w #$FF,d2
 andi.w #$FF,d3
 cmpi.w #$E4,d2
 blo.s EndH
 subi.w #$2D,d2
EndH:
 cmpi.w #$E4,d3
 blo.s StartH
 subi.w #$2D,d3
StartH:
 lsr.w #8,d0
 lsr.w #8,d1
 cmpi.w #224,d0
 bhs.s Skip
 cmpi.w #224,d1
 bhs.s Skip
 sub.w d1,d0
 bmi.s Skip
 mulu.w #211,d0
 sub.w d3,d2
 ext.l d2
 add.l d2,d0
 add.l d0,($FFFF7FF2).l
 addq.w #1,($FFFF7FF6).l
 cmp.w ($FFFF7FFC).l,d0
 bls.s Finish
 move.w d0,($FFFF7FFC).l
 bra.s Finish
Skip:
 addq.w #1,($FFFF7FF8).l
Finish:
 movem.l (sp)+,d0-d4/a1
 move.w (sp)+,ccr
 addq.l #4,sp
 rts
Trampoline:
 btst #7,5(a6)
 bne.s Visible
 jmp ($3ADB9E).l
Visible:
 jmp ($3AD89A).l

