; Cache a reversed raw primitive so large mirrored scenery can use word blits.
ResolveMirroredObject:
        mov.l #$2603F300,r5
        mov.l @r5,r0
        add #1,r0
        mov.l r0,@r5
        mulu.w r3,r4
        sts macl,r0
        mov.w #4096,r5
        cmp/hi r5,r0
        bt MirroredObjectDone
        mov.l #MirroredObjectSource,r8
        mov.w #256,r5
        cmp/hi r5,r0
        bt MirroredLargeSelect
        mov.l @(12,r8),r5
        mov.l #MirroredObjectPixels,r1
        cmp/eq r1,r5
        bf MirroredSmallReady
        mov #0,r5
        mov.l r5,@(8,r8)
MirroredSmallReady:
        bra MirroredKeyReady
        nop
MirroredLargeSelect:
        mov.l #MirroredObjectPixels+256,r1
        mov.w #3840,r5
        cmp/hi r5,r0
        bf MirroredLargeReady
        mov.l #MirroredObjectPixels,r1
        mov #0,r5
        mov.l r5,@r8
MirroredLargeReady:
        add #8,r8
        mov.l r1,@(4,r8)
MirroredKeyReady:
        mov.l @r8,r0
        cmp/eq r9,r0
        bt MirroredObjectReady
        sts macl,r7
        mov.l #$2603F300,r5
        mov.l @(4,r5),r0
        mov r0,r1
        add #1,r1
        mov.l r1,@(4,r5)
        and #63,r0
        shll2 r0
        shll r0
        mov.l #$2603F340,r11
        add r0,r11
        mov.l r9,@r11
        mov.l r7,@(4,r11)
        mov.l @(8,r5),r0
        add r7,r0
        mov.l r0,@(8,r5)
        mov.l r9,@r8
        mov.l @(4,r8),r1
        mov r4,r7
        mov r3,r0
        tst #3,r0
        bf MirroredObjectWordRow
MirroredObjectLongRow:
        mov r9,r11
        add r3,r11
        add #-4,r11
        mov r3,r5
        shlr2 r5
MirroredObjectLong:
        mov.l @r11,r0
        swap.b r0,r0
        swap.w r0,r0
        swap.b r0,r0
        mov.l r0,@r1
        add #4,r1
        add #-4,r11
        dt r5
        bf MirroredObjectLong
        add r3,r9
        dt r7
        bf MirroredObjectLongRow
        bra MirroredObjectReady
        nop
MirroredObjectWordRow:
        mov r9,r11
        add r3,r11
        add #-2,r11
        mov r3,r5
        shlr r5
MirroredObjectWord:
        mov.w @r11,r0
        swap.b r0,r0
        mov.w r0,@r1
        add #2,r1
        add #-2,r11
        dt r5
        bf MirroredObjectWord
        add r3,r9
        dt r7
        bf MirroredObjectWordRow
MirroredObjectReady:
        mov.l @(4,r8),r9
        mov r2,r0
        and #2,r0
        mov r0,r2
        mov #1,r10
MirroredObjectDone:
        rts
        nop
        lits
MirroredObjectSource: dc.l 0,MirroredObjectPixels,0,MirroredObjectPixels+256
MirroredObjectPixels: dcb.b 4096,0
