; Immutable code shared by both CPUs. Direct indexed-word rows preserve the
; exact original pixels; uncommon transforms or left clipping fall back.
BossDirectWordEntry:
        mov.l @(4,r14),r0
        cmp/eq #-1,r0
        bf BDW_MaybeIndexed
        mov #0,r0
        rts
        nop
BDW_MaybeIndexed:
        mova BossDirectWordAddress,r0
        mov.l @r0,r0
        jmp @r0
        nop
        cnop 0,4
BossDirectWordAddress: dc.l 0
        if EggMasterMode=0
BossDirectWordShared:
        sts.l pr,@-r15
        mov.l r1,@-r15
        mov.l r2,@-r15
        mov.l r3,@-r15
        mov.l r4,@-r15
        mov.l r5,@-r15
        mov.l r6,@-r15
        mov.l r7,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        mov.l r11,@-r15
        mov.l r12,@-r15
        mov.l r13,@-r15
        mov.l @(4,r14),r0
        cmp/eq #-1,r0
        bf BDW_StateReady
        bra BDW_Fail
        nop
BDW_StateReady:
        mov.w #256,r0
        cmp/eq r0,r4
        bf BDW_Fail
        mov.l @(36,r14),r2
        cmp/eq r0,r2
        bf BDW_Fail
        mov.l @(60,r14),r0
        and #1,r0
        mov r0,r8
        tst r8,r8
        bt BDW_FlipReady
        cmp/eq r10,r12 ; Require the full true-width span, not padded stride.
        bf BDW_Fail
BDW_FlipReady:
        mov.l @(16,r14),r0
        cmp/eq r9,r0
        bf BDW_Fail
        mov r10,r13
        mov r7,r11
        shll8 r11
        shll r11
        add r9,r11
        mov.l @r14,r0
        add r0,r11
        tst r8,r8
        bt BDW_DestinationReady
        add r10,r11 ; Exclusive true right edge; width50 never includes padding52.
BDW_DestinationReady:
        mov r11,r0
        and #3,r0
        mov r0,r12
        mov r1,r2
        mov.l @(32,r14),r1
        mov r2,r0
        shll r0
        mov.w @(r0,r1),r0
        extu.w r0,r0
        add r1,r0
        mov.b @r0+,r2
        mov #7,r3
        cmp/eq r3,r2
        bf BDW_Fail
        mov.b @r0+,r3
        extu.b r3,r3
        mov r0,r10
        shll r3
        add #3,r3
        mov #-4,r0
        and r0,r3
        mov r1,r9
        add r3,r9
BDW_Next:
        mov.b @r10+,r0
        cmp/eq #-1,r0
        bt BDW_Literal
        extu.b r0,r0
        shll2 r0
        mov.l @(r0,r9),r6
        bra BDW_Word
        nop
BDW_Literal:
        mov.b @r10+,r6
        extu.b r6,r6
        shll8 r6
        mov.b @r10+,r0
        extu.b r0,r0
        or r0,r6
        shll8 r6
        mov.b @r10+,r0
        extu.b r0,r0
        or r0,r6
        shll8 r6
        mov.b @r10+,r0
        extu.b r0,r0
        or r0,r6
BDW_Word:
        mov #4,r0
        cmp/hs r0,r13
        bf BDW_Tail
        tst r8,r8
        bt BDW_Store
        add #-4,r11
        swap.b r6,r6
        swap.w r6,r6
        swap.b r6,r6
BDW_Store:
        mov r12,r0
        tst #1,r0
        bf BDW_Odd
        tst r12,r12
        bf BDW_Halves
        mov.l r6,@r11
        add #4,r11
        bra BDW_Advance
        nop
BDW_Odd:
        mov r6,r0
        shlr16 r0
        shlr8 r0
        mov.b r0,@r11
        add #1,r11
        mov r6,r0
        shlr8 r0
        mov.w r0,@r11
        add #2,r11
        mov.b r6,@r11
        add #1,r11
        bra BDW_Advance
        nop
BDW_Halves:
        swap.w r6,r0
        mov.w r0,@r11
        add #2,r11
        mov.w r6,@r11
        add #2,r11
BDW_Advance:
        tst r8,r8
        bt BDW_Count
        add #-4,r11
BDW_Count:
        add #-4,r13
        cmp/pl r13
        bt BDW_Next
        bra BDW_Success
        nop
BDW_Tail:
        swap.w r6,r0
        shlr8 r0
        tst r8,r8
        bt BDW_TailForward
        mov.b r0,@-r11
        bra BDW_TailCount
        nop
BDW_TailForward:
        mov.b r0,@r11
        add #1,r11
BDW_TailCount:
        shll8 r6
        dt r13
        bf BDW_Tail
BDW_Success:
        mov #1,r0
        bra BDW_Return
        nop
BDW_Fail:
        mov #0,r0
BDW_Return:
        mov.l @r15+,r13
        mov.l @r15+,r12
        mov.l @r15+,r11
        mov.l @r15+,r10
        mov.l @r15+,r9
        mov.l @r15+,r8
        mov.l @r15+,r7
        mov.l @r15+,r6
        mov.l @r15+,r5
        mov.l @r15+,r4
        mov.l @r15+,r3
        mov.l @r15+,r2
        mov.l @r15+,r1
        lds.l @r15+,pr
        rts
        nop
        lits
        endc
