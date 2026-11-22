 org $FF7E00
 move.w #$2700,sr
 jsr ($3AF768).l
 move.b #0,($FFFFF754).l
 move.b #0,($FFFFF756).l
 move.b #8,($FFFFF62A).l
 pea Returned(pc)
 move.w #$2700,-(sp)
 jmp ($10992).l
Returned:
 move.w #1,($FF7EFC).l
Stopped: bra.s Stopped
