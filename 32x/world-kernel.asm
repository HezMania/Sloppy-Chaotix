; Transition-loaded World PIC helpers. Only SDRAM is accessed during gameplay.
        org 0
WorldBankInit:
        mov.l @(56,r1),r0
        add r1,r0
        mov #-1,r2
        mov.l r2,@r0
        mov.l r2,@(8,r0)
        rts
        nop

; FullStageFrame r4, bankbase r1. Only World-owned hardwarecolors change.
WorldPaletteUpdate:
        mov r4,r0
        extu.w r0,r0
        mov r0,r3
        mov.l @(56,r1),r2
        add r1,r2
        mov.l @r2,r0
        cmp/eq r3,r0
        bt WorldPaletteDone
        mov.l r3,@r2
        xor r3,r0
        and #255,r0
        tst r0,r0
        bt WorldPaletteOnlyClock
        mov #-1,r0
        mov.l r0,@(8,r2)
        mov.l r4,@-r15
        mov r4,r0
        and #7,r0
        mov r0,r12
        shlr2 r4
        shlr r4
        mov.l @(48,r1),r7
        add r1,r7
        mov.l @(24,r1),r6
        mov.l #$20004200,r5
WorldPaletteColor:
        mov.w @r7,r0
        extu.w r0,r0
        shll r0
        mov r5,r2
        add r0,r2
        mov r12,r0
        cmp/eq #0,r0
        bt WorldPaletteOriginal
        cmp/eq #2,r0
        bt WorldPaletteOriginal
        cmp/eq #1,r0
        bt WorldPaletteAttractionMask
        cmp/eq #5,r0 ; Active roulette: source region3 plus direct icon lights.
        bf WorldPaletteClear
WorldPaletteAttractionMask:
        mov.w @(8,r7),r0
        tst r4,r0
        bt WorldPaletteUnclear
WorldPaletteClear:
        mov.w @(6,r7),r0
        bra WorldPaletteStore
        nop
WorldPaletteUnclear:
        mov.w @(4,r7),r0
        bra WorldPaletteStore
        nop
WorldPaletteOriginal:
        mov.w @(2,r7),r0
WorldPaletteStore:
        mov.w r0,@r2
        add #10,r7
        dt r6
        bf WorldPaletteColor
        mov.l @r15+,r4
        bra WorldPaletteClock
        nop
WorldPaletteOnlyClock:
        mov.l @(4,r2),r7
        add r1,r7
WorldPaletteClock:
        mov.w #$8000,r0
        extu.w r0,r0
        tst r4,r0
        bt WorldPaletteDone
        mov r4,r0
        shlr8 r0
        and #7,r0
        mov r0,r3
        mov r4,r0
        shlr8 r0
        shlr2 r0
        shlr r0
        and #15,r0
        mov r0,r12
        mov #4,r6
        mov.l #$20004200,r5
WorldPaletteAnimation:
        mov.w @r7,r0
        extu.w r0,r0
        shll r0
        mov r5,r2
        add r0,r2
        mov #2,r0
        cmp/hi r0,r6
        bf WorldPaletteAnimationB
        mov r3,r0
        bra WorldPaletteAnimationIndex
        nop
WorldPaletteAnimationB:
        mov r12,r0
WorldPaletteAnimationIndex:
        shll r0
        mov r7,r1
        add r0,r1
        mov.w @(2,r1),r0
        mov.w r0,@r2
        add #24,r7
        dt r6
        bf WorldPaletteAnimation
WorldPaletteDone:
        rts
        nop
        lits

; Native MD planes own the complete background. Restore transparent 32X pixels.
; r2=normal framebuffer, r3=height, r7=4-byte-aligned width; r8-r14 preserved.
WorldTransparentRestore:
        mov.l r4,@-r15
        mov.w #512,r1
        sub r7,r1
        mov #8,r4
        mov #0,r0
WorldClearRow:
        mov r7,r5
        shlr2 r5
        cmp/hs r4,r5
        bf WorldClearTail
WorldClearEight:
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
        bt WorldClearEight
WorldClearTail:
        tst r5,r5
        bt WorldClearNext
WorldClearWord:
        mov.l r0,@r2
        add #4,r2
        dt r5
        bf WorldClearWord
WorldClearNext:
        add r1,r2
        dt r3
        bf WorldClearRow
        mov.l @r15+,r4
        rts
        nop
        lits


; Resident raw LZ4 decoder; source and destination are both SDRAM.
WorldLZDecode:
        mov r12,r0
        cmp/eq #4,r0
        bf WorldLZToken
        bra WorldThumbnailDecode
        nop
WorldLZToken:
        mov.b @r7+,r0
        extu.b r0,r0
        mov r0,r3
        and #15,r0
        mov r0,r4
        shlr2 r3
        shlr2 r3
        mov r3,r0
        cmp/eq #15,r0
        bf WorldLZLiteralReady
        mov.w #255,r5
WorldLZLiteralExtend:
        mov.b @r7+,r0
        extu.b r0,r0
        add r0,r3
        cmp/eq r5,r0
        bt WorldLZLiteralExtend
WorldLZLiteralReady:
        sub r3,r2
        tst r3,r3
        bt WorldLZAfterLiteral
WorldLZLiteral:
        mov.b @r7+,r0
        mov.b r0,@r11
        add #1,r11
        dt r3
        bf WorldLZLiteral
WorldLZAfterLiteral:
        tst r2,r2
        bt WorldLZDone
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
        bf WorldLZMatchReady
        mov.w #255,r5
WorldLZMatchExtend:
        mov.b @r7+,r0
        extu.b r0,r0
        add r0,r4
        cmp/eq r5,r0
        bt WorldLZMatchExtend
WorldLZMatchReady:
        add #4,r4
        sub r4,r2
WorldLZMatch:
        mov.b @r9+,r0
        mov.b r0,@r11
        add #1,r11
        dt r4
        bf WorldLZMatch
        tst r2,r2
        bf WorldLZTokenContinue
WorldLZDone:
        rts
        mov r8,r9
WorldLZTokenContinue:
        bra WorldLZToken
        nop
        lits


; C400 lowbyte selects170 immutable thumbnail scale views; V uses a separate
; exact sampling phase, while the normal renderer still supplies global H/V.
WorldThumbnailRecord:
        and #255,r0
        mov r0,r7
        mov.w #170,r1
        cmp/hs r1,r0
        bf WorldThumbnailNormal
        bra WorldPanelRecord
        nop
WorldThumbnailNormal:
        mov.l @(28,r6),r0
        tst #2,r0
        bt WorldThumbnailModelReady
        add r1,r7
WorldThumbnailModelReady:
        mova WorldThumbInfoRelativeA,r0
        mov.l @r0,r0
        add r2,r0
        mov.l @(8,r0),r1
        add r2,r1
        mov r7,r0
        shll2 r0
        mov.l @(r0,r1),r1
        add r2,r1
        bra WorldThumbnailDirect
        nop
WorldThumbnailInvalid:
        rts
        mov #0,r1
        align 4
WorldThumbInfoRelativeA: dc.l 0

; Codec4: immutable source72x40 artwork plus exact original affine UV axes.
; A P2 sourcealias is a separate cache key for the original V sampling phase.
WorldThumbnailDecode:
        mov.l r6,@-r15
        mov.l r13,@-r15
        mov.l r14,@-r15
        mov.l #$20000000,r0
        tst r0,r7
        movt r6
        mov.b @r7+,r0
        extu.b r0,r10
        mov.b @r7+,r0
        extu.b r0,r12
        mova WorldThumbInfoRelativeB,r0
        mov.l @r0,r9
        add r5,r9
        mov.l @r9,r1
        add r5,r1
        mov r10,r0
        shll2 r0
        mov.l @(r0,r1),r10
        add r5,r10
        mov.l @(4,r9),r9
        add r5,r9
        mov #36,r0
        mulu.w r12,r0
        sts macl,r0
        add r0,r9
        mov.w @r9,r0
        extu.w r0,r4
        mov.w @(2,r9),r0
        extu.w r0,r7
        mov.w @(10,r9),r0
        extu.w r0,r5
        sub r5,r4
        mov.l @(12,r9),r13
        mov.l @(16,r9),r14
        tst r6,r6
        bt WorldThumbnailVertical
        mov.l @(20,r9),r12
        bra WorldThumbnailAxesReady
        mov.l @(24,r9),r6
WorldThumbnailVertical:
        mov.l @(28,r9),r12
        mov.l @(32,r9),r6
WorldThumbnailAxesReady:
WorldThumbnailRow:
        mov r6,r0
        shlr16 r0
        mov #72,r1
        mulu.w r1,r0
        sts macl,r9
        add r10,r9
        mov r14,r2
        mov r4,r3
WorldThumbnailPixel:
        mov r2,r0
        shlr16 r0
        mov.b @(r0,r9),r0
        mov.b r0,@r11
        add #1,r11
        add r13,r2
        dt r3
        bf WorldThumbnailPixel
        tst r5,r5
        bt WorldThumbnailNextRow
        mov #0,r0
        mov.b r0,@r11
        add #1,r11
WorldThumbnailNextRow:
        add r12,r6
        dt r7
        bf WorldThumbnailRow
        mov.l @r15+,r14
        mov.l @r15+,r13
        mov.l @r15+,r6
        rts
        mov r8,r9
        align 4
WorldThumbInfoRelativeB: dc.l 0
        lits

; Source commandA style0203 is a transparent clearing polygon, not a color2
; fill. Clear only the clipped normal framebuffer; return a dummy model whose
; full bounds join the ordinary dirty-rectangle/HUD restoration protocol.
WorldPanelRecord:
        mov.w #172,r1
        cmp/hs r1,r0
        bf WorldPanelClear
        bra WorldExtraRecord
        nop
WorldPanelClear:
        add #-128,r0
        add #-42,r0
        mov r0,r7
        mova WorldPanelInfoRelative,r0
        mov.l @r0,r0
        add r2,r0
        add #16,r0
        mov r0,r5
        mov r7,r0
        shll2 r0
        mov.l @(r0,r5),r1
        add r2,r1
        mov.l r1,@-r15
        mov.l r6,@-r15
        shll2 r7
        shll2 r7
        add #32,r7
        mov.l @(40,r6),r2
        mov.l @(28,r6),r0
        tst #1,r0
        bt WorldPanelXReady
        sub r7,r2
WorldPanelXReady:
        mov r2,r4
        add r7,r4
        cmp/pl r4
        bf WorldPanelDone
        mov.w #320,r0
        cmp/ge r0,r2
        bt WorldPanelDone
        cmp/pz r2
        bt WorldPanelLeftReady
        mov #0,r2
WorldPanelLeftReady:
        cmp/gt r0,r4
        bf WorldPanelRightReady
        mov r0,r4
WorldPanelRightReady:
        sub r2,r4
        mov.l @(44,r6),r5
        add #-112,r5
        mov r5,r12
        mov.w #224,r0
        add r0,r12
        cmp/pl r12
        bf WorldPanelDone
        cmp/ge r0,r5
        bt WorldPanelDone
        cmp/pz r5
        bt WorldPanelTopReady
        mov #0,r5
WorldPanelTopReady:
        cmp/gt r0,r12
        bf WorldPanelBottomReady
        mov r0,r12
WorldPanelBottomReady:
        sub r5,r12
        shll8 r5
        shll r5
        add r5,r3
        add r2,r3
        mov.l #$FFFDFFFF,r0
        and r0,r3
        mov r4,r2
        mov r3,r0
        and #3,r0
        mov #0,r4
        tst r0,r0
        bt WorldPanelAligned
        mov #4,r4
        sub r0,r4
        cmp/hs r4,r2
        bt WorldPanelAligned
        mov r2,r4
WorldPanelAligned:
        mov r2,r5
        sub r4,r5
        mov r5,r0
        and #3,r0
        mov r0,r7
        shlr2 r5
        mov.w #512,r0
        sub r2,r0
        mov r0,r2
        mov #0,r0
WorldPanelRow:
        mov r4,r1
        tst r1,r1
        bt WorldPanelLongStart
WorldPanelHead:
        mov r3,r6
        mov r3,r0
        tst #1,r0
        bt WorldPanelHeadEven
        add #-1,r6
        mov.w @r6,r0
        shlr8 r0
        shll8 r0
        bra WorldPanelHeadStore
        nop
WorldPanelHeadEven:
        mov.w @r6,r0
        extu.w r0,r0
        and #255,r0
WorldPanelHeadStore:
        mov.w r0,@r6
        add #1,r3
        dt r1
        bf WorldPanelHead
WorldPanelLongStart:
        mov #0,r0
        mov r5,r1
        tst r1,r1
        bt WorldPanelTailStart
WorldPanelLong:
        mov.l r0,@r3
        add #4,r3
        dt r1
        bf WorldPanelLong
WorldPanelTailStart:
        mov r7,r1
        tst r1,r1
        bt WorldPanelNextRow
WorldPanelTail:
        mov r3,r6
        mov r3,r0
        tst #1,r0
        bt WorldPanelTailEven
        add #-1,r6
        mov.w @r6,r0
        shlr8 r0
        shll8 r0
        bra WorldPanelTailStore
        nop
WorldPanelTailEven:
        mov.w @r6,r0
        extu.w r0,r0
        and #255,r0
WorldPanelTailStore:
        mov.w r0,@r6
        add #1,r3
        dt r1
        bf WorldPanelTail
WorldPanelNextRow:
        add r2,r3
        dt r12
        bf WorldPanelRow
WorldPanelDone:
        mov.l @r15+,r6
        mov.l @r15+,r1
        rts
        nop
        align 4
WorldPanelInfoRelative: dc.l 0
        lits

; Additional source overlay commands share the original six-byte pose ABI.
WorldExtraRecord:
        cmp/eq r1,r0
        bf WorldExtraNotFlash
        bra WorldFlashRecord
        nop
WorldExtraNotFlash:
        mov.w #174,r1
        cmp/hs r1,r0
        bt WorldExtraBodyRange
        rts
        mov #0,r1
WorldExtraBodyRange:
        mov.w #190,r1
        cmp/hs r1,r0
        bt WorldDirectRecord
        bra WorldBodyRecord
        nop
WorldDirectRecord:
        mov.w #207,r1
        cmp/hs r1,r0
        bf WorldDirectValid
        rts
        mov #0,r1
WorldDirectValid:
        add #-128,r0
        add #-62,r0
        mov r0,r7
        mova WorldBodyInfoRelative,r0
        mov.l @r0,r0
        add r2,r0
        mov.l @(36,r0),r1
        add r2,r1
        mov r7,r0
        mov.b @(r0,r1),r0
        extu.b r0,r0
        shll2 r0
        mov.l @r2,r1
        add r2,r1
        mov.l @(r0,r1),r1
        rts
        add r2,r1
WorldBodyRecord:
        add #-128,r0
        add #-46,r0
        mov r0,r5
        mov.l @(56,r2),r1
        add r2,r1
        mov.l @(8,r1),r0
        cmp/eq r5,r0
        bt WorldBodyReturn
        mov.l r5,@(8,r1)
        mov.l @(12,r1),r7
        add r2,r7
        shll r5
        mov #3,r12
        mov.l #$20004200,r3
WorldBodyColor:
        mov.w @r7,r0
        extu.w r0,r0
        shll r0
        mov r3,r4
        add r0,r4
        mov r7,r1
        add r5,r1
        mov.w @(2,r1),r0
        mov.w r0,@r4
        add #34,r7
        dt r12
        bf WorldBodyColor
WorldBodyReturn:
        mov.l @r2,r1
        add r2,r1
        mov.l @r1,r1
        rts
        add r2,r1
        align 4
WorldBodyInfoRelative: dc.l 0
        lits

; Original commandA mode5 paints source palette index5 across the viewport.
; Its coordinates are fixed screen-space polygon vertices, not actor-relative.
WorldFlashRecord:
        mova WorldFlashInfoRelative,r0
        mov.l @r0,r0
        add r2,r0
        mov.l @(24,r0),r1
        add r2,r1
        mov.l r1,@-r15
        mov.l @(28,r0),r0
        mov #0,r1
        mov.l r1,@(28,r6)
        mov.l r1,@(40,r6)
        mov #112,r1
        mov.l r1,@(44,r6)
        mov.l #$FFFDFFFF,r1
        and r1,r3
        mov.w #224,r4
WorldFlashRow:
        mov #10,r5
WorldFlashEight:
        mov.l r0,@r3
        mov.l r0,@(4,r3)
        mov.l r0,@(8,r3)
        mov.l r0,@(12,r3)
        mov.l r0,@(16,r3)
        mov.l r0,@(20,r3)
        mov.l r0,@(24,r3)
        mov.l r0,@(28,r3)
        add #32,r3
        dt r5
        bf WorldFlashEight
        mov.w #192,r1
        add r1,r3
        dt r4
        bf WorldFlashRow
        mov.l @r15+,r1
        rts
        nop
        align 4
WorldFlashInfoRelative: dc.l 0
        lits

WorldThumbnailDirect:
        mov.l r1,@-r15
        mov.l r6,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        mov.l r11,@-r15
        mov.l r12,@-r15
        mov.l r13,@-r15
        mov.l r14,@-r15
        mov r3,r8
        mov.l @(28,r6),r3
        mov.l @(40,r6),r4
        mov.l @(44,r6),r5
        mov.w #170,r0
        cmp/hs r0,r7
        bf WorldDirectBaseIndex
        sub r0,r7
WorldDirectBaseIndex:
        mov #0,r1
        mov #34,r0
WorldDirectKind:
        cmp/hs r0,r7
        bf WorldDirectKindReady
        sub r0,r7
        add #1,r1
        bra WorldDirectKind
        nop
WorldDirectKindReady:
        mova WorldThumbDirectInfo,r0
        mov.l @r0,r9
        add r2,r9
        mov.l @r9,r10
        add r2,r10
        mov r1,r0
        shll2 r0
        mov.l @(r0,r10),r10
        add r2,r10
        mov.l @(40,r9),r14
        add r2,r14
        mov #100,r0
        mulu.w r7,r0
        sts macl,r0
        add r0,r14
        mov.l @(4,r9),r9
        add r2,r9
        mov #36,r0
        mulu.w r7,r0
        sts macl,r0
        add r0,r9
        mov.w @r9,r0
        extu.w r0,r6
        mov.w @(10,r9),r0
        sub r0,r6
        mov.w @(2,r9),r0
        extu.w r0,r7
        mov.l @(12,r9),r13
        mov r3,r0
        tst #1,r0
        bt WorldDirectNormalX
        mov.l @(16,r9),r14
        mov.w @(4,r9),r0
        neg r0,r0
        sub r6,r0
        add r0,r4
        mov r6,r0
        add #-1,r0
        dmuls.l r13,r0
        sts macl,r0
        add r0,r14
        neg r13,r13
        bra WorldDirectXReady
        nop
WorldDirectNormalX:
        mov #0,r13
        mov.w @(4,r9),r0
        add r0,r4
WorldDirectXReady:
        mov r3,r0
        tst #2,r0
        bt WorldDirectNormalY
        mov.w @(8,r9),r0
        neg r0,r0
        sub r7,r0
        add r0,r5
        mov.l @(28,r9),r11
        mov.l @(32,r9),r12
        mov r7,r0
        add #-1,r0
        dmuls.l r11,r0
        sts macl,r0
        add r0,r12
        neg r11,r11
        bra WorldDirectYReady
        nop
WorldDirectNormalY:
        mov.w @(6,r9),r0
        add r0,r5
        mov.l @(20,r9),r11
        mov.l @(24,r9),r12
WorldDirectYReady:
        mov r4,r0
        add r6,r0
        cmp/pl r0
        bf WorldDirectExitNear
        mov.w #320,r0
        cmp/ge r0,r4
        bt WorldDirectExitNear
        cmp/pz r4
        bt WorldDirectLeftReady
        tst r13,r13
        bf WorldDirectAffineLeft
        sub r4,r14
        bra WorldDirectLeftMoved
        nop
WorldDirectAffineLeft:
        neg r4,r0
        dmuls.l r13,r0
        sts macl,r0
        add r0,r14
WorldDirectLeftMoved:
        add r4,r6
        mov #0,r4
WorldDirectLeftReady:
        mov r4,r1
        add r6,r1
        mov.w #320,r0
        cmp/gt r0,r1
        bf WorldDirectRightReady
        mov r0,r6
        sub r4,r6
WorldDirectRightReady:
        mov r5,r0
        add r7,r0
        cmp/pl r0
        bf WorldDirectExitNear
        mov.w #224,r0
        cmp/ge r0,r5
        bt WorldDirectExitNear
        bra WorldDirectClipY
        nop
WorldDirectExitNear:
        bra WorldDirectDone
        nop
WorldDirectClipY:
        cmp/pz r5
        bt WorldDirectTopReady
        neg r5,r0
        dmuls.l r11,r0
        sts macl,r0
        add r0,r12
        add r5,r7
        mov #0,r5
WorldDirectTopReady:
        mov r5,r1
        add r7,r1
        mov.w #224,r0
        cmp/gt r0,r1
        bf WorldDirectBottomReady
        mov r0,r7
        sub r5,r7
WorldDirectBottomReady:
        mov r5,r0
        shll8 r0
        shll r0
        add r4,r0
        add r0,r8
        mov.w #512,r3
        sub r6,r3
WorldDirectRow:
        mov r12,r0
        shlr16 r0
        mov #72,r1
        mulu.w r1,r0
        sts macl,r9
        add r10,r9
        mov r14,r2
        mov r6,r4
        tst r13,r13
        bt WorldDirectUVRow
        mov r8,r0
        tst #1,r0
        bt WorldDirectPairsStart
        mov r2,r0
        shlr16 r0
        mov.b @(r0,r9),r0
        mov.b r0,@r8
        add #1,r8
        add r13,r2
        add #-1,r4
WorldDirectPairsStart:
        mov r4,r1
        shlr r1
        tst r1,r1
        bt WorldDirectTail
WorldDirectPair:
        mov r2,r0
        shlr16 r0
        mov.b @(r0,r9),r0
        shll8 r0
        mov r0,r5
        add r13,r2
        mov r2,r0
        shlr16 r0
        mov.b @(r0,r9),r0
        extu.b r0,r0
        or r5,r0
        mov.w r0,@r8
        add #2,r8
        add r13,r2
        dt r1
        bf WorldDirectPair
WorldDirectTail:
        mov r4,r0
        tst #1,r0
        bt WorldDirectNextRow
        mov r2,r0
        shlr16 r0
        mov.b @(r0,r9),r0
        mov.b r0,@r8
        add #1,r8
WorldDirectNextRow:
        add r3,r8
        add r11,r12
        dt r7
        bf WorldDirectRow
        bra WorldDirectDone
        nop
WorldDirectUVRow:
        mov r8,r0
        tst #1,r0
        bt WorldDirectUVPairs
        mov.b @r2+,r0
        mov.b @(r0,r9),r0
        mov.b r0,@r8
        add #1,r8
        add #-1,r4
WorldDirectUVPairs:
        mov r4,r1
        shlr r1
        tst r1,r1
        bt WorldDirectUVTail
WorldDirectUVPair:
        mov.b @r2+,r0
        mov.b @(r0,r9),r0
        shll8 r0
        mov r0,r5
        mov.b @r2+,r0
        mov.b @(r0,r9),r0
        extu.b r0,r0
        or r5,r0
        mov.w r0,@r8
        add #2,r8
        dt r1
        bf WorldDirectUVPair
WorldDirectUVTail:
        mov r4,r0
        tst #1,r0
        bt WorldDirectUVNext
        mov.b @r2+,r0
        mov.b @(r0,r9),r0
        mov.b r0,@r8
        add #1,r8
WorldDirectUVNext:
        bra WorldDirectNextRow
        nop
WorldDirectDone:
        mov.l @r15+,r14
        mov.l @r15+,r13
        mov.l @r15+,r12
        mov.l @r15+,r11
        mov.l @r15+,r10
        mov.l @r15+,r9
        mov.l @r15+,r8
        mov.l @r15+,r6
        mov.l @r15+,r1
        rts
        nop
        align 4
WorldThumbDirectInfo: dc.l 0
        lits
