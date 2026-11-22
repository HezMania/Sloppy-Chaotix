 org $6026F6C
Hook:
 mov.l r2,@-r15
 mov.l r3,@-r15
 mov.l r4,@-r15
 mov.l r5,@-r15
 mov.l #$20004028,r1
 mov.w @r1,r4
 cmp/eq r14,r4
 bt Yes
 mov.w #$4000,r0
 xor r4,r0
 cmp/eq r14,r0
 bf No
 mov.l #$2000410A,r1
 mov.b @r1,r0
 tst #$80,r0
 bt No
Yes: mov #1,r5
 bra Record
 nop
No: mov #0,r5
Record:
 mov.l #$2602736C,r2
 mov.l @r2,r0
 tst r0,r0
 bt Done
 mov.l @(4,r2),r3
 mov r3,r0
 add #1,r0
 mov.l r0,@(4,r2)
 tst r5,r5
 bf Counted
 mov.l @(8,r2),r0
 add #1,r0
 mov.l r0,@(8,r2)
Counted:
 mov #32,r0
 cmp/hs r0,r3
 bt Done
 shll2 r3
 shll2 r3
 add #64,r2
 add r3,r2
 mov.w r14,@r2
 mov r4,r0
 mov.w r0,@(2,r2)
 mov.l #$2000410A,r1
 mov.w @r1,r0
 mov.w r0,@(4,r2)
 mov r5,r0
 mov.w r0,@(6,r2)
 mov.l #$603AE24,r1
 mov.l @r1,r0
 mov.l r0,@(8,r2)
 mov.l #$FFFFFE12,r1
 mov.w @r1,r0
 mov.w r0,@(12,r2)
 mov.l #$602CDCC,r1
 mov.l @r1,r0
 mov.w r0,@(14,r2)
Done:
 mov r5,r0
 mov.l @r15+,r5
 mov.l @r15+,r4
 mov.l @r15+,r3
 mov.l @r15+,r2
 rts
 nop
 lits
