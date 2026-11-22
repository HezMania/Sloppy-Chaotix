; R13=KF_State, R2/R3=min/maxX, R4/R5=min/maxY. Preserve every register.
; The slave alone owns the shared object dirty-rectangle count and union.
BossKaiFieldDirty:
        if EggMasterMode=0
        mov.l r0,@-r15
        mov.l r1,@-r15
        mov.l r2,@-r15
        mov.l r3,@-r15
        mov.l r4,@-r15
        mov.l r5,@-r15
        mov.l r6,@-r15
        mov.l r7,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        cmp/pz r2
        bt KFD_Left
        mov #0,r2
KFD_Left:
        mov.w #319,r0
        cmp/gt r0,r3
        bf KFD_Right
        mov r0,r3
KFD_Right:
        cmp/pz r4
        bt KFD_Top
        mov #0,r4
KFD_Top:
        mov.w #223,r0
        cmp/gt r0,r5
        bf KFD_Bottom
        mov r0,r5
KFD_Bottom:
        cmp/gt r3,r2
        bt KFD_Done
        cmp/gt r5,r4
        bt KFD_Done
        mov.l @r13,r0
        mov.l @(56,r0),r1
        add r0,r1
        add #4,r1
        mov.l #$20000000,r0
        or r0,r1
        mov.l @r1,r7
        tst r7,r7
        bf KFD_Extend
        mov.l @(4,r13),r6
        mov.l @(20,r6),r7
        mov.l r7,@r1
        mov r7,r0
        add #12,r0
        mov.l r0,@(20,r6)
        mov.l @(12,r13),r1
        mov.l @r1,r0
        add #1,r0
        mov.l r0,@r1
        bra KFD_Write
        nop
KFD_Extend:
        mov.l @r7,r0
        mov.l @(8,r7),r9
        shlr16 r9
        add r0,r9
        add #-1,r9
        cmp/ge r2,r0
        bt KFD_MinX
        mov r0,r2
KFD_MinX:
        cmp/ge r9,r3
        bt KFD_MaxX
        mov r9,r3
KFD_MaxX:
        mov.l @(4,r7),r0
        mov.l @(8,r7),r9
        extu.w r9,r9
        add r0,r9
        add #-1,r9
        cmp/ge r4,r0
        bt KFD_MinY
        mov r0,r4
KFD_MinY:
        cmp/ge r9,r5
        bt KFD_Write
        mov r9,r5
KFD_Write:
        mov.l r2,@r7
        mov.l r4,@(4,r7)
        sub r2,r3
        add #1,r3
        sub r4,r5
        add #1,r5
        shll16 r3
        or r5,r3
        mov.l r3,@(8,r7)
KFD_Done:
        mov.l @r15+,r10
        mov.l @r15+,r9
        mov.l @r15+,r7
        mov.l @r15+,r6
        mov.l @r15+,r5
        mov.l @r15+,r4
        mov.l @r15+,r3
        mov.l @r15+,r2
        mov.l @r15+,r1
        mov.l @r15+,r0
        endc
        rts
        nop
        lits
