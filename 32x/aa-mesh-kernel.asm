; PIC stage kernel, copied into SDRAM with AA's sprite bank. No cartridge reads.
; r0=tagged mesh/angle; r2=resident bank; r3=frame origin; r4=rect count pointer;
; r6=ObjectWork; r7=runtime kernel entry. All other registers are scratch.
        org 0
AAKernel:
        sts.l pr,@-r15
        mov r0,r5
        mov.l #KState,r0
        add r7,r0
        mov r0,r14
        mov.l r7,@(56,r14)
        mov.l r3,@r14
        mov.l r4,@(48,r14)
        mov.l @(40,r6),r0
        mov.l r0,@(8,r14)
        mov.l @(44,r6),r0
        mov.l r0,@(12,r14)
        mov r5,r0
        and #255,r0
        shll r0
        mov.l #KSine,r1
        add r7,r1
        mov.w @(r0,r1),r12
        mov r5,r0
        add #64,r0
        and #255,r0
        shll r0
        mov.w @(r0,r1),r13
        mov.l r12,@(32,r14)
        mov.l r13,@(36,r14)
        mov r5,r0
        shlr8 r0
        and #3,r0
        mov r0,r5
        mov.l @(36,r2),r1
        add r2,r1
        mov.b @(r0,r1),r0
        extu.b r0,r0
        mov.l r0,@(4,r14)
        mov r5,r0
        shll2 r0
        mov.l #KMeshes,r1
        add r7,r1
        mov.l @(r0,r1),r1
        add r7,r1
        mov.w @r1+,r5
        mov.l r5,@(40,r14)
        mov.l #KVertices,r0
        add r7,r0
        mov r0,r11
        mov.l r0,@(44,r14)
        mov.w #32767,r0
        mov.l r0,@(16,r14)
        mov.l r0,@(20,r14)
        neg r0,r0
        mov.l r0,@(24,r14)
        mov.l r0,@(28,r14)
KRotate:
        mov.w @r1+,r2
        mov.w @r1+,r3
        muls.w r2,r13
        sts macl,r0
        muls.w r3,r12
        sts macl,r4
        sub r4,r0
        shll2 r0
        swap.w r0,r0
        exts.w r0,r0
        mov.l @(8,r14),r4
        add r4,r0
        mov.l r0,@r11
        mov.l @(16,r14),r4
        cmp/ge r4,r0
        bt KLeftReady
        mov.l r0,@(16,r14)
KLeftReady:
        mov.l @(24,r14),r4
        cmp/ge r0,r4
        bt KRightReady
        mov.l r0,@(24,r14)
KRightReady:
        muls.w r2,r12
        sts macl,r0
        muls.w r3,r13
        sts macl,r4
        add r4,r0
        shll2 r0
        swap.w r0,r0
        exts.w r0,r0
        mov.l @(12,r14),r4
        add r4,r0
        mov.l r0,@(4,r11)
        mov.l @(20,r14),r4
        cmp/ge r4,r0
        bt KTopReady
        mov.l r0,@(20,r14)
KTopReady:
        mov.l @(28,r14),r4
        cmp/ge r0,r4
        bt KBottomReady
        mov.l r0,@(28,r14)
KBottomReady:
        add #8,r11
        dt r5
        bf KRotate
        ; Record exactly the rotated polygon's bounding rectangle for restore.
        mov.l @(20,r6),r1
        mov.l @(16,r14),r0
        mov.l r0,@r1
        mov.l @(24,r14),r2
        sub r0,r2
        add #1,r2
        mov.l @(20,r14),r0
        mov.l r0,@(4,r1)
        mov.l @(28,r14),r3
        sub r0,r3
        add #1,r3
        shll16 r2
        or r3,r2
        mov.l r2,@(8,r1)
        add #12,r1
        mov.l r1,@(20,r6)
        mov.l @(48,r14),r1
        mov.l @r1,r0
        add #1,r0
        mov.l r0,@r1
        mov.l @(20,r14),r7
        cmp/pz r7
        bt KClipTopReady
        mov #0,r7
KClipTopReady:
        mov.l @(28,r14),r8
        mov.w #223,r0
        cmp/ge r8,r0
        bt KClipBottomReady
        mov r0,r8
KClipBottomReady:
        cmp/gt r8,r7
        bt KReturn
        mov.l r7,@(52,r14)
        mov.l r8,@(60,r14)
        mov.l @(56,r14),r0
        mov.l #KMinX,r12
        add r0,r12
        mov.l #KMaxX,r13
        add r0,r13
        mov r7,r0
        shll r0
        mov.w #320,r2
        mov #-1,r3
KClearRows:
        mov.w r2,@(r0,r12)
        mov.w r3,@(r0,r13)
        add #2,r0
        add #1,r7
        cmp/ge r7,r8
        bt KClearRows
        mov.l @(44,r14),r1
        mov.l @(40,r14),r5
        mov.l r5,@(48,r14)
KEdge:
        mov.l @r1,r7
        mov.l @(4,r1),r8
        add #8,r1
        mov.l @(48,r14),r0
        add #-1,r0
        mov.l r0,@(48,r14)
        tst r0,r0
        bf KNextVertex
        mov.l @(44,r14),r1
KNextVertex:
        mov.l @r1,r9
        mov.l @(4,r1),r10
        mov.l r1,@(56,r14)
        mov r9,r2
        sub r7,r2
        mov #1,r4
        cmp/pz r2
        bt KDXReady
        neg r2,r2
        mov #-1,r4
KDXReady:
        mov r10,r3
        sub r8,r3
        mov #1,r5
        cmp/pz r3
        bt KDYReady
        neg r3,r3
        mov #-1,r5
KDYReady:
        neg r3,r3
        mov r2,r11
        add r3,r11
KEdgePixel:
        mov r8,r0
        mov.w #224,r1
        cmp/hs r1,r0
        bt KEdgeAdvance
        shll r0
        mov.w @(r0,r12),r1
        cmp/ge r1,r7
        bt KMinReady
        mov.w r7,@(r0,r12)
KMinReady:
        mov.w @(r0,r13),r1
        cmp/ge r7,r1
        bt KEdgeAdvance
        mov.w r7,@(r0,r13)
KEdgeAdvance:
        cmp/eq r7,r9
        bf KEdgeStep
        cmp/eq r8,r10
        bt KEdgeDone
KEdgeStep:
        mov r11,r1
        shll r1
        cmp/ge r3,r1
        bf KKeepX
        add r3,r11
        add r4,r7
KKeepX:
        cmp/ge r1,r2
        bf KEdgePixel
        add r2,r11
        add r5,r8
        bra KEdgePixel
        nop
KEdgeDone:
        mov.l @(56,r14),r1
        mov.l @(48,r14),r0
        tst r0,r0
        bf KEdge
        mov.l @(52,r14),r7
        mov.l @(60,r14),r8
        mov.l @(4,r14),r5
KFillRow:
        mov r7,r0
        shll r0
        mov.w @(r0,r12),r2
        mov.w @(r0,r13),r3
        cmp/pz r2
        bt KFillLeftReady
        mov #0,r2
KFillLeftReady:
        mov.w #319,r0
        cmp/ge r3,r0
        bt KFillRightReady
        mov r0,r3
KFillRightReady:
        cmp/gt r3,r2
        bt KFillNext
        mov r7,r0
        shll8 r0
        shll r0
        add r2,r0
        mov.l @r14,r1
        add r1,r0
        sub r2,r3
        add #1,r3
KFillSpan:
        mov.b r5,@r0
        add #1,r0
        dt r3
        bf KFillSpan
KFillNext:
        add #1,r7
        cmp/ge r7,r8
        bt KFillRow
KReturn:
        lds.l @r15+,pr
        rts
        nop
        lits
        cnop 0,4
KMeshes: dc.l KMesh0,KMesh1,KMesh2
KMesh0: dc.w 4,0,-34,4,0,0,5,-4,0
KMesh1: dc.w 5,0,-34,2,-29,2,-2,-2,-2,-2,-29
KMesh2: dc.w 4,0,-25,4,-14,0,-2,-4,-14
        cnop 0,4
KSine: incbin "32x/generated/aa-original-sine.bin"
        cnop 0,4
KState: dcb.l 16,0
KVertices: dcb.l 16,0
KMinX: dcb.w 224,0
KMaxX: dcb.w 224,0
        cnop 0,4
