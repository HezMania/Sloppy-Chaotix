 org $0603F500
 sts.l pr,@-r15
 mov.l r3,@-r15
 mov.l r0,@-r15
 mov.l r1,@-r15
 mov.l r2,@-r15
 mov.l #$FFFFFE80,r1
 mov.w #$A527,r0
 mov.w r0,@r1
 add #1,r1
 mov.b @r1,r0
 extu.b r0,r0
 mov.l #$2603F240,r2
 tst r3,r3
 bt masterstart
 add #16,r2
masterstart:
 mov.l r0,@r2
 mov.l @r15+,r2
 mov.l @r15+,r1
 mov.l @r15+,r0
 mov.l #$6020084,r0
 jsr @r0
 nop
 mov.l r0,@-r15
 mov.l r1,@-r15
 mov.l r2,@-r15
 mov.l r3,@-r15
 mov.l @(16,r15),r3
 mov.l #$2603F240,r2
 tst r3,r3
 bt masterend
 add #16,r2
masterend:
 mov.l #$FFFFFE81,r1
 mov.b @r1,r0
 extu.b r0,r0
 mov.l @r2,r3
 sub r3,r0
 extu.b r0,r0
 mov.l @(4,r2),r3
 add r0,r3
 mov.l r3,@(4,r2)
 mov.l @(8,r2),r3
 add #1,r3
 mov.l r3,@(8,r2)
 mov.l @(12,r2),r3
 cmp/hi r3,r0
 bf workdone
 mov.l r0,@(12,r2)
workdone:
 mov.l @r15+,r3
 mov.l @r15+,r2
 mov.l @r15+,r1
 mov.l @r15+,r0
 add #4,r15
 lds.l @r15+,pr
 rts
 nop
 lits
