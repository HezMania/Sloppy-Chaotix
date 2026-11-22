; Every passage variant is resident in the selected stage bank. A control
; exchanges only its layout bytes; gameplay never reloads these masks from ROM.
UpdateCapMasks:
        mov.l #StageCapPatches,r0
        mov.l @r0,r5
        tst r5,r5
        bt CapMasksDone
        mov.l #StageFrame,r0
        mov.l @r0,r0
        and #15,r0
        mov r0,r7
        mov.l #StageCapsState,r1
        mov.l @r1,r2
        cmp/eq r2,r0
        bt CapMasksDone
        mov.l r0,@r1
        and #3,r0
        mov #102,r1
        mulu.w r1,r0
        sts macl,r0
        mov r5,r1
        add r0,r1
        mov.l #StageMaskSpace,r0
        mov.l @(12,r0),r3
        mov r3,r2
        add #34,r2
        mov #51,r4
CapUpperWords:
        mov.w @r1+,r0
        mov.w r0,@r2
        add #2,r2
        dt r4
        bf CapUpperWords
        mov r7,r0
        shlr2 r0
        and #3,r0
        mov #102,r1
        mulu.w r1,r0
        sts macl,r0
        mov.w #306,r1
        add r1,r0
        mov r5,r1
        add r0,r1
        mov.w #816,r0
        add r0,r3
        mov #51,r4
CapLowerWords:
        mov.w @r1+,r0
        mov.w r0,@r3
        add #2,r3
        dt r4
        bf CapLowerWords
        mov.l #StageMaskBank,r1
        mov.l @r1,r0
        add #1,r0
        mov.l r0,@r1
        mov.l #$FFFFFE92,r1
        mov #$11,r0
        mov.b r0,@r1
CapMasksDone:
        rts
        nop
        lits
