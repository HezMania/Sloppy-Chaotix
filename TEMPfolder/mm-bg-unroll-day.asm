        org 0
MMBackdropDraw8:
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        mov.l r12,@-r15
        mov.l r13,@-r15
        mov.l #$24000200,r0
        mov r2,r6
        sub r0,r6
        mov r6,r4
        shlr8 r6
        shlr r6
        mov.w #224,r5
        sub r6,r5
        cmp/pl r5
        bf MM8Done
        cmp/gt r5,r3
        bf MM8Height
        mov r5,r3
MM8Height:
        mov.w #511,r0
        and r0,r4
        mov.l @(44,r1),r12
        add r1,r12
        shll r6
        add r6,r12
        mov.l @(56,r1),r13
        add r1,r13
        mov.w #512,r10
        sub r7,r10
        mov.w #320,r9
        sub r4,r9
        cmp/pz r9
        bt MM8XAvailable
        mov #0,r9
MM8XAvailable:
        cmp/gt r7,r9
        bf MM8XClipped
        mov r7,r9
MM8XClipped:
        mov r7,r8
        sub r9,r8
        shlr2 r8
        shlr2 r9
MM8Row:
        mov.w @r12+,r0
        mov r9,r7
        tst r7,r7
        bt MM8Tail
        cmp/pz r0
        bt MM8Uniform
        extu.w r0,r0
        mov.w #$7FFF,r1
        and r1,r0
        add r13,r0
        add r4,r0
        mov r0,r1
MM8Copy:
        mov r7,r0
        and #7,r0
        mov r0,r5
        shlr2 r7
        shlr r7
        tst r7,r7
        bt MM8CopyRest
MM8CopyFour:
        mov.l @r1+,r0
        mov.l r0,@r2
        mov.l @r1+,r0
        mov.l r0,@(4,r2)
        mov.l @r1+,r0
        mov.l r0,@(8,r2)
        mov.l @r1+,r0
        mov.l r0,@(12,r2)
        mov.l @r1+,r0
        mov.l r0,@(16,r2)
        mov.l @r1+,r0
        mov.l r0,@(20,r2)
        mov.l @r1+,r0
        mov.l r0,@(24,r2)
        mov.l @r1+,r0
        mov.l r0,@(28,r2)
        add #32,r2
        dt r7
        bf MM8CopyFour
MM8CopyRest:
        mov r5,r7
        tst r7,r7
        bt MM8Tail
MM8CopyOne:
        mov.l @r1+,r0
        mov.l r0,@r2
        add #4,r2
        dt r7
        bf MM8CopyOne
        bra MM8Tail
        nop
MM8Uniform:
        mov r0,r6
        shll16 r6
        or r0,r6
MM8UniformPixels:
        mov r7,r0
        and #7,r0
        mov r0,r5
        shlr2 r7
        shlr r7
        tst r7,r7
        bt MM8UniformPixelsRest
MM8UniformPixelsFour:
        mov.l r6,@r2
        mov.l r6,@(4,r2)
        mov.l r6,@(8,r2)
        mov.l r6,@(12,r2)
        mov.l r6,@(16,r2)
        mov.l r6,@(20,r2)
        mov.l r6,@(24,r2)
        mov.l r6,@(28,r2)
        add #32,r2
        dt r7
        bf MM8UniformPixelsFour
MM8UniformPixelsRest:
        mov r5,r7
        tst r7,r7
        bt MM8Tail
MM8UniformPixelsOne:
        mov.l r6,@r2
        add #4,r2
        dt r7
        bf MM8UniformPixelsOne
MM8Tail:
        mov r8,r7
        tst r7,r7
        bt MM8Next
        mov #0,r0
MM8Zero:
        mov.l r0,@r2
        add #4,r2
        dt r7
        bf MM8Zero
MM8Next:
        add r10,r2
        dt r3
        bf MM8Row
MM8Done:
        mov.l @r15+,r13
        mov.l @r15+,r12
        mov.l @r15+,r10
        mov.l @r15+,r9
        mov.l @r15+,r8
        rts
        nop
        lits
