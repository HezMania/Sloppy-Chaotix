 org $7F000
Hook:
 cmpi.b #4,($FFFFFE10).w
 bne.w Original
 cmpi.w #4,-8(a4)
 bne.w Original
 cmpi.w #31,d6
 bne.w Original
 movem.l d0-d7/a0-a6,-(sp)
 add.w 4(a3),d4
 andi.w #$FFF0,d4
 move.w d4,d0
 lsr.w #5,d0
 andi.w #$FC,d0
 movea.w (a4,d0.w),a4
 moveq #0,d0
 move.b ($FFFFFE11).w,d0
 lsl.w #3,d0
 lea ($25FE4).l,a2
 movea.l (a2,d0.w),a2
 move.w d4,d5
 andi.w #$F0,d5
 lsl.w #4,d5
 ori.w #$8000,d5
 andi.w #$78,d4
 lsl.w #2,d4
 move.w #$100,($A11100).l
wait:
 btst #0,($A11100).l
 bne.s wait
 moveq #1,d7
half:
 movea.l a4,a3
 lea ($FFFFC700).w,a1
 moveq #3,d6
chunk:
 moveq #0,d0
 move.b (a3)+,d0
 lsl.w #2,d0
 movea.l (a2,d0.w),a0
 adda.w d4,a0
 rept 8
 move.l (a0)+,(a1)+
 endr
 dbf d6,chunk
 lea ($FFFFC700).w,a0
 move.w #128,d1
 move.w d5,d2
 jsr ($1B67E).l
 addi.w #32,d4
 addi.w #$80,d5
 dbf d7,half
 move.w #0,($A11100).l
 movem.l (sp)+,d0-d7/a0-a6
 rts
Original:
 incbin "TEMPfolder/aa-row-gather/prefix.bin"
 jmp ($1BE3C).l
