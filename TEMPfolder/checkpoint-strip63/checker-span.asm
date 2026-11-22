; Alternating foreground alpha needs one source byte/store per two pixels.
; Test every bit used by this span, so arbitrary terrain masks still fall back.
TryFlatCheckerSpan:
        mov.l #$55555555,r1
        cmp/eq r4,r1
        bt CheckerPatternAccepted
        mov.l #$AAAAAAAA,r1
        cmp/eq r4,r1
        bt CheckerPatternAccepted
        mov r5,r0
        shll2 r0
        mov.l #CheckerSpanPrefixes,r1
        mov.l @(r0,r1),r2
        mov.l #$55555555,r1
        cmp/pz r4
        bt CheckerPatternReady
        mov.l #$AAAAAAAA,r1
CheckerPatternReady:
        xor r4,r1
        and r2,r1
        tst r1,r1
        bf CheckerSpanReject
CheckerPatternAccepted:
        mov #1,r0
        cmp/eq r10,r0
        bf CheckerBytePrefix
        mov r11,r0
        or r8,r0
        tst #3,r0
        bf CheckerBytePrefix
        mov r5,r1
        shlr2 r1
        tst r1,r1
        bt CheckerBytePrefix
        mov.l r4,@-r15
        mov.l #$FF00FF00,r2
        cmp/pz r4
        bt CheckerLongMask
        mov.l #$00FF00FF,r2
CheckerLongMask:
        mov r1,r4
        shlr2 r4
        mov r1,r0
        and #3,r0
        mov r0,r3
        tst r4,r4
        bt CheckerLongTail
CheckerLongGroup:
        mov.l @r11+,r0
        and r2,r0
        mov.l r0,@(0,r8)
        mov.l @r11+,r0
        and r2,r0
        mov.l r0,@(4,r8)
        mov.l @r11+,r0
        and r2,r0
        mov.l r0,@(8,r8)
        mov.l @r11+,r0
        and r2,r0
        mov.l r0,@(12,r8)
        add #16,r8
        dt r4
        bf CheckerLongGroup
CheckerLongTail:
        tst r3,r3
        bt CheckerLongDone
CheckerLongQuad:
        mov.l @r11+,r0
        and r2,r0
        mov.l r0,@r8
        add #4,r8
        dt r3
        bf CheckerLongQuad
CheckerLongDone:
        shll2 r1
        add r1,r13
        sub r1,r5
        mov.l @r15+,r4
        tst r5,r5
        bf CheckerBytePrefix
        rts
        mov #1,r0
CheckerBytePrefix:
        mov r5,r0
        muls.w r10,r0
        sts macl,r12
        add r11,r12
        mov r8,r3
        add r5,r3
        mov r5,r1
        add #1,r1
        cmp/pz r4
        bt CheckerCountReady
        add r10,r11
        add #1,r8
        add #-1,r1
CheckerCountReady:
        shlr r1
        mov r10,r2
        add r2,r2
        mov r1,r4
        shlr2 r4
        shlr r4
        mov r1,r0
        and #7,r0
        mov r0,r1
        tst r4,r4
        bt CheckerByteTail
CheckerEightPairs:
        mov.b @r11,r0
        mov.b r0,@(0,r8)
        add r2,r11
        mov.b @r11,r0
        mov.b r0,@(2,r8)
        add r2,r11
        mov.b @r11,r0
        mov.b r0,@(4,r8)
        add r2,r11
        mov.b @r11,r0
        mov.b r0,@(6,r8)
        add r2,r11
        mov.b @r11,r0
        mov.b r0,@(8,r8)
        add r2,r11
        mov.b @r11,r0
        mov.b r0,@(10,r8)
        add r2,r11
        mov.b @r11,r0
        mov.b r0,@(12,r8)
        add r2,r11
        mov.b @r11,r0
        mov.b r0,@(14,r8)
        add r2,r11
        add #16,r8
        dt r4
        bf CheckerEightPairs
CheckerByteTail:
        tst r1,r1
        bt CheckerSpanDone
CheckerBytePair:
        mov.b @r11,r0
        mov.b r0,@r8
        add r2,r11
        add #2,r8
        dt r1
        bf CheckerBytePair
CheckerSpanDone:
        mov r12,r11
        mov r3,r8
        add r5,r13
        rts
        mov #1,r0
CheckerSpanReject:
        rts
        mov #0,r0
        lits
        cnop 0,4
CheckerSpanPrefixes:
        dc.l $00000000
        dc.l $80000000
        dc.l $C0000000
        dc.l $E0000000
        dc.l $F0000000
        dc.l $F8000000
        dc.l $FC000000
        dc.l $FE000000
        dc.l $FF000000
        dc.l $FF800000
        dc.l $FFC00000
        dc.l $FFE00000
        dc.l $FFF00000
        dc.l $FFF80000
        dc.l $FFFC0000
        dc.l $FFFE0000
        dc.l $FFFF0000
        dc.l $FFFF8000
        dc.l $FFFFC000
        dc.l $FFFFE000
        dc.l $FFFFF000
        dc.l $FFFFF800
        dc.l $FFFFFC00
        dc.l $FFFFFE00
        dc.l $FFFFFF00
        dc.l $FFFFFF80
        dc.l $FFFFFFC0
        dc.l $FFFFFFE0
        dc.l $FFFFFFF0
        dc.l $FFFFFFF8
        dc.l $FFFFFFFC
        dc.l $FFFFFFFE
        dc.l $FFFFFFFF
