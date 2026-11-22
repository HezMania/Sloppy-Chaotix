; Source-exact monochrome opaque runs for SSZ unity-scale body slices.
; Caller has registered dirty bounds and applied CPU/viewport clipping.
; R7/R8 first/lastY, R9 left, R10 width, R14 ordinary privateKState.
; Prefix: length.word,color.byte,pad, rowOffsets.word[], count/start/len rows.
BossMonoDraw:
        mov.l r6,@-r15
        add r9,r10
        mov.l @(32,r14),r12
        mov.l @(16,r14),r11
        mov.l @(20,r14),r13
        mov.b @(2,r12),r0
        extu.b r0,r0
        mov r0,r5
        shll8 r0
        or r0,r5
        mov r5,r0
        shll16 r0
        or r0,r5
BM_Row:
        mov r7,r0
        sub r13,r0
        mov.l @(60,r14),r1
        mov #2,r2
        tst r2,r1
        bt BM_SourceY
        mov.l @(40,r14),r2
        add #-1,r2
        sub r0,r2
        mov r2,r0
BM_SourceY:
        shll r0
        add #4,r0
        mov.w @(r0,r12),r0
        extu.w r0,r0
        mov r12,r6
        add r0,r6
        mov.b @r6+,r4
        extu.b r4,r4
        tst r4,r4
        bt BM_NextRow
BM_Run:
        mov.b @r6+,r2
        extu.b r2,r2
        mov.b @r6+,r3
        extu.b r3,r3
        mov.l @(60,r14),r0
        tst #1,r0
        bt BM_SourceX
        mov.l @(44,r14),r0
        sub r2,r0
        sub r3,r0
        mov r0,r2
BM_SourceX:
        add r11,r2
        add r2,r3
        cmp/gt r9,r2
        bt BM_LeftReady
        mov r9,r2
BM_LeftReady:
        cmp/gt r10,r3
        bf BM_RightReady
        mov r10,r3
BM_RightReady:
        cmp/ge r3,r2
        bt BM_NextRun
        sub r2,r3
        mov r7,r0
        shll8 r0
        shll r0
        add r2,r0
        mov.l @r14,r1
        add r0,r1
        mov r1,r0
        tst #1,r0
        bt BM_AlignedWord
        mov.b r5,@r1
        add #1,r1
        add #-1,r3
BM_AlignedWord:
        mov #2,r0
        cmp/hs r0,r3
        bf BM_ByteTail
        mov r1,r0
        tst #2,r0
        bt BM_AlignedLong
        mov.w r5,@r1
        add #2,r1
        add #-2,r3
BM_AlignedLong:
        mov #4,r0
        cmp/hs r0,r3
        bf BM_WordTail
BM_Long:
        mov.l r5,@r1
        add #4,r1
        add #-4,r3
        cmp/hs r0,r3
        bt BM_Long
BM_WordTail:
        mov #2,r0
        cmp/hs r0,r3
        bf BM_ByteTail
        mov.w r5,@r1
        add #2,r1
        add #-2,r3
BM_ByteTail:
        tst r3,r3
        bt BM_NextRun
        mov.b r5,@r1
BM_NextRun:
        dt r4
        bf BM_Run
BM_NextRow:
        add #1,r7
        cmp/gt r8,r7
        bf BM_Row
        mov.l @(56,r14),r0
        mov.l #KReturn,r1
        add r1,r0
        mov.l @r15+,r6
        jmp @r0
        nop
        lits
