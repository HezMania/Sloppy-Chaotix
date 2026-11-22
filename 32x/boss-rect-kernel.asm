; Compact source mode2: preceding metadata holds X1/Y1 and an odd color tag;
; the draw record holds X2/Y2. Reconstruct the original four-corner polygon.
BossCompactRect:
        mov r1,r8
        add #-2,r8
        mov.w @r8,r0
        extu.w r0,r0
        shlr r0
        and #255,r0
        mov.l @(48,r2),r3
        add r2,r3
        mov.b @(r0,r3),r0
        extu.b r0,r0
        mov.l r0,@(4,r14)
        mov.w @r1,r8
        mov.w @(2,r1),r0
        mov r0,r9
        mov.l @(40,r6),r10
        mov.l @(44,r6),r11
        add #-6,r1
        mov.w @r1,r2
        mov.w @(2,r1),r0
        mov r0,r3
        sub r8,r2
        add r10,r2
        sub r9,r3
        add r11,r3
BCR_FromCorners:
        mov.l @(56,r14),r13
        mov.l #KVertices,r0
        add r0,r13
        mov.l r13,@(44,r14)
        mov.l r2,@r13
        mov.l r3,@(4,r13)
        mov.l r10,@(8,r13)
        mov.l r3,@(12,r13)
        mov.l r10,@(16,r13)
        mov.l r11,@(20,r13)
        mov.l r2,@(24,r13)
        mov.l r11,@(28,r13)
        mov #4,r0
        mov.l r0,@(40,r14)
        cmp/gt r10,r2
        bf BCR_XReady
        mov r2,r0
        mov r10,r2
        mov r0,r10
BCR_XReady:
        cmp/gt r11,r3
        bf BCR_YReady
        mov r3,r0
        mov r11,r3
        mov r0,r11
BCR_YReady:
        mov.l r2,@(16,r14)
        mov.l r3,@(20,r14)
        mov.l r10,@(24,r14)
        mov.l r11,@(28,r14)
        mov.l @(56,r14),r0
        mov.l #EggUnionStart,r1
        add r0,r1
        jmp @r1
        nop
        lits
