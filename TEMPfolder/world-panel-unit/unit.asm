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
        mov.l #$24000200,r1
        mov.l #$5A5A5A5A,r0
        mov.w #30720,r2
UnitSeedFramebuffer:
        mov.l r0,@r1
        add #4,r1
        dt r2
        bf UnitSeedFramebuffer
        mov.l #$26002000,r7
        mov.l @(4,r7),r0
        mov.l #$06003000,r2
        mov.l @(36,r2),r1
        add r2,r1
        mov.l #$24020200,r3
        mov.l #$26002100,r6
        jsr @r1
        nop
        mov.l #$26002000,r7
        mov.l r1,@(12,r7)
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
