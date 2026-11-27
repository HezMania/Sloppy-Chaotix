; Capture-time boss expansion. ObjectCommitted remains owned by BP_Pending.
; Entry inherits CaptureObjects' saved R2. Preserve its untouched registers.
        if EggMasterMode=0
BossCaptureCompounds:
        mov.l r3,@-r15
        mov.l r6,@-r15
        mov.l r7,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        mov.l r11,@-r15
        mov.l r12,@-r15
        mov.l r13,@-r15
        if BossCaptureCatalogue|BossCaptureBBZ
        mova BossCompoundCatalogAddress,r0
        mov.l @r0,r6
        endc
        mov.l #$20000000+ObjectCommittedCount,r0
        mov.l @r0,r4
        mov.l #$20000000+ObjectCommitted,r1
        mov.l #$20000000+ObjectFrame,r2
        mov #0,r5
BCC_Next:
        tst r4,r4
        bf BCC_HasRecord
        bra BCC_Done
        nop
BCC_HasRecord:
        mov.w @(4,r1),r0
        extu.w r0,r0
        mov r0,r3
        mov.w #$FC07,r7
        and r7,r0
        mov.w #$C003,r7
        extu.w r7,r7
        cmp/eq r7,r0
        bf BCC_Copy
        mov #2,r0
        cmp/hs r0,r4
        bf BCC_Copy
        mov.w @(10,r1),r0
        mov.w #$C4FF,r7
        and r7,r0
        cmp/eq r7,r0
        bf BCC_Copy
        mov r3,r0
        shlr2 r0
        shlr r0
        and #127,r0
        cmp/eq #127,r0
        bt BCC_Dynamic
        if BossCaptureBBZ
        mov #9,r7
        cmp/hi r7,r0
        bt BCC_Copy
        mov r6,r8
        mov #7,r7
        cmp/hi r7,r0
        bt BCC_BBZLongList
        mov #8,r9
        sub r0,r9
        shll2 r0
        add r0,r8
        bra BCC_Scales
        nop
BCC_BBZLongList:
        add #32,r8
        mov #10,r9
        cmp/eq #9,r0
        bt BCC_Scales
        add #32,r8
        mov #2,r9
        bra BCC_Scales
        nop
        else
        if BossCaptureCatalogue
        mov.w @r6,r7
        extu.w r7,r7
        cmp/hs r7,r0
        bt BCC_Copy
        shll r0
        mov r6,r8
        add #2,r8
        mov.w @(r0,r8),r7
        add #2,r0
        mov.w @(r0,r8),r9
        extu.w r7,r7
        extu.w r9,r9
        sub r7,r9
        shlr2 r9
        tst r9,r9
        bt BCC_Copy
        mov r6,r8
        add r7,r8
        bra BCC_Scales
        nop
        else
        bra BCC_Copy
        nop
        endc
        endc
BCC_Dynamic:
        ; Native validates the known Work tuple list and reserves its full N.
        mov #BossCaptureDynamicParts,r9
        mov r1,r8
        add #12,r8
BCC_Scales:
        mov.w @r1,r10
        mov.w @(2,r1),r0
        mov r0,r11
        mov.w #256,r0
        tst r10,r10
        bf BCC_XScale
        mov r0,r10
BCC_XScale:
        tst r11,r11
        bf BCC_YScale
        mov r0,r11
BCC_YScale:
        mov r9,r7
        cmp/eq r0,r10
        bf BCC_ExplicitCount
        cmp/eq r0,r11
        bt BCC_CountReady
BCC_ExplicitCount:
        shll r7
BCC_CountReady:
        cmp/hi r4,r7
        bt BCC_Copy
        mov.w @(6,r1),r0
        mov r0,r12
        mov.w @(8,r1),r0
        mov r0,r13
        mov.w @(10,r1),r0
        mov #-128,r3
        and r0,r3
        sub r7,r4
        mov r7,r0
        shll r0
        add r7,r0
        shll r0
        add r0,r1
BCC_Part:
        mov.w #256,r0
        cmp/eq r0,r10
        bf BCC_Scale
        cmp/eq r0,r11
        bt BCC_X
BCC_Scale:
        mov.w r10,@r2
        add #2,r2
        mov.w r11,@r2
        add #2,r2
        mov.w #$C001,r0
        mov.w r0,@r2
        add #2,r2
        add #1,r5
BCC_X:
        mov.b @(1,r8),r0
        exts.b r0,r7
        mov r3,r0
        shlr8 r0
        tst #1,r0
        bt BCC_XReady
        neg r7,r7
BCC_XReady:
        add r12,r7
        mov.w r7,@r2
        add #2,r2
        mov.b @r8,r7
        mov r3,r0
        shlr8 r0
        tst #2,r0
        bt BCC_YReady
        neg r7,r7
BCC_YReady:
        add r13,r7
        mov.w r7,@r2
        add #2,r2
        mov.b @(2,r8),r0
        extu.b r0,r7
        mov.b @(3,r8),r0
        and #3,r0
        shll8 r0
        xor r3,r0
        or r7,r0
        mov.w r0,@r2
        add #2,r2
        add #1,r5
        add #4,r8
        dt r9
        bf BCC_Part
        bra BCC_Next
        nop
BCC_Copy:
        mov.w @(4,r1),r0
        tst r0,r0
        bt BCC_Skip
        mov.w r0,@(4,r2)
        mov.w @r1,r0
        mov.w r0,@r2
        mov.w @(2,r1),r0
        mov.w r0,@(2,r2)
        add #6,r2
        add #1,r5
BCC_Skip:
        add #6,r1
        add #-1,r4
        bra BCC_Next
        nop
BCC_Done:
        mov.l @r15+,r13
        mov.l @r15+,r12
        mov.l @r15+,r11
        mov.l @r15+,r10
        mov.l @r15+,r9
        mov.l @r15+,r8
        mov.l @r15+,r7
        mov.l @r15+,r6
        mov.l @r15+,r3
        mov.l #BossCaptureObjectsDoneAddress,r0
        jmp @r0
        nop
        lits
        cnop 0,4
BossCompoundCatalogAddress: dc.l 0
        endc


