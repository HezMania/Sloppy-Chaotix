UpdateLiftPalette:
        mov.l #LevelLayout,r0
        mov.l @r0,r0
        cmp/eq #4,r0
        bf LiftPaletteDone
        mov.l #StageFrame,r0
        mov.l @r0,r0
        shlr2 r0
        shlr2 r0
        and #7,r0
        mov.l #BBZLiftPaletteState,r1
        mov.l @r1,r2
        cmp/eq r2,r0
        bt LiftPaletteDone
        mov.l r0,@r1
        tst r0,r0
        bt LiftPaletteInitial
        shll2 r0
        shll r0
        mov.l #BBZLiftColors,r1
        add r0,r1
        mov.l #BBZLiftColorIndices,r2
        mov.l #$20000000+BossPaletteTarget,r3
        mov.l @r3,r3
        mov #4,r4
LiftPaletteColor:
        mov.w @r2+,r0
        mov r3,r5
        add r0,r5
        mov.w @r1+,r0
        mov.w r0,@r5
        dt r4
        bf LiftPaletteColor
        bra LiftPaletteDone
        nop
; Restoring phase zero must use the chosen time's four lamp colors.
LiftPaletteInitial:
        mov.l #BBZActivePalette,r0
        mov.l @r0,r1
        mov.l #BBZLiftColorIndices,r2
        mov.l #$20000000+BossPaletteTarget,r3
        mov.l @r3,r3
        mov #4,r4
LiftPaletteInitialColor:
        mov.w @r2+,r0
        mov r3,r5
        add r0,r5
        mov.w @(r0,r1),r0
        mov.w r0,@r5
        dt r4
        bf LiftPaletteInitialColor
LiftPaletteDone:
        rts
        nop
        lits
; BBZLiftPaletteState is adjacent to BBZTimePaletteState in object-bank.asm.
