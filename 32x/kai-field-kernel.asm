; Original Chaotix SH2 command $16 (sprite mode $0B), $4050..$429F.
; Immutable sectors/quads/depths/sine are extracted verbatim from sh2_program.bin.
; Called from EggSpecial with its parent PR already on the stack. Two skipped
; metadata records precede R1: anchorX/Y, then angle/scale. Each private CPU
; instance projects and rasterizes locally; no per-frame 68000 geometry upload.
BossKaiField:
        mov.l r2,@-r15
        mov.l r3,@-r15
        mov.l r4,@-r15
        mov.l r5,@-r15
        mov.l r6,@-r15
        mov.l r7,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        mov.l r11,@-r15
        mov.l r12,@-r15
        mov.l r13,@-r15
        mov.l r14,@-r15
        mov.l @r14,r3 ; EggSpecial already repurposed liveR3 as uncached alias
        mov.l @(48,r14),r4
        mov r1,r8
        bsr KF_GetState
        nop
        mov.l r2,@r0
        mov.l r6,@(4,r0)
        mov.l r3,@(8,r0)
        mov.l r4,@(12,r0)
        mov.l #EggSpecial,r1
        mov.l @(56,r14),r7
        add r7,r1
        mov.l r1,@(16,r0)
        mov.l @(40,r6),r1
        mov.l r1,@(20,r0)
        mov.l @(44,r6),r1
        mov.l r1,@(24,r0)
        bsr KFO_Init
        nop
        add #-12,r8
        mov.w @r8+,r1
        mov.w @r8+,r2
        add #2,r8
        mov.w @r8+,r4
        mov.w @r8,r3
        bsr KF_ProjectWalls
        nop
        bsr KF_GetState
        nop
        mov.l @(4,r0),r6
        mov.l @(20,r0),r1
        mov.l r1,@(40,r6)
        mov.l @(24,r0),r1
        mov.l r1,@(44,r6)
        mov.l @r15+,r14
        mov.l @r15+,r13
        mov.l @r15+,r12
        mov.l @r15+,r11
        mov.l @r15+,r10
        mov.l @r15+,r9
        mov.l @r15+,r8
        mov.l @r15+,r7
        mov.l @r15+,r6
        mov.l @r15+,r5
        mov.l @r15+,r4
        mov.l @r15+,r3
        mov.l @r15+,r2
        mov.l #KReturn,r0
        add r7,r0
        jmp @r0
        nop
        lits
KF_ProjectWalls:
        mov.l r14,@-r15
        sts.l pr,@-r15
        add #-80,r15
        add #-80,r15
        bsr KF_GetData
        nop
        mov r0,r5
        mov.w #212,r0
        add r0,r5
        mov r15,r6
        mov #1,r7
        shll16 r7
        mov.w #$FF00,r8
        mov #20,r9
KF_Depth:
        mov.w @r5+,r0
        add r3,r0
        mov.l r0,@r8
        mov.l r7,@(4,r8)
        mov.l @(4,r8),r0
        mov.w r0,@r6
        mov.w r0,@(6,r6)
        mov.w @r5+,r0
        add r3,r0
        mov.l r0,@r8
        mov.l r7,@(4,r8)
        mov.l @(4,r8),r0
        mov.w r0,@(2,r6)
        mov.w r0,@(4,r6)
        dt r9
        bf/s KF_Depth
        add #8,r6
        neg r1,r1
        shll8 r1
        neg r2,r2
        shll8 r2
        neg r4,r4
        extu.b r4,r4
        bsr KF_GetData
        nop
        mov r0,r13
        mov #8,r14
KF_Sector:
        mov r15,r3
        mov.l r4,@-r15
        mov.l r2,@-r15
        mov.l r1,@-r15
        mov.l r14,@-r15
        bsr KF_GetData
        nop
        mov.w #292,r7
        add r7,r0
        mov r0,r8
        mov r4,r7
        add #64,r7
        extu.b r7,r7
        shll r7
        add r7,r0
        mov.w @r0,r7
        mov r4,r0
        shll r0
        mov.w @(r0,r8),r8
        mov.w @r13+,r5
        mov.w @r13+,r6
        muls.w r7,r5
        sts macl,r9
        mov.w @r13+,r0
        muls.w r8,r6
        add r9,r1
        sts macl,r9
        add r0,r4
        muls.w r7,r6
        add r9,r1
        sts macl,r9
        mov.l r13,@-r15
        muls.w r8,r5
        add r9,r2
        sts macl,r9
        bsr KF_ProjectQuads
        sub r9,r2
        mov.l @r15+,r13
        mov.l @r15+,r14
        mov.l @r15+,r1
        mov.l @r15+,r2
        dt r14
        bf/s KF_Sector
        mov.l @r15+,r4
        add #80,r15
        add #80,r15
        lds.l @r15+,pr
        rts
        mov.l @r15+,r14
        lits
KF_ProjectQuads:
        sts.l pr,@-r15
        bsr KF_GetData
        nop
        mov r0,r5
        add #48,r5
        mov.w #292,r6
        add r6,r0
        mov r0,r7
        extu.b r4,r4
        mov r4,r6
        add #64,r6
        extu.b r6,r6
        shll r6
        add r6,r0
        mov.w @r0,r6
        mov r4,r0
        shll r0
        mov.w @(r0,r7),r7
        neg r7,r7
        mov.l r7,@-r15
        mov.l r6,@-r15
        mov.l r2,@-r15
        mov.l r1,@-r15
        bra KF_NextQuad
        add #-20,r15
KF_Quad:
        mov.l @(20,r15),r1
        mov.l @(24,r15),r2
        mov.l @(28,r15),r6
        mov.l @(32,r15),r7
        mov r15,r4
        mov.l r0,@r4
        mov #2,r11
KF_Edge:
        mov.w @r5+,r8
        muls.w r7,r8
        sts macl,r9
        muls.w r6,r8
        add r2,r9
        sts macl,r8
        mov #2,r10
        add r1,r8
KF_Vertex:
        mov.w @r3+,r12
        add #4,r4
        dmuls.l r12,r8
        sts macl,r0
        dmuls.l r12,r9
        shlr16 r0
        add #80,r0
        add #80,r0
        mov.w r0,@r4
        sts macl,r0
        dt r10
        shlr16 r0
        add #112,r0
        bf/s KF_Vertex
        mov.w r0,@(2,r4)
        dt r11
        bf KF_Edge
        mov.l r5,@-r15
        mov.l r3,@-r15
        mov r15,r1
        bsr KF_DrawQuad
        add #8,r1
        mov.l @r15+,r3
        mov.l @r15+,r5
KF_NextQuad:
        mov.l @r5+,r0
        tst r0,r0
        bf KF_Quad
        add #20,r15
        add #16,r15
        lds.l @r15+,pr
        rts
        nop
        lits
KF_DrawQuad:
        sts.l pr,@-r15
        mov.l r1,@-r15
        mov.l r2,@-r15
        mov.l r3,@-r15
        mov.l r4,@-r15
        mov.l r5,@-r15
        mov.l r6,@-r15
        mov.l r7,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        mov.l r11,@-r15
        mov.l r12,@-r15
        mov.l r13,@-r15
        mov.l r14,@-r15
        ; Original $45E8 skips backface rejection when flag$10 is clear.
        ; Every modeB source descriptor uses flag$02, so preserve all quads.
KF_FrontFacing:
        mov r1,r8
        bsr KF_GetState
        nop
        mov r0,r13
        mov.l @r8+,r11
        shlr16 r11
        mov.w #$C500,r0
        or r0,r11
        mov r13,r9
        add #32,r9
        mov #4,r10
        mov.w #32767,r2
        mov r2,r4
        neg r2,r3
        mov r3,r5
KF_CopyVertex:
        mov.w @r8+,r0
        mov.w r0,@r9
        cmp/ge r2,r0
        bt KF_MinX
        mov r0,r2
KF_MinX:
        cmp/ge r0,r3
        bt KF_MaxX
        mov r0,r3
KF_MaxX:
        mov.w @r8+,r0
        mov.w r0,@(2,r9)
        cmp/ge r4,r0
        bt KF_MinY
        mov r0,r4
KF_MinY:
        cmp/ge r0,r5
        bt KF_MaxY
        mov r0,r5
KF_MaxY:
        mov.w #$C001,r0
        mov.w r0,@(4,r9)
        add #6,r9
        dt r10
        bf KF_CopyVertex
        cmp/pz r3
        bf KF_QuadDone
        cmp/pz r5
        bf KF_QuadDone
        mov.w #319,r0
        cmp/gt r0,r2
        bt KF_QuadDone
        mov.w #223,r0
        cmp/gt r0,r4
        bt KF_QuadDone
        bsr BossKaiFieldDirty
        nop
        ; Retain original viewport clipping for straddlers, skip only quads
        ; that cannot contribute any row to this CPU's disjoint output band.
        mov.w #EggSplitY,r0
        if EggMasterMode=1
        cmp/ge r0,r4
        bt KF_QuadDone
        else
        cmp/gt r0,r5
        bf KF_QuadDone
        endif
        add #-20,r8
        bsr KFO_Draw
        nop
KF_QuadDone:
        mov.l @r15+,r14
        mov.l @r15+,r13
        mov.l @r15+,r12
        mov.l @r15+,r11
        mov.l @r15+,r10
        mov.l @r15+,r9
        mov.l @r15+,r8
        mov.l @r15+,r7
        mov.l @r15+,r6
        mov.l @r15+,r5
        mov.l @r15+,r4
        mov.l @r15+,r3
        mov.l @r15+,r2
        mov.l @r15+,r1
        lds.l @r15+,pr
        rts
        nop
        lits
KF_GetState:
        mova KF_State,r0
        rts
        nop
KF_GetData:
        mova KF_DataOffset,r0
        mov.l @r0,r0
        rts
        nop
        cnop 0,4
KF_State: dcb.l 14,0
KF_DataOffset: dc.l 0


        include "32x/kai-original-raster.asm"
