; Clip a raw unmasked primitive before entering the existing word/byte blitters.
; Pointer/stride adjustments retain overwrite-window zero transparency.
UnmaskedClipRoutine:
        mov.l @(4,r6),r3
        mov.l @(8,r6),r4
        mov.l @r6,r7
        mov.l @(12,r6),r1
        tst r12,r12
        bt ClipSourceReady
        mov.l #VerticalWidth,r0
        mov.l @r0,r2
        mov r7,r0
        shlr8 r0
        mulu.w r2,r0
        sts macl,r7
        mov.l #VerticalSource,r0
        mov.l @r0,r0
        add r0,r7
        cmp/pz r1
        bt ClipPositiveStride
        neg r2,r2
ClipPositiveStride:
        mov r2,r1
ClipSourceReady:
        cmp/pz r14
        bt ClipBottom
        muls.w r14,r1
        sts macl,r0
        sub r0,r7
        add r14,r4
        mov #0,r14
ClipBottom:
        mov.w #224,r0
        sub r14,r0
        cmp/gt r0,r4
        bf ClipHeightReady
        mov r0,r4
ClipHeightReady:
        cmp/pl r4
        bf ClipNothing
        cmp/pz r13
        bt ClipRight
        sub r13,r7
        add r13,r3
        mov #0,r13
ClipRight:
        mov.w #320,r0
        sub r13,r0
        cmp/gt r0,r3
        bf ClipWidthReady
        mov r0,r3
ClipWidthReady:
        cmp/pl r3
        bf ClipNothing
        mov r14,r0
        shll8 r0
        shll r0
        add r13,r0
        mov.l #ObjectFrameOrigin,r2
        mov.l @r2,r8
        add r0,r8
        sub r3,r1
        mov.w #512,r2
        sub r3,r2
        mov r8,r0
        or r7,r0
        or r3,r0
        bra UnmaskedLongProbe
        nop
ClipNothing:
        rts
        mov #1,r0
        lits
