; Lossless packed-nibble unity rendering, after ordinary CPU/viewport bounds.
; The caller selects no horizontal reflection; either nibble phase is valid.
BossKaiPackedUnity:
        mov.l @(44,r14),r12
        shlr r12
        mov r12,r3
        mov r7,r1
        mov.l @(20,r14),r0
        sub r0,r1
        mov.l @(60,r14),r0
        tst #2,r0
        bt BKU_FirstSourceRow
        mov.l @(40,r14),r0
        add #-1,r0
        sub r1,r0
        mov r0,r1
        neg r3,r3
BKU_FirstSourceRow:
        mov.l r3,@(28,r14)
        mulu.w r12,r1
        sts macl,r0
        mov.l @(32,r14),r1
        add r0,r1
        mov r9,r0
        mov.l @(16,r14),r2
        sub r2,r0
        mov r0,r2
        and #1,r0
        mov.l r0,@(36,r14)
        shlr r2
        add r2,r1
        mov.l r1,@(24,r14)
        mov.l @(56,r14),r12
        mov.l #EggBankOffset,r0
        add r12,r0
        mov.l @r0,r0
        sub r0,r12
        mov.l @(44,r12),r0
        add r0,r12
BKU_Row:
        mov.l @(24,r14),r11
        mov.l @(28,r14),r0
        add r11,r0
        mov.l r0,@(24,r14)
        mov r7,r0
        shll8 r0
        shll r0
        add r9,r0
        mov.l @r14,r3
        add r0,r3
        mov r10,r13
        mov.l @(36,r14),r4
        mov r3,r0
        tst #3,r0
        bf BKU_OnePixel
BKU_Group:
        mov.l @(16,r14),r0
        and #1,r0
        mov r0,r4
        mov #4,r0
        cmp/hs r0,r13
        bf BKU_OnePixel
        tst r4,r4
        bt BKU_EvenPacked
        mov.b @r11+,r0
        extu.b r0,r4
        shll8 r4
        mov.b @r11+,r0
        extu.b r0,r0
        or r0,r4
        shll2 r4
        shll2 r4
        extu.w r4,r4
        mov.b @r11,r0
        shlr2 r0
        shlr2 r0
        and #15,r0
        or r0,r4
        mov r4,r1
        extu.b r1,r1
        bra BKU_PackedReady
        nop
BKU_EvenPacked:
        mov.b @r11+,r0
        extu.b r0,r4
        mov.b @r11+,r0
        extu.b r0,r1
        shll8 r4
        or r1,r4
BKU_PackedReady:
        tst r4,r4
        bt BKU_SkipFour
        mov r4,r0
        shlr8 r0
        shll r0
        mov.w @(r0,r12),r2
        extu.w r2,r2
        shll16 r2
        mov r1,r0
        shll r0
        mov.w @(r0,r12),r0
        extu.w r0,r0
        or r2,r0
        mov.l r0,@r3
BKU_SkipFour:
        add #4,r3
        add #-4,r13
        tst r13,r13
        bt BKU_NextRow
        bra BKU_Group
        nop
BKU_OnePixel:
        mov.b @r11,r0
        tst r4,r4
        bf BKU_LowPixel
        shlr2 r0
        shlr2 r0
        and #15,r0
        mov #1,r4
        bra BKU_PixelReady
        nop
BKU_LowPixel:
        and #15,r0
        add #1,r11
        mov #0,r4
BKU_PixelReady:
        tst r0,r0
        bt BKU_PixelSkip
        shll r0
        mov.w @(r0,r12),r0
        mov.b r0,@r3
BKU_PixelSkip:
        add #1,r3
        add #-1,r13
        tst r13,r13
        bt BKU_NextRow
        mov r3,r0
        tst #3,r0
        bf BKU_OnePixel
        bra BKU_Group
        nop
BKU_NextRow:
        add #1,r7
        cmp/gt r8,r7
        bt BKU_Done
        bra BKU_Row
        nop
BKU_Done:
        mov.l @(56,r14),r0
        mov.l #KReturn,r1
        add r1,r0
        jmp @r0
        nop
        lits
