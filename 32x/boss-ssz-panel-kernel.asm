; Original SSZ state2/sub6 panels. The record contains the actor's world
; origin; low tag bits encode half its original six-byte table offset.
BossSSZPanel:
        mov r2,r9
        mov r5,r0
        and #127,r0
        add #-64,r0
        shll r0
        mov.l #BossSSZPanelTable,r8
        add r7,r8
        add r0,r8
        mov.b @r8,r2
        mov r8,r0
        add #1,r0
        mov.b @r0,r3
        mov.w @(2,r8),r0
        mov.w @r1,r12
        add r0,r12
        exts.w r12,r12
        add r12,r2
        exts.w r2,r2
        mov.w @r1,r0
        mov.l @(40,r6),r10
        sub r0,r10
        add r10,r12
        add r10,r2
        mov.w @(4,r8),r0
        mov r1,r13
        add #2,r13
        mov.w @r13,r13
        add r0,r13
        exts.w r13,r13
        add r13,r3
        exts.w r3,r3
        mov.w @(2,r1),r0
        mov.l @(44,r6),r11
        sub r0,r11
        add r11,r13
        add r11,r3
        ; Preserve the source's ordered corners, including signed extents.
        mov r2,r10
        mov r12,r2
        mov r3,r11
        mov r13,r3
        mov.l @(48,r9),r8
        add r9,r8
        mov #121,r0
        mov.b @(r0,r8),r0
        extu.b r0,r0
        mov.l r0,@(4,r14)
        mov.l #BCR_FromCorners,r0
        add r7,r0
        jmp @r0
        nop
        lits
