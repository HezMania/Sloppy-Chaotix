; Only MM invokes this transition-loaded PIC background fill kernel.
MMGradientRestore:
        mov.l #$20000000+AutoClearMode,r1
        mov.l @r1,r5
MMGradientDispatch:
        mov.l #StageFrame,r1
        mov.l @r1,r4
        mov.l #BGTexture,r1
        mov.l @(60,r1),r0
        add r1,r0
        jmp @r0
        nop
        lits
