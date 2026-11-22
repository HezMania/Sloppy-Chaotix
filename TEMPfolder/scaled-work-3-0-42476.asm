 org $0603F300
 mov.l #$2603F200,r1
 mov.l @r15,r0
 mov.l r0,@r1
 mov.l @(8,r1),r0
 tst r0,r0
 bf timer_ready
 mov.l #$FFFFFE80,r0
 mov.w #$A527,r7
 mov.w r7,@r0
timer_ready:
 mov.l #$FFFFFE81,r0
 mov.b @r0,r0
 extu.b r0,r0
 mov.l r0,@(4,r1)
 mov.l #finished,r0
 mov.l r0,@r15
 mov.l @(60,r14),r0
 and #3,r0
 mov.l r0,@(60,r14)
 mov.l @(20,r14),r7
 cmp/pz r7
 bf negative_top
 mov.l #$06020376,r0
 jmp @r0
 nop
negative_top:
 mov.l #$06020374,r0
 jmp @r0
 nop
finished:
 mov.l r0,@-r15
 mov.l r2,@-r15
 mov.l #$2603F200,r1
 mov.l #$FFFFFE81,r0
 mov.b @r0,r0
 extu.b r0,r0
 mov.l @(4,r1),r2
 sub r2,r0
 extu.b r0,r0
 mov.l @(12,r1),r2
 add r0,r2
 mov.l r2,@(12,r1)
 mov.l @(16,r1),r2
 cmp/hi r2,r0
 bf max_ready
 mov.l r0,@(16,r1)
max_ready:
 mov.l @(8,r1),r0
 add #1,r0
 mov.l r0,@(8,r1)
 mov.l @r1,r1
 lds r1,pr
 mov.l @r15+,r2
 mov.l @r15+,r0
 mov #0,r1
 rts
 nop
 lits
