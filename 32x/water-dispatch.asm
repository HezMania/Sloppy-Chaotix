; Occupies the existing boot-code gap, rather than growing the SDRAM payload.
WaterPlayerPalette:
        mov #0,r0
        bra WaterDispatch
        nop
WaterSlave:
        mov #24,r0
        bra WaterDispatch
        nop
WaterPost:
        mov #4,r0
WaterDispatch:
        sts.l pr,@-r15
        mov.l r2,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        mov.l r11,@-r15
        mov.l r12,@-r15
        mov.l r13,@-r15
        mov.l r14,@-r15
        mov r0,r8
        mov.l #WaterActive,r1
        mov #0,r0
        mov.l r0,@r1
        mov.l #StageFrame,r0
        mov.l @r0,r2
        shlr16 r2
        mov r2,r0
        shlr8 r0
        and #15,r0
        cmp/eq #5,r0
        bf WaterDispatchDone
        mov.w #$7FF,r0
        and r2,r0
        mov.w #$502,r2
        cmp/eq r2,r0
        mov #0,r0
        bf WaterDispatchFlag
        mov #1,r0
WaterDispatchFlag:
        tst r8,r8
        bt WaterDispatchCall
        tst r0,r0
        bt WaterDispatchDone
WaterDispatchCall:
        mov.l #BGTexture,r1
        mov.l @(32,r1),r0
        add r1,r0
        add #4,r8
        mov.l @(r0,r8),r2
        add r2,r0
        mov.l #StageMaskSpace+19456,r3
        mov.l #WaterGlobals,r4
        mov.l #CTTZResidentSource,r7
        mov.l @r7,r7
        jsr @r0
        nop
WaterDispatchDone:
        mov.l @r15+,r14
        mov.l @r15+,r13
        mov.l @r15+,r12
        mov.l @r15+,r11
        mov.l @r15+,r10
        mov.l @r15+,r9
        mov.l @r15+,r8
        mov.l @r15+,r2
        lds.l @r15+,pr
        rts
        nop
        lits
