 org $95000
 move.w sr,-(sp)
 cmpi.b #3,($FFFFFF8D).w
 bne.s Done
 addq.l #1,($FFFF7FC0).l
 cmpi.w #191*16,d1
 bne.s Full
 addq.l #1,($FFFF7FC4).l
 bra.s Done
Full:
 cmpi.w #254*16,d1
 bne.s Other
 addq.l #1,($FFFF7FC8).l
 bra.s Done
Other:
 addq.l #1,($FFFF7FCC).l
Done:
 move.w (sp)+,ccr
 dc.b $02,$40,$00,$0F,$D2,$40
 jmp ($3AFEA8).l
