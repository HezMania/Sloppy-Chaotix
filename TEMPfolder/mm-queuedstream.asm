 org $7F400
Main:
 jsr ($15560).l
 jsr ($155CE).l
 cmpi.b #5,($FFFFFE10).w
 bne.w mainDone
 cmpi.b #12,($FFFFF600).w
 bne.w mainDone
 movem.l d0-d7/a0-a6,-(sp)
 move.l #$FF6C00,($FF73F0).l
 move.w #1,($FF73F6).l
 movem.l ($FFFFF700).w,d0-d7
 movem.l d0-d7,($FFFFFF10).w
 movem.l ($FFFFF754).w,d0-d1
 movem.l d0-d1,($FFFFFF30).w
 jsr ($16364).l
 clr.w ($FF73F6).l
 move.w #$AA55,($FF73F8).l
 movem.l (sp)+,d0-d7/a0-a6
mainDone:rts
Early:
 jsr ($898).l
 cmpi.b #5,($FFFFFE10).w
 bne.w earlyDone
 cmpi.b #12,($FFFFF600).w
 bne.w earlyDone
 cmpi.w #$AA55,($FF73F8).l
 bne.w earlyDone
 movem.l d0-d7/a0-a6,-(sp)
 clr.w ($FF73F8).l
 move.w #$100,($A11100).l
wait: btst #0,($A11100).l
 bne.s wait
 lea ($C00004).l,a5
 lea ($FF6C00).l,a4
flush:
 cmpa.l ($FF73F0).l,a4
 bhs.s finish
 move.w (a4)+,d1
 move.w (a4)+,d2
 move.w (a4)+,(a5)
 move.w d1,d0
 lsr.w #1,d0
 ori.w #$9300,d0
 move.w d0,(a5)
 move.w #$9400,(a5)
 move.l a4,d0
 lsr.l #1,d0
 move.w d0,d3
 andi.w #$FF,d3
 ori.w #$9500,d3
 move.w d3,(a5)
 lsr.w #8,d0
 ori.w #$9600,d0
 move.w d0,(a5)
 move.w #$977F,(a5)
 move.w d2,d0
 andi.w #$3FFF,d0
 ori.w #$4000,d0
 move.w d0,(a5)
 move.w #$83,($FFFFF640).w
 move.w ($FFFFF640).w,(a5)
 adda.w d1,a4
 bra.s flush
finish:
 move.w #$8F02,(a5)
 move.w #0,($A11100).l
 movem.l (sp)+,d0-d7/a0-a6
earlyDone:rts
Late:
 cmpi.b #5,($FFFFFE10).w
 bne.s lateOriginal
 cmpi.b #12,($FFFFF600).w
 beq.s lateDone
lateOriginal:jmp ($16364).l
lateDone:rts
Capture:
 tst.w ($FF73F6).l
 beq.w captureOriginal
 movem.l d1-d7/a0-a4,-(sp)
 movea.l ($FF73F0).l,a1
 move.l a1,d0
 add.l d1,d0
 addq.l #6,d0
 cmpi.l #$FF73E0,d0
 bhi.s overflow
 move.w d1,(a1)+
 move.w d2,(a1)+
 move.w #$8F02,d0
 move.l 48(sp),d3
 cmpi.l #$1C9DE,d3
 blo.s incReady
 cmpi.l #$1CB24,d3
 bhs.s incReady
 move.w #$8F80,d0
incReady:move.w d0,(a1)+
 move.w d1,d0
 lsr.w #2,d0
 subq.w #1,d0
copy: move.l (a0)+,(a1)+
 dbf d0,copy
 move.l a1,($FF73F0).l
 movem.l (sp)+,d1-d7/a0-a4
 rts
overflow:illegal
captureOriginal:
 dc.b $30,$01,$E2,$48,$00,$40
 jmp ($1CB2A).l
Demo:
 jsr ($23904).l
 jmp Late
