 org $7FC00
 cmpi.b #4,($FFFFFE10).w
 bne.s fallback
 tst.b ($FFFFFE11).w
 bne.s fallback
 cmpa.w #$800A,a4
 bne.s fallback
 movem.l d0-d7/a0-a6,-(sp)
 add.w 4(a3),d4
 move.w d4,d0
 andi.w #$7F0,d0
 lsr.w #2,d0
 lea ($14A000).l,a0
 movea.l (a0,d0.w),a0
 andi.w #$F0,d4
 lsl.w #4,d4
 move.w #$E000,d2
 or.w d4,d2
 move.w #256,d1
 move.w #$100,($A11100).l
waitz:
 btst #0,($A11100).l
 bne.s waitz
 jsr ($1B718).l
 move.w #0,($A11100).l
 movem.l (sp)+,d0-d7/a0-a6
 rts
fallback:
 dc.b $48,$E7,$FF,$FE,$D8,$6B,$00,$04
 jmp ($1C012).l
