; One immutable unpacker, two CPU-private row buffers.
BossDecodeIndexedRow:
        sts.l pr,@-r15
        bsr BossRowPointer
        nop
        mov r0,r11
        if EggMasterMode=0
        bra BossRowSharedDecode
        nop
        else
        mova BossSharedRowDecodeOffset,r0
        mov.l @r0,r0
        jmp @r0
        nop
        endc
        if EggMasterMode=0
BossRowSharedDecode:
        mov.l r11,@-r15
        mov.l r1,@-r15
        mov.l r2,@-r15
        mov.l r3,@-r15
        mov.l r4,@-r15
        mov.l r6,@-r15
        mov.l r7,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        mov.l r12,@-r15
        mov.l r13,@-r15
        shll r2
        mov r2,r0
        mov.w @(r0,r1),r0
        extu.w r0,r0
        add r1,r0
        mov.b @r0+,r12
        mov.b @r0+,r5
        extu.b r5,r5
        mov r0,r9
        add r5,r0
        mov r0,r10
        mov r3,r13
        mov r12,r0
        mov r0,r8
        shll2 r8
        mova BossRowDispatch,r0
        mov r0,r5
        mov r8,r0
        mov.l @(r0,r5),r0
        add r5,r0
        jmp @r0
        nop
        cnop 0,4
BossRowDispatch:
        dc.l BossRowBits0-BossRowDispatch
        dc.l BossRowBits1-BossRowDispatch
        dc.l BossRowBadMode-BossRowDispatch
        dc.l BossRowBadMode-BossRowDispatch
        dc.l BossRowBadMode-BossRowDispatch
        dc.l BossRowBadMode-BossRowDispatch
        dc.l BossRowBits6-BossRowDispatch
        dc.l BossRowBits7-BossRowDispatch
BossRowBits0:
        mov.b @r9,r0
BossRowConstant:
        mov.b r0,@r11
        add #1,r11
        dt r13
        bf BossRowConstant
        bra BossRowReturn
        nop
        lits
BossRowBits1:
        mov.b @r10+,r1
        extu.b r1,r1
        mov r1,r0
        shlr2 r0
        shlr2 r0
        shlr2 r0
        shlr r0
        and #1,r0
        mov.b @(r0,r9),r0
        mov.b r0,@r11
        add #1,r11
        mov r1,r0
        shlr2 r0
        shlr2 r0
        shlr2 r0
        and #1,r0
        mov.b @(r0,r9),r0
        mov.b r0,@r11
        add #1,r11
        mov r1,r0
        shlr2 r0
        shlr2 r0
        shlr r0
        and #1,r0
        mov.b @(r0,r9),r0
        mov.b r0,@r11
        add #1,r11
        mov r1,r0
        shlr2 r0
        shlr2 r0
        and #1,r0
        mov.b @(r0,r9),r0
        mov.b r0,@r11
        add #1,r11
        mov r1,r0
        shlr2 r0
        shlr r0
        and #1,r0
        mov.b @(r0,r9),r0
        mov.b r0,@r11
        add #1,r11
        mov r1,r0
        shlr2 r0
        and #1,r0
        mov.b @(r0,r9),r0
        mov.b r0,@r11
        add #1,r11
        mov r1,r0
        shlr r0
        and #1,r0
        mov.b @(r0,r9),r0
        mov.b r0,@r11
        add #1,r11
        mov r1,r0
        and #1,r0
        mov.b @(r0,r9),r0
        mov.b r0,@r11
        add #1,r11
        add #-8,r13
        cmp/pl r13
        bt BossRowBits1
BossRowBits1Done:
        bra BossRowReturn
        nop
        lits
BossRowBadMode:
        mov #0,r0
        bra BossRowConstant
        nop
        lits
BossRowBits7:
        mov r9,r10
        mov r9,r0
        add #-1,r0
        mov.b @r0,r6
        extu.b r6,r6
        shll r6
        add #3,r6
        mov #-4,r0
        and r0,r6
        mov r1,r9
        add r6,r9
BossRowWord:
        mov.b @r10+,r0
        extu.b r0,r0
        mov.w #255,r6
        cmp/eq r6,r0
        bt BossRowWordLiteral
        shll2 r0
        mov.l @(r0,r9),r6
        bra BossRowWordStore
        nop
BossRowWordLiteral:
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
BossRowWordStore:
        mov.l r6,@r11
        add #4,r11
        add #-4,r13
        cmp/pl r13
        bt BossRowWord
        bra BossRowReturn
        nop
        lits
BossRowBits6:
        mov.b @r10+,r0
        extu.b r0,r0
        mov r0,r6
        and #31,r0
        mov.b @(r0,r9),r0
        shlr2 r6
        shlr2 r6
        shlr r6
        add #1,r6
        mov #8,r8
        cmp/eq r8,r6
        bf BossRowRunReady
        mov.b @r10+,r6
        extu.b r6,r6
BossRowRunReady:
        sub r6,r13
BossRowRunFill:
        mov.b r0,@r11
        add #1,r11
        dt r6
        bf BossRowRunFill
        cmp/pl r13
        bt BossRowBits6
BossRowReturn:
        mov.l @r15+,r13
        mov.l @r15+,r12
        mov.l @r15+,r10
        mov.l @r15+,r9
        mov.l @r15+,r8
        mov.l @r15+,r7
        mov.l @r15+,r6
        mov.l @r15+,r4
        mov.l @r15+,r3
        mov.l @r15+,r2
        mov.l @r15+,r1
        mov.l @r15+,r11
        lds.l @r15+,pr
        rts
        nop
        endc
        lits
        cnop 0,4
BossSharedRowDecodeOffset: dc.l 0
BossRowPointer:
        mova BossRowScratch,r0
        rts
        nop
        cnop 0,4
BossRowScratch: dcb.b 256,0
