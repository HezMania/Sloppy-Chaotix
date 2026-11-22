 org $0603F300
 mov.l r2,@-r15
 mov.l r3,@-r15
 mov.l #$2603F200,r2
 mov.l @r2,r0
 add #1,r0
 mov.l r0,@r2
 mov.l #$FFFFFE81,r1
 mov.b @r1,r0
 extu.b r0,r0
 mov.l r0,@(36,r2)
 mov.l @(32,r2),r3
 sub r3,r0
 extu.b r0,r0
 mov.l @(40,r2),r3
 add r0,r3
 mov.l r3,@(40,r2)
 mov.l @(44,r2),r3
 cmp/hi r3,r0
 bf maxready
 mov.l r0,@(44,r2)
maxready:
 mov.l @(48,r2),r3
 cmp/hi r0,r3
 bf minready
 mov.l r0,@(48,r2)
minready:
 mov.l r14,@(16,r2)
 mov.l #$20004028,r1
 mov.w @r1,r0
 mov.l r0,@(20,r2)
 cmp/eq r14,r0
 bt equal
 mov.w #$4000,r1
 xor r1,r0
 cmp/eq r14,r0
 bf different
 mov.l #$2000410A,r1
 mov.b @r1,r0
 mov.l r0,@(24,r2)
 tst #$80,r0
 bt consumed
 mov.l @(8,r2),r0
 add #1,r0
 mov.l r0,@(8,r2)
 bra current
 nop
equal:
 mov.l @(4,r2),r0
 add #1,r0
 mov.l r0,@(4,r2)
current:
 mov #1,r0
 bra done
 nop
consumed:
 mov.l @(12,r2),r0
 add #1,r0
 mov.l r0,@(12,r2)
 bra obsolete
 nop
different:
 mov.l @(28,r2),r0
 add #1,r0
 mov.l r0,@(28,r2)
obsolete:
 mov #0,r0
done:
 mov.l @r15+,r3
 mov.l @r15+,r2
 rts
 nop
 lits
