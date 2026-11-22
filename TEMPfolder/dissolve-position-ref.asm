 org $06004050
BD_PosTest:
 add #7,r14
 mov.l r14,@-r15
 sts.l pr,@-r15
 mov.l #$0603E700,r2
 mov.l #$0600631E,r1
 mov.w @r2,r0
 mov.w r0,@(10,r1)
 mov.w @(2,r2),r0
 mov.w r0,@(12,r1)
 mov.b @(4,r2),r0
 mov.b r0,@(4,r1)
 mov.b @(5,r2),r0
 mov.b r0,@(9,r1)
 mov.w @(6,r2),r0
 extu.w r0,r0
 mov r0,r3
 shlr8 r0
 shlr r0
 mov.b r0,@(5,r1)
 mov r3,r0
 shlr2 r0
 shlr r0
 and #63,r0
 mov r0,r5
 add #32,r0
 mov.b r0,@(6,r1)
 mov r3,r0
 and #7,r0
 mov.b r0,@(7,r1)
 shll2 r0
 shll2 r0
 shll2 r0
 add r5,r0
 mov.l #$0603E300,r5
 mov.b @(r0,r5),r0
 mov.b r0,@(8,r1)
 mov.l #$060029BC,r5
 jsr @r5
 nop
 mov.l #$0603E700,r1
 mov.w @(6,r1),r0
 mov r0,r2
 extu.w r2,r2
 shlr8 r2
 shlr r2
 mov.l #$0603E200,r4
 bsr BD_Position
 nop
 mov.l #$0603E608,r1
 mov.l r0,@r1
 mov.l r3,@(4,r1)
 lds.l @r15+,pr
 rts
 mov.l @r15+,r14
 lits
 include "32x/boss-dissolve-kernel.asm"

