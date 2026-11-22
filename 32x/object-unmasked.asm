; Fully visible, unmasked byte primitives need no per-scanline dispatch.
; Uses the overwrite window, where zero pixels retain sprites underneath.
DrawUnmaskedObject:
        bra UnmaskedBegin
        nop
NoObjectPixels:
        rts
        mov #1,r0
UnmaskedClipped:
        bra UnmaskedClipRoutine
        nop
UnmaskedReject:
        rts
        mov #0,r0
UnmaskedBegin:
        mov.l @(60,r6),r0
        mov.l #NoObjectPixels,r1
        cmp/eq r1,r0
        bt NoObjectPixels
        tst r12,r12
        bt UnmaskedKindReady
        mov r12,r0
        cmp/eq #1,r0
        bf UnmaskedReject
        mov.l @(12,r6),r0
        mov.w #256,r1
        cmp/eq r1,r0
        bt UnmaskedKindReady
        neg r1,r1
        cmp/eq r1,r0
        bf UnmaskedReject
UnmaskedKindReady:
        mov #1,r0
        cmp/eq r10,r0
        bf UnmaskedReject
        mov.l @(24,r6),r0
        tst r0,r0
        bf UnmaskedBounds
        mov.l @(60,r6),r0
        mov.l #NoTerrainMaskRow,r1
        cmp/eq r1,r0
        bf UnmaskedReject
UnmaskedBounds:
        mov.l @(16,r6),r13
        cmp/pz r13
        bf UnmaskedClipped
        cmp/pz r14
        bf UnmaskedClipped
        mov.l @(4,r6),r3
        mov.l @(8,r6),r4
        mov.w #320,r0
        sub r3,r0
        cmp/gt r0,r13
        bt UnmaskedClipped
        mov.w #224,r0
        sub r4,r0
        cmp/gt r0,r14
        bt UnmaskedClipped
        mov r14,r0
        shll8 r0
        shll r0
        add r13,r0
        mov.l #ObjectFrameOrigin,r1
        mov.l @r1,r8
        add r0,r8
        mov.l @r6,r7
        mov.l @(12,r6),r1
        tst r12,r12
        bt UnmaskedSourceReady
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
        bt UnmaskedPositiveStride
        neg r2,r2
UnmaskedPositiveStride:
        mov r2,r1
UnmaskedSourceReady:
        sub r3,r1
        mov.w #512,r2
        sub r3,r2
        mov r8,r0
UnmaskedLongProbe:
        mov r0,r5
        mov r8,r0
        or r7,r0
        or r1,r0
        or r3,r0
        tst #3,r0
        bf UnmaskedOriginalAlignment
        mov r3,r0
        tst #7,r0
        bf UnmaskedOriginalAlignment
        bra UnmaskedLongBegin
        nop
UnmaskedOriginalAlignment:
        mov r5,r0
        tst #1,r0
        bf UnmaskedByteRow
UnmaskedWordRow:
        mov r3,r5
        mov r3,r0
        tst #15,r0
        bf UnmaskedWordRow8
        shlr2 r5
        shlr2 r5
UnmaskedWords16:
        mov.w @r7+,r0
        mov.w r0,@r8
        mov.w @r7+,r0
        mov.w r0,@(2,r8)
        mov.w @r7+,r0
        mov.w r0,@(4,r8)
        mov.w @r7+,r0
        mov.w r0,@(6,r8)
        mov.w @r7+,r0
        mov.w r0,@(8,r8)
        mov.w @r7+,r0
        mov.w r0,@(10,r8)
        mov.w @r7+,r0
        mov.w r0,@(12,r8)
        mov.w @r7+,r0
        mov.w r0,@(14,r8)
        add #16,r8
        dt r5
        bf UnmaskedWords16
        bra UnmaskedWordRowDone
        nop
UnmaskedWordRow8:
        shlr2 r5
        shlr r5
        tst r5,r5
        bt UnmaskedWordTail
UnmaskedWords8:
        mov.w @r7+,r0
        mov.w r0,@r8
        mov.w @r7+,r0
        mov.w r0,@(2,r8)
        mov.w @r7+,r0
        mov.w r0,@(4,r8)
        mov.w @r7+,r0
        mov.w r0,@(6,r8)
        add #8,r8
        dt r5
        bf UnmaskedWords8
UnmaskedWordTail:
        mov r3,r0
        and #7,r0
        mov r0,r5
        shlr r5
        tst r5,r5
        bt UnmaskedWordRowDone
UnmaskedWord:
        mov.w @r7+,r0
        mov.w r0,@r8
        add #2,r8
        dt r5
        bf UnmaskedWord
UnmaskedWordRowDone:
        add r1,r7
        add r2,r8
        dt r4
        bf UnmaskedWordRow
        rts
        mov #1,r0
UnmaskedByteRow:
        mov r3,r0
        tst #15,r0
        bf UnmaskedByteRow8
        mov r3,r5
        shlr2 r5
        shlr2 r5
UnmaskedBytes16:
        mov.b @r7+,r0
        mov.b r0,@r8
        mov.b @r7+,r0
        mov.b r0,@(1,r8)
        mov.b @r7+,r0
        mov.b r0,@(2,r8)
        mov.b @r7+,r0
        mov.b r0,@(3,r8)
        mov.b @r7+,r0
        mov.b r0,@(4,r8)
        mov.b @r7+,r0
        mov.b r0,@(5,r8)
        mov.b @r7+,r0
        mov.b r0,@(6,r8)
        mov.b @r7+,r0
        mov.b r0,@(7,r8)
        mov.b @r7+,r0
        mov.b r0,@(8,r8)
        mov.b @r7+,r0
        mov.b r0,@(9,r8)
        mov.b @r7+,r0
        mov.b r0,@(10,r8)
        mov.b @r7+,r0
        mov.b r0,@(11,r8)
        mov.b @r7+,r0
        mov.b r0,@(12,r8)
        mov.b @r7+,r0
        mov.b r0,@(13,r8)
        mov.b @r7+,r0
        mov.b r0,@(14,r8)
        mov.b @r7+,r0
        mov.b r0,@(15,r8)
        add #16,r8
        dt r5
        bf UnmaskedBytes16
        bra UnmaskedByteRowDone
        nop
UnmaskedByteRow8:
        mov r3,r5
        shlr2 r5
        shlr r5
        tst r5,r5
        bt UnmaskedByteTail
UnmaskedBytes8:
        mov.b @r7+,r0
        mov.b r0,@r8
        mov.b @r7+,r0
        mov.b r0,@(1,r8)
        mov.b @r7+,r0
        mov.b r0,@(2,r8)
        mov.b @r7+,r0
        mov.b r0,@(3,r8)
        mov.b @r7+,r0
        mov.b r0,@(4,r8)
        mov.b @r7+,r0
        mov.b r0,@(5,r8)
        mov.b @r7+,r0
        mov.b r0,@(6,r8)
        mov.b @r7+,r0
        mov.b r0,@(7,r8)
        add #8,r8
        dt r5
        bf UnmaskedBytes8
UnmaskedByteTail:
        mov r3,r0
        and #7,r0
        mov r0,r5
        tst r5,r5
        bt UnmaskedByteRowDone
UnmaskedByte:
        mov.b @r7+,r0
        mov.b r0,@r8
        add #1,r8
        dt r5
        bf UnmaskedByte
UnmaskedByteRowDone:
        add r1,r7
        add r2,r8
        dt r4
        bf UnmaskedByteRow
        rts
        mov #1,r0
UnmaskedLongBegin:
        mov r3,r0
        tst #15,r0
        bf UnmaskedLong8Row
UnmaskedLong16Row:
        mov r3,r5
        shlr2 r5
        shlr2 r5
UnmaskedLong16:
        mov.l @r7+,r0
        mov.l r0,@r8
        mov.l @r7+,r0
        mov.l r0,@(4,r8)
        mov.l @r7+,r0
        mov.l r0,@(8,r8)
        mov.l @r7+,r0
        mov.l r0,@(12,r8)
        add #16,r8
        dt r5
        bf UnmaskedLong16
        add r1,r7
        add r2,r8
        dt r4
        bf UnmaskedLong16Row
        rts
        mov #1,r0
UnmaskedLong8Row:
        mov r3,r5
        shlr2 r5
        shlr r5
UnmaskedLong8:
        mov.l @r7+,r0
        mov.l r0,@r8
        mov.l @r7+,r0
        mov.l r0,@(4,r8)
        add #8,r8
        dt r5
        bf UnmaskedLong8
        add r1,r7
        add r2,r8
        dt r4
        bf UnmaskedLong8Row
        rts
        mov #1,r0
        lits

        include "32x/clipped-object.asm"
