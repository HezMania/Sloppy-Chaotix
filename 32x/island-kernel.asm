; Transition-loaded Island PIC helpers. Only SDRAM is accessed during gameplay.
        org 0
IslandBankInit:
        rts
        nop

; Native MD planes own the complete background. Restore transparent 32X pixels.
; r2=normal framebuffer, r3=height, r7=4-byte-aligned width; r8-r14 preserved.
IslandTransparentRestore:
        mov.l r4,@-r15
        mov.w #512,r1
        sub r7,r1
        mov #8,r4
        mov #0,r0
IslandClearRow:
        mov r7,r5
        shlr2 r5
        cmp/hs r4,r5
        bf IslandClearTail
IslandClearEight:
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
        bt IslandClearEight
IslandClearTail:
        tst r5,r5
        bt IslandClearNext
IslandClearWord:
        mov.l r0,@r2
        add #4,r2
        dt r5
        bf IslandClearWord
IslandClearNext:
        add r1,r2
        dt r3
        bf IslandClearRow
        mov.l @r15+,r4
        rts
        nop
        lits

