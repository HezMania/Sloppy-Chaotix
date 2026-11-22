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
        mov.l #$26002000,r4
UnitWait:
        mov.l @r4,r0
        tst r0,r0
        bt UnitWait
        mov.l @(4,r4),r7
        mov.l @(8,r4),r8
        mov.l @(12,r4),r2
        mov r8,r11
        mov.b @r7+,r0
        extu.b r0,r12
        mov.l #$06003000,r5
        mov.l @(52,r5),r0
        add r5,r0
        mov #$6D,r6
        mov #$13,r13
        mov #$14,r14
        jsr @r0
        nop
        mov.l #$26002014,r4
        mov.l r9,@r4
        mov.l r6,@(4,r4)
        mov.l r13,@(8,r4)
        mov.l r14,@(12,r4)
        mov.l #$26002000,r4
        mov #0,r0
        mov.l r0,@r4
        mov #1,r0
        mov.l r0,@(16,r4)
        bra UnitWait
        nop
        lits
        org $06002000
UnitControl: dcb.l 10,0
        org $06003000
        incbin "32x/generated/world-object-bank-packed.bin"
