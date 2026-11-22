 org $7F000
 cmpi.w #1,($FFFFA3F0).w
 beq.s proof
 cmpi.w #2,($FFFFA3F0).w
 bne.s original
 bra.w original
original:
 cmpi.b #6,($FFFFD005).w
 jmp ($154C6).l
proof:
 move.w #$2700,sr
 move.w #2,($FFFFA3F0).w
 move.w #63,($FFFFA3F4).w
loop:
 addq.w #1,($FFFFFE04).w
 jsr ($1AD50).l
 jsr ($15E26).l
 jsr ($1DF1A).l
 jsr ($236A8).l
 jsr ($154C0).l
 jsr ($15558).l
 subq.w #1,($FFFFA3F4).w
 bpl.s loop
 move.w #1,($FFFFA3F2).w
pause:bra.s pause
