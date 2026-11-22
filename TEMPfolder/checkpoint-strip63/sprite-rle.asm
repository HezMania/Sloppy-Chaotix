; Pixel-pair literals, repetitions and LZ references; odd cache origins allowed.
UnpackSpriteRLE:
        mov.l r6,@-r15
        mov.l r9,@-r15
        mov r8,r0
        and #1,r0
        mov r0,r9
        mov.l #SpritePairTables,r7
        mov r5,r0
        and #64,r0
        shll2 r0
        shll r0
        add r0,r7
SpriteLZToken:
        mov.b @r3+,r0
        cmp/pz r0
        bt SpriteLZLiteral
        extu.b r0,r5
        and #63,r0
        add #3,r0
        mov r0,r6
        mov r5,r0
        tst #64,r0
        bf SpriteLZReference
        sub r6,r4
        mov.b @r3+,r0
        extu.b r0,r0
        shll r0
        mov.w @(r0,r7),r5
        tst r9,r9
        bf SpriteLZRepeatOdd
SpriteLZRepeat:
        mov.w r5,@r8
        add #2,r8
        dt r6
        bf SpriteLZRepeat
        bra SpriteLZAdvance
        nop
SpriteLZRepeatOdd:
        mov r5,r0
        shlr8 r0
        mov.b r0,@r8
        add #1,r8
        mov.b r5,@r8
        add #1,r8
        dt r6
        bf SpriteLZRepeatOdd
        bra SpriteLZAdvance
        nop
SpriteLZReference:
        add #1,r6
        sub r6,r4
        mov.b @r3+,r0
        extu.b r0,r5
        shll8 r5
        mov.b @r3+,r0
        extu.b r0,r0
        or r0,r5
        shll r5
        mov r8,r1
        sub r5,r1
        tst r9,r9
        bf SpriteLZCopyOdd
SpriteLZCopy:
        mov.w @r1+,r0
        mov.w r0,@r8
        add #2,r8
        dt r6
        bf SpriteLZCopy
        bra SpriteLZAdvance
        nop
SpriteLZCopyOdd:
        mov.b @r1+,r0
        mov.b r0,@r8
        add #1,r8
        mov.b @r1+,r0
        mov.b r0,@r8
        add #1,r8
        dt r6
        bf SpriteLZCopyOdd
        bra SpriteLZAdvance
        nop
SpriteLZLiteral:
        add #1,r0
        mov r0,r6
        sub r6,r4
        tst r9,r9
        bf SpriteLZLiteralOdd
SpriteLZLiteralPair:
        mov.b @r3+,r0
        extu.b r0,r0
        shll r0
        mov.w @(r0,r7),r0
        mov.w r0,@r8
        add #2,r8
        dt r6
        bf SpriteLZLiteralPair
        bra SpriteLZAdvance
        nop
SpriteLZLiteralOdd:
        mov.b @r3+,r0
        extu.b r0,r0
        shll r0
        mov.w @(r0,r7),r5
        mov r5,r0
        shlr8 r0
        mov.b r0,@r8
        add #1,r8
        mov.b r5,@r8
        add #1,r8
        dt r6
        bf SpriteLZLiteralOdd
SpriteLZAdvance:
        tst r4,r4
        bt SpriteLZDone
        bra SpriteLZToken
        nop
SpriteLZDone:
        mov.l @r15+,r9
        mov.l @r15+,r6
        rts
        nop
        lits
SpritePairTables: incbin "32x/generated/sprite-pair-tables.bin"
        cnop 0,4
