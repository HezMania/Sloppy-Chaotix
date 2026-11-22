 org $7F000
 move.w #$2700,sr
 clr.l (a0)
 move.w #63,($FFFFA3F4).w
loop:
 addq.w #1,($FFFFFE04).w
 jsr ($1AD58).l
 jsr ($15E2E).l
 jsr ($1DF4C).l
 jsr ($236DA).l
 jsr ($154C8).l
 jsr ($15560).l
 subq.w #1,($FFFFA3F4).w
 bpl.s loop
 move.w #1,($FFFFA3F2).w
pause:bra.s pause
