 org $06004050
NP_Test:
 mov.l r4,@-r15
 mov.l r6,@-r15
 mov.l r7,@-r15
 mov.l r10,@-r15
 mov.l r13,@-r15
 mov.l r14,@-r15
 sts.l pr,@-r15
 mov.l #$0603E700,r10
 mov.w @(6,r10),r0
 extu.w r0,r0
 mov r0,r5
 shlr8 r0
 shlr r0
 mov r0,r2
 mov.l #$0603E200,r14
 mov.w #$1111,r4
 mov.w #$2222,r6
 mov.w #$3333,r7
 mov.w #$4444,r13
 include "32x/boss-dissolve-position-inline.asm"
 mov.l #$0603E608,r1
 mov.l r0,@r1
 mov.l r3,@(4,r1)
 mov.l r4,@(8,r1)
 mov.l r6,@(12,r1)
 mov.l r7,@(16,r1)
 mov.l r13,@(20,r1)
 lds.l @r15+,pr
 mov.l @r15+,r14
 mov.l @r15+,r13
 mov.l @r15+,r10
 mov.l @r15+,r7
 mov.l @r15+,r6
 rts
 mov.l @r15+,r4
 lits
