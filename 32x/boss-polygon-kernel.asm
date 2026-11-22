; Explicit polygon and mesh selectors keep source color bytes separate from
; object opcodes. The preceding odd metadata tag carries color in bits1..8.
BossWirePolygon:
        add #-39,r0
        shll8 r0
        mov r0,r5
        mov r1,r8
        add #-2,r8
        mov.w @r8,r0
        extu.w r0,r0
        shlr r0
        and #255,r0
        mov.l @(48,r2),r3
        add r2,r3
        mov.b @(r0,r3),r0
        extu.b r0,r0
        mov.l r0,@(4,r14)
        mov.l @(56,r14),r0
        mov.l #BossFlatVertices,r3
        add r0,r3
        jmp @r3
        nop
        lits
BossWireMesh:
        mov r1,r8
        add #-2,r8
        mov.w @r8,r0
        extu.w r0,r0
        shlr r0
        and #255,r0
        mov.l @(48,r2),r3
        add r2,r3
        mov.b @(r0,r3),r0
        extu.b r0,r0
        mov.l r0,@(4,r14)
        mov.l @(56,r14),r0
        mov.l #EggMeshTransform,r3
        add r0,r3
        jmp @r3
        nop
        lits
