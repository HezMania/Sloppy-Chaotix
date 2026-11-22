 org $7F000
 move.w d0,-(sp)
 cmpi.b #5,($FFFFFE10).w
 bne.s cont
 cmpi.b #12,($FFFFF600).w
 bne.s cont
 move.w ($FFFFFE04).w,d0
 cmp.w ($FFFFA3F0).w,d0
 bne.s cont
 move.w #1,($FFFFA3F2).w
pause:bra.s pause
cont:
 move.w (sp)+,d0
 cmpi.b #5,($FFFFFE10).w
 beq.s skip
 cmpi.b #6,($FFFFD005).w
 jmp ($154C6).l
skip:rts
