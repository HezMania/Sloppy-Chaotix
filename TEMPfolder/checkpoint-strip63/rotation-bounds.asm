; Tight bounds for the actual angle replace duplicated pose/facing tables.
; Forward Q14 coefficients invert the renderer's Q8 sine/cosine matrix.
ComputeRotationBounds:
        sts.l pr,@-r15
        mov.l r1,@-r15
        mov.l r2,@-r15
        mov.l r5,@-r15
        mov.l r7,@-r15
        mov.l r11,@-r15
        mov.l r12,@-r15
        shll r0
        mov.l #ForwardSine,r3
        add r0,r3
        mov.w @r3,r9
        mov.w #128,r0
        add r0,r3
        mov.l #ForwardSineEnd,r4
        cmp/hs r4,r3
        bf ForwardCosReady
        mov.w #512,r0
        sub r0,r3
ForwardCosReady:
        mov.w @r3,r8
        mov.w @(4,r2),r0
        mov r0,r3
        mov.w @(8,r2),r0
        mov r0,r4
        mov.w @(2,r1),r0
        tst #1,r0
        bt ForwardFacingReady
        neg r3,r3
        add #-1,r3
        sub r4,r3
ForwardFacingReady:
        mov.w @(6,r2),r0
        mov r0,r5
        mov.w @(10,r2),r0
        mov r0,r7
        mov r3,r1
        mov r3,r2
        add r4,r2
        mov r5,r4
        add r7,r5
        mov r8,r0
        neg r9,r3
        bsr ProjectBoundsAxis
        nop
        mov.l r10,@(20,r6)
        mov.l r14,@(52,r6)
        mov r9,r0
        mov r8,r3
        bsr ProjectBoundsAxis
        nop
        mov.l r10,@(24,r6)
        mov.l r14,@(36,r6)
        mov.l @r15+,r12
        mov.l @r15+,r11
        mov.l @r15+,r7
        mov.l @r15+,r5
        mov.l @r15+,r2
        mov.l @r15+,r1
        lds.l @r15+,pr
        rts
        nop
        lits
; r0/r3 coefficients; r1/r2 horizontal and r4/r5 vertical source edges.
; Return first integer coordinate in r10 and inclusive raster extent in r14.
ProjectBoundsAxis:
        muls.w r1,r0
        sts macl,r10
        muls.w r2,r0
        sts macl,r14
        cmp/gt r14,r10
        bf ProjectFirstReady
        mov r10,r13
        mov r14,r10
        mov r13,r14
ProjectFirstReady:
        muls.w r4,r3
        sts macl,r11
        muls.w r5,r3
        sts macl,r12
        cmp/gt r12,r11
        bf ProjectSecondReady
        mov r11,r13
        mov r12,r11
        mov r13,r12
ProjectSecondReady:
        add r11,r10
        add r12,r14
        shll2 r10
        shlr16 r10
        exts.w r10,r10
        shll2 r14
        shlr16 r14
        exts.w r14,r14
        add #2,r14
        sub r10,r14
        rts
        nop
ForwardSine: incbin "32x/generated/forward-sine.bin"
ForwardSineEnd:
        cnop 0,4
