 org $0603F400
 mov.l #$FFFFFE80,r1
 mov.w #$A527,r0
 mov.w r0,@r1
 mov.l #$FFFFFE81,r1
 mov.b @r1,r0
 extu.b r0,r0
 mov.l #$2603F220,r1
 mov.l r0,@r1
 mov.l #$60025C4,r1
 mov.l r8,@r1
 mov.l r9,@(4,r1)
 mov.l #$6000E04,r0
 jsr @r0
 nop
 mov.l #$2602D6A4,r1
 mov.l #$600092A,r0
 jmp @r0
 nop
 lits
