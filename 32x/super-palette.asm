; One-time6015 selects resident metadata; no palette/art ROM traffic per frame.
SuperPaletteCommand:
        mov.l #$20004020,r4
        mov.l @r4,r0
        mov.l #$20000000+SuperPaletteState,r4
        mov.l r0,@r4
        tst r0,r0
        bt SuperPaletteCommandReady
        mov.l @r0,r5
        mov.l r5,@(12,r4)
        mov.l @(4,r0),r5
        mov.l r5,@(16,r4)
SuperPaletteCommandReady:
        mov #0,r0
        mov.l r0,@(4,r4)
        mov.l r0,@(8,r4)
        mov.w #$6015,r2
        mov.l #SlaveHudAck,r0
        jmp @r0
        nop
        lits

SuperPaletteUpdate:
        mov.l r1,@-r15
        mov.l r2,@-r15
        mov.l r3,@-r15
        mov.l r4,@-r15
        mov.l r5,@-r15
        mov.l r6,@-r15
        mov.l r7,@-r15
        mov.l #$20000000+SuperPaletteState,r7
        mov.l @r7,r4
        tst r4,r4
        bt SuperPaletteDone
        mov.l #$20000000,r0
        or r0,r4
        mov.l @(4,r7),r5
        mov.l @(8,r7),r0
        add #-1,r0
        cmp/pz r0
        bt SuperPaletteClockStore
        mov #3,r0
        mov #6,r1
        cmp/hs r1,r5
        bf SuperPaletteClockStore
        mov #7,r0
SuperPaletteClockStore:
        mov.l r0,@(8,r7)
        mov r5,r6
        mov #8,r1
        mov r6,r0
        shll2 r0
        shll2 r0
        add r4,r0
        add #8,r0
        mov r0,r2
        mov.l #BGPalette,r5
        mov.l #$20004200,r6
SuperPaletteColors:
        mov.b @r4+,r0
        extu.b r0,r0
        shll r0
        mov.w @r2+,r3
        tst r0,r0
        bt SuperPaletteNextColor
        mov.w r3,@(r0,r5)
        mov.w r3,@(r0,r6)
SuperPaletteNextColor:
        dt r1
        bf SuperPaletteColors
        mov.l @(8,r7),r0
        tst r0,r0
        bf SuperPaletteDone
        mov.l @(4,r7),r0
        add #1,r0
        mov #15,r1
        cmp/hs r1,r0
        bf SuperPalettePhaseStore
        mov #6,r0
SuperPalettePhaseStore:
        mov.l r0,@(4,r7)
SuperPaletteDone:
        mov.l @r15+,r7
        mov.l @r15+,r6
        mov.l @r15+,r5
        mov.l @r15+,r4
        mov.l @r15+,r3
        mov.l @r15+,r2
        mov.l @r15+,r1
        rts
        nop
        lits
        cnop 0,4
SuperPaletteState: dc.l 0,0,0,0,0

SuperPaletteRestore:
        mov.l #$20000000+SuperPaletteState+12,r1
        mov.l #BGPalette,r4
        mov.l #$20004200,r5
        mov #8,r3
SuperPaletteRestoreLoop:
        mov.b @r1+,r0
        extu.b r0,r0
        shll r0
        tst r0,r0
        bt SuperPaletteRestoreNext
        mov.w @(r0,r4),r2
        mov.w r2,@(r0,r5)
SuperPaletteRestoreNext:
        dt r3
        bf SuperPaletteRestoreLoop
        rts
        nop
        lits

; Secondary Super art has its own dense IDs, retaining the existing gait packet.
SuperGaitFrame:
        mov.l r1,@-r15
        mov.l #$20000000+SuperPaletteState,r6
        mov.l @r6,r6
        mov.l #TailsPixels+23200,r1
        cmp/eq r1,r6
        bf SuperGaitOrdinary
        add #124,r6
        add #124,r6
        mov.b @(r0,r6),r0
        extu.b r0,r0
        mov.l @r15+,r1
        rts
        nop
SuperGaitOrdinary:
        mov #8,r6
        cmp/hs r6,r0
        bt SuperGaitRun
        mov.l @r15+,r1
        rts
        add #$E,r0
SuperGaitRun:
        mov.l @r15+,r1
        rts
        add #$26,r0
        lits
