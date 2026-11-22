; Small sprites use four resolved terrain-block pointers for all their rows.
; This preserves exact native foreground occlusion during a 32-ring burst.
DrawSmallMaskedObject:
        tst r12,r12
        bf SmallMaskReject
        mov #1,r0
        cmp/eq r10,r0
        bf SmallMaskReject
        mov r6,r1
        add #88,r1
        mov.l @r1,r0
        tst r0,r0
        bt SmallMaskReject
        mov.l @(16,r6),r13
        cmp/pz r13
        bf SmallMaskReject
        cmp/pz r14
        bf SmallMaskReject
        mov.l @(4,r6),r3
        mov.l @(8,r6),r4
        mov.w #320,r0
        sub r3,r0
        cmp/gt r0,r13
        bt SmallMaskReject
        mov.w #224,r0
        sub r4,r0
        cmp/gt r0,r14
        bt SmallMaskReject
        bra SmallMaskStart
        nop
SmallMaskReject:
        rts
        mov #0,r0
SmallMaskStart:
        mov r14,r0
        shll8 r0
        shll r0
        add r13,r0
        mov.l #ObjectFrameOrigin,r1
        mov.l @r1,r8
        add r0,r8
        mov.l @r6,r7
        mov.l #$20000000+PackedFrame,r1
        mov.w @(12,r1),r0
        add r13,r0
        and #15,r0
        shll r0
        mov #30,r2
        sub r0,r2
        mov r2,r0
        mov.l #MaskBits,r2
        mov.w @(r0,r2),r11
        extu.w r11,r11
        mov.w @(14,r1),r0
        add r14,r0
        and #15,r0
        mov r0,r10
        mov.l @(12,r6),r9
        sub r3,r9
        mov.w #512,r12
        sub r3,r12
        mov r3,r0
        shll r0
        add #-4,r0
        mov.l #SmallVisibleBits,r1
        mov.l @(r0,r1),r13
SmallMaskRow:
        mov r6,r1
        add #64,r1
        mov r10,r0
        tst #16,r0
        bt SmallMaskTop
        add #8,r1
SmallMaskTop:
        and #15,r0
        shll r0
        mov.l @r1,r2
        mov.w @(r0,r2),r2
        shll16 r2
        mov.l @(4,r1),r1
        mov.w @(r0,r1),r0
        extu.w r0,r0
        or r0,r2
        dmulu.l r11,r2
        sts macl,r2
        and r13,r2
        mov r3,r5
        cmp/eq r13,r2
        bt SmallMaskSkipRow
        tst r2,r2
        bt SmallMaskClearRow
        mov r3,r0
        tst #7,r0
        bf SmallMaskPixel
        shlr2 r5
        shlr r5
SmallMaskPixels8:
        mov.b @r7+,r0
        shll r2
        bt SmallMaskHidden0
        mov.b r0,@(0,r8)
SmallMaskHidden0:
        mov.b @r7+,r0
        shll r2
        bt SmallMaskHidden1
        mov.b r0,@(1,r8)
SmallMaskHidden1:
        mov.b @r7+,r0
        shll r2
        bt SmallMaskHidden2
        mov.b r0,@(2,r8)
SmallMaskHidden2:
        mov.b @r7+,r0
        shll r2
        bt SmallMaskHidden3
        mov.b r0,@(3,r8)
SmallMaskHidden3:
        mov.b @r7+,r0
        shll r2
        bt SmallMaskHidden4
        mov.b r0,@(4,r8)
SmallMaskHidden4:
        mov.b @r7+,r0
        shll r2
        bt SmallMaskHidden5
        mov.b r0,@(5,r8)
SmallMaskHidden5:
        mov.b @r7+,r0
        shll r2
        bt SmallMaskHidden6
        mov.b r0,@(6,r8)
SmallMaskHidden6:
        mov.b @r7+,r0
        shll r2
        bt SmallMaskHidden7
        mov.b r0,@(7,r8)
SmallMaskHidden7:
        add #8,r8
        dt r5
        bf SmallMaskPixels8
        bra SmallMaskRowDone
        nop
SmallMaskPixel:
        mov.b @r7+,r0
        shll r2
        bt SmallMaskHidden
        mov.b r0,@r8
SmallMaskHidden:
        add #1,r8
        dt r5
        bf SmallMaskPixel
        bra SmallMaskRowDone
        nop
SmallMaskSkipRow:
        add r3,r7
        add r3,r8
        bra SmallMaskRowDone
        nop
SmallMaskClearRow:
        mov r8,r0
        tst #1,r0
        bf SmallMaskClearByte
        mov r3,r0
        tst #7,r0
        bf SmallMaskClearSlowWords
        shlr2 r5
        shlr r5
SmallMaskClearWords8:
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
        bf SmallMaskClearWords8
        bra SmallMaskRowDone
        nop
SmallMaskClearSlowWords:
        shlr r5
SmallMaskClearWord:
        mov.w @r7+,r0
        mov.w r0,@r8
        add #2,r8
        dt r5
        bf SmallMaskClearWord
        bra SmallMaskRowDone
        nop
SmallMaskClearByte:
        mov r3,r0
        tst #7,r0
        bf SmallMaskClearSlowByte
        shlr2 r5
        shlr r5
SmallMaskClearBytes8:
        mov.b @r7+,r0
        mov.b r0,@(0,r8)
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
        bf SmallMaskClearBytes8
        bra SmallMaskRowDone
        nop
SmallMaskClearSlowByte:
        mov.b @r7+,r0
        mov.b r0,@r8
        add #1,r8
        dt r5
        bf SmallMaskClearSlowByte
SmallMaskRowDone:
        add r9,r7
        add r12,r8
        add #1,r10
        dt r4
        bt SmallMaskFinished
        bra SmallMaskRow
        nop
SmallMaskFinished:
        rts
        mov #1,r0
        lits
SmallVisibleBits:
        dc.l $C0000000,$F0000000,$FC000000,$FF000000
        dc.l $FFC00000,$FFF00000,$FFFC0000,$FFFF0000
