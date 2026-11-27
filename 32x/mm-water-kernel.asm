; PIC compositor. Work: [0,512) CLUT; [512,768) inverse effect map;
; [768,1024) wet map; [1024,2144) eight-pixel bins / pre-draw scratch;
; metadata starts at 2944. Only Post owns bins after sprite drawing ends.
        include "32x/generated/water-primitive-layout.asm"
; r1 bank, r3 workspace, r4 global pointer table, r7 transition ROM bank.
MMWaterPrepare:
        sts.l pr,@-r15
        mov r3,r12
        mov r4,r10
        mov.l @(32,r1),r11
        add r1,r11
        mov.l #MMWaterContext,r0
        add r11,r0
        mov.l r12,@r0
        mov.l #MMWaterBgWork,r0
        add r11,r0
        mov.l r12,@r0
        mov.l #MMWaterNightSource,r0
        add r11,r0
        mov.l @(52,r1),r2
        add r1,r2
        mov.l r2,@r0
        mov.l #MMWaterNightOriginal,r0
        add r11,r0
        mov.l r2,@r0
        mov.w #2304,r0
        add r12,r0
        mov r0,r3
        mov.l #MMWaterNightWork,r0
        add r11,r0
        mov.l r3,@r0
        mov.w #2944,r0
        add r12,r0
        mov r0,r9
        mov.l r10,@(20,r9)
        mov.l @r10,r0
        mov.l @r0,r8
        mov r8,r0
        shlr16 r0
        mov.w #$7FF,r2
        and r2,r0
        mov.w #$502,r2
        cmp/eq r2,r0
        bt MMWaterEnabled
        mov.l @r9,r0
        tst r0,r0
        bf MMWaterWasEnabled
        bra MMWaterPrepareDone
        nop
MMWaterWasEnabled:
        mov #0,r0
        mov.l r0,@r9
        mov.w #224,r0
        mov.l r0,@(8,r9)
        mov.l @(4,r10),r1
        mov.w #192,r0
        add r0,r1
        mov.l #$200042C0,r2
        mov.w #160,r3
MMWaterRestoreShared:
        mov.w @r1+,r0
        mov.w r0,@r2
        add #2,r2
        dt r3
        bf MMWaterRestoreShared
        bsr MMWaterRestoreSources
        nop
        bsr MMWaterReleaseRings
        nop
        bsr MMWaterInvalidate
        nop
        bra MMWaterPrepareDone
        nop
MMWaterEnabled:
        mov.l #MMWaterActorContext,r0
        add r11,r0
        mov.l r12,@r0
        mov.l r10,@(4,r0)
        mov.w #2980,r0
        add r12,r0
        mov #0,r1
        mov.l r1,@r0
        mov.l #MMWaterActorCache,r0
        add r11,r0
        mov r10,r1
        add #-4,r1 ; WaterActive precedes the resident context table.
        mov.l r0,@r1
        mov r8,r0
        shlr16 r0
        shlr8 r0
        shlr2 r0
        shlr2 r0
        and #3,r0
        add #1,r0
        mov.l @(4,r9),r2
        cmp/eq r2,r0
        bf MMWaterLoadPlan
        mov.l @r9,r2
        tst r2,r2
        bf MMWaterSetLine
MMWaterLoadPlan:
        mov.l r0,@(4,r9)
        mov.l #MMWaterNightSource,r0
        add r11,r0
        mov.l @r0,r2
        mov.w #2304,r3
        add r12,r3
        mov.w #256,r5
MMWaterNightPairs:
        mov.w @r2+,r0
        mov r0,r6
        mov.w #$4040,r0
        and r6,r0
        shlr2 r0
        or r6,r0
        mov.w r0,@r3
        add #2,r3
        dt r5
        bf MMWaterNightPairs
        mov.l @(4,r9),r0
        mov.l r0,@(4,r9)
        add #-1,r0
        shll8 r0
        shll2 r0
        mov r0,r2
        ; Solo actor banks provide their own exact dry/wet plan. This pointer
        ; is selected only while loading a plan, never during pixel rendering.
        mov r10,r0
        add #80,r0
        mov.l @r0,r0
        mov.l @r0,r0
        tst r0,r0
        bt MMWaterDefaultPlan
        cmp/pz r0
        bt MMWaterOrdinaryActorPlan
        shll r0
        shlr r0
        shlr8 r2
        add r0,r2
        mov.l @r2,r2
        bra MMWaterPlanSelected
        nop
MMWaterOrdinaryActorPlan:
        add r0,r2
        bra MMWaterPlanSelected
        nop
MMWaterDefaultPlan:
        mov.l #MMWaterPlansOffset,r0
        add r11,r0
        mov.l @r0,r0
        add r7,r0
        add r0,r2
MMWaterPlanSelected:
        mov #0,r4
MMWaterPlanUnwrap:
        cmp/pz r2
        bt MMWaterPlanRaw
        shll r2
        shlr r2
        mov.l @(4,r2),r0
        mov.l r0,@-r15
        add #1,r4
        mov.l @r2,r2
        bra MMWaterPlanUnwrap
        nop
MMWaterPlanRaw:
        mov r12,r1
        mov.w #256,r3
MMWaterCopyPlan:
        mov.l @r2+,r0
        mov.l r0,@r1
        add #4,r1
        dt r3
        bf MMWaterCopyPlan
MMWaterPlanApply:
        tst r4,r4
        bt MMWaterPlanReady
        mov.l @r15+,r2
        add #-1,r4
MMWaterPlanPatch:
        mov.w @r2+,r0
        cmp/eq #-1,r0
        bt MMWaterPlanApply
        cmp/pz r0
        bt MMWaterPlanSingle
        mov.w #$7FFF,r5
        and r5,r0
        add r12,r0
        mov.w @r2+,r3
MMWaterPlanRun:
        mov.w @r2+,r1
        mov.w r1,@r0
        add #2,r0
        dt r3
        bf MMWaterPlanRun
        bra MMWaterPlanPatch
        nop
MMWaterPlanSingle:
        add r12,r0
        mov.w @r2+,r1
        mov.w r1,@r0
        bra MMWaterPlanPatch
        nop
MMWaterPlanReady:
        bsr MMWaterTintSources
        nop
        bsr MMWaterBuildRings
        nop
        bsr MMWaterBuildActorInverse
        nop
        mov r12,r1
        mov.l #$20004200,r2
        mov.w #256,r3
MMWaterInstallCLUT:
        mov.w @r1+,r0
        mov.w r0,@r2
        add #2,r2
        dt r3
        bf MMWaterInstallCLUT
        mov #1,r0
        mov.l r0,@r9
        bsr MMWaterInvalidate
        nop
MMWaterSetLine:
        extu.w r8,r0
        tst r0,r0
        bf MMWaterPacketVisible
        mov.w #225,r0
MMWaterPacketVisible:
        add #-1,r0
        mov.l r0,@(8,r9)
        mov r13,r2
        shll2 r2
        mov r9,r1
        add #12,r1
        add r2,r1
        mov.l @r1,r3
        cmp/eq r3,r0
        bt MMWaterPrepareDone
        mov.l r0,@r1
        mov r0,r2
        cmp/gt r3,r0
        bf MMWaterBandMin
        mov r3,r2
MMWaterBandMin:
        sub r0,r3
        cmp/pz r3
        bt MMWaterBandPositive
        neg r3,r3
MMWaterBandPositive:
        shll8 r2
        shll r2
        mov.l #$24000200,r0
        add r0,r2
        mov.l @(48,r10),r1
        mov r8,r4
        mov.w #320,r7
        bsr MMBackdropDraw
        nop
        mov.l @(20,r10),r1
        mov r13,r0
        shll2 r0
        shll2 r0
        shll2 r0
        add r0,r1
        mov #1,r0
        mov.l r0,@(52,r1)
MMWaterPrepareDone:
        lds.l @r15+,pr
        rts
        nop
MMWaterInvalidate:
        mov.l @(8,r10),r1
        mov #-1,r0
        mov.l r0,@(48,r1)
        add #64,r1
        mov.l r0,@(48,r1)
        mov.w #224,r0
        mov.l r0,@(12,r9)
        mov.l r0,@(16,r9)
        mov r10,r1
        add #92,r1
        mov #3,r7
MMWaterResetActorCache:
        mov.l @r1+,r2
        ; Actor count comes from the player-cache configuration.
        mov #MMWaterActorCacheSlots,r3
        mov #1,r0
        cmp/eq r0,r7
        bf MMWaterCacheSizeReady
        mov #4,r3
MMWaterCacheSizeReady:
        mov #-1,r0
MMWaterResetActorID:
        mov.l r0,@r2
        add #4,r2
        dt r3
        bf MMWaterResetActorID
        dt r7
        bf MMWaterResetActorCache
        mov r10,r1
        add #104,r1
        mov.l @r1,r1
        mov #0,r0
        mov.l r0,@r1
        rts
        nop
        lits

MMWaterPost:
        mov.w #2944,r0
        add r3,r0
        mov.l @(8,r0),r0
        mov.w #224,r2
        cmp/ge r2,r0
        bf MMWaterPostVisible
        rts
        nop
MMWaterPostVisible:
        sts.l pr,@-r15
        mov r3,r12
        mov r4,r10
        mov.l @(32,r1),r11
        add r1,r11
        mov.w #1024,r0
        add r12,r0
        mov r0,r1
        mov.w #280,r2
        mov #0,r0
MMWaterClearBins:
        mov.l r0,@r1
        add #4,r1
        dt r2
        bf MMWaterClearBins
        mov.w #2984,r1
        add r12,r1
        mov.w #224,r0
        mov.l r0,@r1
        mov #0,r0
        mov.l r0,@(4,r1)
        mov.l @(8,r10),r8
        mov r13,r0
        shll2 r0
        shll2 r0
        shll2 r0
        add r0,r8
        add #4,r8
        mov #3,r9
MMWaterActorRect:
        mov.w #2980,r1
        add r12,r1
        mov.l @r1,r0
        shlr r0
        mov.l r0,@r1
        bt MMWaterActorRectNext
        mov r8,r1
        mov #1,r2
        bsr MMWaterMarkRect
        nop
MMWaterActorRectNext:
        add #16,r8
        dt r9
        bf MMWaterActorRect
        mov.l @(32,r10),r0
        mov.l @r0,r9
        mov.l @(36,r10),r8
        tst r9,r9
        bt MMWaterRectsDone
MMWaterObjectRect:
        mov r8,r1
        bsr MMWaterSourceRect
        nop
        add #6,r8
        dt r9
        bf MMWaterObjectRect
MMWaterRectsDone:
        mov.l @(60,r10),r1
        mov #7,r0
        mov.l r0,@r1
        mov #0,r10
        bsr MMWaterShadeRows
        nop
        mov.w #2944,r0
        add r12,r0
        mov.l @(20,r0),r1
        mov.l @(60,r1),r1
MMWaterWaitSlave:
        mov.l @r1,r0
        cmp/eq #8,r0
        bf MMWaterWaitSlave
        mov #0,r0
        mov.l r0,@r1
        mov.w #2944,r0
        add r12,r0
        mov.l @(8,r0),r2
        mov.l @(20,r0),r7
        mov.l @(40,r0),r1
        mov #56,r3
        cmp/ge r3,r1
        bf MMWaterHudMayOverlap
        mov.l @(44,r0),r1
        mov.w #192,r3
        cmp/gt r3,r1
        bf MMWaterPostDone
MMWaterHudMayOverlap:
        mov.w #1024,r1
        add r12,r1
        mov #0,r3
MMWaterHudScan:
        cmp/ge r2,r3
        bf MMWaterHudNext
        mov #56,r0
        cmp/ge r0,r3
        bf MMWaterHudCheck
        mov.w #192,r0
        cmp/ge r0,r3
        bf MMWaterHudNext
MMWaterHudCheck:
        mov.b @r1,r0
        mov.b @(1,r1),r0
        mov r0,r4
        mov.b @r1,r0
        or r4,r0
        tst r0,r0
        bf MMWaterHudRepaint
MMWaterHudNext:
        add #5,r1
        add #1,r3
        mov.w #224,r0
        cmp/eq r0,r3
        bf MMWaterHudScan
        bra MMWaterPostDone
        nop
MMWaterHudRepaint:
        mov #0,r0
        mov.l @(24,r7),r1
        mov.l r0,@r1
        mov.l @(52,r7),r1
        mov.l r0,@r1
        mov.l @(56,r7),r1
        mov.l r0,@r1
MMWaterPostDone:
        lds.l @r15+,pr
        rts
        nop
        lits

; r1 -> x,y,(width<<16)|height. Only r0-r7 are scratch.
MMWaterMarkRect:
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l @r1+,r4
        mov.l @r1+,r5
        mov.l @r1,r0
        extu.w r0,r6
        swap.w r0,r7
        extu.w r7,r7
        tst r6,r6
        bt MMWaterMarkDone
        add r4,r7
        add r5,r6
        tst r2,r2
        bt MMWaterMarkDry
        mov.w #2944,r0
        add r12,r0
        mov.l @(8,r0),r0
        cmp/ge r0,r5
        bt MMWaterMarkDry
        mov r0,r5
MMWaterMarkDry:
        cmp/pl r7
        bf MMWaterMarkDone
        cmp/pl r6
        bf MMWaterMarkDone
        cmp/pz r4
        bt MMWaterMarkX
        mov #0,r4
MMWaterMarkX:
        cmp/pz r5
        bt MMWaterMarkY
        mov #0,r5
MMWaterMarkY:
        mov.w #320,r0
        cmp/gt r0,r7
        bf MMWaterMarkRight
        mov r0,r7
MMWaterMarkRight:
        mov.w #224,r0
        cmp/gt r0,r6
        bf MMWaterMarkBottom
        mov r0,r6
MMWaterMarkBottom:
        cmp/ge r7,r4
        bt MMWaterMarkDone
        cmp/ge r6,r5
        bt MMWaterMarkDone
        mov.w #2984,r1
        add r12,r1
        mov.l @r1,r0
        cmp/gt r5,r0
        bf MMWaterMinReady
        mov.l r5,@r1
MMWaterMinReady:
        mov.l @(4,r1),r0
        cmp/gt r0,r6
        bf MMWaterMaxReady
        mov.l r6,@(4,r1)
MMWaterMaxReady:
        shlr2 r4
        shlr r4
        add #7,r7
        shlr2 r7
        shlr r7
        ; Build first/last byte masks once, then update bytes rather than
        ; recomputing each eight-pixel bit on every row of a sprite.
        mov r4,r0
        and #7,r0
        mov.l #MMWaterBitMasks,r8
        add r11,r8
        mov.b @(r0,r8),r8
        neg r8,r8
        extu.b r8,r8
        mov r7,r0
        and #7,r0
        mov.l #MMWaterBitMasks,r9
        add r11,r9
        mov.b @(r0,r9),r9
        add #-1,r9
        tst r0,r0
        bf MMWaterRightMaskReady
        mov #-1,r9
MMWaterRightMaskReady:
        add #-1,r7
        shlr2 r7
        shlr r7
        shlr2 r4
        shlr r4
        sub r4,r7
        add #1,r7
        sub r5,r6
        mov r5,r1
        shll2 r1
        add r5,r1
        mov.w #1024,r0
        add r12,r0
        add r0,r1
        add r4,r1
        mov #1,r0
        cmp/eq r0,r7
        bf MMWaterMarkWide
        and r9,r8
MMWaterMarkSingleRow:
        mov.b @r1,r0
        or r8,r0
        mov.b r0,@r1
        add #5,r1
        dt r6
        bf MMWaterMarkSingleRow
        bra MMWaterMarkDone
        nop
MMWaterMarkWide:
        mov r1,r3
        mov.b @r3,r0
        or r8,r0
        mov.b r0,@r3
        add #1,r3
        mov r7,r2
        add #-2,r2
        tst r2,r2
        bt MMWaterMarkLastByte
        mov #-1,r0
MMWaterMarkMiddleBytes:
        mov.b r0,@r3
        add #1,r3
        dt r2
        bf MMWaterMarkMiddleBytes
MMWaterMarkLastByte:
        mov.b @r3,r0
        or r9,r0
        mov.b r0,@r3
        add #5,r1
        dt r6
        bf MMWaterMarkWide
MMWaterMarkDone:
        mov.l @r15+,r9
        mov.l @r15+,r8
        rts
        nop
        lits

        cnop 0,4
MMWaterBitMasks: dc.b 1,2,4,8,16,32,64,128

; Resolve packet model bounds directly, so dry rings need no framebuffer pass.
MMWaterSourceRect:
        sts.l pr,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.w @r1,r5
        mov.w @(2,r1),r0
        mov r0,r6
        mov.w @(4,r1),r0
        mov r0,r7
        mov.l @(44,r10),r1
        mov.w @(12,r1),r0
        mov.w #$3FFF,r2
        and r2,r0
        sub r0,r5
        mov.w @(14,r1),r0
        mov.w #$FFF,r2
        and r2,r0
        sub r0,r6
        mov r7,r0
        mov.w #$C000,r2
        and r0,r2
        mov.w #$C000,r3
        cmp/eq r3,r2
        bt MMWaterSourceDone
        mov.w #$8000,r2
        tst r2,r0
        bt MMWaterSourceCommon
        and #255,r0
        mov #87,r2
        cmp/hs r2,r0
        bt MMWaterSourceDone ; resident water primitives tint before drawing
        shll2 r0
        mov.l @(48,r10),r1
        mov.l @r1,r2
        add r1,r2
        mov.l @(r0,r2),r2
        add r1,r2
        mov #0,r9
        bra MMWaterSourceBounds
        nop
MMWaterSourceCommon:
        and #255,r0
        mov #21,r2
        cmp/hi r2,r0
        bf MMWaterSourceDone ; rings, checkpoints and giants tint before drawing
        mov #28,r2
        cmp/hs r2,r0
        bf MMWaterSourceNotWet
        mov #29,r2
        cmp/hi r2,r0
        bf MMWaterSourceDone ; resident Super stars tint in the RLE decode hook
        mov #30,r2
        cmp/hs r2,r0
        bf MMWaterSourceNotWet
        mov #63,r2
        cmp/hi r2,r0
        bf MMWaterSourceDone ; pretranslated monitor body/icon bank
        mov #70,r2
        cmp/hs r2,r0
        bf MMWaterSourceNotWet
        mov #82,r2
        cmp/hi r2,r0
        bf MMWaterSourceDone ; common RLE spikes
        mov.w #136,r2
        cmp/hs r2,r0
        bf MMWaterSourceNotWet
        mov.w #149,r2
        cmp/hi r2,r0
        bf MMWaterSourceDone ; pretranslated shield/explosion frames
MMWaterSourceNotWet:
        mov #0,r9
MMWaterSourceModel:
        shll2 r0
        mov.l @(40,r10),r1
        mov.l @(r0,r1),r2
MMWaterSourceBounds:
        mov.w @(6,r2),r0
        mov r0,r3
        mov.w @(8,r2),r0
        mov r0,r4
        mov.w @(2,r2),r0
        mov r0,r8
        mov.w @(4,r2),r0
        mov r0,r1
        mov r7,r0
        mov.w #$100,r2
        tst r2,r0
        bt MMWaterSourceX
        neg r8,r8
        sub r3,r8
MMWaterSourceX:
        mov.w #$200,r2
        tst r2,r0
        bt MMWaterSourceY
        neg r1,r1
        sub r4,r1
MMWaterSourceY:
        add r8,r5
        add r1,r6
        tst r9,r9
        bt MMWaterSourceNeedsPost
        mov.w #2952,r0
        add r12,r0
        mov.l @r0,r0
        cmp/ge r0,r6
        bt MMWaterSourceDone
MMWaterSourceNeedsPost:
        shll16 r3
        or r4,r3
        mov.w #2864,r1
        add r12,r1
        mov.l r5,@r1
        mov.l r6,@(4,r1)
        mov.l r3,@(8,r1)
        mov #1,r2
        bsr MMWaterMarkRect
        nop
MMWaterSourceDone:
        mov.l @r15+,r9
        mov.l @r15+,r8
        lds.l @r15+,pr
        rts
        nop
        lits

; Row mask/lookup selection uses resident context only.
MMWaterBackgroundThreshold:
        mov.l r0,@-r15
        mov.l r1,@-r15
        mova MMWaterBgWork,r0
        mov.l @r0,r0
        mov.w #2944+8,r1
        add r1,r0
        mov.l @r0,r14
        shll8 r14
        shll r14
        mov.l #$24000200,r0
        add r0,r14
        mov.l @r15+,r1
        mov.l @r15+,r0
        rts
        nop
        lits
        cnop 0,4
MMWaterBgWork: dc.l 0
MMWaterNightSource: dc.l 0
MMWaterNightWet:
        mov.l r0,@-r15
        mova MMWaterNightWork,r0
        mov.l @r0,r13
        mov.l @r15+,r0
        rts
        nop
        cnop 0,4
MMWaterNightWork: dc.l 0
MMWaterNightOriginal: dc.l 0

MMWaterShadeRows:
        mov.w #2944,r0
        add r12,r0
        mov.l #$20000000,r1
        or r1,r0
        mov.l @(44,r0),r2
        mov.l @(40,r0),r11
        mov r11,r0
        and #1,r0
        xor r10,r0
        add r11,r0
        mov r0,r10
        cmp/ge r2,r10
        bt MMWaterShadeDone
        mov.w #1024,r8
        add r12,r8
        mov r10,r0
        shll2 r0
        add r10,r0
        add r0,r8
        mov.l #$20000000,r0
        or r0,r8
        mov.l #$24000200,r9
        mov r10,r0
        shll8 r0
        shll r0
        add r0,r9
MMWaterShadeRow:
        mov.w #768,r5
MMWaterDryRow:
        add r12,r5
        mov #5,r6
        mov r9,r4
MMWaterShadeChunk:
        mov.b @r8+,r3
        extu.b r3,r3
        tst r3,r3
        bf MMWaterChunkBits
        add #64,r4
        bra MMWaterChunkDone
        nop
MMWaterChunkBits:
        mov #8,r7
MMWaterShadeBin:
        mov r3,r0
        tst #1,r0
        bt MMWaterBinDone
        mov r4,r1
        ; Four word pairs per bin: remove the per-pair counter/branch.
        mov.w @r1,r0
        extu.w r0,r14
        tst r14,r14
        bt MMWaterPairUnchanged0
        mov r14,r0
        shlr8 r0
        extu.b r0,r0
        mov.b @(r0,r5),r13
        shll8 r13
        mov r14,r0
        and #255,r0
        mov.b @(r0,r5),r0
        extu.b r0,r0
        or r13,r0
        extu.w r0,r0
        cmp/eq r14,r0
        bt MMWaterPairUnchanged0
        mov.w r0,@r1
MMWaterPairUnchanged0:
        add #2,r1
        mov.w @r1,r0
        extu.w r0,r14
        tst r14,r14
        bt MMWaterPairUnchanged1
        mov r14,r0
        shlr8 r0
        extu.b r0,r0
        mov.b @(r0,r5),r13
        shll8 r13
        mov r14,r0
        and #255,r0
        mov.b @(r0,r5),r0
        extu.b r0,r0
        or r13,r0
        extu.w r0,r0
        cmp/eq r14,r0
        bt MMWaterPairUnchanged1
        mov.w r0,@r1
MMWaterPairUnchanged1:
        add #2,r1
        mov.w @r1,r0
        extu.w r0,r14
        tst r14,r14
        bt MMWaterPairUnchanged2
        mov r14,r0
        shlr8 r0
        extu.b r0,r0
        mov.b @(r0,r5),r13
        shll8 r13
        mov r14,r0
        and #255,r0
        mov.b @(r0,r5),r0
        extu.b r0,r0
        or r13,r0
        extu.w r0,r0
        cmp/eq r14,r0
        bt MMWaterPairUnchanged2
        mov.w r0,@r1
MMWaterPairUnchanged2:
        add #2,r1
        mov.w @r1,r0
        extu.w r0,r14
        tst r14,r14
        bt MMWaterPairUnchanged3
        mov r14,r0
        shlr8 r0
        extu.b r0,r0
        mov.b @(r0,r5),r13
        shll8 r13
        mov r14,r0
        and #255,r0
        mov.b @(r0,r5),r0
        extu.b r0,r0
        or r13,r0
        extu.w r0,r0
        cmp/eq r14,r0
        bt MMWaterPairUnchanged3
        mov.w r0,@r1
MMWaterPairUnchanged3:
        add #2,r1
MMWaterBinDone:
        shlr r3
        add #8,r4
        dt r7
        bf MMWaterShadeBin
MMWaterChunkDone:
        dt r6
        bf MMWaterShadeChunk
        add #5,r8
        mov.w #1024,r0
        add r0,r9
        add #2,r10
        cmp/ge r2,r10
        bf MMWaterShadeRow
MMWaterShadeDone:
        rts
        nop
        lits

MMWaterSlave:
        sts.l pr,@-r15
        mov r3,r12
        mov #1,r10
        bsr MMWaterShadeRows
        nop
        mov.w #2944,r0
        add r12,r0
        mov.l #$20000000,r1
        or r1,r0
        mov.l @(20,r0),r1
        mov.l @(60,r1),r1
        mov #8,r0
        mov.l r0,@r1
        lds.l @r15+,pr
        rts
        nop
        lits

; Cold path: ring source bytes stay in SDRAM beside the selected backdrop.
MMWaterBuildRings:
        sts.l pr,@-r15
        mov.l r7,@-r15
        mov.l @(24,r9),r2
        tst r2,r2
        bf MMWaterRingReserved
        mov.l @(48,r10),r1
        mov.l @(28,r1),r3
        mov.l r3,@(28,r9)
        mov r1,r2
        add r3,r2
        mov.l r2,@(24,r9)
        mov.w #7168,r0
        add r0,r3
        mov.l r3,@(28,r1)
        bsr MMWaterRingCacheLayout
        nop
MMWaterRingReserved:
        mov.l @(24,r9),r2
        mov r10,r1
        add #64,r1
        mov.l @r1,r1
        mov.w #768,r5
        add r12,r5
        mov.w #6656,r3
MMWaterRingPixel:
        mov.b @r1+,r0
        extu.b r0,r0
        mov.b @(r0,r5),r0
        mov.b r0,@r2
        add #1,r2
        dt r3
        bf MMWaterRingPixel
        bsr MMWaterRingInvalidate
        nop
        mov.l @r15+,r7
        lds.l @r15+,pr
        rts
        nop
MMWaterReleaseRings:
        mov.l @(24,r9),r0
        tst r0,r0
        bt MMWaterReleaseDone
        mov.l @(28,r9),r3
        mov.l @(48,r10),r1
        mov.l r3,@(28,r1)
        mov #0,r0
        mov.l r0,@(24,r9)
        mov.l r0,@(28,r9)
        bra MMWaterRingCacheLayout
        nop
MMWaterReleaseDone:
        rts
        nop
MMWaterRingCacheLayout:
        mov r10,r1
        add #68,r1
        mov.l @r1,r1
        mov.l r3,@r1
        mov.l #15232+64576,r0
        sub r3,r0
        mov.l r0,@(4,r1)
MMWaterRingInvalidate:
        mov r10,r1
        add #72,r1
        mov.l @r1+,r2
        mov #0,r0
        mov.l r0,@r2
        mov.l r0,@(4,r2)
        mov.l @r1,r2
        mov.l r0,@r2
        mov.l r0,@(8,r2)
        rts
        nop
        lits

; R9 is the raw source before the ordinary mirror/clip/word-blit paths.
; r1 is the uncached water workspace; preserve all live component registers.
MMWaterRingSource:
        mov.l r5,@-r15
        mov.l r7,@-r15
        mov.w #2944,r0
        add r1,r0
        mov r0,r7
        mov.l @r7,r0
        tst r0,r0
        bf MMWaterReturnNear1
        bra MMWaterRingSelectDone
        nop
MMWaterReturnNear1:
        mov r12,r0
        cmp/eq #2,r0
        bf MMWaterCheckDecodedGiant
        bra MMWaterGiantCacheKey
        nop
MMWaterCheckDecodedGiant:
        cmp/eq #-1,r0
        bf MMWaterOrdinarySource
        bra MMWaterTintGiantCache
        nop
MMWaterOrdinarySource:
        mov.l @(36,r6),r0
        mov.w @(4,r0),r0
        extu.w r0,r0
        mov.w #MMWaterShadeFirst,r1
        extu.w r1,r1
        cmp/hs r1,r0
        bf MMWaterSelectCommon
        mov.w #MMWaterShadeLast,r1
        extu.w r1,r1
        cmp/hi r1,r0
        bf MMWaterEffectSource
MMWaterSelectCommon:
        mov.l @(20,r7),r1
        add #64,r1
        mov.l @r1,r1
        cmp/hs r1,r9
        bt MMWaterReturnNear2
        bra MMWaterRingSelectDone
        nop
MMWaterReturnNear2:
        mov r9,r5
        sub r1,r5
        mov.w #6656,r0
        cmp/hs r0,r5
        bf MMWaterReturnNear3
        bra MMWaterRingSelectDone
        nop
MMWaterReturnNear3:
        mov.l @(8,r7),r0
        cmp/ge r0,r14
        bf MMWaterRingCrossing
        mov.l @(24,r7),r9
        add r5,r9
        bra MMWaterRingSelectDone
        nop
MMWaterRingCrossing:
        sub r14,r0
        cmp/ge r4,r0
        bf MMWaterRingCrossVisible
        bra MMWaterRingSelectDone
        nop
MMWaterRingCrossVisible:
        mov.l r2,@-r15
        mov.l r3,@-r15
        mov.l r4,@-r15
        mov.l r8,@-r15
        mov.l r10,@-r15
        mov r0,r10
        mov.l @(24,r7),r8
        add r5,r8
        mov r9,r1
        mov r2,r0
        tst #2,r0
        bt MMWaterRingOrderReady
        mov r4,r0
        sub r10,r0
        mov r0,r10
        mov r1,r0
        mov r8,r1
        mov r0,r8
MMWaterRingOrderReady:
        mulu.w r3,r10
        sts macl,r5
        mulu.w r3,r4
        sts macl,r4
        sub r5,r4
        add r5,r8
        mov r7,r10
        mov.w #2944-1024,r0
        sub r0,r10
        mov.l #$DFFFFFFF,r0
        and r0,r10
        mov r10,r9
        mov r5,r3
        shlr2 r3
MMWaterRingFirstRows:
        mov.l @r1+,r0
        mov.l r0,@r10
        add #4,r10
        dt r3
        bf MMWaterRingFirstRows
        mov r4,r3
        shlr2 r3
MMWaterRingLastRows:
        mov.l @r8+,r0
        mov.l r0,@r10
        add #4,r10
        dt r3
        bf MMWaterRingLastRows
        mov.l @(20,r7),r1
        add #76,r1
        mov.l @r1,r1
        mov #0,r0
        mov.l r0,@r1
        mov.l r0,@(8,r1)
        mov.l @r15+,r10
        mov.l @r15+,r8
        mov.l @r15+,r4
        mov.l @r15+,r3
        mov.l @r15+,r2
        bra MMWaterRingSelectDone
        nop
; Water effects use the dirty bitmap as slave-private scratch before Post
; clears and owns that region. No art or palette bytes come from cartridge.
MMWaterEffectSource:
        mov.l @(8,r7),r0
        cmp/ge r0,r14
        bf MMWaterEffectCrossing
        bra MMWaterRingSelectDone
        nop
MMWaterEffectCrossing:
        mov #1,r0
MMWaterScratchSource:
        mov.l r2,@-r15
        mov.l r3,@-r15
        mov.l r4,@-r15
        mov.l r8,@-r15
        mov.l r10,@-r15
        mov.l r11,@-r15
        mov.l r12,@-r15
        mov r0,r12
        mov.l @(8,r7),r11
        mov r14,r8
        mov #1,r5
        mov r2,r0
        tst #2,r0
        bt MMWaterEffectRowsReady
        add r4,r8
        add #-1,r8
        mov #-1,r5
MMWaterEffectRowsReady:
        mov r7,r10
        mov.w #2944-1024,r0
        sub r0,r10
        mov.l #$DFFFFFFF,r0
        and r0,r10
        mov r9,r1
        mov r10,r9
        mov r7,r2
        mov.w #2944-768,r0
        tst r12,r12
        bt MMWaterScratchMap
        mov.w #2944-512,r0
MMWaterScratchMap:
        sub r0,r2
        mov.l #$DFFFFFFF,r0
        and r0,r2
MMWaterEffectRow:
        mov r3,r0
        mov r0,r7
        cmp/ge r11,r8
        movt r0
        xor r12,r0
        tst r0,r0
        bt MMWaterEffectDry
MMWaterEffectWet:
        mov.b @r1+,r0
        extu.b r0,r0
        mov.b @(r0,r2),r0
        mov.b r0,@r10
        add #1,r10
        dt r7
        bf MMWaterEffectWet
        bra MMWaterEffectNext
        nop
MMWaterEffectDry:
        mov.b @r1+,r0
        mov.b r0,@r10
        add #1,r10
        dt r7
        bf MMWaterEffectDry
MMWaterEffectNext:
        add r5,r8
        dt r4
        bf MMWaterEffectRow
        ; Recover metadata from the fixed scratch address.
        mov r9,r1
        mov.w #2944-1024,r0
        add r0,r1
        mov.l @(20,r1),r1
        add #76,r1
        mov.l @r1,r1
        mov #0,r0
        mov.l r0,@r1
        mov.l r0,@(8,r1)
        mov.l @r15+,r12
        mov.l @r15+,r11
        mov.l @r15+,r10
        mov.l @r15+,r8
        mov.l @r15+,r4
        mov.l @r15+,r3
        mov.l @r15+,r2
MMWaterRingSelectDone:
        mov.l @r15+,r7
        mov.l @r15+,r5
        rts
        nop
        lits

; Only level/time activation rewrites the local palettes in resident water
; streams. Decoded poses are invalidated together with the ordinary cache.
MMWaterTintSources:
        mov.w #768,r5
        add r12,r5
        bra MMWaterSourcePalettes
        nop
MMWaterRestoreSources:
        mov #0,r5
MMWaterSourcePalettes:
        mov.w #512,r6
        add r12,r6
        mov r6,r2
        mov #0,r0
        mov.w #256,r3
MMWaterInverseIdentity:
        mov.b r0,@r2
        add #1,r2
        add #1,r0
        dt r3
        bf MMWaterInverseIdentity
        mov.l #MMWaterPaletteHeaders,r4
        add r11,r4
MMWaterSourceHeader:
        mov.w @r4+,r0
        cmp/pz r0
        bf MMWaterSourcesDone
        mov r12,r2
        mov.w #4224,r1
        sub r1,r2
        add r0,r2
        mov.w @r4+,r3
MMWaterSourceColor:
        mov.b @r4+,r0
        extu.b r0,r0
        mov r0,r1
        tst r5,r5
        bt MMWaterSourceColorWrite
        mov.b @(r0,r5),r0
        extu.b r0,r0
        mov.b r1,@(r0,r6)
MMWaterSourceColorWrite:
        mov.b r0,@r2
        add #1,r2
        dt r3
        bf MMWaterSourceColor
        bra MMWaterSourceHeader
        nop
MMWaterSourcesDone:
        rts
        nop
        lits
        cnop 0,4
        include "32x/generated/water-palette-headers.asm"


; Build reversible species-local maps once at the level/time transition.
; The 16 source indices come from the resident pair-decoder palette.
MMWaterBuildActorInverse:
        mov.l r7,@-r15
        mov r10,r0
        add #84,r0
        mov.l @r0,r4
        add #1,r4
        mov.l @(24,r9),r1
        mov.w #6656,r0
        add r0,r1
        mov.w #2992,r0
        add r12,r0
        mov.l r1,@r0
        mov r1,r2
        mov.w #256,r0
        add r0,r2
        mov.w #2996,r0
        add r12,r0
        mov.l r2,@r0
        mov r1,r2
        mov #0,r0
        mov.w #512,r3
MMWaterActorInverseIdentity:
        mov.b r0,@r2
        add #1,r2
        add #1,r0
        dt r3
        bf MMWaterActorInverseIdentity
        mov.w #768,r5
        add r12,r5
        mov #2,r7
MMWaterActorInverseSpecies:
        mov #16,r3
MMWaterActorInverseColor:
        mov.b @r4,r0
        extu.b r0,r0
        mov r0,r6
        mov.b @(r0,r5),r0
        extu.b r0,r0
        cmp/eq r6,r0
        bt MMWaterInverseColorNext
        mov.b r6,@(r0,r1)
MMWaterInverseColorNext:
        add #2,r4
        dt r3
        bf MMWaterActorInverseColor
        mov.w #256,r0
        add r0,r1
        mov.w #480,r0
        add r0,r4
        dt r7
        bf MMWaterActorInverseSpecies
        mov.l @r15+,r7
        rts
        nop
        lits

; Incrementally translate only source rows crossing the waterline. Cache-ID
; high word is first wet row + 1; zero means all original dry pixels. Rotated
; and scaled actors restore dry cache pixels and use the general compositor.
MMWaterActorCache:
        mov.l r8,@-r15
        mov.l r10,@-r15
        mov.l r11,@-r15
        mov.l r12,@-r15
        mov.l r13,@-r15
        mov.l r14,@-r15
        mov r0,r8
        mova MMWaterActorContext,r0
        mov.l @r0,r12
        mov.l @(4,r0),r10
        mov.w @(10,r2),r0
        mov r0,r13
        mov r0,r14
        mov r10,r0
        add #88,r0
        mov.l @r0,r0
        mov.l @r0,r0
        cmp/pz r0
        bt MMWaterActorDesired
        mov.l @(44,r10),r1
        mov.w @(2,r1),r0
        extu.w r0,r0
        shlr8 r0
        tst r0,r0
        bf MMWaterActorDesired
        mov.w @(2,r1),r0
        tst #32,r0
        bf MMWaterActorDesired
        mov.w @(6,r1),r0
        mov r0,r3
        mov.w @(6,r2),r0
        add r0,r3
        mov.w #2952,r0
        add r12,r0
        mov.l @r0,r13
        sub r3,r13
        cmp/pz r13
        bt MMWaterActorClampBottom
        mov #0,r13
MMWaterActorClampBottom:
        cmp/gt r14,r13
        bf MMWaterActorMark
        mov r14,r13
MMWaterActorMark:
        mov #1,r1
        mov r8,r0
        shlr2 r0
        shlr2 r0
        tst r0,r0
        bt MMWaterActorMaskReady
MMWaterActorMaskShift:
        shll r1
        dt r0
        bf MMWaterActorMaskShift
MMWaterActorMaskReady:
        mov.w #2980,r0
        add r12,r0
        mov.l @r0,r3
        or r1,r3
        mov.l r3,@r0
MMWaterActorDesired:
        mov.l @r9,r11
        mov r11,r0
        shlr16 r0
        tst r0,r0
        bt MMWaterActorOldDry
        add #-1,r0
        mov r0,r14
MMWaterActorOldDry:
        cmp/eq r13,r14
        bt MMWaterActorDone
        mov.w @(8,r2),r0
        mov r0,r5
        mov r14,r3
        sub r13,r3
        cmp/pz r3
        bt MMWaterActorWet
        neg r3,r3
        mov r14,r4
        mov.w #2992,r7
        tst r8,r8
        bt MMWaterActorInverseReady
        add #4,r7
MMWaterActorInverseReady:
        add r12,r7
        mov.l @r7,r7
        bra MMWaterActorRange
        nop
MMWaterActorWet:
        mov r13,r4
        mov #0,r7
MMWaterActorRange:
        mulu.w r5,r4
        sts macl,r0
        mov.l @r6,r1
        add r0,r1
        mulu.w r5,r3
        sts macl,r3
        tst r3,r3
        bt MMWaterActorTagged
        tst r7,r7
        bf MMWaterActorDryPixels
        mov.w #768,r4
        add r12,r4
MMWaterActorWetPixels:
        mov.b @r1,r0
        extu.b r0,r0
        mov.b @(r0,r4),r0
        mov.b r0,@r1
        add #1,r1
        dt r3
        bf MMWaterActorWetPixels
        bra MMWaterActorTagged
        nop
MMWaterActorDryPixels:
        mov.b @r1,r0
        extu.b r0,r0
        mov.b @(r0,r7),r0
        mov.b r0,@r1
        add #1,r1
        dt r3
        bf MMWaterActorDryPixels
MMWaterActorTagged:
        extu.w r11,r11
        mov.w @(10,r2),r0
        cmp/eq r13,r0
        bt MMWaterActorStoreTag
        mov r13,r0
        add #1,r0
        shll16 r0
        or r0,r11
MMWaterActorStoreTag:
        mov.l r11,@r9
MMWaterActorDone:
        mov.l @r15+,r14
        mov.l @r15+,r13
        mov.l @r15+,r12
        mov.l @r15+,r11
        mov.l @r15+,r10
        mov.l @r15+,r8
        rts
        nop
        lits
        cnop 0,4
MMWaterActorContext: dc.l 0,0

; Pre-decode hook: choose a separate immutable wet key for fully submerged
; giant components. Mixed-surface components keep dry pixels for the compositor.
MMWaterGiantCacheKey:
        mov.l @(36,r6),r1
        mov.w @(2,r1),r0
        mov r0,r2
        mov.l @(28,r6),r0
        tst #2,r0
        bt MMWaterGiantYReady
        neg r2,r2
        sub r4,r2
MMWaterGiantYReady:
        mov.l @(44,r6),r0
        add r0,r2
        mov.l @(8,r7),r0
        sub r2,r0 ; first submerged screen row within this component
        cmp/ge r4,r0
        bt MMWaterGiantKeyDone
        cmp/pz r0
        bt MMWaterWetRowReady
        mov #0,r0
MMWaterWetRowReady:
        mov r0,r2
        mov.l @(36,r6),r1
        mov.w @(6,r1),r0
        mov.l @(28,r6),r1
        xor r1,r0
        tst #2,r0
        mov r2,r0
        bt MMWaterWetTagReady
        or #64,r0
MMWaterWetTagReady:
        or #128,r0
        shll16 r0
        shll8 r0
        mov r0,r2
        mov.l #$00FFFFFF,r0
        and r0,r9
        or r2,r9
MMWaterGiantKeyDone:
        bra MMWaterRingSelectDone
        nop
        lits
MMWaterTintGiantCache:
        mov r9,r0
        shlr16 r0
        shlr8 r0
        mov r0,r12
        and #63,r0
        mov r4,r2
        sub r0,r2
        mulu.w r3,r2
        sts macl,r2
        mov r8,r1
        mov r0,r5
        mov r12,r0
        tst #64,r0
        bf MMWaterTintRangeReady
        mulu.w r3,r5
        sts macl,r0
        add r0,r1
MMWaterTintRangeReady:
        mov.w #2944-768,r0
        mov r7,r5
        sub r0,r5
        mov.l #$DFFFFFFF,r0
        and r0,r5
MMWaterGiantPixel:
        mov.b @r1,r0
        extu.b r0,r0
        mov.b @(r0,r5),r0
        mov.b r0,@r1
        add #1,r1
        dt r2
        bf MMWaterGiantPixel
        bra MMWaterRingSelectDone
        nop
        lits
