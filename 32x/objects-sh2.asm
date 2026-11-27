; The slave draws common objects. All cross-CPU state uses uncached aliases.
CaptureObjects:
        mov.l r2,@-r15
        mov.l #$20000000+ObjectArtBank,r0
        mov.l @r0,r0
        cmp/eq #13,r0
        bt CaptureObjectsBoss
        cmp/eq #10,r0
        bf CaptureObjectsOrdinary
CaptureObjectsBoss:
        mov.l #BGTexture,r0
        add #64,r0
        mov.l @r0,r1
        mov.l #BGTexture,r0
        add r0,r1
        jmp @r1
        nop
CaptureObjectsOrdinary:
        mov.l #$20000000+ObjectCommittedCount,r1
        mov.l @r1,r4
        mov.l #$20000000+ObjectFrame,r2
        mov.l #$20000000+ObjectCommitted,r1
        mov #0,r5
        tst r4,r4
        bt CaptureObjectsDone
CaptureObjectRecord:
        mov.w @(4,r1),r0
        tst r0,r0
        bt CaptureObjectSkip
        mov.w r0,@(4,r2)
        mov.w @r1,r0
        mov.w r0,@r2
        mov.w @(2,r1),r0
        mov.w r0,@(2,r2)
        add #6,r2
        add #1,r5
CaptureObjectSkip:
        add #6,r1
        dt r4
        bf CaptureObjectRecord
CaptureObjectsDone:
        mov.l #$20000000+ObjectFrameCount,r2
        mov.l r5,@r2
        mov.l @r15+,r2
        rts
        nop
        lits

ObjectWorker:
        sts.l pr,@-r15
        mov.l #$20000000+StageMaskBank,r1
        mov.l @r1,r0
        mov.l #SlaveArtBank,r2
        mov.l @r2,r3
        cmp/eq r3,r0
        bt ObjectCacheBankReady
        mov.l r0,@r2
        mov.l #$FFFFFE92,r1
        mov #$11,r0
        mov.b r0,@r1
ObjectCacheBankReady:
        mov.l #BucketObjectFrame,r0
        jsr @r0
        nop
        mov.l #$20000000+ObjectBank,r1
        mov.l @r1,r13
        mov r13,r0
        shll2 r0
        mov.l #$20000000+ObjectRectCounts,r1
        add r0,r1
        mov.l @r1,r12
        mov #0,r0
        mov.l r0,@r1
        mov r13,r0
        shll8 r0
        shll r0
        mov r0,r2
        shll r0
        add r2,r0
        mov.l #$20000000+ObjectRects,r11
        add r0,r11
        mov.l #ObjectWork,r6 ; slave-private scratch can use its data cache
        mov.l r11,@(20,r6)
        mov.l #$20000000+ObjectRectCountPointer,r0
        mov.l r1,@r0
        tst r12,r12
        bt ObjectRestoreComplete
ObjectRestoreNext:
        mov.l #$20000000+ObjectRestoreScratch,r4
        mov.l @r11,r0
        mov.l r0,@(4,r4)
        mov.l @(4,r11),r0
        mov.l r0,@(8,r4)
        mov.l @(8,r11),r0
        mov.l r0,@(12,r4)
        mov.l #RestoreRect,r0
        jsr @r0
        nop
        add #12,r11
        dt r12
        bf ObjectRestoreNext
ObjectRestoreComplete:
        ; Complete VDP framebuffer writes before publishing restoration to
        ; the other processor through SDRAM (a different bus target).
        mov.l #$24000200,r1
        mov.l @r1,r0
        ; The master may draw its half only after ALL old object rectangles
        ; have been restored, not merely after the priority buckets exist.
        mov.l #$20000000+ObjectBucketsReady,r1
        mov #1,r0
        mov.l r0,@r1
        mov.l #$20000000+ObjectWorkerStatus,r1
ObjectWaitActorsRestored:
        mov.l @r1,r0
        cmp/eq #2,r0
        bf ObjectWaitActorsRestored
        mov.l #ObjectWork,r6
        mov.l #LoadObjectMaskRow,r1
        mov.l #$20000000+LevelLayout,r0
        mov.l @r0,r0
        cmp/eq #4,r0
        bf ObjectReaderReady
        mov.l #LoadObjectBBZMaskRow,r1
ObjectReaderReady:
        mov.l r1,@(60,r6)
        mov.l #$20000000+ObjectOverlayPass,r1
        mov #0,r0
        mov.l r0,@r1
        mov.l #$20000000+CameraOffset,r1
        mov.l @(4,r1),r0
        shll8 r0
        shll r0
        mov.l @r1,r2
        add r2,r0
        mov.l #$24020200,r1
        add r1,r0
        mov.l #ObjectFrameOrigin,r1
        mov.l r0,@r1
ObjectStartPriority:
        mov.l #$20000000+ObjectPriority,r1
        mov #7,r0
        mov.l r0,@r1
ObjectStartPass:
        mov.l #$20000000+ObjectPriority,r1
        mov.l @r1,r0
        shll2 r0
        mov r0,r2
        mov.l #$20000000+ObjectOverlayPass,r1
        mov.l @r1,r0
        shlr8 r0
        shlr r0
        add r2,r0
        mov.l #ObjectBucketHeads,r1
        mov.l @(r0,r1),r0
        mov.l r0,@(52,r6)
        tst r0,r0
        bt ObjectPriorityDone
ObjectNext:
        mov.l @(52,r6),r1
        add #-1,r1
        shll2 r1
        mov.l #$20000000+ObjectBucketNodes,r0
        add r0,r1
        mov.w @(2,r1),r0
        extu.w r0,r0
        mov.l r0,@(52,r6)
        mov.w @r1,r1
        extu.w r1,r1
        mov.l #$20000000+ObjectFrame,r0
        add r0,r1
        mov.w @(4,r1),r0
        mov.w #$C000,r2
        and r0,r2
        mov.w #$C000,r3
        cmp/eq r3,r2
        bf ObjectSpriteRecord
        mov.l #ObjectArtBank,r2
        mov.l @r2,r0
        mov #6,r2
        cmp/hs r2,r0
        bf ObjectCheckAAMesh
        mov.w @(4,r1),r0
        mov.w #$400,r2
        tst r2,r0
        bt ObjectRopeRecord
        bra ObjectCTTZSpecialRecord
        nop
ObjectCheckAAMesh:
        cmp/eq #3,r0
        bf ObjectRopeRecord
        mov.w @(4,r1),r0
        mov.w #$400,r2
        tst r2,r0
        bt ObjectRopeRecord
        mov.l #DrawAAMeshRecord,r0
        jsr @r0
        nop
        bra ObjectAdvance
        nop
ObjectRopeRecord:
        bsr DrawRopeLine
        nop
        bra ObjectAdvance
        nop
ObjectSpriteRecord:
        mov.w @r1+,r0
        mov r0,r2
        mov.l #$20000000+PackedFrame,r3
        mov.w @(12,r3),r0
        mov.w #$3FFF,r4
        and r4,r0
        sub r0,r2
        mov.l r2,@(40,r6)
        mov.w @r1+,r0
        mov r0,r2
        mov.w @(14,r3),r0
        mov.w #$FFF,r4
        and r4,r0
        sub r0,r2
        mov.l r2,@(44,r6)
        mov.w @r1,r0
        mov r0,r2
        mov.w #$400,r3
        and r3,r2
        mov.l r2,@(24,r6)
        mov r0,r2
        shlr8 r2
        mov #3,r3
        and r3,r2
        mov.l r2,@(28,r6)
        mov.w #$8000,r3
        tst r3,r0
        bt ObjectOrdinaryModel
        mov.l #ObjectArtBank,r1
        mov.l @r1,r1
        mov #2,r3
        cmp/hs r3,r1
        bf ObjectTallModel
ObjectResidentModel:
        and #255,r0
        mov.l #BGTexture,r1
        mov.l @(16,r1),r3
        cmp/hs r3,r0
        bt ObjectAdvance
        shll2 r0
        mov.l @r1,r3
        add r1,r3
        mov.l @(r0,r3),r0
        add r0,r1
        bra ObjectResolvedModel
        nop
ObjectTallModel:
        and #255,r0
        bsr ConfigureTallDoor
        nop
        mov.w #Object_TallDoor,r0
        bra ObjectModelReady
        nop
ObjectOrdinaryModel:
        and #255,r0
        tst r0,r0
        bt ObjectAdvance
        cmp/eq #1,r0
        bf ObjectModelReady
        mov.l #$20000000+RingPhase,r1
        mov.l @r1,r0
        add #1,r0
ObjectModelReady:
        shll2 r0
        mov.l #ObjectModels,r1
        mov.l @(r0,r1),r1
ObjectResolvedModel:
        mov.w @r1,r0
        mov.l r0,@(32,r6)
        add #12,r1
        mov.l r1,@(36,r6)
        add #-12,r1
        bsr ObjectRecordRect
        nop
ObjectNextComponent:
        bsr DrawObjectComponent
        nop
        mov.l @(36,r6),r0
        add #8,r0
        mov.l r0,@(36,r6)
        mov.l @(32,r6),r0
        add #-1,r0
        mov.l r0,@(32,r6)
        tst r0,r0
        bf ObjectNextComponent
ObjectAdvance:
        mov.l @(52,r6),r0
        tst r0,r0
        bf ObjectNext
ObjectPriorityDone:
        mov.l #$20000000+ObjectPriority,r1
        mov.l @r1,r0
        add #-1,r0
        mov.l r0,@r1
        cmp/pz r0
        bf ObjectWorkerDone
        bra ObjectStartPass
        nop
ObjectWorkerDone:
        mov.l #$20000000+ObjectOverlayPass,r1
        mov.l @r1,r0
        tst r0,r0
        bf ObjectOverlayDone
        mov.w #$4000,r0
        mov.l r0,@r1
        mov.l #$20000000+ObjectWorkerStatus,r1
        mov #4,r0
        mov.l r0,@r1
ObjectWaitOverlay:
        mov.l @r1,r0
        cmp/eq #5,r0
        bf ObjectWaitOverlay
        bra ObjectStartPriority
        nop
ObjectOverlayDone:
        mov.l #$20000000+HudWorkerDraw,r1
        mov.l @r1,r0
        tst r0,r0
        bt ObjectHudComplete
        mov.l #$20000000+ObjectBank,r1
        mov.l @r1,r13
        mov.l #$20000000+PackedFrame,r1
        mov.w @(8,r1),r0
        mov r0,r14
        mov.l #DrawHud,r0
        jsr @r0
        nop
ObjectHudComplete:
        mov.l #$20000000+ObjectWorkerStatus,r1
        mov #6,r0
        mov.l r0,@r1
        lds.l @r15+,pr
        rts
        nop
        lits

; CTTZ uses a bank-local renderer/descriptor selector for exact source scales.
; This path is reached only by namespace C400 in resident banks6 and8; legacy bitmap
; dispatch does not acquire per-object scale comparisons.
ObjectCTTZSpecialRecord:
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
        mov r0,r2
        shlr8 r2
        mov #3,r3
        and r3,r2
        mov.l r2,@(28,r6)
        mov.w #$400,r2
        mov.l r2,@(24,r6)
        mov.l #BGTexture,r2
        mov.l @(36,r2),r7
        add r2,r7
        mov.l #ObjectFrameOrigin,r3
        mov.l @r3,r3
        mov.l #$20000000+ObjectRectCountPointer,r4
        mov.l @r4,r4
        jsr @r7
        nop
        tst r1,r1
        bt ObjectCTTZSpecialDone
        bra ObjectResolvedModel
        nop
ObjectCTTZSpecialDone:
        bra ObjectAdvance
        nop
        lits

ObjectRecordRect:
        mov.w @(2,r1),r0
        mov r0,r2
        mov.w @(6,r1),r0
        mov r0,r4
        mov.l @(28,r6),r0
        tst #1,r0
        bt ObjectRectXReady
        neg r2,r2
        sub r4,r2
ObjectRectXReady:
        mov.l @(40,r6),r0
        add r0,r2
        mov.w @(4,r1),r0
        mov r0,r5
        mov.w @(8,r1),r0
        mov r0,r7
        mov.l @(28,r6),r0
        tst #2,r0
        bt ObjectRectYReady
        neg r5,r5
        sub r7,r5
ObjectRectYReady:
        mov.l @(44,r6),r0
        add r0,r5
        mov.l #$20000000+CameraOffset,r3
        mov.l @r3,r0
        add r0,r2
        mov.l @(4,r3),r0
        add r0,r5
        mov.l @(20,r6),r1
        mov.l r2,@r1
        mov.l r5,@(4,r1)
        shll16 r4
        or r7,r4
        mov.l r4,@(8,r1)
        add #12,r1
        mov.l r1,@(20,r6)
        mov.l #$20000000+ObjectRectCountPointer,r1
        mov.l @r1,r1
        mov.l @r1,r0
        add #1,r0
        mov.l r0,@r1
        mov #0,r0
        rts
        nop
        lits

DrawObjectComponent:
        sts.l pr,@-r15
        mov.l @(36,r6),r1
        mov.w @(4,r1),r0
        cmp/pz r0
        bt ObjectNativePrimitive
        mov.l #SSZResolvePrimitive,r2
        jsr @r2
        nop
        bra ObjectPixelsReady
        nop
ObjectNativePrimitive:
        shll2 r0
        shll r0
        mov.l #ObjectPrimitives,r2
        add r0,r2
        mov.l @r2,r9
        mov r9,r0
        and #3,r0
        mov r0,r12
        sub r12,r9
        mov.w @(4,r2),r0
        mov r0,r3
        mov.l r0,@(4,r6)
        mov.w @(6,r2),r0
        mov r0,r4
        mov.l r0,@(8,r6)
        mov r12,r0
        cmp/eq #2,r0
        bf ObjectPixelsReady
        bsr ObjectResolveShield
        nop
ObjectPixelsReady:
        mov.w @r1,r2
        mov.w @(2,r1),r0
        mov r0,r5
        mov r12,r0
        cmp/eq #3,r0
        bf ObjectDimensionsReady
        mov.l #TallWidth,r0
        mov.l @r0,r3
        mov.l #TallHeight,r0
        mov.l @r0,r4
        mov.l r3,@(4,r6)
        mov.l r4,@(8,r6)
        neg r4,r5
ObjectDimensionsReady:
        mov.l @(28,r6),r0
        tst #1,r0
        bt ObjectComponentX
        neg r2,r2
        sub r3,r2
ObjectComponentX:
        tst #2,r0
        bt ObjectComponentY
        neg r5,r5
        sub r4,r5
ObjectComponentY:
        mov.l @(40,r6),r0
        add r0,r2
        mov.l r2,@(16,r6)
        mov.l @(44,r6),r14
        add r5,r14
        mov.w @(6,r1),r0
        mov.l @(28,r6),r1
        xor r1,r0
        mov r0,r2
        mov #1,r10
        tst #1,r0
        bt ObjectSourceX
        mov #-1,r10
ObjectSourceX:
        mov.l #WaterSelectRing,r0
        jsr @r0
        nop
        mov r12,r0
        tst r0,r0
        bf ObjectMirrorReady
        cmp/pz r10
        bt ObjectMirrorReady
        mov.l #ResolveMirroredObject,r0
        jsr @r0
        nop
ObjectMirrorReady:
        mov r12,r0
        cmp/eq #3,r0
        bf ObjectUnscaledSource
        mov.l #TallPixels,r0
        mov.l r9,@r0
        mov.l #TallScaleY,r0
        mov.l @r0,r5
        mulu.w r5,r4
        sts macl,r0
        mov.l #32768,r1
        sub r0,r1
        mov.l r1,@r6
        mov.l r5,@(12,r6)
        mov #0,r9
        bra ObjectSourceBias
        nop
ObjectUnscaledSource:
        mov r12,r0
        cmp/eq #1,r0
        bf ObjectByteSource
        mov.l @r9,r0
        mov.l #VerticalSource,r1
        mov.l r0,@r1
        mov.w @(4,r9),r0
        mov.l #VerticalWidth,r1
        mov.l r0,@r1
        mov.w @(6,r9),r0
        extu.w r0,r5
        mov.l @(8,r9),r1
        mov r2,r0
        tst #2,r0
        bt ObjectVerticalStart
        add #-1,r4
        mulu.w r5,r4
        sts macl,r0
        add r0,r1
        neg r5,r5
ObjectVerticalStart:
        mov.l r1,@r6
        mov.l r5,@(12,r6)
        bra ObjectSourceFlipBias
        nop
ObjectByteSource:
        mov r3,r5
        mov r12,r0
        tst #1,r0
        bf ObjectSourceRows
        tst #2,r0
        bt ObjectSourceStride
        shlr r5
        bra ObjectSourceStride
        nop
ObjectSourceRows:
        mov #4,r5
ObjectSourceStride:
        mov r2,r0
        tst #2,r0
        bt ObjectSourceY
        add #-1,r4
        mulu.w r5,r4
        sts macl,r0
        add r0,r9
        neg r5,r5
ObjectSourceY:
        mov.l r5,@(12,r6)
        mov.l r9,@r6
ObjectSourceFlipBias:
        mov #0,r9
        mov r2,r0
        tst #1,r0
        bt ObjectSourceBias
        mov r3,r9
        add #-1,r9
ObjectSourceBias:
        mov.l #ObjectMaskCache,r1
        mov #-1,r0
        mov.l r0,@r1
        mov r6,r1
        add #88,r1
        mov #0,r0
        mov.l r0,@r1
        bsr SelectObjectMaskReader
        nop
        mov.l #DrawUnmaskedObject,r0
        jsr @r0
        nop
        tst r0,r0
        bf ObjectComponentDoneFast
        mov.l #DrawSmallMaskedObject,r0
        jsr @r0
        nop
        tst r0,r0
        bt ObjectRow
ObjectComponentDoneFast:
        bra ObjectComponentDone
        nop
ObjectRow:
        cmp/pz r14
        bt ObjectRowNonnegative
        bra ObjectNextRow
        nop
ObjectRowNonnegative:
        mov.w #224,r0
        cmp/ge r0,r14
        bf ObjectRowOnScreen
        bra ObjectComponentDone
        nop
ObjectRowOnScreen:
        mov.l @(16,r6),r13
        mov.l @(4,r6),r7
        mov.l @r6,r11
        mov r12,r0
        cmp/eq #3,r0
        bf ObjectRegularRow
        bsr ObjectScaleDoorRow
        nop
        bra ObjectRawRow
        nop
ObjectRegularRow:
        mov r12,r0
        tst #1,r0
        bt ObjectMaybePackedRow
        bsr ObjectVerticalRow
        nop
        bra ObjectRawRow
        nop
ObjectMaybePackedRow:
        tst #2,r0
        bt ObjectRawRow
ObjectRawRow:
        add r9,r11
        cmp/pz r13
        bt ObjectClipRight
        add r13,r7
        cmp/pl r7
        bt ObjectRowVisible0
        bra ObjectNextRow
        nop
ObjectRowVisible0:
        muls.w r13,r10
        sts macl,r0
        sub r0,r11
        mov #0,r13
ObjectClipRight:
        mov.w #320,r0
        sub r13,r0
        cmp/pl r0
        bt ObjectRowVisible1
        bra ObjectNextRow
        nop
ObjectRowVisible1:
        cmp/gt r0,r7
        bf ObjectRowReady
        mov r0,r7
ObjectRowReady:
        mov r14,r0
        shll8 r0
        shll r0
        add r13,r0
        mov.l #ObjectFrameOrigin,r8
        mov.l @r8,r8
        add r0,r8
        mov.l @(24,r6),r0
        tst r0,r0
        bf ObjectUnmaskedSpan
        mov.l @(60,r6),r0
        mov.l #NoTerrainMaskRow,r5
        cmp/eq r5,r0
        bf ObjectSpan
ObjectUnmaskedSpan:
        mov r7,r5
        mov #0,r7
        bra ObjectClearSpan
        nop
ObjectSpan:
        bsr BeginObjectSpan
        nop
        tst r4,r4
        bt ObjectClearSpan
ObjectPixel:
        ; Hidden terrain pixels need no source SRAM read. Both branches still
        ; advance the source exactly once, including horizontal mirroring.
        shll r4
        bt ObjectPixelSkip
        mov.b @r11,r0
        tst r0,r0
        bt ObjectPixelSkip
        mov.b r0,@r8
ObjectPixelSkip:
        add r10,r11
        add #1,r8
        add #1,r13
        dt r5
        bf ObjectPixel
        bra ObjectSpanDone
        nop
ObjectClearSpan:
        add r5,r13
        mov #1,r0
        cmp/eq r10,r0
        bf ObjectClearBytes
        mov r11,r0
        xor r8,r0
        tst #1,r0
        bf ObjectMisalignedCall
        mov r8,r0
        tst #1,r0
        bt ObjectClearWords
        mov.b @r11+,r0
        mov.b r0,@r8
        add #1,r8
        add #-1,r5
ObjectClearWords:
        mov r11,r0
        xor r8,r0
        tst #2,r0
        bf ObjectOnlyWords
        mov r8,r0
        tst #2,r0
        bt ObjectLongAligned
        mov #2,r0
        cmp/hs r0,r5
        bf ObjectOnlyWords
        mov.w @r11+,r0
        mov.w r0,@r8
        add #2,r8
        add #-2,r5
ObjectLongAligned:
        mov r5,r4
        shlr2 r4
        tst r4,r4
        bt ObjectOnlyWords
        mov r4,r3
        shlr2 r3
        tst r3,r3
        bt ObjectClearLongTail
ObjectClearLongGroup:
        mov.l @r11+,r0
        mov.l r0,@r8
        mov.l @r11+,r0
        mov.l r0,@(4,r8)
        mov.l @r11+,r0
        mov.l r0,@(8,r8)
        mov.l @r11+,r0
        mov.l r0,@(12,r8)
        add #16,r8
        dt r3
        bf ObjectClearLongGroup
ObjectClearLongTail:
        mov r4,r0
        and #3,r0
        mov r0,r4
        tst r4,r4
        bt ObjectClearLongDone
ObjectClearLong:
        mov.l @r11+,r0
        mov.l r0,@r8
        add #4,r8
        dt r4
        bf ObjectClearLong
ObjectClearLongDone:
        mov r5,r0
        and #3,r0
        mov r0,r5
ObjectOnlyWords:
        mov r5,r4
        shlr r4
        tst r4,r4
        bt ObjectClearTail
ObjectClearWord:
        mov.w @r11+,r0
        mov.w r0,@r8
        add #2,r8
        dt r4
        bf ObjectClearWord
ObjectClearTail:
        mov r5,r0
        and #1,r0
        tst r0,r0
        bt ObjectSpanDone
        mov.b @r11+,r0
        mov.b r0,@r8
        add #1,r8
        bra ObjectSpanDone
        nop
ObjectMisalignedCall:
        bsr ObjectMisalignedWords
        nop
        bra ObjectSpanDone
        nop
ObjectClearBytes:
        mov.b @r11,r0
        mov.b r0,@r8
        add r10,r11
        add #1,r8
        dt r5
        bf ObjectClearBytes
ObjectSpanDone:
        tst r7,r7
        bf ObjectSpan
ObjectNextRow:
        mov.l @r6,r0
        mov.l @(12,r6),r1
        add r1,r0
        mov.l r0,@r6
        add #1,r14
        mov.l @(8,r6),r0
        add #-1,r0
        mov.l r0,@(8,r6)
        tst r0,r0
        bt ObjectRowsComplete
        bra ObjectRow
        nop
ObjectRowsComplete:
ObjectComponentDone:
        lds.l @r15+,pr
        rts
        nop
        lits

BeginObjectSpan:
        ; Resolve terrain once per block, even when the span starts on air.
        mov #0,r0
        mov.l r0,@(56,r6)
        sts.l pr,@-r15
        mov.l r7,@-r15
        mov.l @(60,r6),r0
        jsr @r0
        nop
        mov.l @r15+,r7
        mov.l @(56,r6),r4
        mov.l #$20000000+PackedFrame,r1
        mov.w @(12,r1),r0
        add r13,r0
        and #15,r0
        mov #16,r5
        sub r0,r5
        cmp/gt r7,r5
        bf ObjectSpanSize
        mov r7,r5
ObjectSpanSize:
        sub r5,r7
        ; Shift the first bit in the span into bit 31.
        shll r0
        mov #30,r1
        sub r0,r1
        mov r1,r0
        mov.l #MaskBits,r1
        mov.w @(r0,r1),r0
        mulu.w r0,r4
        sts macl,r4
        shll16 r4
        lds.l @r15+,pr
        rts
        nop
        lits

LoadObjectMaskRow:
        mov.l @(24,r6),r0
        tst r0,r0
        mov.l #$20000000+PackedFrame,r1
        bf ObjectMaskDone
        mov.w @(12,r1),r0
        mov.w #$3FFF,r3
        and r0,r3
        add r13,r3
        cmp/pz r3
        bf ObjectMaskDone
        mov.w @(14,r1),r0
        mov.w #$FFF,r4
        and r0,r4
        add r14,r4
        cmp/pz r4
        bf ObjectMaskDone
        mov r4,r0
        shlr2 r0
        shlr2 r0
        mov.l #ObjectMaskCache,r1
        mov.l @r1,r2
        cmp/eq r2,r0
        bt ObjectMaskCacheRow
        mov.l r0,@r1
        mov #-1,r0
        mov.l r0,@(4,r1)
        mov.l r0,@(8,r1)
        mov.l r0,@(12,r1)
        mov.l r0,@(16,r1)
ObjectMaskCacheRow:
        mov r3,r0
        and #48,r0
        shlr2 r0
        add #4,r0
        mov.l @(r0,r1),r2
        cmp/pz r2
        bt ObjectMaskCachedPattern
        mov.l #$20000000+ActiveOcclusionLayout,r2
        mov.l @r2,r2
        mov.l @(4,r2),r7
        mov r3,r0
        shlr2 r0
        shlr2 r0
        shlr2 r0
        shlr r0
        mov.w @r2,r1
        cmp/hs r1,r0
        bt ObjectMaskDone
        mov r0,r5
        mov r4,r0
        shlr2 r0
        shlr2 r0
        shlr2 r0
        shlr r0
        mov r0,r1
        mov.w @(2,r2),r0
        cmp/hs r0,r1
        bt ObjectMaskDone
        mov r1,r0
        mov.w @r2,r1
        mulu.w r1,r0
        sts macl,r0
        add r5,r0
        mov.l @(8,r2),r5
        mov.l @(12,r2),r2
        mov.b @(r0,r2),r0
        extu.b r0,r0
        shll r0
        shll2 r0
        shll2 r0
        shll2 r0
        add r0,r7
        mov r4,r0
        and #112,r0
        shlr r0
        mov r0,r2
        mov r3,r0
        and #112,r0
        shlr2 r0
        shlr2 r0
        add r2,r0
        shll r0
        mov.w @(r0,r7),r2
        extu.w r2,r2
ObjectMaskIndexReady:
        shll2 r2
        shll2 r2
        shll r2
        add r5,r2
        mov r3,r0
        and #48,r0
        shlr2 r0
        add #4,r0
        mov.l #ObjectMaskCache,r1
        mov.l r2,@(r0,r1)
ObjectMaskCachedPattern:
        mov r4,r0
        and #15,r0
        shll r0
        mov.w @(r0,r2),r0
ObjectMaskStoreRow:
        extu.w r0,r0
        mov.l r0,@(56,r6)
ObjectMaskDone:
        rts
        nop
        lits

LoadObjectBBZMaskRow:
        sts.l pr,@-r15
        bsr LoadObjectMaskRow
        nop
        lds.l @r15+,pr
LoadObjectWallMaskRow:
        mov.l @(24,r6),r0
        tst r0,r0
        mov.l #$20000000+PackedFrame,r1
        bf ObjectWallMaskDone
        mov.w @(12,r1),r0
        mov.w #$3FFF,r3
        and r0,r3
        add r13,r3
        mov.w @(14,r1),r0
        mov.w #$FFF,r4
        and r0,r4
        add r14,r4
        mov.l #$20000000+BBZWallCount,r0
        mov.l @r0,r7
        tst r7,r7
        bt ObjectWallMaskDone
        mov.l #$20000000+BBZWallEntries,r2
ObjectWallMaskEntry:
        mov.w @r2,r1
        mov r3,r0
        sub r1,r0
        mov #64,r1
        shll r1
        cmp/hs r1,r0
        bt ObjectWallMaskNext
        mov r0,r5
        mov.w @(2,r2),r0
        mov r0,r1
        mov r4,r0
        sub r1,r0
        mov #64,r1
        cmp/hs r1,r0
        bt ObjectWallMaskNext
        mov r0,r3
        mov.w @(4,r2),r0
        extu.w r0,r0
        mov.l #WallMaskBase,r1
        mov.l @r1,r1
        add r0,r1
ObjectWallMaskSelected:
        shll2 r3
        shll2 r3
        shlr2 r5
        shlr2 r5
        shll r5
        add r5,r3
        mov r3,r0
        mov.w @(r0,r1),r0
        extu.w r0,r0
        mov.l @(56,r6),r1
        or r1,r0
        mov.l r0,@(56,r6)
        bra ObjectWallMaskDone
        nop
ObjectWallMaskNext:
        add #6,r2
        dt r7
        bf ObjectWallMaskEntry
ObjectWallMaskDone:
        rts
        nop
        lits

SelectObjectMaskReader:
        mov.l #LoadObjectMaskRow,r5
        mov.l #$20000000+LevelLayout,r0
        mov.l @r0,r0
        cmp/eq #4,r0
        bf ObjectSmallMaskProbe
        mov.l #NoTerrainMaskRow,r5
        mov.l #$20000000+PackedFrame,r1
        mov.w @(12,r1),r0
        mov.w #$3FFF,r2
        and r0,r2
        mov.l @(16,r6),r0
        add r0,r2
        mov.w @(14,r1),r0
        mov.w #$FFF,r3
        and r0,r3
        add r14,r3
        mov.l @(4,r6),r0
        mov.l @(8,r6),r1
        sts.l pr,@-r15
        mov.l #WallBoundsOverlap,r4
        jsr @r4
        nop
        lds.l @r15+,pr
        mov.l #NoTerrainMaskRow,r5
        tst r0,r0
        bt ObjectMaskReaderSelected
        mov.l #LoadObjectWallMaskRow,r5
ObjectMaskReaderSelected:
        mov.l r5,@(60,r6)
        rts
        nop
        lits

; Rings/sparkles span at most two blocks on either axis. If all four
; corner blocks use the canonical empty mask, skip per-row terrain work.
; Nonempty blocks retain the normal pixel-accurate occlusion path.
ObjectSmallMaskProbe:
        mov.l @(24,r6),r0
        tst r0,r0
        bf ObjectMaskReaderSelected
        mov #16,r1
        mov.l @(4,r6),r0
        cmp/gt r1,r0
        bt ObjectMaskReaderSelected
        mov.l @(8,r6),r0
        cmp/gt r1,r0
        bt ObjectMaskReaderSelected
        sts.l pr,@-r15
        mov.l r14,@-r15
        mov #0,r8
ObjectProbeCorner:
        mov.l @r15,r14
        mov.l @(16,r6),r13
        mov r8,r0
        tst #1,r0
        bt ObjectProbeX
        mov.l @(4,r6),r0
        add #-1,r0
        add r0,r13
ObjectProbeX:
        mov r8,r0
        tst #2,r0
        bt ObjectProbeY
        mov.l @(8,r6),r0
        add #-1,r0
        add r0,r14
ObjectProbeY:
        mov #0,r2
        bsr LoadObjectMaskRow
        nop
        tst r2,r2
        bt ObjectProbeMasked
        mov r6,r1
        add #64,r1
        mov r8,r0
        shll2 r0
        mov.l r2,@(r0,r1)
        add #1,r8
        mov r8,r0
        cmp/eq #4,r0
        bf ObjectProbeCorner
        mov r6,r1
        add #88,r1
        mov #1,r0
        mov.l r0,@r1
        mov r6,r1
        add #64,r1
        mov.l @r1,r11
        mov.l @(4,r1),r0
        cmp/eq r0,r11
        bf ObjectProbeMasked
        mov.l @(8,r1),r0
        cmp/eq r0,r11
        bf ObjectProbeMasked
        mov.l @(12,r1),r0
        cmp/eq r0,r11
        bf ObjectProbeMasked
        mov.l #$20000000+ActiveOcclusionLayout,r0
        mov.l @r0,r0
        mov.l @(8,r0),r0
        cmp/eq r0,r11
        bt ObjectProbeEmpty
        mov #8,r7
ObjectProbeFull:
        mov.l @r11+,r0
        cmp/eq #-1,r0
        bf ObjectProbeMasked
        dt r7
        bf ObjectProbeFull
        mov.l #NoObjectPixels,r5
        bra ObjectProbeDone
        nop
ObjectProbeEmpty:
        mov.l #NoTerrainMaskRow,r5
        bra ObjectProbeDone
        nop
ObjectProbeMasked:
        mov.l #LoadObjectMaskRow,r5
ObjectProbeDone:
        mov.l @r15+,r14
        lds.l @r15+,pr
        bra ObjectMaskReaderSelected
        nop
        lits
ObjectMaskCache: dc.l -1,-1,-1,-1,-1

ObjectFrameOrigin: dc.l $24000200

        cnop 0,4
SlaveArtBank: dc.l -1

        cnop 0,4

; Align destination words even when the source row has the opposite parity.
ObjectMisalignedWords:
        mov r8,r0
        tst #1,r0
        bt ObjectMisalignedEven
        mov.b @r11+,r0
        mov.b r0,@r8
        add #1,r8
        add #-1,r5
ObjectMisalignedEven:
        add #-1,r11
        mov.w @r11+,r3
        extu.b r3,r3
        shll8 r3
        mov r5,r4
        shlr r4
        tst r4,r4
        bt ObjectMisalignedTail
ObjectMisalignedPair:
        mov.w @r11+,r0
        extu.w r0,r2
        shlr8 r0
        and #255,r0
        or r3,r0
        mov.w r0,@r8
        extu.b r2,r3
        shll8 r3
        add #2,r8
        dt r4
        bf ObjectMisalignedPair
ObjectMisalignedTail:
        add #-1,r11
        mov r5,r0
        tst #1,r0
        bt ObjectMisalignedDone
        mov.b @r11+,r0
        mov.b r0,@r8
        add #1,r8
ObjectMisalignedDone:
        rts
        nop
        lits

 ; Decode a shield pose once, then share its resident pixels across frames.
ObjectResolveShield:
        mov.l #ShieldRLEStart,r0
        cmp/hs r0,r9
        bf ObjectResolveCommonRLE
        mov.l #ShieldRLEEnd,r0
        cmp/hs r0,r9
        bt ObjectResolveCommonRLE
        sts.l pr,@-r15
        mov.l #WaterSelectRing,r0
        jsr @r0
        nop
        mov.l #ShieldCachedSource,r5
        mov.l @r5,r0
        cmp/eq r9,r0
        bt ObjectShieldCached
        mov.l r9,@r5
        mov.l #MirroredObjectSource,r5
        mov #0,r0
        mov.l r0,@r5
        mov.l r0,@(8,r5)
        mulu.w r3,r4
        sts macl,r2
        mov.l #ShieldPixels,r8
        mov.l #SSZDecodeInto,r0
        jsr @r0
        nop
ObjectShieldCached:
        mov.l #ShieldPixels,r9
        lds.l @r15+,pr
        rts
        mov #0,r12
        lits
; Other common RLE poses use the level's multi-pose cache. Legacy levels
; retain their own image buffer, independent of shield animation.
ObjectResolveCommonRLE:
        mov.l #ObjectArtBank,r0
        mov.l @r0,r0
        tst r0,r0
        bt ObjectLegacyCommonRLE
        sts.l pr,@-r15
        ; The MM resident hook may select a separate pre-tinted giant pose.
        ; R12=2 identifies the pre-decode call; ordinary draw hooks use zero.
        mov.l #WaterSelectRing,r0
        jsr @r0
        nop
        mov.l #SSZDecodePose,r0
        jsr @r0
        nop
        lds.l @r15+,pr
        rts
        mov #0,r12
ObjectLegacyCommonRLE:
        mov.l #CommonRLECachedSource,r5
        mov.l @r5,r0
        cmp/eq r9,r0
        bt CommonRLECached
        mov.l r9,@r5
        mov.l #MirroredObjectSource,r5
        mov #0,r0
        mov.l r0,@r5
        mov.l r0,@(8,r5)
        mulu.w r3,r4
        sts macl,r2
        mov.l #CommonRLEPixels,r8
        sts.l pr,@-r15
        mov.l #SSZDecodeInto,r0
        jsr @r0
        nop
        lds.l @r15+,pr
CommonRLECached:
        mov.l #CommonRLEPixels,r9
        rts
        mov #0,r12
        lits
CommonRLECachedSource: dc.l 0
        cnop 0,4
ShieldCachedSource: dc.l 0

        include "32x/scaled-object.asm"

        include "32x/rope-line.asm"

; Parameterized inverse-Y sampling replaces resident row-pointer arrays.
ObjectVerticalRow:
        mov.l @r6,r0
        shlr8 r0
        mov.l #VerticalWidth,r1
        mov.l @r1,r1
        mulu.w r1,r0
        sts macl,r0
        mov.l #VerticalSource,r1
        mov.l @r1,r11
        add r0,r11
        rts
        nop
        lits
VerticalSource: dc.l 0
VerticalWidth: dc.l 0

        include "32x/ssz-renderer.asm"
        include "32x/aa-renderer.asm"
