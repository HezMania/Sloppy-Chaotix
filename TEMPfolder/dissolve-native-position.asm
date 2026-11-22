 org $06004050
NP_Test:
 mov.l r14,@-r15
 sts.l pr,@-r15
 add #7,r14
 mov.l #$0603E700,r1
 mov.w @(6,r1),r0
 extu.w r0,r0
 shlr8 r0
 shlr r0
 mov r0,r2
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
