 include "Constants.asm"
 include "Variables.asm"

 org $95400
 move.w sr,-(sp)
 cmpi.l #$484F5451,($FF7BF8).l
 bne.s Cold
 move.w (sp)+,ccr
 jmp ($FF7C00).l
Cold:
 move.w (sp)+,ccr
 dc.b $08,$2E,$00,$07,$00,$05
 jmp ($3AD878).l
