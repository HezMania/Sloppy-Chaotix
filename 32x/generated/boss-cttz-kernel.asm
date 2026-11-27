; PIC Egg Barrier polygon rasterizer. Records carry the original vertices.
; r1=last vertex record; r0=tag, r2=bank, r3=frame origin, r4=rect counter.
        include "32x/generated/boss-cttz-runtime.asm"
; Other boss kernels specialize this template with their own parallel pass.
EggOrderedCockpit: equ 0
EggSplitY: equ 112
        org 0
        if EggMasterMode=0
EggBankInit:
        mov.l @(56,r1),r0
        add r1,r0
        mov #-1,r2
        mov.l r2,@r0
        rts
        nop
EggPalette:
        mov.l r6,@-r15
        mov.l r7,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov r1,r7
        mov.l @(56,r7),r0
        add r7,r0
        mov.l @r0,r2
        cmp/pz r2
        bt BossPaletteDelta
        mov #0,r2
        mov.l r2,@r0
        sts.l pr,@-r15
        mov.l @(32,r7),r0
        add r7,r0
        mov.l #BossDissolveInit-EggBankInit,r1
        add r1,r0
        jsr @r0
        nop
        lds.l @r15+,pr
        mov.l @(8,r7),r1
        add r7,r1
        mov.l #BossPaletteTargetAddress,r2
        mov.l @r2,r2
        mov #96,r3
        mov.l #$2000410A,r4
        mov.w #$2000,r5
BossPaletteInitial:
        mov.l #BossObjectWorkerStatusAddress,r0
        mov.l @r0,r0
        mov r2,r0
        shlr16 r0
        shlr8 r0
        cmp/eq #$20,r0
        bf BossPaletteInitialReady
        mov.w @r4,r0
        tst r5,r0
        bt BossPaletteInitial
BossPaletteInitialReady:
        mov.w @r1+,r0
        mov.w r0,@r2
        add #2,r2
        dt r3
        bf BossPaletteInitial
BossPaletteDelta:
        mov.l @(48,r7),r8
        add r7,r8
        mov.l #EggObjectCountAddress,r0
        mov.l @r0,r9
        mov.l #EggObjectFrameAddress,r6
        mov.l #$2000410A,r4
        mov.w #$2000,r5
        tst r9,r9
        bt BossPaletteDone
BossPaletteRecord:
        mov.w @(4,r6),r0
        mov.w #$C021,r1
        cmp/eq r1,r0
        bf BossPaletteNext
        mov.w @r6,r0
        extu.b r0,r0
        mov.b @(r0,r8),r0
        extu.b r0,r0
        tst r0,r0
        bt BossPaletteNext
        mov #95,r1
        cmp/hi r1,r0
        bt BossPaletteNext
        shll r0
        mov.l #BossPaletteTargetAddress,r2
        mov.l @r2,r2
        add r0,r2
BossPaletteWait:
        mov.l #BossObjectWorkerStatusAddress,r0
        mov.l @r0,r0
        mov r2,r0
        shlr16 r0
        shlr8 r0
        cmp/eq #$20,r0
        bf BossPaletteDeltaReady
        mov.w @r4,r0
        tst r5,r0
        bt BossPaletteWait
BossPaletteDeltaReady:
        mov.w @(2,r6),r0
        mov.w r0,@r2
BossPaletteNext:
        add #6,r6
        dt r9
        bf BossPaletteRecord
BossPaletteDone:
        mov.l @r15+,r9
        mov.l @r15+,r8
        mov.l @r15+,r7
        mov.l @r15+,r6
        rts
        nop
        lits
EggSpecial:
        ; Optional diagnostic isolates simultaneous SH-2 framebuffer writes.
        ; Production builds retain the parallel top/bottom renderer.
        if EggSerializeVDP
        if EggMasterMode=0
        mov.l r0,@-r15
        mov.l r2,@-r15
        mov.l r3,@-r15
        mov.l #EggBucketsReadyAddress,r0
EggDiagnosticWaitMaster:
        mov.l #BossObjectWorkerStatusAddress,r2
        mov.l @r2,r2
        mov.l @r0,r2
        mov #2,r3
        cmp/eq r3,r2
        bf EggDiagnosticWaitMaster
        mov.l @r15+,r3
        mov.l @r15+,r2
        mov.l @r15+,r0
        endc
        endc
        sts.l pr,@-r15
        mov r0,r5
        mov.l #EggSpecial,r0
        sub r0,r7
        mov.l #KState,r0
        add r7,r0
        mov r0,r14
        mov.l r7,@(56,r14)
        mov.l r3,@r14
        mov.l r4,@(48,r14)
        mov.l @(56,r2),r0
        add r2,r0
        add #4,r0
        mov.l #$20000000,r3
        or r3,r0
        mov.l r0,@(12,r14)
        if EggMasterMode=0
        if EggOrderedCockpit
        mov.l #EggCockpitAck,r3
        add r7,r3
        mov #0,r0
        mov.l r0,@r3
        endc
        endc
        mov r5,r0
        and #255,r0
        cmp/eq #32,r0
        bf EggNotRing
        bra EggRing
        nop
EggNotRing:
        cmp/eq #33,r0
        bf BossNotPalette
        bra KReturn
        nop
BossNotPalette:
        cmp/eq #38,r0
        bf BossNotCompactRect
        mov.l #BossCompactRect,r0
        add r7,r0
        jmp @r0
        nop
BossNotCompactRect:
        cmp/eq #42,r0
        bf BossNotWireMesh
        mov.l #BossWireMesh,r0
        add r7,r0
        jmp @r0
        nop
BossNotWireMesh:
        mov #39,r3
        cmp/hs r3,r0
        bf BossNotWirePolygon
        mov #41,r3
        cmp/hi r3,r0
        bt BossNotWirePolygon
        mov.l #BossWirePolygon,r3
        add r7,r3
        jmp @r3
        nop
BossNotWirePolygon:
        cmp/eq #34,r0
        bf BossNotViewport
        bra BossViewport
        nop
BossNotViewport:
        cmp/eq #36,r0
        bf BossNotParticleTick
        mov.l #BossDissolveTick,r0
        add r7,r0
        jmp @r0
        nop
BossNotParticleTick:
        cmp/eq #37,r0
        bf BossNotDissolve
        mov.l #BossDissolveSpawn,r0
        add r7,r0
        jmp @r0
        nop
BossNotDissolve:
        tst #128,r0
        bt BossFlatColor
        bra EggScaled
        nop
BossFlatColor:
        mov.l @(56,r2),r0
        add r2,r0
        add #4,r0
        mov.l #$20000000,r3
        or r3,r0
        mov.l r0,@(12,r14)
        mov.l @(48,r2),r0
        add r2,r0
        mov r0,r2
        mov r5,r0
        and #127,r0
        mov.b @(r0,r2),r0
        extu.b r0,r0
        mov.l r0,@(4,r14)
        mov r5,r0
        shlr8 r0
        and #3,r0
        cmp/eq #3,r0
        bf BossFlatVertices
        bra EggMeshTransform
        nop
BossFlatVertices:
EggFlatVertices:
        mov.w @r1,r8
        mov.l @(40,r6),r0
        sub r0,r8
        mov.w @(2,r1),r0
        mov r0,r9
        mov.l @(44,r6),r0
        sub r0,r9
        mov r5,r0
        shlr8 r0
        and #3,r0
        add #3,r0
        mov.l r0,@(40,r14)
        mov r0,r5
        add #-1,r0
        mov #6,r2
        muls.w r0,r2
        sts macl,r0
        sub r0,r1
EggVerticesInit:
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
EggReadVertex:
        mov.w @r1,r0
        sub r8,r0
        mov.l r0,@r11
        mov.l @(16,r14),r2
        cmp/ge r2,r0
        bt EggLeftReady
        mov.l r0,@(16,r14)
EggLeftReady:
        mov.l @(24,r14),r2
        cmp/ge r0,r2
        bt EggRightReady
        mov.l r0,@(24,r14)
EggRightReady:
        mov.w @(2,r1),r0
        sub r9,r0
        mov.l r0,@(4,r11)
        mov.l @(20,r14),r2
        cmp/ge r2,r0
        bt EggTopReady
        mov.l r0,@(20,r14)
EggTopReady:
        mov.l @(28,r14),r2
        cmp/ge r0,r2
        bt EggBottomReady
        mov.l r0,@(28,r14)
EggBottomReady:
        add #8,r11
        add #6,r1
        dt r5
        bf EggReadVertex
        bra EggUnionStart
        nop
        lits
EggUnionStart:
        if EggMasterMode
        bra EggPolygonDraw
        nop
        endc
        mov r14,r4
        add #80,r4
        mov.l @(16,r14),r0
        cmp/pz r0
        bt BossDirtyLeft
        mov #0,r0
BossDirtyLeft:
        mov.l r0,@r4
        mov.l @(24,r14),r0
        mov.w #319,r2
        cmp/gt r2,r0
        bf BossDirtyRight
        mov r2,r0
BossDirtyRight:
        mov.l r0,@(8,r4)
        mov.l @r4,r2
        cmp/gt r0,r2
        bf BossDirtyXVisible
        bra KReturn
        nop
BossDirtyXVisible:
        mov.l @(20,r14),r0
        cmp/pz r0
        bt BossDirtyTop
        mov #0,r0
BossDirtyTop:
        mov.l r0,@(4,r4)
        mov.l @(28,r14),r0
        mov.w #223,r2
        cmp/gt r2,r0
        bf BossDirtyBottom
        mov r2,r0
BossDirtyBottom:
        mov.l r0,@(12,r4)
        mov.l @(4,r4),r2
        cmp/gt r0,r2
        bf BossDirtyVisible
        bra KReturn
        nop
BossDirtyVisible:
        ; All shield pieces share one union dirty rectangle. Clearing their
        ; overlapping boxes individually costs more than drawing the shield.
        mov.l @(12,r14),r0
        mov.l @r0,r1
        tst r1,r1
        bt EggNewRect
        mov.l @r1,r5
        mov.l @(8,r1),r2
        shlr16 r2
        add r5,r2
        add #-1,r2
        mov.l @(8,r4),r0
        cmp/ge r0,r2
        bt EggUnionRight
        mov r0,r2
EggUnionRight:
        mov.l @r4,r0
        cmp/ge r5,r0
        bt EggUnionLeft
        mov r0,r5
EggUnionLeft:
        mov.l r5,@r1
        sub r5,r2
        add #1,r2
        mov.l @(4,r1),r5
        mov.l @(8,r1),r3
        extu.w r3,r3
        add r5,r3
        add #-1,r3
        mov.l @(12,r4),r0
        cmp/ge r0,r3
        bt EggUnionBottom
        mov r0,r3
EggUnionBottom:
        mov.l @(4,r4),r0
        cmp/ge r5,r0
        bt EggUnionTop
        mov r0,r5
EggUnionTop:
        mov.l r5,@(4,r1)
        sub r5,r3
        add #1,r3
        shll16 r2
        or r3,r2
        mov.l r2,@(8,r1)
        bra EggRectReady
        nop
EggNewRect:
        mov.l @(20,r6),r1
        mov.l @(12,r14),r0
        mov.l r1,@r0
        mov.l @r4,r0
        mov.l r0,@r1
        mov.l @(24,r14),r2
        sub r0,r2
        add #1,r2
        mov.l @(4,r4),r0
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
EggRectReady:
        if EggMasterMode=0
        mov.l @(56,r14),r0
        mov.l #BossPublishScaled,r1
        add r0,r1
        jsr @r1
        nop
        endc
        mov.l @(4,r14),r0
        cmp/pz r0
        bt EggPolygonDraw
        bra EggDrawScaled
        nop
        else
EggBankInit:
EggPalette:
BossPaletteInitial:
BossPaletteInitialReady:
BossPaletteDelta:
BossPaletteRecord:
BossPaletteWait:
BossPaletteDeltaReady:
BossPaletteNext:
BossPaletteDone:
EggSpecial:
EggDiagnosticWaitMaster:
EggNotRing:
BossNotPalette:
BossNotCompactRect:
BossNotWireMesh:
BossNotWirePolygon:
BossNotViewport:
BossNotParticleTick:
BossNotDissolve:
BossFlatColor:
BossFlatVertices:
EggFlatVertices:
EggVerticesInit:
EggReadVertex:
EggLeftReady:
EggRightReady:
EggTopReady:
EggBottomReady:
EggUnionStart:
BossDirtyLeft:
BossDirtyRight:
BossDirtyXVisible:
BossDirtyTop:
BossDirtyBottom:
BossDirtyVisible:
EggUnionRight:
EggUnionLeft:
EggUnionBottom:
EggUnionTop:
EggNewRect:
EggRectReady:
        bra KReturn
        nop
        lits
        endc
EggPolygonDraw:
        mov.l @(4,r14),r5
        mov r5,r0
        shll8 r0
        or r0,r5
        mov r5,r0
        shll16 r0
        or r0,r5
        mov.l @(20,r14),r7
        mov.l @(28,r14),r8
        cmp/eq r8,r7
        bf EggWalkNonFlat
        if EggMasterMode
        mov r14,r0
        add #64,r0
        mov.l @(4,r0),r0
        add #-1,r0
        cmp/ge r7,r0
        bt EggHorizontalHalfReady
        bra KReturn
        nop
        else
        mov r14,r0
        add #64,r0
        mov.l @(4,r0),r0
        cmp/ge r0,r7
        bt EggHorizontalHalfReady
        bra KReturn
        nop
        endc
EggHorizontalHalfReady:
        cmp/pz r7
        bt EggContinueReturn1
        bra KReturn
        nop
EggContinueReturn1:
        mov.w #223,r0
        cmp/ge r7,r0
        bt EggContinueReturn2
        bra KReturn
        nop
EggContinueReturn2:
        mov.l @(16,r14),r2
        mov.l @(24,r14),r3
        bra KFillClip
        nop
EggWalkNonFlat:
        mov.l @(44,r14),r1
        mov.l @(40,r14),r2
        mov r1,r3
        mov.w #32767,r4
EggFindTop:
        mov.l @(4,r1),r0
        cmp/ge r4,r0
        bt EggTopNext
        mov r0,r4
        mov r1,r3
EggTopNext:
        add #8,r1
        dt r2
        bf EggFindTop
        mov.l @(56,r14),r0
        mov.l #EggEdges,r12
        add r0,r12
        mov r12,r13
        add #20,r13
        mov.l r3,@r12
        mov.l r3,@r13
        mov #8,r0
        mov.l r0,@(4,r12)
        neg r0,r0
        mov.l r0,@(4,r13)
        cmp/pz r7
        bt EggWalkTopClipped
        mov #0,r7
EggWalkTopClipped:
        if EggMasterMode
        mov r14,r0
        add #64,r0
        mov.l @(4,r0),r0
        add #-1,r0
        else
        mov r14,r0
        add #64,r0
        mov.l @(4,r0),r0
        cmp/ge r0,r7
        bt EggSlaveTopReady
        mov r0,r7
EggSlaveTopReady:
        mov.w #223,r0
        endc
        cmp/ge r8,r0
        bt EggWalkBottomClipped
        mov r0,r8
EggWalkBottomClipped:
        cmp/gt r8,r7
        bf EggContinueReturn3
        bra KReturn
        nop
EggContinueReturn3:
        mov r12,r1
        bsr EggWalkEdge
        nop
        mov r13,r1
        bsr EggWalkEdge
        nop
        mov.l @(12,r12),r9
        mov.l @(16,r12),r11
        mov.l @(12,r13),r10
        mov.l @(16,r13),r4
        bra KFillRow
        nop
        lits
; Advance one convex-polygon edge to the current row. Original Q16 rounding.
EggWalkEdge:
        mov.l @r1,r2
        mov.l @(4,r1),r3
        add r2,r3
        mov.l @(44,r14),r4
        cmp/hs r4,r3
        bt EggWalkEndCheck
        mov.l @(40,r14),r0
        shll2 r0
        shll r0
        add r0,r3
EggWalkEndCheck:
        mov.l @(40,r14),r0
        shll2 r0
        shll r0
        add r4,r0
        cmp/hs r0,r3
        bf EggWalkWrapped
        mov r4,r3
EggWalkWrapped:
        mov.l r3,@r1
        mov.l @(4,r2),r9
        mov.l @(4,r3),r10
        sub r9,r10
        cmp/pl r10
        bf EggWalkEdge
        mov.l @r3,r11
        mov.l @r2,r2
        sub r2,r11
        mov.l @(56,r14),r0
        mov.l #BossSharedReciprocalOffset,r3
        add r0,r3
        mov.l @r3,r3
        mov r10,r0
        shll2 r0
        mov.l @(r0,r3),r3
        dmuls.l r11,r3
        sts macl,r3
        mov.l r3,@(16,r1)
        add r9,r10
        mov.l r10,@(8,r1)
        mov r7,r0
        sub r9,r0
        dmuls.l r0,r3
        sts macl,r0
        shll16 r2
        add r0,r2
        mov.l r2,@(12,r1)
        ; A clipped start can skip several positive-height segments.
        ; Advance until this edge actually reaches the current scanline.
        cmp/gt r10,r7
        bt EggWalkEdge
        rts
        nop
        lits
KFillRow:
        mov.l @(8,r12),r0
        cmp/gt r0,r7
        bf EggLeftEdgeReady
        mov.l r10,@-r15
        mov.l r4,@-r15
        mov r12,r1
        bsr EggWalkEdge
        nop
        mov.l @(12,r12),r9
        mov.l @(16,r12),r11
        mov.l @r15+,r4
        mov.l @r15+,r10
EggLeftEdgeReady:
        mov.l @(8,r13),r0
        cmp/gt r0,r7
        bf EggRightEdgeReady
        mov.l r9,@-r15
        mov.l r11,@-r15
        mov r13,r1
        bsr EggWalkEdge
        nop
        mov.l @(12,r13),r10
        mov.l @(16,r13),r4
        mov.l @r15+,r11
        mov.l @r15+,r9
EggRightEdgeReady:
        swap.w r9,r2
        exts.w r2,r2
        swap.w r10,r3
        exts.w r3,r3
        cmp/ge r2,r3
        bt EggWalkSorted
        mov r2,r0
        mov r3,r2
        mov r0,r3
EggWalkSorted:
KFillClip:
        cmp/pz r2
        bt KFillLeftReady
        mov #0,r2
KFillLeftReady:
        mov.l @(56,r14),r0
        mov.l #BossClipState,r1
        add r0,r1
        mov.l @r1,r0
        cmp/ge r0,r2
        bt BossClipLeftReady
        mov r0,r2
BossClipLeftReady:
        mov.l @(4,r1),r0
        cmp/ge r3,r0
        bt BossClipRightReady
        mov r0,r3
BossClipRightReady:
        mov.l @(8,r1),r0
        cmp/ge r0,r7
        bf KFillNext
        mov.l @(12,r1),r0
        cmp/ge r7,r0
        bf KFillNext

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
        mov r0,r1
        tst #1,r0
        bt KFillPairs
        mov.b r5,@r1
        add #1,r1
        add #-1,r3
KFillPairs:
        mov r1,r0
        tst #2,r0
        bt KLongSetup
        mov #2,r0
        cmp/hs r0,r3
        bf KFillTail
        mov.w r5,@r1
        add #2,r1
        add #-2,r3
KLongSetup:
        mov #16,r0
        cmp/hs r0,r3
        bf KLongTail
KLong16:
        mov.l r5,@r1
        mov.l r5,@(4,r1)
        mov.l r5,@(8,r1)
        mov.l r5,@(12,r1)
        add #16,r1
        add #-16,r3
        cmp/hs r0,r3
        bt KLong16
KLongTail:
        mov #4,r0
        cmp/hs r0,r3
        bf KWordTail
KLong4:
        mov.l r5,@r1
        add #4,r1
        add #-4,r3
        cmp/hs r0,r3
        bt KLong4
KWordTail:
        mov #2,r0
        cmp/hs r0,r3
        bf KFillTail
        mov.w r5,@r1
        add #2,r1
        add #-2,r3
KFillTail:
        tst r3,r3
        bt KFillNext
        mov.b r5,@r1
KFillNext:
        cmp/ge r8,r7
        bf EggMoreRows
        bra KReturn
        nop
EggMoreRows:
        add r11,r9
        add r4,r10
        add #1,r7
        bra KFillRow
        nop
KReturn:
        if EggMasterMode=0
        mov.l @(56,r14),r0
        mov.l #BossWaitScaled,r1
        add r0,r1
        jsr @r1
        nop
        endc
        if EggMasterMode=0
        if EggOrderedCockpit
        mov.l @(56,r14),r1
        mov.l #EggCockpitAck,r0
        add r0,r1
        mov.l @r1,r2
        tst r2,r2
        bt EggNoCockpitAck
        mov #0,r0
        mov.l r0,@r1
        mov.l #$24000200,r1
        mov.l @r1,r0 ; finish the full-height sprite before front panels
        mov.l #EggBucketsReadyAddress,r1
        mov.l r2,@r1
EggNoCockpitAck:
        endc
        endc
        mov #0,r1
        lds.l @r15+,pr
        rts
        nop
        lits
        cnop 0,4
KState: dcb.l 28,0
        if EggMasterMode=0
        if EggOrderedCockpit
EggCockpitAck: dc.l 0 ; private kernel scratch, no shared decode-cache ownership
        endc
        endc
KVertices: dcb.l 32,0
EggEdges: dcb.l 10,0

; Fixed 16x16 common-ring views, padded for five aligned overwrite stores.
; No source-art DMA or palette conversion is performed during gameplay.
BossViewport:
        mov.l @(56,r14),r7
        mov.l #BossClipState,r8
        add r7,r8
        mov r1,r9
        add #-6,r9
        mov.w @r9,r0
        mov.l r0,@r8
        mov.w @(2,r9),r0
        mov.l r0,@(8,r8)
        mov.w @r1,r0
        mov.l r0,@(4,r8)
        mov.w @(2,r1),r0
        mov.l r0,@(12,r8)
        bra KReturn
        nop
        cnop 0,4
BossClipState: dc.l 0,319,0,223
EggRing:
        mov.l #EggRingPhaseAddress,r0
        mov.l @r0,r0
        and #7,r0
        add #64,r0
        or #128,r0
        mov r0,r5
        mov.l @(56,r14),r7
        mov.l #BossRingScale,r1
        add r7,r1
        add #6,r1
        bra EggScaled
        nop
        cnop 0,4
BossRingScale: dc.w 256,256,$C001
        cnop 0,4
EggClear:
        if EggMasterMode
        ; No header or published callback targets this second-copy entry.
        rts
        nop
        else
        tst r3,r3
        bf EggOrdinaryClear
        mov.l #EggMasterEntry-EggClear,r2
        add r0,r2
        jmp @r2
        nop
EggOrdinaryClear:
        mov.l @(56,r1),r0
        add r1,r0
        mov.l #$20000000,r5
        or r5,r0
        mov #0,r5
        mov.l r5,@(4,r0)
        mov.l r4,@-r15
        mov.w #512,r1
        sub r7,r1
        mov #8,r4
        mov #0,r0
CTTZClearRow:
        mov r7,r5
        shlr2 r5
        cmp/hs r4,r5
        bf CTTZClearTail
CTTZClearEight:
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
        bt CTTZClearEight
CTTZClearTail:
        tst r5,r5
        bt CTTZClearNext
CTTZClearWord:
        mov.l r0,@r2
        add #4,r2
        dt r5
        bf CTTZClearWord
CTTZClearNext:
        add r1,r2
        dt r3
        bf CTTZClearRow
        mov.l @r15+,r4
        rts
        nop
        lits
        endc


        if EggMasterMode=0
EggLZDecode:
CTTZLZToken:
        mov.b @r7+,r0
        extu.b r0,r0
        mov r0,r3
        and #15,r0
        mov r0,r4
        shlr2 r3
        shlr2 r3
        mov r3,r0
        cmp/eq #15,r0
        bf CTTZLZLiteralReady
        mov.w #255,r5
CTTZLZLiteralExtend:
        mov.b @r7+,r0
        extu.b r0,r0
        add r0,r3
        cmp/eq r5,r0
        bt CTTZLZLiteralExtend
CTTZLZLiteralReady:
        sub r3,r2
        tst r3,r3
        bt CTTZLZAfterLiteral
CTTZLZLiteral:
        mov.b @r7+,r0
        mov.b r0,@r11
        add #1,r11
        dt r3
        bf CTTZLZLiteral
CTTZLZAfterLiteral:
        tst r2,r2
        bt CTTZLZDone
        mov.b @r7+,r0
        extu.b r0,r5
        mov.b @r7+,r0
        extu.b r0,r0
        shll8 r0
        or r0,r5
        mov r11,r9
        sub r5,r9
        mov r4,r0
        cmp/eq #15,r0
        bf CTTZLZMatchReady
        mov.w #255,r5
CTTZLZMatchExtend:
        mov.b @r7+,r0
        extu.b r0,r0
        add r0,r4
        cmp/eq r5,r0
        bt CTTZLZMatchExtend
CTTZLZMatchReady:
        add #4,r4
        sub r4,r2
CTTZLZMatch:
        mov.b @r9+,r0
        mov.b r0,@r11
        add #1,r11
        dt r4
        bf CTTZLZMatch
        tst r2,r2
        bf CTTTZLZTokenContinue
CTTZLZDone:
        rts
        mov r8,r9
CTTTZLZTokenContinue:
        bra CTTZLZToken
        nop
        lits


        cnop 0,4
EggPaletteLast: dc.l -1
EggUnionRect: dc.l 0

        cnop 0,4

        else
EggLZDecode:
        rts
        nop
        lits
        endc
        if EggMasterMode=0
EggMeshTransform:
        ; r6 holds this record's camera-relative origin, prepared by each CPU.
        ; Translate into source view space before the perspective divide.
        mov.l @(40,r6),r0
        mov.w #160,r2
        sub r2,r0
        mov.l r0,@(8,r14)
        mov.l @(44,r6),r0
        add #-112,r0
        mov.l r0,@(36,r14)
        mov.l @(56,r14),r7
        mov.l #EggMeshSines,r10
        add r7,r10
        mov r10,r11
        mov.l #BossSharedSineOffset,r9
        add r7,r9
        mov.l @r9,r9
        add #-6,r1
        mov.b @(3,r1),r0
        extu.b r0,r0
        shll2 r0
        mov.l #BossSharedMeshOffset,r12
        add r7,r12
        mov.l @r12,r12
        mov.l @(r0,r12),r0
        add r0,r12
        mov.w @r12+,r13
        mov.l r13,@(40,r14)
        mov #3,r8
EggMeshAngles:
        mov.b @r1+,r0
        extu.b r0,r0
        shll r0
        mov.w @(r0,r9),r2
        mov.w r2,@r11
        add #2,r11
        add #127,r0
        add #1,r0
        mov.w #511,r2
        and r2,r0
        mov.w @(r0,r9),r2
        mov.w r2,@r11
        add #2,r11
        dt r8
        bf EggMeshAngles
        mov.l #EggMeshOutput,r11
        add r7,r11
EggMeshVertex:
        mov.w @r12+,r2
        mov.w @r12+,r3
        mov.w @r10,r0
        muls.w r3,r0
        sts macl,r4
        shll2 r4
        swap.w r4,r4
        exts.w r4,r4
        mov.w @(2,r10),r0
        muls.w r3,r0
        sts macl,r5
        shll2 r5
        swap.w r5,r5
        exts.w r5,r5
        mov.w @(6,r10),r0
        muls.w r2,r0
        sts macl,r7
        mov.w @(4,r10),r0
        muls.w r4,r0
        sts macl,r8
        add r8,r7
        shll2 r7
        swap.w r7,r7
        exts.w r7,r7
        mov.w @(6,r10),r0
        muls.w r4,r0
        sts macl,r8
        mov.w @(4,r10),r0
        muls.w r2,r0
        sts macl,r3
        sub r3,r8
        shll2 r8
        swap.w r8,r8
        exts.w r8,r8
        mov.w @(10,r10),r0
        muls.w r7,r0
        sts macl,r9
        mov.w @(8,r10),r0
        muls.w r5,r0
        sts macl,r3
        sub r3,r9
        shll2 r9
        swap.w r9,r9
        exts.w r9,r9
        mov.w @(8,r10),r0
        muls.w r7,r0
        sts macl,r3
        mov.w @(10,r10),r0
        muls.w r5,r0
        sts macl,r4
        add r4,r3
        shll2 r3
        swap.w r3,r3
        exts.w r3,r3
        mov.w #256,r0
        add r0,r8
        mov.l #$FFFFFF00,r2
        mov.l r8,@r2
        mov.l @(8,r14),r0
        add r0,r9
        shll8 r9
        mov.l r9,@(4,r2)
        mov #11,r0
EggMeshDivideX:
        dt r0
        bf EggMeshDivideX
        mov.l @(4,r2),r9
        mov.l @(36,r14),r0
        add r0,r3
        shll8 r3
        mov.l r3,@(4,r2)
        mov.w #160,r0
        add r0,r9
        mov.w r9,@r11
        add #2,r11
        mov #11,r0
EggMeshDivideY:
        dt r0
        bf EggMeshDivideY
        mov.l @(4,r2),r3
        add #112,r3
        mov.w r3,@r11
        add #4,r11
        dt r13
        bf EggMeshVertex
        mov.l @(56,r14),r7
        mov.l #EggMeshOutput,r1
        add r7,r1
        mov.l @(40,r14),r5
        mov #0,r8
        mov #0,r9
        bra EggVerticesInit
        nop
        lits
        cnop 0,4
EggMeshSines: dcb.w 6,0
EggMeshOutput: dcb.w 48,0
BossSharedMeshOffset: dc.l 0
        cnop 0,4
BossSharedSineOffset: dc.l 0


; The source uses inverse Q8 sprite scales for the foreground escape.
; Decode immutable source pixels once; sample the resident pixels directly.
        else
EggMeshTransform:
        bra KReturn
        nop
        lits
        cnop 0,4
BossSharedSineOffset: dc.l 0
BossSharedMeshOffset: dc.l 0
        endc
        if EggMasterMode=0
EggScaled:
        mov #-1,r0
        mov.l r0,@(4,r14)

        if EggMasterMode=0
        ; Wait only for preceding top-half panels. Later front panels must
        ; remain able to cover the cockpit, matching the source draw order.
        mov.l #EggBucketsReadyAddress,r0
        if EggOrderedCockpit
        mov.l #EggObjectFrameAddress,r2
        mov r1,r3
        sub r2,r3
        mov.l #$10000,r2
        add r2,r3
EggCockpitWaitRecord:
        mov.l @r0,r2
        cmp/eq r3,r2
        bf EggCockpitWaitRecord
        mov.l #$10000,r2
        add r2,r3
        mov.l @(56,r14),r2
        mov.l #EggCockpitAck,r0
        add r2,r0
        mov.l r3,@r0
        else
EggCockpitWaitMaster:
        mov.l #BossObjectWorkerStatusAddress,r2
        mov.l @r2,r2
        mov.l @r0,r2
        mov #2,r3
        cmp/eq r3,r2
        bf EggCockpitWaitMaster
        endc
        endc
        mov.l @(56,r14),r7
        mov #0,r0
        mov.l r0,@(60,r14)
        mov.l @(28,r6),r0
        mov.l r0,@(60,r14)
        mov.w #256,r0
        mov.l r0,@(8,r14)
        mov.l r0,@(36,r14)
        mov.l #EggObjectFrameAddress,r2
        cmp/eq r2,r1
        bt BossScaleReady
        mov r1,r2
        add #-2,r2
        mov.w @r2,r0
        mov.w #$C001,r3
        cmp/eq r3,r0
        bf BossScaleReady
        add #-4,r2
        mov.w @r2,r0
        mov.l r0,@(8,r14)
        mov.w @(2,r2),r0
        mov.l r0,@(36,r14)
BossScaleReady:
        mov r5,r0
        and #127,r0
        mov.l @(56,r14),r1
        mov.l #BossSliceOffsets,r3
        add r1,r3
        mov.b @(r0,r3),r0
        extu.b r0,r0
        mov.w #255,r1
        cmp/eq r1,r0
        bf BossSliceFound
        mov #0,r3
        bra BossSliceStore
        nop
BossSliceFound:
        mov r0,r3
        mov.l @(60,r14),r0
        tst #2,r0
        bt BossSliceForward
        mov.w #0,r0
        sub r3,r0
        mov r0,r3
BossSliceForward:
        add #1,r3
BossSliceStore:
        mov r14,r1
        add #64,r1
        mov.l r3,@r1
        mov r5,r0
        and #127,r0
        shll2 r0
        mov.l @(56,r14),r7
        ; Bank base is the runtime kernel base minus its header32 offset.
        mov.l @(56,r14),r7
        mov.l #EggBankOffset,r3
        add r7,r3
        mov.l @r3,r3
        mov r7,r2
        sub r3,r2
        mov.l @(16,r2),r1
        shll2 r1
        cmp/hs r1,r0
        bf BossScaledModelValid
        bra KReturn
        nop
BossScaledModelValid:
        mov.l @r2,r1
        add r2,r1
        mov.l @(r0,r1),r1
        add r2,r1
        mov.w @(2,r1),r0
        mov.l r0,@(16,r14)
        mov.w @(4,r1),r0
        mov.l r0,@(20,r14)
        mov.w @(16,r1),r0
        mov.w #$7FFF,r3
        and r3,r0
        shll2 r0
        shll2 r0
        mov.l @(4,r2),r1
        add r2,r1
        add r0,r1
        mov.l @r1,r9
        add r2,r9
        mov.w @(4,r1),r0
        mov r0,r3
        mov.l r0,@(44,r14)
        mov.w @(6,r1),r0
        mov r0,r4
        mov.l r0,@(40,r14)
        mov.w @(14,r1),r0
        cmp/eq #4,r0
        bt BossRawDescriptor
        cmp/eq #5,r0
        bf BossIndexedCheckMode
        mov.l #$80000000,r3
        or r3,r9
BossRawDescriptor:
        mov #-2,r0
        mov.l r0,@(4,r14)
        bra BossIndexedDescriptorReady
        nop
BossIndexedCheckMode:
        cmp/eq #3,r0
        bf BossIndexedDescriptorReady
        mov r9,r0
        mov.l #$80000000,r3
        or r3,r0
        mov.l r0,@(4,r14)
BossIndexedDescriptorReady:
        mov.l @(16,r14),r0
        mov.l @(60,r14),r1
        mov #1,r2
        tst r2,r1
        bt EggScaleXAnchor
        neg r0,r0
        mov.l @(44,r14),r2
        sub r2,r0
EggScaleXAnchor:
        shll8 r0
        mov.l @(8,r14),r2
        bsr EggDivide
        nop
        mov.l @(40,r6),r1
        add r1,r0
        mov.l r0,@(16,r14)
        mov.l @(44,r14),r0
        shll8 r0
        mov.l @(8,r14),r2
        add r2,r0
        add #-1,r0
        bsr EggDivide
        nop
        mov.l @(16,r14),r1
        add r1,r0
        add #-1,r0
        mov.l r0,@(24,r14)
        mov.l @(20,r14),r0
        mov.l @(60,r14),r1
        mov #2,r2
        tst r2,r1
        bt EggScaleYAnchor
        neg r0,r0
        mov.l @(40,r14),r2
        sub r2,r0
EggScaleYAnchor:
        shll8 r0
        mov.l @(36,r14),r2
        bsr EggDivide
        nop
        mov r14,r1
        add #64,r1
        mov.l @r1,r3
        tst r3,r3
        bt BossSliceAnchorReady
        bsr BossSlicePhase
        nop
BossSliceAnchorReady:
        mov.l @(44,r6),r1
        add r1,r0
        mov.l r0,@(20,r14)
        mov.l @(40,r14),r0
        shll8 r0
        mov.l @(36,r14),r2
        add r2,r0
        add #-1,r0
        bsr EggDivide
        nop
        mov.l @(20,r14),r1
        add r1,r0
        add #-1,r0
        mov.l r0,@(28,r14)
        mov.l @(24,r14),r0
        cmp/pz r0
        bf BossScaledInvisible
        mov.l @(28,r14),r0
        cmp/pz r0
        bf BossScaledInvisible
        mov.l @(16,r14),r0
        mov.w #319,r1
        cmp/gt r1,r0
        bt BossScaledInvisible
        mov.l @(20,r14),r0
        mov.w #223,r1
        cmp/gt r1,r0
        bf BossScaledDecodeVisible
BossScaledInvisible:
        bra KReturn
        nop
BossScaledDecodeVisible:
        mov.l @(4,r14),r0
        cmp/eq #-2,r0
        bf BossRawBodyDecodeNormal
        mov.l r9,@(32,r14)
        mov #-1,r0
        mov.l r0,@(4,r14)
        bra EggUnionStart
        nop
        lits
BossRawBodyDecodeNormal:
        mov.l @(44,r14),r3
        mov.l @(40,r14),r4
        mov.l @(4,r14),r0
        cmp/eq #-1,r0
        bt BossIndexedDecodeNormal
        mov.l r9,@(32,r14)
        bra EggUnionStart
        nop
BossIndexedDecodeNormal:
        mov.l #EggDecodePoseAddress,r0
        jsr @r0
        nop
        mov.l r9,@(32,r14)
        bra EggUnionStart
        nop
        lits
EggDivide:
        mov.w #256,r3
        cmp/eq r3,r2
        bf BossDivideHardware
        cmp/pz r0
        bf BossDivideUnityNegative
        shlr8 r0
        rts
        nop
BossDivideUnityNegative:
        neg r0,r0
        shlr8 r0
        neg r0,r0
        rts
        nop
BossDivideHardware:
        mov.l #$FFFFFF00,r3
        mov.l r2,@r3
        mov.l r0,@(4,r3)
        mov #11,r1
EggDivideWait:
        dt r1
        bf EggDivideWait
        mov.l @(4,r3),r0
        rts
        nop
        lits
EggDrawScaled:
        mov.l @(20,r14),r7
        cmp/pz r7
        bt EggScaledTop
        mov #0,r7
EggScaledTop:
        mov.l @(56,r14),r0
        mov.l #BossClipState,r1
        add r0,r1
        mov.l @(8,r1),r0
        cmp/ge r0,r7
        bt BossClipEggScaledTop
        mov r0,r7
BossClipEggScaledTop:
        if EggMasterMode=0
        mov.l #BossObjectWorkerStatusAddress,r0
        mov.l @r0,r0
        cmp/eq #2,r0
        bf BossSlaveScaledFull
        mov r14,r0
        add #64,r0
        mov.l @(4,r0),r0
        cmp/ge r0,r7
        bt BossSlaveScaledFull
        mov r0,r7
BossSlaveScaledFull:
        endc

        mov.l @(28,r14),r8
        mov.w #223,r0
        cmp/ge r8,r0
        bt EggScaledBottom
        mov r0,r8
EggScaledBottom:
        mov.l @(56,r14),r0
        mov.l #BossClipState,r1
        add r0,r1
        mov.l @(12,r1),r0
        cmp/ge r8,r0
        bt BossClipEggScaledBottom
        mov r0,r8
BossClipEggScaledBottom:
        if EggMasterMode=1
        mov r14,r0
        add #64,r0
        mov.l @(4,r0),r0
        add #-1,r0
        cmp/ge r8,r0
        bt BossMasterScaledBottom
        mov r0,r8
BossMasterScaledBottom:
        endc

        cmp/gt r8,r7
        bf EggScaledYVisible
        bra KReturn
        nop
EggScaledYVisible:
        mov.l @(16,r14),r9
        cmp/pz r9
        bt EggScaledLeft
        mov #0,r9
EggScaledLeft:
        mov.l @(56,r14),r0
        mov.l #BossClipState,r1
        add r0,r1
        mov.l @r1,r0
        cmp/ge r0,r9
        bt BossClipEggScaledLeft
        mov r0,r9
BossClipEggScaledLeft:

        mov.l @(24,r14),r10
        mov.w #319,r0
        cmp/ge r10,r0
        bt EggScaledRight
        mov r0,r10
EggScaledRight:
        mov.l @(56,r14),r0
        mov.l #BossClipState,r1
        add r0,r1
        mov.l @(4,r1),r0
        cmp/ge r10,r0
        bt BossClipEggScaledRight
        mov r0,r10
BossClipEggScaledRight:

        cmp/gt r10,r9
        bf EggScaledXVisible
        bra KReturn
        nop
EggScaledXVisible:
        sub r9,r10
        add #1,r10
        mov.l @(44,r14),r12
        mov.l @(8,r14),r4
        mov #-1,r0
        mov.l r0,@(24,r14)
        bra BossScaledRowsBegin
        nop
        lits
BossScaledRowsBegin:
EggScaledRow:
        mov.l @(20,r14),r0
        mov r7,r1
        sub r0,r1
        mov.l @(36,r14),r0
        mulu.w r0,r1
        sts macl,r1
        mov r14,r0
        add #64,r0
        mov.l @r0,r0
        add r0,r1
        shlr8 r1
        mov.l @(40,r14),r0
        cmp/ge r0,r1
        bf BossSliceRowValid
        bra EggScaledNextRow
        nop
BossSliceRowValid:
        mov.l @(60,r14),r0
        tst #2,r0
        bt EggScaledVReady
        mov.l @(40,r14),r0
        add #-1,r0
        sub r1,r0
        mov r0,r1
EggScaledVReady:
        mov.l @(24,r14),r0
        cmp/eq r1,r0
        bf EggScaledNewRow
        bra EggScaledReuseRow
        nop
EggScaledNewRow:
        mov.l @(56,r14),r0
        mov.l #BossDirectWordEntry,r5
        add r0,r5
        jsr @r5
        nop
        tst r0,r0
        bt BossDirectWordFallback
        bra EggScaledNextRow
        nop
BossDirectWordFallback:
        mov.l r1,@(24,r14)
        mov #0,r0
        mov.l r0,@(28,r14)
        mov.l @(4,r14),r0
        cmp/eq #-1,r0
        bt BossIndexedRegularRow
        mov r1,r2
        mov.l @(32,r14),r1
        mov r12,r3
        mov.l @(60,r14),r0
        tst #1,r0
        bf BossIndexedFullWidth
        ; Only the source prefix that can reach the visible right edge is
        ; needed. Hidden suffix bytes stay private and are never sampled.
        mov r9,r3
        add r10,r3
        add #-1,r3
        mov.l @(16,r14),r0
        sub r0,r3
        mulu.w r4,r3
        sts macl,r3
        shlr8 r3
        add #1,r3
        cmp/ge r3,r12
        bt BossIndexedFullWidth
        mov r12,r3
BossIndexedFullWidth:
        mov.l @(56,r14),r0
        mov.l #BossDecodeIndexedRow,r5
        add r0,r5
        jsr @r5
        nop
        bra BossIndexedRowReady
        nop
BossIndexedRegularRow:
        mov.l @(32,r14),r0
        cmp/pz r0
        bt BossRawContiguousRow
        mov.l #$7FFFFFFF,r5
        and r5,r0
        mov r0,r11
        mov r1,r0
        shll r0
        mov.w @(r0,r11),r0
        extu.w r0,r0
        add r0,r11
        bra BossRawRowReady
        nop
BossRawContiguousRow:
        mulu.w r1,r12
        sts macl,r11
        add r0,r11
BossRawRowReady:
BossIndexedRowReady:
        mov.l @(60,r14),r0
        mov #0,r5
        tst #1,r0
        bt EggScaledHReady
        mov #-1,r5
        add r12,r11
EggScaledHReady:
        mov.w #256,r0
        cmp/eq r0,r4
        bf BossUnitSpanFallback
        mov.l @(36,r14),r2
        cmp/eq r0,r2
        bf BossUnitSpanFallback
        mov r9,r13
        mov.l @(16,r14),r0
        sub r0,r13
        shll8 r13
        mov r7,r1
        shll8 r1
        shll r1
        add r9,r1
        mov.l @r14,r0
        add r0,r1
        mov.l r1,@(48,r14)
        mov r10,r2
        bra BossUnitCopy
        nop
        lits
BossUnitSpanFallback:
        mov #0,r2
        mov r12,r0
EggScaleContinue0_1:
        tst r5,r5
        bt EggScaledLimits
        mov r12,r1
        sub r0,r1
        mov r12,r0
        sub r2,r0
        mov r1,r2
EggScaledLimits:
        mov.l r0,@(28,r14)
        mov r2,r0
        shll8 r0
        add r4,r0
        add #-1,r0
        mov r4,r2
        bsr EggDivide
        nop
        mov.l @(16,r14),r1
        add r1,r0
        cmp/ge r9,r0
        bt EggScaledSpanLeft
        mov r9,r0
EggScaledSpanLeft:
        mov.l r0,@(52,r14)
        mov.l @(28,r14),r0
        shll8 r0
        add r4,r0
        add #-1,r0
        mov r4,r2
        bsr EggDivide
        nop
        mov.l @(16,r14),r1
        add r1,r0
        add #-1,r0
        mov r9,r1
        add r10,r1
        add #-1,r1
        cmp/ge r0,r1
        bt EggScaledSpanRight
        mov r1,r0
EggScaledSpanRight:
        mov.l @(52,r14),r1
        sub r1,r0
        add #1,r0
        cmp/pl r0
        bt EggScaleContinue1_1
        bra EggScaledNextRow
        nop
EggScaleContinue1_1:
        mov r0,r2
        mov.l r0,@(28,r14)
        mov.l @(16,r14),r0
        mov r1,r13
        sub r0,r13
        mulu.w r13,r4
        sts macl,r13
        mov r7,r0
        shll8 r0
        shll r0
        add r1,r0
        mov.l @r14,r1
        add r0,r1
        mov.l r1,@(48,r14)
        mov.w #256,r0
        cmp/eq r0,r4
        bf BossScaledSampleRow
        mov.l @(36,r14),r3
        cmp/eq r0,r3
        bf BossScaledSampleRow
BossUnitCopy:
        tst r5,r5
        bf BossScaledMirrorReady
        mov r13,r0
        shlr8 r0
        add r0,r11
        mov r11,r0
        xor r1,r0
        tst #3,r0
        bt BossScaledDirectAligned
        bra EggScaledBlitAlign
        nop
BossScaledDirectAligned:
        bra EggScaledBlitAlign
        nop
BossScaledMirrorReady:
        mov r13,r0
        shlr8 r0
        mov r11,r3
        sub r0,r3
BossScaledMirrorDirect:
        mov r3,r11
BossScaledMirrorAlign:
        mov r1,r0
        tst #3,r0
        bt BossScaledMirrorLong
        add #-1,r11
        mov.b @r11,r0
        tst r0,r0
        bt BossScaledMirrorAlignSkip
        mov.b r0,@r1
BossScaledMirrorAlignSkip:
        add #1,r1
        dt r2
        bf BossScaledMirrorAlign
        bra EggScaledNextRow
        nop
BossScaledMirrorLong:
        mov #4,r3
        cmp/hs r3,r2
        bf BossScaledMirrorTail
        mov r11,r5
        add #-4,r5
        mov r5,r0
        and #3,r0
        tst r0,r0
        bt BossMirrorAlignedLoad
        mov r5,r3
        shlr2 r3
        shll2 r3
        mov.l @(4,r3),r5
        cmp/eq #2,r0
        bt BossMirrorHalf
        cmp/eq #1,r0
        bt BossMirrorOne
        mov.l @r3,r0
        shll16 r0
        shll8 r0
        shlr8 r5
        bra BossMirrorMerge
        nop
BossMirrorOne:
        mov.l @r3,r0
        shll8 r0
        shlr16 r5
        shlr8 r5
        bra BossMirrorMerge
        nop
BossMirrorHalf:
        mov.l @r3,r0
        xtrct r0,r5
        mov r5,r0
        bra BossMirrorLoaded
        nop
BossMirrorMerge:
        or r5,r0
        bra BossMirrorLoaded
        nop
BossMirrorAlignedLoad:
        mov.l @r5,r0
BossMirrorLoaded:
        tst r0,r0
        bt BossScaledMirrorSkipLong
        swap.b r0,r0
        swap.w r0,r0
        swap.b r0,r0
        mov.l r0,@r1
BossScaledMirrorSkipLong:
        add #-4,r11
        add #4,r1
        add #-4,r2
        bra BossScaledMirrorLong
        nop
BossScaledMirrorTail:
        tst r2,r2
        bt BossScaledMirrorDone
BossScaledMirrorTailByte:
        add #-1,r11
        mov.b @r11,r0
        tst r0,r0
        bt BossScaledMirrorTailSkip
        mov.b r0,@r1
BossScaledMirrorTailSkip:
        add #1,r1
        dt r2
        bf BossScaledMirrorTailByte
BossScaledMirrorDone:
        bra EggScaledNextRow
        nop
BossScaledSampleRow:
        mov.l @(56,r14),r1
        mov.l #EggScaleRowBuffer,r0
        add r0,r1
        mov.l @(52,r14),r0
        and #3,r0
        add r0,r1
EggScaledPixel:
        mov r13,r0
        shlr8 r0
        xor r5,r0
        mov.b @(r0,r11),r0
        mov.b r0,@r1
        add r4,r13
        add #1,r1
        dt r2
        bf EggScaledPixel
        bra EggScaledBlitRow
        nop
EggScaledReuseRow:
        mov.l @(28,r14),r0
        tst r0,r0
        bf EggScaleContinue0_2
        bra EggScaledNextRow
        nop
EggScaleContinue0_2:
        mov r7,r0
        shll8 r0
        shll r0
        mov.l @(52,r14),r1
        add r1,r0
        mov.l @r14,r1
        add r0,r1
        mov.l r1,@(48,r14)
EggScaledBlitRow:
        mov.l @(48,r14),r1
        mov.l @(28,r14),r2
        mov.l @(56,r14),r11
        mov.l #EggScaleRowBuffer,r0
        add r0,r11
        mov.l @(52,r14),r0
        and #3,r0
        add r0,r11
EggScaledBlitAlign:
        mov r1,r0
        tst #3,r0
        bt BossScaledRowDispatch
        mov.b @r11+,r0
        tst r0,r0
        bt BossScaledAlignSkip
        mov.b r0,@r1
BossScaledAlignSkip:
        add #1,r1
        dt r2
        bt EggScaledNextRow
        bra EggScaledBlitAlign
        nop
BossScaledRowDispatch:
        mov #16,r3
        cmp/hs r3,r2
        bf BossScaledLong
        mov r11,r0
        and #3,r0
        tst r0,r0
        bt BossScaledSixteenAligned
        cmp/eq #2,r0
        bf BossScaledLong
        mov r11,r3
        add #-2,r3
BossScaledSixteenHalf:
        mov.l @r3+,r0
        mov.l @r3,r5
        xtrct r0,r5
        mov.l r5,@r1
        mov.l @r3+,r0
        mov.l @r3,r5
        xtrct r0,r5
        mov.l r5,@(4,r1)
        mov.l @r3+,r0
        mov.l @r3,r5
        xtrct r0,r5
        mov.l r5,@(8,r1)
        mov.l @r3+,r0
        mov.l @r3,r5
        xtrct r0,r5
        mov.l r5,@(12,r1)
        add #16,r1
        add #-16,r2
        mov #16,r0
        cmp/hs r0,r2
        bt BossScaledSixteenHalf
        mov r3,r11
        add #2,r11
        bra BossScaledLong
        nop
BossScaledSixteenAligned:
        mov.l @r11+,r0
        mov.l r0,@r1
        mov.l @r11+,r0
        mov.l r0,@(4,r1)
        mov.l @r11+,r0
        mov.l r0,@(8,r1)
        mov.l @r11+,r0
        mov.l r0,@(12,r1)
        add #16,r1
        add #-16,r2
        cmp/hs r3,r2
        bt BossScaledSixteenAligned
BossScaledLong:
        mov #4,r3
        cmp/hs r3,r2
        bf BossScaledTail
        mov r11,r0
        and #3,r0
        tst r0,r0
        bt BossScaledAlignedLoad
        mov r11,r3
        shlr2 r3
        shll2 r3
        mov.l @(4,r3),r5
        cmp/eq #2,r0
        bt BossScaledLoadHalf
        cmp/eq #1,r0
        bt BossScaledLoadOne
        mov.l @r3,r0
        shll16 r0
        shll8 r0
        shlr8 r5
        bra BossScaledMergeLoad
        nop
BossScaledLoadOne:
        mov.l @r3,r0
        shll8 r0
        shlr16 r5
        shlr8 r5
        bra BossScaledMergeLoad
        nop
BossScaledLoadHalf:
        mov.l @r3,r0
        xtrct r0,r5
        mov r5,r0
        bra BossScaledLoaded
        nop
BossScaledMergeLoad:
        or r5,r0
        bra BossScaledLoaded
        nop
BossScaledAlignedLoad:
        mov.l @r11,r0
BossScaledLoaded:
        mov.l r0,@r1
BossScaledSkipLong:
        add #4,r11
        add #4,r1
        add #-4,r2
        bra BossScaledLong
        nop
BossScaledTail:
        tst r2,r2
        bt EggScaledNextRow
BossScaledTailByte:
        mov.b @r11+,r0
        tst r0,r0
        bt BossScaledTailSkip
        mov.b r0,@r1
BossScaledTailSkip:
        add #1,r1
        dt r2
        bf BossScaledTailByte
EggScaledNextRow:
        add #1,r7
        cmp/ge r7,r8
        bf EggScaledDone
        bra EggScaledRow
        nop
EggScaledDone:
        bra KReturn
        nop
        lits
        cnop 0,4

BossSlicePhase:
        sts.l pr,@-r15
        mov r3,r0
        add #-1,r0
        shll8 r0
        mov.l r0,@-r15
        add r2,r0
        add #-1,r0
        bsr EggDivide
        nop
        mov r0,r1
        muls.w r2,r1
        sts macl,r1
        mov.l @r15+,r3
        sub r3,r1
        mov r14,r3
        add #64,r3
        mov.l r1,@r3
        mov.l r0,@-r15
        mov.l @(60,r14),r0
        tst #2,r0
        bt BossSliceWholeForward
        mov.w #-40,r0
        bra BossSliceWholeAnchor
        nop
BossSliceWholeForward:
        mov.w #-40,r0
BossSliceWholeAnchor:
        shll8 r0
        bsr EggDivide
        nop
        mov.l @r15+,r1
        add r1,r0
        lds.l @r15+,pr
        rts
        nop
        lits
BossSliceOffsets:
        dc.b 255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,0,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255
        cnop 0,4
        else
EggScaled:
        bra KReturn
        nop
        lits
EggDivide:
        mov.w #256,r3
        cmp/eq r3,r2
        bf BossDivideHardware
        cmp/pz r0
        bf BossDivideUnityNegative
        shlr8 r0
        rts
        nop
BossDivideUnityNegative:
        neg r0,r0
        shlr8 r0
        neg r0,r0
        rts
        nop
BossDivideHardware:
        mov.l #$FFFFFF00,r3
        mov.l r2,@r3
        mov.l r0,@(4,r3)
        mov #11,r1
EggDivideWait:
        dt r1
        bf EggDivideWait
        mov.l @(4,r3),r0
        rts
        nop
        lits
EggDrawScaled:
        mov.l @(20,r14),r7
        cmp/pz r7
        bt EggScaledTop
        mov #0,r7
EggScaledTop:
        mov.l @(56,r14),r0
        mov.l #BossClipState,r1
        add r0,r1
        mov.l @(8,r1),r0
        cmp/ge r0,r7
        bt BossClipEggScaledTop
        mov r0,r7
BossClipEggScaledTop:
        if EggMasterMode=0
        mov.l #BossObjectWorkerStatusAddress,r0
        mov.l @r0,r0
        cmp/eq #2,r0
        bf BossSlaveScaledFull
        mov r14,r0
        add #64,r0
        mov.l @(4,r0),r0
        cmp/ge r0,r7
        bt BossSlaveScaledFull
        mov r0,r7
BossSlaveScaledFull:
        endc

        mov.l @(28,r14),r8
        mov.w #223,r0
        cmp/ge r8,r0
        bt EggScaledBottom
        mov r0,r8
EggScaledBottom:
        mov.l @(56,r14),r0
        mov.l #BossClipState,r1
        add r0,r1
        mov.l @(12,r1),r0
        cmp/ge r8,r0
        bt BossClipEggScaledBottom
        mov r0,r8
BossClipEggScaledBottom:
        if EggMasterMode=1
        mov r14,r0
        add #64,r0
        mov.l @(4,r0),r0
        add #-1,r0
        cmp/ge r8,r0
        bt BossMasterScaledBottom
        mov r0,r8
BossMasterScaledBottom:
        endc

        cmp/gt r8,r7
        bf EggScaledYVisible
        bra KReturn
        nop
EggScaledYVisible:
        mov.l @(16,r14),r9
        cmp/pz r9
        bt EggScaledLeft
        mov #0,r9
EggScaledLeft:
        mov.l @(56,r14),r0
        mov.l #BossClipState,r1
        add r0,r1
        mov.l @r1,r0
        cmp/ge r0,r9
        bt BossClipEggScaledLeft
        mov r0,r9
BossClipEggScaledLeft:

        mov.l @(24,r14),r10
        mov.w #319,r0
        cmp/ge r10,r0
        bt EggScaledRight
        mov r0,r10
EggScaledRight:
        mov.l @(56,r14),r0
        mov.l #BossClipState,r1
        add r0,r1
        mov.l @(4,r1),r0
        cmp/ge r10,r0
        bt BossClipEggScaledRight
        mov r0,r10
BossClipEggScaledRight:

        cmp/gt r10,r9
        bf EggScaledXVisible
        bra KReturn
        nop
EggScaledXVisible:
        sub r9,r10
        add #1,r10
        mov.l @(44,r14),r12
        mov.l @(8,r14),r4
        mov #-1,r0
        mov.l r0,@(24,r14)
        bra BossScaledRowsBegin
        nop
        lits
BossScaledRowsBegin:
EggScaledRow:
        mov.l @(20,r14),r0
        mov r7,r1
        sub r0,r1
        mov.l @(36,r14),r0
        mulu.w r0,r1
        sts macl,r1
        mov r14,r0
        add #64,r0
        mov.l @r0,r0
        add r0,r1
        shlr8 r1
        mov.l @(40,r14),r0
        cmp/ge r0,r1
        bf BossSliceRowValid
        bra EggScaledNextRow
        nop
BossSliceRowValid:
        mov.l @(60,r14),r0
        tst #2,r0
        bt EggScaledVReady
        mov.l @(40,r14),r0
        add #-1,r0
        sub r1,r0
        mov r0,r1
EggScaledVReady:
        mov.l @(24,r14),r0
        cmp/eq r1,r0
        bf EggScaledNewRow
        bra EggScaledReuseRow
        nop
EggScaledNewRow:
        mov.l @(56,r14),r0
        mov.l #BossDirectWordEntry,r5
        add r0,r5
        jsr @r5
        nop
        tst r0,r0
        bt BossDirectWordFallback
        bra EggScaledNextRow
        nop
BossDirectWordFallback:
        mov.l r1,@(24,r14)
        mov #0,r0
        mov.l r0,@(28,r14)
        mov.l @(4,r14),r0
        cmp/eq #-1,r0
        bt BossIndexedRegularRow
        mov r1,r2
        mov.l @(32,r14),r1
        mov r12,r3
        mov.l @(60,r14),r0
        tst #1,r0
        bf BossIndexedFullWidth
        ; Only the source prefix that can reach the visible right edge is
        ; needed. Hidden suffix bytes stay private and are never sampled.
        mov r9,r3
        add r10,r3
        add #-1,r3
        mov.l @(16,r14),r0
        sub r0,r3
        mulu.w r4,r3
        sts macl,r3
        shlr8 r3
        add #1,r3
        cmp/ge r3,r12
        bt BossIndexedFullWidth
        mov r12,r3
BossIndexedFullWidth:
        mov.l @(56,r14),r0
        mov.l #BossDecodeIndexedRow,r5
        add r0,r5
        jsr @r5
        nop
        bra BossIndexedRowReady
        nop
BossIndexedRegularRow:
        mov.l @(32,r14),r0
        cmp/pz r0
        bt BossRawContiguousRow
        mov.l #$7FFFFFFF,r5
        and r5,r0
        mov r0,r11
        mov r1,r0
        shll r0
        mov.w @(r0,r11),r0
        extu.w r0,r0
        add r0,r11
        bra BossRawRowReady
        nop
BossRawContiguousRow:
        mulu.w r1,r12
        sts macl,r11
        add r0,r11
BossRawRowReady:
BossIndexedRowReady:
        mov.l @(60,r14),r0
        mov #0,r5
        tst #1,r0
        bt EggScaledHReady
        mov #-1,r5
        add r12,r11
EggScaledHReady:
        mov.w #256,r0
        cmp/eq r0,r4
        bf BossUnitSpanFallback
        mov.l @(36,r14),r2
        cmp/eq r0,r2
        bf BossUnitSpanFallback
        mov r9,r13
        mov.l @(16,r14),r0
        sub r0,r13
        shll8 r13
        mov r7,r1
        shll8 r1
        shll r1
        add r9,r1
        mov.l @r14,r0
        add r0,r1
        mov.l r1,@(48,r14)
        mov r10,r2
        bra BossUnitCopy
        nop
        lits
BossUnitSpanFallback:
        mov #0,r2
        mov r12,r0
EggScaleContinue0_1:
        tst r5,r5
        bt EggScaledLimits
        mov r12,r1
        sub r0,r1
        mov r12,r0
        sub r2,r0
        mov r1,r2
EggScaledLimits:
        mov.l r0,@(28,r14)
        mov r2,r0
        shll8 r0
        add r4,r0
        add #-1,r0
        mov r4,r2
        bsr EggDivide
        nop
        mov.l @(16,r14),r1
        add r1,r0
        cmp/ge r9,r0
        bt EggScaledSpanLeft
        mov r9,r0
EggScaledSpanLeft:
        mov.l r0,@(52,r14)
        mov.l @(28,r14),r0
        shll8 r0
        add r4,r0
        add #-1,r0
        mov r4,r2
        bsr EggDivide
        nop
        mov.l @(16,r14),r1
        add r1,r0
        add #-1,r0
        mov r9,r1
        add r10,r1
        add #-1,r1
        cmp/ge r0,r1
        bt EggScaledSpanRight
        mov r1,r0
EggScaledSpanRight:
        mov.l @(52,r14),r1
        sub r1,r0
        add #1,r0
        cmp/pl r0
        bt EggScaleContinue1_1
        bra EggScaledNextRow
        nop
EggScaleContinue1_1:
        mov r0,r2
        mov.l r0,@(28,r14)
        mov.l @(16,r14),r0
        mov r1,r13
        sub r0,r13
        mulu.w r13,r4
        sts macl,r13
        mov r7,r0
        shll8 r0
        shll r0
        add r1,r0
        mov.l @r14,r1
        add r0,r1
        mov.l r1,@(48,r14)
        mov.w #256,r0
        cmp/eq r0,r4
        bf BossScaledSampleRow
        mov.l @(36,r14),r3
        cmp/eq r0,r3
        bf BossScaledSampleRow
BossUnitCopy:
        tst r5,r5
        bf BossScaledMirrorReady
        mov r13,r0
        shlr8 r0
        add r0,r11
        mov r11,r0
        xor r1,r0
        tst #3,r0
        bt BossScaledDirectAligned
        bra EggScaledBlitAlign
        nop
BossScaledDirectAligned:
        bra EggScaledBlitAlign
        nop
BossScaledMirrorReady:
        mov r13,r0
        shlr8 r0
        mov r11,r3
        sub r0,r3
BossScaledMirrorDirect:
        mov r3,r11
BossScaledMirrorAlign:
        mov r1,r0
        tst #3,r0
        bt BossScaledMirrorLong
        add #-1,r11
        mov.b @r11,r0
        tst r0,r0
        bt BossScaledMirrorAlignSkip
        mov.b r0,@r1
BossScaledMirrorAlignSkip:
        add #1,r1
        dt r2
        bf BossScaledMirrorAlign
        bra EggScaledNextRow
        nop
BossScaledMirrorLong:
        mov #4,r3
        cmp/hs r3,r2
        bf BossScaledMirrorTail
        mov r11,r5
        add #-4,r5
        mov r5,r0
        and #3,r0
        tst r0,r0
        bt BossMirrorAlignedLoad
        mov r5,r3
        shlr2 r3
        shll2 r3
        mov.l @(4,r3),r5
        cmp/eq #2,r0
        bt BossMirrorHalf
        cmp/eq #1,r0
        bt BossMirrorOne
        mov.l @r3,r0
        shll16 r0
        shll8 r0
        shlr8 r5
        bra BossMirrorMerge
        nop
BossMirrorOne:
        mov.l @r3,r0
        shll8 r0
        shlr16 r5
        shlr8 r5
        bra BossMirrorMerge
        nop
BossMirrorHalf:
        mov.l @r3,r0
        xtrct r0,r5
        mov r5,r0
        bra BossMirrorLoaded
        nop
BossMirrorMerge:
        or r5,r0
        bra BossMirrorLoaded
        nop
BossMirrorAlignedLoad:
        mov.l @r5,r0
BossMirrorLoaded:
        tst r0,r0
        bt BossScaledMirrorSkipLong
        swap.b r0,r0
        swap.w r0,r0
        swap.b r0,r0
        mov.l r0,@r1
BossScaledMirrorSkipLong:
        add #-4,r11
        add #4,r1
        add #-4,r2
        bra BossScaledMirrorLong
        nop
BossScaledMirrorTail:
        tst r2,r2
        bt BossScaledMirrorDone
BossScaledMirrorTailByte:
        add #-1,r11
        mov.b @r11,r0
        tst r0,r0
        bt BossScaledMirrorTailSkip
        mov.b r0,@r1
BossScaledMirrorTailSkip:
        add #1,r1
        dt r2
        bf BossScaledMirrorTailByte
BossScaledMirrorDone:
        bra EggScaledNextRow
        nop
BossScaledSampleRow:
        mov.l @(56,r14),r1
        mov.l #EggScaleRowBuffer,r0
        add r0,r1
        mov.l @(52,r14),r0
        and #3,r0
        add r0,r1
EggScaledPixel:
        mov r13,r0
        shlr8 r0
        xor r5,r0
        mov.b @(r0,r11),r0
        mov.b r0,@r1
        add r4,r13
        add #1,r1
        dt r2
        bf EggScaledPixel
        bra EggScaledBlitRow
        nop
EggScaledReuseRow:
        mov.l @(28,r14),r0
        tst r0,r0
        bf EggScaleContinue0_2
        bra EggScaledNextRow
        nop
EggScaleContinue0_2:
        mov r7,r0
        shll8 r0
        shll r0
        mov.l @(52,r14),r1
        add r1,r0
        mov.l @r14,r1
        add r0,r1
        mov.l r1,@(48,r14)
EggScaledBlitRow:
        mov.l @(48,r14),r1
        mov.l @(28,r14),r2
        mov.l @(56,r14),r11
        mov.l #EggScaleRowBuffer,r0
        add r0,r11
        mov.l @(52,r14),r0
        and #3,r0
        add r0,r11
EggScaledBlitAlign:
        mov r1,r0
        tst #3,r0
        bt BossScaledRowDispatch
        mov.b @r11+,r0
        tst r0,r0
        bt BossScaledAlignSkip
        mov.b r0,@r1
BossScaledAlignSkip:
        add #1,r1
        dt r2
        bt EggScaledNextRow
        bra EggScaledBlitAlign
        nop
BossScaledRowDispatch:
        mov #16,r3
        cmp/hs r3,r2
        bf BossScaledLong
        mov r11,r0
        and #3,r0
        tst r0,r0
        bt BossScaledSixteenAligned
        cmp/eq #2,r0
        bf BossScaledLong
        mov r11,r3
        add #-2,r3
BossScaledSixteenHalf:
        mov.l @r3+,r0
        mov.l @r3,r5
        xtrct r0,r5
        mov.l r5,@r1
        mov.l @r3+,r0
        mov.l @r3,r5
        xtrct r0,r5
        mov.l r5,@(4,r1)
        mov.l @r3+,r0
        mov.l @r3,r5
        xtrct r0,r5
        mov.l r5,@(8,r1)
        mov.l @r3+,r0
        mov.l @r3,r5
        xtrct r0,r5
        mov.l r5,@(12,r1)
        add #16,r1
        add #-16,r2
        mov #16,r0
        cmp/hs r0,r2
        bt BossScaledSixteenHalf
        mov r3,r11
        add #2,r11
        bra BossScaledLong
        nop
BossScaledSixteenAligned:
        mov.l @r11+,r0
        mov.l r0,@r1
        mov.l @r11+,r0
        mov.l r0,@(4,r1)
        mov.l @r11+,r0
        mov.l r0,@(8,r1)
        mov.l @r11+,r0
        mov.l r0,@(12,r1)
        add #16,r1
        add #-16,r2
        cmp/hs r3,r2
        bt BossScaledSixteenAligned
BossScaledLong:
        mov #4,r3
        cmp/hs r3,r2
        bf BossScaledTail
        mov r11,r0
        and #3,r0
        tst r0,r0
        bt BossScaledAlignedLoad
        mov r11,r3
        shlr2 r3
        shll2 r3
        mov.l @(4,r3),r5
        cmp/eq #2,r0
        bt BossScaledLoadHalf
        cmp/eq #1,r0
        bt BossScaledLoadOne
        mov.l @r3,r0
        shll16 r0
        shll8 r0
        shlr8 r5
        bra BossScaledMergeLoad
        nop
BossScaledLoadOne:
        mov.l @r3,r0
        shll8 r0
        shlr16 r5
        shlr8 r5
        bra BossScaledMergeLoad
        nop
BossScaledLoadHalf:
        mov.l @r3,r0
        xtrct r0,r5
        mov r5,r0
        bra BossScaledLoaded
        nop
BossScaledMergeLoad:
        or r5,r0
        bra BossScaledLoaded
        nop
BossScaledAlignedLoad:
        mov.l @r11,r0
BossScaledLoaded:
        mov.l r0,@r1
BossScaledSkipLong:
        add #4,r11
        add #4,r1
        add #-4,r2
        bra BossScaledLong
        nop
BossScaledTail:
        tst r2,r2
        bt EggScaledNextRow
BossScaledTailByte:
        mov.b @r11+,r0
        tst r0,r0
        bt BossScaledTailSkip
        mov.b r0,@r1
BossScaledTailSkip:
        add #1,r1
        dt r2
        bf BossScaledTailByte
EggScaledNextRow:
        add #1,r7
        cmp/ge r7,r8
        bf EggScaledDone
        bra EggScaledRow
        nop
EggScaledDone:
        bra KReturn
        nop
        lits
        cnop 0,4


        endc
EggBankOffset: dc.l 0

BossSharedReciprocalOffset: dc.l 0
        cnop 0,4
EggScaleRowBuffer:
        dcb.b 324,0



        cnop 0,4
EggRingPixels:

        if EggMasterMode=0
        include "32x/generated/boss-cttz-master.asm"
        endc

        if EggMasterMode=0
        include "32x/boss-dissolve-pipeline.asm"
        else
BossDissolveSpawn:
BossDissolveTick:
        mov.l #KReturn,r0
        add r7,r0
        jmp @r0
        nop
        lits
BossDissolveInit:
        rts
        nop
        cnop 0,4
BossDissolveDataOffset: dc.l 0
        endc

        include "32x/boss-parallel-kernel.asm"

        include "32x/boss-rect-kernel.asm"

        include "32x/boss-polygon-kernel.asm"

        include "32x/generated/boss-row-decoder.asm"

        include "32x/boss-word-direct.asm"

        include "32x/boss-compound-capture.asm"
