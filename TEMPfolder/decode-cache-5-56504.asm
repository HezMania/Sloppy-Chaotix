 org $0603F620
 mov.l r1,@-r15
 mov.l r5,@-r15
 mov.l r6,@-r15
 mov.l #$2603F200,r1
 mov.l @r1,r0
 add #1,r0
 mov.l r0,@r1
 add #16,r1
 mov #64,r6
search:
 mov.l @r1,r0
 tst r0,r0
 bt empty
 cmp/eq r9,r0
 bt found
 add #16,r1
 dt r6
 bf search
 bra done
 nop
empty:
 mov.l r9,@r1
 mov.l r2,@(4,r1)
 mov.l #$060377B0,r5
 mov.l @r5,r0
 mov.l r0,@(12,r1)
found:
 mov.l @(8,r1),r0
 add #1,r0
 mov.l r0,@(8,r1)
done:
 mov.l @r15+,r6
 mov.l @r15+,r5
 mov.l @r15+,r1
 mov.l #$060375A0,r5
 mov r10,r0
 add #1,r0
 mov.l r0,@r5
 shll2 r10
 shll r10
 mov.l #$0603745E,r0
 jmp @r0
 nop
 lits
