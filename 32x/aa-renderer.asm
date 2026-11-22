; The stage-specific polygon kernel is part of the resident AA bank, so future
; stage kernels do not consume permanent player/HUD payload space.
DrawAAMeshRecord:
        sts.l pr,@-r15
        mov.l #$20000000+PackedFrame,r3
        mov.w @r1,r2
        mov.w @(12,r3),r0
        mov.w #$3FFF,r4
        and r4,r0
        sub r0,r2
        mov.l r2,@(40,r6)
        mov.w @(2,r1),r0
        mov r0,r2
        mov.w @(14,r3),r0
        mov.w #$FFF,r4
        and r4,r0
        sub r0,r2
        mov.l r2,@(44,r6)
        mov.w @(4,r1),r0
        mov.l #ObjectFrameOrigin,r3
        mov.l @r3,r3
        mov.l #$20000000+ObjectRectCountPointer,r4
        mov.l @r4,r4
        mov.l #BGTexture,r2
        mov.l @(32,r2),r7
        add r2,r7
        jsr @r7
        nop
        lds.l @r15+,pr
        rts
        nop
        lits
