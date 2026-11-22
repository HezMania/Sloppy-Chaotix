 org $7FC00
 cmpi.b #5,($FFFFFE10).w
 bne.s legacy
 cmpi.b #12,($FFFFF600).w
 beq.s ready
legacy:
 move.w #$700,d0
waitPAL:dbf d0,waitPAL
ready:jmp ($1099A).l
