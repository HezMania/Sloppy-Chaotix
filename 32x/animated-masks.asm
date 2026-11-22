; All three mask poses stay resident beside the selected level's layout.
UpdateAnimatedMasks:
        mov.l #StageAnimationPatches,r0
        mov.l @r0,r5
        tst r5,r5
        bt AnimatedMasksDone
        mov.l #StageFrame,r0
        mov.l @r0,r0
        shlr8 r0
        and #255,r0
        mov r0,r7
        mov.l #StageAnimationState,r1
        mov.l @r1,r2
        cmp/eq r2,r0
        bt AnimatedMasksDone
        mov.l r0,@r1
        mov.l @r5+,r4
AnimatedMaskNext:
        mov.l @r5+,r2
        mov.l #StageMaskSpace,r0
        add r0,r2
        mov.l @r5+,r1
        mov r7,r0
AnimatedMaskShift:
        tst r1,r1
        bt AnimatedMaskPose
        shlr r0
        bra AnimatedMaskShift
        add #-1,r1
AnimatedMaskPose:
        and #3,r0
        shll2 r0
        shll2 r0
        shll r0
        mov r5,r1
        add r0,r1
        mov #8,r3
AnimatedMaskLong:
        mov.l @r1+,r0
        mov.l r0,@r2
        add #4,r2
        dt r3
        bf AnimatedMaskLong
        add #96,r5
        dt r4
        bf AnimatedMaskNext
        mov.l #StageMaskBank,r1
        mov.l @r1,r0
        add #1,r0
        mov.l r0,@r1
        mov.l #$FFFFFE92,r1
        mov #$11,r0
        mov.b r0,@r1
AnimatedMasksDone:
        rts
        nop
        lits
StageAnimationPatches: dc.l 0
StageAnimationState: dc.l -1
