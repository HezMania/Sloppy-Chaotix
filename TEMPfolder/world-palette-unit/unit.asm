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
        mov.l #$20004000,r1
        mov #$80,r0
        mov.b r0,@r1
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
        mov.l #$26002000,r7
UnitWait:
        mov.l @r7,r0
        tst r0,r0
        bt UnitWait
        mov.l @(12,r7),r0
        tst r0,r0
        bt UnitNoReset
        mov.l #$20004200,r2
        mov.w #256,r3
        mov.w #$1000,r0
UnitSeed:
        mov.w r0,@r2
        add #2,r2
        add #1,r0
        dt r3
        bf UnitSeed
        mov.l #$06003000,r1
        mov.l @(32,r1),r0
        add r1,r0
        jsr @r0
        nop
UnitNoReset:
        mov.l #$26002000,r7
        mov.l @(4,r7),r4
        mov.l #$06003000,r1
        mov.l @(40,r1),r0
        add r1,r0
        mov #$18,r8
        mov #$29,r9
        mov #$3A,r10
        mov #$4B,r11
        mov #$5C,r13
        mov #$6D,r14
        jsr @r0
        nop
        mov.l #$26002010,r7
        mov.l r8,@r7
        mov.l r9,@(4,r7)
        mov.l r10,@(8,r7)
        mov.l r11,@(12,r7)
        mov.l r13,@(16,r7)
        mov.l r14,@(20,r7)
        mov.l #$26002000,r7
        mov #0,r0
        mov.l r0,@r7
        mov #1,r0
        mov.l r0,@(8,r7)
        bra UnitWait
        nop
        lits
        org $06002000
UnitControl: dcb.l 10,0
        org $06003000
        incbin "32x/generated/world-object-bank-packed.bin"
