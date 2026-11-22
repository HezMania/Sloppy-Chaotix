        org $06000000
        dc.l MasterStart,$0603FF00,MasterStart,$0603FF00
        dcb.l 124,MasterStart
        dc.l SlaveStart,$0603FE00,SlaveStart,$0603FE00
        dcb.l 124,MasterStart
MasterStart:
        mov.w #$F0,r0
        ldc r0,sr
        mov.l #$0603FF00,r15
        mov.l #$20004020,r1
        mov.l #$4D5F4F4B,r2
MasterWait:
        mov.l @r1,r0
        cmp/eq r2,r0
        bt MasterWait
        mov.l #$20004022,r1
        mov #-1,r2
MasterWaitMD:
        mov.w @r1,r0
        cmp/eq r2,r0
        bf MasterWaitMD
        mov.l #UnitMain,r0
        jmp @r0
        nop
        lits
        org $06000500
SlaveStart:
        bra SlaveStart
        nop
        org $06000600
UnitMain:
        mov.l #$26002000,r4
UnitWait:
        mov.l @r4,r0
        tst r0,r0
        bt UnitWait
        mov.l @(4,r4),r0
        mov.l #$26008000,r2
        mov.l #$26003000,r6
        mov.l #CTTZSpecialRecord,r7
        jsr @r7
        nop
        mov.l #$26002000,r4
        mov #0,r0
        mov.l r0,@r4
        mov #1,r0
        mov.l r0,@(16,r4)
        bra UnitWait
        nop
        lits
; Transition-loaded CTTZ PIC helpers. Only SDRAM is accessed during gameplay.
        org $06000800
CTTZBankInit:
        rts
        nop

; Native MD planes own the complete background. Restore transparent 32X pixels.
; r2=normal framebuffer, r3=height, r7=4-byte-aligned width; r8-r14 preserved.
CTTZTransparentRestore:
        mov.l r4,@-r15
        mov.w #512,r1
        sub r7,r1
        mov #8,r4
        mov #0,r0
CTTZClearRow:
        mov r7,r5
        shlr2 r5
        cmp/hs r4,r5
        bf CTTZClearTail
CTTZClearEight:
        mov.l r0,@r2
        mov.l r0,@(4,r2)
        mov.l r0,@(8,r2)
        mov.l r0,@(12,r2)
        mov.l r0,@(16,r2)
        mov.l r0,@(20,r2)
        mov.l r0,@(24,r2)
        mov.l r0,@(28,r2)
        add #32,r2
        add #-8,r5
        cmp/hs r4,r5
        bt CTTZClearEight
CTTZClearTail:
        tst r5,r5
        bt CTTZClearNext
CTTZClearWord:
        mov.l r0,@r2
        add #4,r2
        dt r5
        bf CTTZClearWord
CTTZClearNext:
        add r1,r2
        dt r3
        bf CTTZClearRow
        mov.l @r15+,r4
        rts
        nop
        lits

; Codec3 is a raw LZ4 block. SSZDecodeInto has already consumed its format byte.
; r7=stream, r8=destination base, r11=destination cursor, r2=decoded byte count.
; Match copying remains bytewise because distances may overlap.
CTTZLZDecode:
        mov r12,r0
        cmp/eq #4,r0
        bf CTTZLZToken
        bra CTTZD8Decode
        nop
CTTZLZToken:
        mov.b @r7+,r0
        extu.b r0,r0
        mov r0,r3
        and #15,r0
        mov r0,r4
        shlr2 r3
        shlr2 r3
        mov r3,r0
        cmp/eq #15,r0
        bf CTTZLZLiteralReady
        mov.w #255,r5
CTTZLZLiteralExtend:
        mov.b @r7+,r0
        extu.b r0,r0
        add r0,r3
        cmp/eq r5,r0
        bt CTTZLZLiteralExtend
CTTZLZLiteralReady:
        sub r3,r2
        tst r3,r3
        bt CTTZLZAfterLiteral
CTTZLZLiteral:
        mov.b @r7+,r0
        mov.b r0,@r11
        add #1,r11
        dt r3
        bf CTTZLZLiteral
CTTZLZAfterLiteral:
        tst r2,r2
        bt CTTZLZDone
        mov.b @r7+,r0
        extu.b r0,r5
        mov.b @r7+,r0
        extu.b r0,r0
        shll8 r0
        or r0,r5
        mov r11,r9
        sub r5,r9
        mov r4,r0
        cmp/eq #15,r0
        bf CTTZLZMatchReady
        mov.w #255,r5
CTTZLZMatchExtend:
        mov.b @r7+,r0
        extu.b r0,r0
        add r0,r4
        cmp/eq r5,r0
        bt CTTZLZMatchExtend
CTTZLZMatchReady:
        add #4,r4
        sub r4,r2
CTTZLZMatch:
        mov.b @r9+,r0
        mov.b r0,@r11
        add #1,r11
        dt r4
        bf CTTZLZMatch
        tst r2,r2
        bf CTTTZLZTokenContinue
CTTZLZDone:
        rts
        mov r8,r9
CTTTZLZTokenContinue:
        bra CTTZLZToken
        nop
        lits

; r0=special record tag, r2=bank, r6=object work. Return model pointer in r1.
; D8's continuous scaler is supplied by this same resident entry point.
CTTZSpecialRecord:
        and #255,r0
        mov #121,r1
        cmp/hs r1,r0
        bt CTTZDoorRecord
        mov.l @(56,r2),r7
        add r2,r7
        tst r0,r0
        bf CTTZD8Scaled
        mov.l @r7,r1
        rts
        add r2,r1
CTTZD8Scaled:
        shll2 r0
        shll2 r0
        mov.l @(28,r6),r3
        mov #2,r5
        and r3,r5
        shll2 r5
        add r5,r0
        mov #-3,r5
        and r5,r3
        mov.l r3,@(28,r6)
        mov.l @(12,r7),r3
        add r0,r3
        mov.l @(8,r7),r5
        add r2,r5
        mov.l r3,@r5
        add r2,r3
        mov.b @(2,r3),r0
        extu.b r0,r3
        mov r3,r0
        mov.w r0,@(6,r5)
        mov.w r0,@(10,r5)
        shll r0
        mov.w r0,@(4,r5)
        mov.w r0,@(8,r5)
        mov.l @(4,r7),r1
        add r2,r1
        mov r0,r7
        mov r3,r0
        neg r0,r0
        mov.w r0,@(2,r1)
        mov.w r0,@(12,r1)
        add #1,r3
        shar r3
        neg r3,r0
        mov.w r0,@(4,r1)
        mov.w r0,@(14,r1)
        mov r7,r0
        mov.w r0,@(6,r1)
        mov.w @(6,r5),r0
        mov.w r0,@(8,r1)
        rts
        nop
CTTZDoorRecord:
        add #-121,r0
        mov #72,r1
        cmp/hs r1,r0
        bt CTTZSpecialInvalid
        mov r0,r3
        mov #7,r5
        and r5,r3
        shll2 r3
        shll r3
        mov.l @(48,r2),r7
        add r2,r7
        add r3,r7
        mov.l @(28,r6),r3
        mov #2,r5
        and r3,r5
        mov r0,r8
        mov r5,r0
        mov.w @(r0,r7),r5
        mov #0,r9
        tst r0,r0
        bt CTTZDoorYFlagReady
        mov.w @(4,r7),r0
        mov r0,r9
CTTZDoorYFlagReady:
        mov r8,r0
        shll2 r0
        mov.l @(40,r2),r1
        add r2,r1
        mov.l @(r0,r1),r1
        add r2,r1
        mov.w @(10,r1),r0
        mov r9,r8
        sub r0,r9
        mov r8,r0
        mov.w r0,@(10,r1)
        mov.w @(4,r1),r0
        add r9,r0
        mov.w r0,@(4,r1)
        mov.w @r1,r10
        mov r1,r11
        add #12,r11
        mov.l @(4,r2),r12
        add r2,r12
CTTZDoorComponent:
        mov.w @(2,r11),r0
        add r9,r0
        mov.w r0,@(2,r11)
        mov.w @(4,r11),r0
        mov.w #$7FFF,r7
        and r7,r0
        shll2 r0
        shll2 r0
        add r12,r0
        mov r0,r7
        mov r5,r0
        mov.w r0,@(14,r7)
        add #8,r11
        dt r10
        bf CTTZDoorComponent
        rts
        nop
CTTZSpecialInvalid:
        rts
        mov #0,r1
        lits

; Codec4: exact original separable UV axes and current editable 32x32 source.
; One immutable stream per inverse-scale/V state keeps the ordinary pose cache.
CTTZD8Decode:
        mov.b @r7+,r0
        extu.b r0,r12
        mov.b @r7+,r0
        extu.b r0,r4
        add #1,r7
        mov.w @r7+,r0
        extu.w r0,r9
        add r5,r9
        mov.w @r7+,r0
        extu.w r0,r10
        add r5,r10
        mov #0,r3
CTTZD8Row:
        mov r3,r0
        mov.b @(r0,r9),r0
        extu.b r0,r7
        tst r12,r12
        bt CTTZD8YReady
        mov #31,r0
        sub r7,r0
        mov r0,r7
CTTZD8YReady:
        shll2 r7
        shll2 r7
        shll r7
        add r10,r7
        mov #0,r2
CTTZD8Pixel:
        mov r4,r0
        shll r0
        add #-1,r0
        cmp/eq r2,r0
        bt CTTZD8Pad
        mov r2,r0
        cmp/hs r4,r0
        bf CTTZD8Left
        sub r4,r0
        add #1,r0
CTTZD8Left:
        mov.b @(r0,r9),r0
        extu.b r0,r0
        mov.b @(r0,r7),r0
        bra CTTZD8Store
        nop
CTTZD8Pad:
        mov #0,r0
CTTZD8Store:
        mov.b r0,@r11
        add #1,r11
        add #1,r2
        mov r4,r0
        shll r0
        cmp/hi r2,r0
        bt CTTZD8Pixel
        add #1,r3
        cmp/hi r3,r4
        bt CTTZD8Row
        rts
        mov r8,r9
        lits

        org $06002000
UnitControl: dcb.l 5,0
