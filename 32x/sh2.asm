        include "32x/generated/object-ids.asm"
        include "32x/generated/hud-reuse-flags.asm"
; Native SH-2 renderer. Everything, including the texture, is boot-loaded into SDRAM.
        org $06000000
        dc.l MasterStart,$0603FF00,MasterStart,$0603FF00
        dcb.l 124,Unexpected
        dc.l SlaveStart,$0603FB00,SlaveStart,$0603FB00
        dcb.l 124,Unexpected
MasterStart:
        mov.w #$F0,r0
        ldc r0,sr
        mov.l #$0603FF00,r15
        mov.l #$20004020,r1
        mov.l #$4D5F4F4B,r2
MasterWait:
        mov.l @r1,r0
        cmp/eq r2,r0
        bt MasterWait
        mov.l #$20004022,r1
        mov #-1,r2
MasterWaitMD:
        mov.w @r1,r0
        cmp/eq r2,r0
        bf MasterWaitMD
        bsr PlayerBankBootClear
        nop
        mov.l #Renderer,r0
        jmp @r0
        nop
        lits
        include "32x/water-dispatch.asm"
WaterDispatchEnd:
PlayerBankBootClear:
        mov.l #StageMaskSpace,r1
        mov.w #5632,r2
        mov #0,r0
PlayerBankBootClearLoop:
        mov.l r0,@r1
        add #4,r1
        dt r2
        bf PlayerBankBootClearLoop
        rts
        nop
        lits
PlayerBankClearTails:
        mov.l #TailsCache,r1
        mov.w #TailsCacheBytes/4,r2
        bra PlayerBankBootClearLoop
        mov #0,r0
        lits
PlayerBankBootEnd:
        org $06000500
SlaveStart:
        mov.w #$F0,r0
        ldc r0,sr
        ; Kai's nested field/quad pass exceeds 256 bytes. Keep its slave
        ; stack separate from the master stack descending from $0603FF00.
        mov.l #$0603FB00,r15
        mov.l #$FFFFFE92,r1
        mov #$11,r0
        mov.b r0,@r1
        mov.l #$20004024,r1
        mov.l #$535F4F4B,r2
SlaveWait:
        mov.l @r1,r0
        cmp/eq r2,r0
        bt SlaveWait
        mov.l #$2000402E,r1
        mov.w #$51A7,r0
        mov.w r0,@r1
SlaveIdle:
        mov.l #$20004028,r1
        mov.w @r1,r0
        mov.l #BossPipeSlave,r4
        jsr @r4
        nop
        cmp/eq #2,r0
        bf SlavePipeNoAck
        bra SlaveHudAck
        nop
SlavePipeNoAck:
        tst r0,r0
        bf SlaveIdle
        mov.w @r1,r0
        mov.w #$4001,r2
        cmp/eq r2,r0
        bf SlaveNotHudFirst
        bra SlaveHudFirst
        nop
SlaveNotHudFirst:
        add #2,r2
        cmp/eq r2,r0
        bf SuperCheckPaletteCommand
        bra SlaveHudFirst
        nop
SuperCheckPaletteCommand:
        mov.w #$6015,r2
        cmp/eq r2,r0
        bf SuperNotPaletteCommand
        mov.l #SuperPaletteCommand,r0
        jmp @r0
        nop
SuperNotPaletteCommand:
        mov.w #$6011,r2
        cmp/eq r2,r0
        bt SlavePlayerBankCommand
        add #2,r2 ; Palette-only transfer uses a distinct transaction ID.
        cmp/eq r2,r0
        bf SlaveNotPlayerBank
SlavePlayerBankCommand:
        bra SlavePlayerBank
        nop
SlaveNotPlayerBank:
        mov.w #$6009,r2
        cmp/eq r2,r0
        bt SlaveStageRead
        mov.w #$6005,r2
        cmp/eq r2,r0
        bf SlaveNotObjectsClear
        bra SlaveObjectsClear
        nop
SlaveNotObjectsClear:
        mov.w #$600B,r2
        cmp/eq r2,r0
        bt SlaveObjectsBulk
        mov.w #$6001,r2
        cmp/eq r2,r0
        bt SlaveObjectsRead
        mov.w #$6003,r2
        cmp/eq r2,r0
        bt SlaveObjectsRead
        tst #1,r0
        bt SlaveWorkerCheck
        mov r0,r2
        shlr8 r2
        mov r2,r0
        cmp/eq #$68,r0
        bf SlaveWorkerCheck
        mov.w @r1,r2
        bra SlaveObjectsIndexed
        nop
SlaveWorkerCheck:
        mov.l #BossPipeCapture,r4
        jsr @r4
        nop
        bsr SlavePublishQueued
        nop
        mov.l #$20000000+ObjectWorkerStatus,r4
        mov.l @r4,r0
        cmp/eq #7,r0
        bt SlaveWaterJob
        tst r0,r0
        bt SlaveIdle
        cmp/hi r2,r0
        bt SlaveIdle
        bra SlaveBeginObjectWorker
        nop
SlaveWaterJob:
        mov.l #WaterSlave,r0
        jsr @r0
        nop
        bra SlaveIdle
        nop
SlaveBeginObjectWorker:
        mov.l #ObjectWorker,r0
        jsr @r0
        nop
        bra SlaveIdle
        nop
SlaveStageRead:
        ; Low16 carries live BBZ animation/cap state, not a bank replacement.
        ; Purging those updates would discard the worker cache every few frames.
        mov.l #$20004020,r4
        mov.l @r4,r3
        mov.l #$20000000+StageCommitted,r4
        mov.l @r4,r0
        xor r3,r0
        shlr16 r0
        tst r0,r0
        bt SlaveStageCacheReady
        ; Both SH2s must discard old code/data on a level identity change.
        mov.l #$FFFFFE92,r4
        mov #$11,r0
        mov.b r0,@r4
SlaveStageCacheReady:
        ; The master can observe StageCommitted before the native ACK returns.
        ; Publish the dependent resident pointer before the stage identity.
        mov.l #$20004024,r4
        mov.l @r4,r0
        mov.l #$20000000+CTTZResidentSource,r4
        mov.l r0,@r4
        mov.l #$20000000+StageCommitted,r4
        mov.l r3,@r4
        bra SlaveHudAck
        nop
SlaveObjectsBulk:
        mov.l #$FFFFFF80,r3
        mov #0,r0
        mov.l r0,@(12,r3)
        mov.l #$FFFFFE71,r4
        mov.b r0,@r4
        mov.l #$FFFFFFB0,r4
        mov #1,r0
        mov.l r0,@r4
        mov.l #$20004012,r0
        mov.l r0,@r3
        mov.l #$20000000+ObjectCommitted,r0
        mov.l r0,@(4,r3)
        mov.l #$20004020,r4
        mov.w @r4,r5
        mov.w @(2,r4),r0
        extu.w r0,r0
        mov.l r0,@(8,r3)
        mov.l #BossFifoTailSave,r4
        jsr @r4
        nop
        mov.w #$44E1,r0
        mov.l r0,@(12,r3)
        mov.l #$2000402A,r4
        mov.w r2,@r4
SlaveObjectsBulkWait:
        mov.l @(12,r3),r0
        tst #2,r0
        bf SlaveObjectsBulkDone
        ; A complete owned sender may have filled the final FIFO while68S
        ; already auto-cleared. Only TE completes/cancels this transaction.
        mov.l #$20000000+BossFifoOwned,r4
        mov.l @r4,r0
        tst r0,r0
        bf SlaveObjectsBulkWait
        mov.l #$20004007,r4
        mov.w @r1,r0 ; alternate poll address; payload/ACK state is unchanged
        mov.w @(4,r1),r0 ; COMM12 is distinct even from a paired16-bit poll
        mov.b @r4,r0
        tst #4,r0
        bf SlaveObjectsBulkWait
        mov #0,r5 ; cancelled transfer must never publish partial records
SlaveObjectsBulkDone:
        tst r6,r6
        bt SlaveObjectsBulkTailRestored
        mov.l r7,@r6
SlaveObjectsBulkTailRestored:
        mov #0,r0
        mov.l r0,@(12,r3)
        mov.l #$20000000+ObjectCommittedCount,r4
        mov.l r5,@r4
        mov.l #$2000402A,r4
        mov.w #$600D,r0
        bra SlaveHudWait
        mov.w r0,@r4
SlaveHudFirst:
        mov.l #$20000000+HudCommitted,r4
        mov r2,r0
        and #2,r0
        mov.l r0,@(8,r4)
        bsr SlaveReadHud
        nop
SlaveHudAck:
        mov.l #$2000402A,r4
        mov.w r2,@r4
        ; The master also owns COMM10 when it queues a finished frame.
        ; Keep this transaction's ACK visible until the native sender moves
        ; to the next command; never read or commit its payload a second time.
        mov.w @r1,r0
        cmp/eq r2,r0
        bt SlaveHudAck
SlaveHudWait:
        mov.w @r1,r0
        cmp/eq r2,r0
        bt SlaveHudWait
        bra SlaveIdle
        nop
SlaveObjectsClear:
        mov.l #$20000000+ObjectCommittedCount,r4
        mov #0,r0
        mov.l r0,@r4
        bra SlaveHudAck
        nop
SlaveObjectsRead:
        mov.l #$20000000+ObjectCommittedCount,r4
        mov.l @r4,r5
        mov r5,r0
        shll r0
        mov r0,r6
        shll r0
        add r6,r0
        bra SlaveObjectsAddress
        nop
SlaveObjectsIndexed:
        mov r2,r0
        and #126,r0
        mov r0,r5
        shll r0
        add r5,r0
        shll r0
        mov #0,r4
SlaveObjectsAddress:
        mov.l #$20000000+ObjectCommitted,r6
        add r0,r6
        mov.l #$20004020,r7
        mov.l @r7+,r0
        mov.l r0,@r6
        add #4,r6
        mov.l @r7,r0
        mov.l r0,@r6
        add #4,r6
        mov.l #$2000402C,r7
        mov.l @r7,r0
        mov.l r0,@r6
        tst r4,r4
        bt SlaveHudAck
        add #2,r5
        mov.l r5,@r4
        bra SlaveHudAck
        nop
        lits
SlaveReadHud:
        mov.l #$20004020,r5
        mov.l @r5+,r0
        mov.l r0,@r4
        mov.l @r5,r0
        mov.l r0,@(4,r4)
        rts
        nop
        lits
        include "32x/water-ring-hook.asm"
WaterRingHookEnd:
        include "32x/player-bank.asm"
Unexpected:
        rte
        nop
HudBootDataEnd:
        org $06000800
Renderer:
        mov.l #$FFFFFE92,r1
        mov #$11,r0
        mov.b r0,@r1
        mov.l #$20004000,r1
        mov #$80,r0
        mov.b r0,@r1
        mov.l #$20004100,r1
        mov #0,r0
        mov.w r0,@r1
        mov.l #BGPalette,r1
        mov.l #$20004200,r2
        mov.w #256,r3
PaletteLoop:
        mov.w @r1+,r0
        mov.w r0,@r2
        add #2,r2
        dt r3
        bf PaletteLoop
        bra RendererPaletteReady
        nop
        lits
RendererPaletteReady:
        mov.l #Banks,r1
        mov #-1,r0
        mov.l r0,@r1
        add #64,r1
        mov.l r0,@r1
        mov #0,r13
        mov #-1,r14
        mov.l #$2000402C,r1
        mov.w #$3210,r0
        mov.w r0,@r1
        ; Slave readiness was already published; COM14 becomes camera Y later.
        bra MainLoop
        nop
        lits
MainLoop:
        mov.l #$20004022,r1
        mov.w @r1,r0
        cmp/eq #-1,r0
        bt BankParkBlank
        cmp/eq #-2,r0
        bt BankParkLive
        cmp/eq #-3,r0
        bf ReadCommand
        mov #3,r0
        bra BankParkReady
        nop
BankParkLive:
        mov #2,r0
        bra BankParkReady
        nop
BankParkBlank:
        mov.l #$20004100,r1
        mov #0,r0
        mov.w r0,@r1
BankParkReady:
        mov.l #$20000000+QueuedFrame,r1
        mov #-1,r2
        mov.l r2,@r1
        mov.l #$20000000+PlayerBankLive,r1
        mov.l r0,@r1
        mov.l #$20004028,r1
        mov #1,r0
        mov.w r0,@r1
        mov.l #$20004022,r1
        mov #0,r0
        mov.w r0,@r1
        mov.l #$2000402C,r1
        mov.w #$3210,r0
        mov.w r0,@r1
        mov.w #$51A7,r0
        mov.w r0,@(2,r1)
        mov #-1,r14
ReadCommand:
        mov.l #BossPipeRead,r0
        jsr @r0
        nop
        cmp/eq #2,r0
        bt ReadCommand
        tst r0,r0
        bf BossFrameCaptured
        mov.l #$20004028,r1
        mov.w @r1,r0
        cmp/eq #-1,r0
        bt MainLoop
        cmp/eq r14,r0
        bt ReadCommand
        mov.w #$4001,r2
        tst r2,r0
        bf ReadCommand ; busy or already presented by the native layer
        mov r0,r3
        mov.l #$20004020,r1
        mov.l #PackedFrame,r2
        mov.l @r1+,r0
        mov.l r0,@r2
        mov.l @r1+,r0
        mov.l r0,@(4,r2)
        mov.l @r1+,r0
        mov.l r0,@(8,r2)
        mov.l @r1+,r0
        mov.l r0,@(12,r2)
        mov.l #$20000000+HudCommitted,r1
        mov.l #HudFrame,r4
        mov #3,r5
ReadHudFrame:
        mov.l @r1+,r0
        mov.l r0,@r4
        add #4,r4
        dt r5
        bf ReadHudFrame
        mov.l #$20000000+StageCommitted,r1
        mov.l @r1,r0
        mov.l #StageFrame,r1
        mov.l r0,@r1
        mov.l #$20004028,r1
        mov.w @r1,r0
        cmp/eq r3,r0
        bf ReadCommand
        mov r3,r14
        mov.l #CaptureObjects,r0
        jsr @r0
        nop
        mov.l #CollectWallMasks,r0
        jsr @r0
        nop
        mov.l #$20004028,r1
        mov.w @r1,r0
        cmp/eq r14,r0
        bf ReadCommand
BossFrameCaptured:
        mov.l #PlayerBankRefresh,r0
        jsr @r0
        nop
        ; Both legacy and explicit captures decode the owned packed image.
        ; BossPipeRead copies through R4, and a live actor-bank refresh may
        ; also consume R2; neither leaves DecodeFrame's input implicit.
        mov.l #PackedFrame,r2
        bsr DecodeFrame
        nop
        mov.l #SwitchObjectBank,r0
        jsr @r0
        nop
        mov.l #WaterPlayerPalette,r0
        jsr @r0
        nop
        mov.l #SuperPaletteUpdate,r0
        jsr @r0
        nop
        bsr DecodeHud
        nop
        mov.l #DecodeShield,r0
        jsr @r0
        nop
        mov.w @r2,r0
        mov.w #$400,r1
        tst r1,r0
        bf MainLayerEnabled
        bra DisableLayer
        nop
MainLayerEnabled:
        ; Parallax texture coordinates. GHZ uses a transparent framebuffer.
        mov #0,r8
        mov #0,r9
        mov.w @r2,r0
        mov.w #$100,r1
        tst r1,r0
        bt CameraReady
        mov.w @(12,r2),r0
        extu.w r0,r8
        shlr2 r8
ModuloX:
        mov.w #192,r0
        cmp/hs r0,r8
        bf XReady
        sub r0,r8
        bra ModuloX
        nop
XReady:
        mov.w @(14,r2),r0
        extu.w r0,r9
        shlr8 r9
        mov r9,r0
        and #15,r0
        mov r0,r9
CameraReady:
        mov.l #CameraOffset,r1
        mov.l r8,@r1
        mov.l r9,@(4,r1)
        bsr PrepareBuffer
        nop
        mov.l #$20000000+ObjectBank,r1
        mov.l r13,@r1
        mov.l #$20000000+ObjectFrameCount,r1
        mov.l @r1,r0
        tst r0,r0
        bf ObjectStartRestore
        mov r13,r0
        shll2 r0
        mov.l #$20000000+ObjectRectCounts,r1
        mov.l @(r0,r1),r0
        tst r0,r0
        bt ObjectSkipRestore
ObjectStartRestore:
        mov.l #$20000000+ObjectBucketsReady,r2
        mov #0,r0
        mov.l r0,@r2
        mov.l #$20000000+ObjectWorkerStatus,r1
        mov #1,r0
        mov.l r0,@r1
ObjectSkipRestore:
        mov.l #BuildLines,r0
        jsr @r0
        nop
        bsr RestoreHud
        nop
        mov.l #RestoreActors,r0
        jsr @r0
        nop
        mov.l #$20000000+ObjectWorkerStatus,r1
        mov.l @r1,r0
        tst r0,r0
        bt ObjectDrawingDone
        mov #2,r0
        mov.l r0,@r1
        mov.l #ObjectArtBank,r0
        mov.l @r0,r0
        mov #9,r1
        cmp/hs r1,r0
        bf EggMasterSkipped
        mov.l #BGTexture,r1
        mov.l @(60,r1),r0
        add r1,r0
        mov #0,r3
        jsr @r0
        nop
EggMasterSkipped:
        mov.l #$20000000+ObjectWorkerStatus,r1
WaitObjectDrawing:
        mov.l @r1,r0
        cmp/eq #4,r0
        bf WaitObjectDrawing
ObjectDrawingDone:
        mov.l #ChooseParallelHud,r0
        jsr @r0
        nop
        mov.l #$20000000+ObjectWorkerStatus,r1
        mov.l @r1,r0
        tst r0,r0
        bt ActorsCanDraw
        mov #5,r0
        mov.l r0,@r1
ActorsCanDraw:
        bsr DrawActors
        nop
        mov.l #TryDrawHudEarly,r0
        jsr @r0
        nop
        mov.l #$20000000+ObjectWorkerStatus,r1
        mov.l @r1,r0
        tst r0,r0
        bt ObjectOverlayComplete
WaitObjectOverlay:
        mov.l @r1,r0
        cmp/eq #6,r0
        bf WaitObjectOverlay
        mov #0,r0
        mov.l r0,@r1
ObjectOverlayComplete:
        mov.l #WaterPost,r0
        jsr @r0
        nop
        mov.l #HudEarlyDrawn,r0
        mov.l @r0,r0
        tst r0,r0
        bf HudAlreadyDrawn
        mov.l #$20000000+HudWorkerDraw,r0
        mov.l @r0,r0
        tst r0,r0
        bf HudAlreadyDrawn
        bsr DrawHud
        nop
HudAlreadyDrawn:
        mov.l #BossPipeFinish,r0
        jsr @r0
        nop
        cmp/eq #1,r0
        bt QueueFrame
        cmp/eq #-1,r0
        bt DiscardFrame
        mov.l #FrameStillCurrent,r0
        jsr @r0
        nop
        tst r0,r0
        bt DiscardFrame
QueueFrame:
        ; Queue the completed bank before blanking so the VDP can latch it
        ; at the same boundary as the native sprite and scroll tables.
        mov.l #SwapBuffer,r0
        jsr @r0
        nop
        mov.l #$20004100,r1
        mov #1,r0
        mov.w r0,@r1
        mov.l #$20004102,r1
        mov r8,r0
        and #1,r0
        mov.w r0,@r1
DiscardFrame:
        mov.l #EarlyClearBBZBank,r0
        jsr @r0
        nop
        bra ReadCommand
        nop
DisableLayer:
        mov.l #WaitVBlank,r0
        jsr @r0
        nop
        mov.l #$20004100,r1
        mov #0,r0
        mov.w r0,@r1
Acknowledge:
        mov.l #$20000000+QueuedFrame,r1
        mov.l r14,@r1
        bra ReadCommand
        nop
        lits

SlavePublishQueued:
        mov.l #$20000000+BossPipeState,r4
        mov.l @r4,r0
        tst r0,r0
        bf SlaveQueuedFrameDone
        ; Only the slave writes COMM10. A completed even frame must not
        ; overwrite an in-flight odd transaction's acknowledgement.
        mov.w @r1,r0 ; SlaveIdle retains the COMM8 pointer in r1
        tst #1,r0
        bf SlaveQueuedFrameDone
        mov.l #$20000000+QueuedFrame,r4
        mov.l @r4,r2
        cmp/eq r2,r0
        bt SlaveQueuedFrameAck
        mov.w #$4000,r4
        xor r4,r0
        cmp/eq r2,r0
        bf SlaveQueuedFrameDone
SlaveQueuedFrameAck:
        mov.l #$2000402A,r4
        mov.w r2,@r4
SlaveQueuedFrameDone:
        rts
        mov #2,r2 ; SlaveWorkerCheck's following status comparison
        lits

; Expand the compact HUD after the pose snapshot passes its sequence check.
DecodeHud:
        mov.l #HudFrame,r1
        mov.b @(11,r1),r0
        mov.b r0,@(15,r1)
        mov.w @(4,r1),r0
        extu.w r0,r4
        shlr8 r0
        shlr2 r0
        and #7,r0
        mov.l #RingPhase,r3
        mov.l r0,@r3
        mov.w #$E3FF,r0
        and r4,r0
        mov.w r0,@(4,r1)
        mov.l #BBZWallFlags,r3
        mov #0,r0
        mov.l r0,@r3
        mov.l #LevelLayout,r1
        mov.l @r1,r0
        cmp/eq #4,r0
        bf DecodeWallFlagsReady
        mov.l #HudFrame,r1
        mov.w @(4,r1),r0
        extu.w r0,r4
        shlr8 r0
        shlr2 r0
        shlr2 r0
        shlr r0
        mov.l r0,@r3
        mov.w #$1FFF,r0
        and r4,r0
        mov.w r0,@(4,r1)
DecodeWallFlagsReady:
        mov.l #HudFrame,r1
        mov.b @(7,r1),r0
        tst #1,r0
        bf DecodeHudDebug
        mov.l @r1,r3
        mov r3,r0
        and #63,r0
        mov.b r0,@(14,r1)
        mov r3,r0
        shlr2 r0
        shlr2 r0
        shlr2 r0
        and #15,r0
        mov.b r0,@(13,r1)
        shlr8 r3
        shlr2 r3
        mov.l r3,@r1
        rts
        nop
DecodeHudDebug:
        extu.b r0,r0
        shlr r0
        mov.b r0,@(12,r1)
        mov.w @(2,r1),r0
        mov.w r0,@(10,r1)
        mov.w @r1,r0
        mov.w r0,@(2,r1)
        mov.l #PackedFrame,r3
        mov.w @(12,r3),r0
        mov.w #$3FFF,r4
        and r4,r0
        mov.w r0,@r1
        mov.w @(14,r3),r0
        mov.w #$FFF,r4
        and r4,r0
        mov.w r0,@(8,r1)
        rts
        nop
        lits

; Decode the single coherent packet into three poses and one shared camera.
DecodeFrame:
        mov.l #ActorScaleMode,r5
        mov #1,r0
        mov.l r0,@r5
        mov.l #ActorGrowth,r5
        mov #-1,r0
        mov.l r0,@r5
        mov.w @(2,r2),r0
        extu.w r0,r7
        shlr8 r0
        shlr2 r0
        shlr2 r0
        shlr r0
        and #7,r0
        mov r0,r4
        cmp/eq #6,r0
        bt DecodeSizeEnabled
        cmp/eq #7,r0
        bf DecodeGrowthReady
        mov.l #ActorScaleMode,r3
        mov #-1,r0
        mov.l r0,@r3
DecodeSizeEnabled:
        mov #4,r4
        mov.w @(8,r2),r0
        tst #128,r0
        mov #0,r0
        bt DecodeGrowthTarget
        mov #16,r0
DecodeGrowthTarget:
        mov.l r0,@r5
DecodeGrowthReady:
        mov.l #Command,r1
        mov #5,r3
        cmp/hs r3,r4
        bf DecodeLevel
        mov #0,r0
        mov.w r0,@r1
        mov r1,r2
        rts
        nop
DecodeLevel:
        sts.l pr,@-r15
        mov.w #$400,r3
        tst r4,r4
        bf DecodeLayout
        mov.w #$500,r3
DecodeLayout:
        mov.l #LevelLayout,r5
        mov.l r4,@r5
        mov.l #StageMaskSpace,r0
        mov.l #ActiveOcclusionLayout,r5
        mov.l r0,@r5
        mov r4,r0
        and #3,r0
        mov r0,r4
        shll2 r4
        shll r4
        mov.w @(12,r2),r0
        mov.w #$3FFF,r5
        and r0,r5
        mov r5,r0
        mov.w r0,@(12,r1)
        mov.w @(14,r2),r0
        mov.w #$FFF,r5
        and r0,r5
        mov r5,r0
        mov.w r0,@(14,r1)
        ; Sonic's original frame ID and horizontal flip.
        mov.w @r2,r0
        extu.w r0,r5
        and #127,r0
        tst r0,r0
        bt DecodeSonicFlags
        mov.w #$200,r6
        or r6,r0
DecodeSonicFlags:
        or r3,r0
        mov.w r0,@r1
        mov.w #$FF00,r6
        and r5,r6
        mov r5,r0
        shlr2 r0
        shlr2 r0
        shlr2 r0
        shlr r0
        and #1,r0
        or r0,r6
        mov r7,r0
        shlr8 r0
        shlr r0
        and #4,r0
        or r6,r0
        or r4,r0
        mov.w r0,@(2,r1)
        mov.w @(4,r2),r0
        extu.w r0,r8
        mov.w #511,r5
        and r5,r0
        add #-64,r0
        mov.w r0,@(4,r1)
        mov.w @(6,r2),r0
        extu.w r0,r9
        and r5,r0
        add #-64,r0
        mov.w r0,@(6,r1)
        ; Tails' body and tail share the same screen origin.
        mov r9,r10
        shlr8 r10
        shlr r10
        mov.w #$300,r0
        and r14,r0
        shlr r0
        or r0,r10
        add #-64,r10
        mov.w @(14,r2),r0
        extu.w r0,r11
        shlr8 r11
        shlr2 r11
        shlr2 r11
        mov.w #$3C00,r0
        and r14,r0
        shlr2 r0
        shlr2 r0
        shlr2 r0
        or r0,r11
        mov.w @(12,r2),r0
        extu.w r0,r0
        shlr8 r0
        and #128,r0
        shll r0
        or r0,r11
        add #-64,r11
        ; Unpack the 13-bit Tails body pose around the shared fields.
        mov.w #$7FF,r6
        and r7,r6
        mov.w #$1000,r0
        and r7,r0
        shlr r0
        or r0,r6
        mov.w #$8000,r0
        and r14,r0
        extu.w r0,r0
        shlr2 r0
        shlr r0
        or r6,r0
        mov r0,r7
        mov.w @(12,r2),r0
        shlr8 r0
        shlr2 r0
        shlr2 r0
        and #4,r0
        mov r0,r9 ; body priority is independent of rotation
        mov.l #TailsCommands,r5
        mov.w #$400,r0
        cmp/hs r0,r7
        bt DecodeTailsGait
        mov r7,r0
        and #255,r0
        bsr StoreTailsFlags
        nop
        mov r7,r0
        shlr8 r0
        and #3,r0
        or r9,r0
        bsr StoreTailsPose
        nop
        bra DecodeTail
        nop
DecodeTailsGait:
        sub r0,r7
        mov r7,r0
        shlr8 r0
        shlr r0
        mov.l #SuperGaitFrame,r6
        jsr @r6
        nop
        bra StoreTailsGait
        nop
DecodeTailsRun:
        add #$26,r0
StoreTailsGait:
        bsr StoreTailsFlags
        nop
        mov r7,r0
        and #1,r0
        or r9,r0
        mov r0,r9
        mov r7,r0
        shlr r0
        and #255,r0
        shll8 r0
        or r9,r0
        bsr StoreTailsControl
        nop
DecodeTail:
        add #8,r5
        mov r8,r0
        shlr8 r0
        shlr r0
        and #31,r0
        mov.l #TailFrameIDs,r6
        mov.b @(r0,r6),r0
        extu.b r0,r0
        bsr StoreTailsFlags
        nop
        mov r8,r0
        shlr8 r0
        shlr2 r0
        shlr2 r0
        shlr2 r0
        and #3,r0
        mov r0,r6
        mov r9,r0
        and #4,r0 ; the separate tails share their body's terrain priority
        or r6,r0
        bsr StoreTailsPose
        nop
        mov r1,r2
        lds.l @r15+,pr
        rts
        nop
StoreTailsFlags:
        tst r0,r0
        bt StoreTailsEmpty
        mov.w #$200,r6
        or r6,r0
StoreTailsEmpty:
        or r3,r0
        mov.w r0,@r5
        rts
        nop
StoreTailsPose:
        ; Move native Y flip out of the high-priority bit position.
        mov r0,r6
        and #5,r0
        mov r0,r12
        mov r6,r0
        tst #2,r0
        mov r12,r0
        bt StoreTailsControl
        or #32,r0
StoreTailsControl:
        or r4,r0
        mov.w r0,@(2,r5)
        mov r10,r0
        mov.w r0,@(4,r5)
        mov r11,r0
        mov.w r0,@(6,r5)
        rts
        nop
        lits

RestoreActors:
        sts.l pr,@-r15
        mov.l #DrawTarget,r1
        mov #0,r0
        mov.l r0,@r1
        bsr RestoreSonic
        nop
        mov.l #DrawTarget,r1
        mov #16,r0
        mov.l r0,@r1
        bsr RestoreSonic
        nop
        mov.l #DrawTarget,r1
        mov #32,r0
        mov.l r0,@r1
        bsr RestoreSonic
        nop
        lds.l @r15+,pr
        rts
        nop
        lits
DrawActors:
        sts.l pr,@-r15
        mov.l #Command,r1
        mov.l @r1,r0
        mov.l r0,@-r15
        mov.l @(4,r1),r0
        mov.l r0,@-r15
        mov.l #TailsCommands+8,r2
        bsr UsePose
        nop
        bsr DrawSonic
        nop
        mov.l #DrawTarget,r1
        mov #16,r0
        mov.l r0,@r1
        mov.l #TailsCommands,r2
        bsr UsePose
        nop
        bsr DrawSonic
        nop
        mov.l #DrawTarget,r1
        mov #0,r0
        mov.l r0,@r1
        mov.l #Command,r1
        mov.l @r15+,r0
        mov.l r0,@(4,r1)
        mov.l @r15+,r0
        mov.l r0,@r1
        bsr DrawSonic
        nop
        lds.l @r15+,pr
        rts
        nop
UsePose:
        mov.l #Command,r1
        mov.l @r2+,r0
        mov.l r0,@r1
        mov.l @r2,r0
        mov.l r0,@(4,r1)
        rts
        nop
        lits

; Reinitialize only when a bank changes between the TTZ texture and transparency.
PrepareBuffer:
        mov.l #Banks,r4
        mov r13,r0
        shll2 r0
        shll2 r0
        shll2 r0
        add r0,r4
        mov.l #Command,r1
        mov.w @r1,r0
        mov.w #$100,r1
        and r1,r0
        mov.l #ObjectArtBank,r1
        mov.l @r1,r1
        mov #4,r5
        cmp/hs r5,r1
        bf BufferKeyReady
        mov.l #StageFrame,r1
        mov.l @r1,r0
        shlr16 r0
        shlr8 r0
        shlr2 r0
        shlr2 r0
        and #3,r0
        add #2,r0
        ; Resident backdrop banks share time IDs but contain different pixels.
        ; A bank transition must clear both buffers, including RLE load scratch.
        mov.l #ObjectArtBank,r1
        mov.l @r1,r1
        shll2 r1
        shll r1
        add r1,r0
BufferKeyReady:
        mov.l @r4,r1
        cmp/eq r0,r1
        bt BufferReady
        mov.l r0,@r4
        mov #0,r1
        mov.l r1,@(12,r4)
        mov.l r1,@(28,r4)
        mov.l r1,@(44,r4)
        mov.l #BGTexture,r1
        mov.l #$24000200,r2
        mov.l #30720,r3
        mov.l #ObjectArtBank,r5
        mov.l @r5,r5
        mov #4,r6
        cmp/hs r6,r5
        bf BufferOrdinaryInit
        mov.w #240,r3
        mov.w #512,r7
        mov #1,r5
        mov.l #MMGradientDispatch,r0
        jmp @r0
        nop
BufferOrdinaryInit:
        tst r0,r0
        bt ClearBuffer
CopyBuffer:
        mov.w #240,r3
CopyTextureRow:
        mov #3,r5
CopyTexturePeriod:
        mov r1,r4
        mov #48,r6
        mov #1,r0
        cmp/eq r0,r5
        bf CopyTexturePixel
        mov #32,r6
CopyTexturePixel:
        mov.l @r4+,r0
        mov.l r0,@r2
        add #4,r2
        dt r6
        bf CopyTexturePixel
        dt r5
        bf CopyTexturePeriod
        add #96,r1
        add #96,r1
        dt r3
        bf CopyTextureRow
        bra BufferReady
        nop
ClearBuffer:
        mov #0,r0
ClearBufferLoop:
        mov.l r0,@r2
        add #4,r2
        dt r3
        bf ClearBufferLoop
BufferReady:
        rts
        nop
        lits

; Restore only the area occupied by the previous sprite in this bank.
RestoreSonic:
        mov.l #Banks,r4
        mov r13,r0
        shll2 r0
        shll2 r0
        shll2 r0
        add r0,r4
        mov.l #DrawTarget,r0
        mov.l @r0,r0
        add r0,r4
RestoreRect:
        mov.l @(12,r4),r0
        tst r0,r0
        bf RestoreHasRect
RestoreEmpty:
        rts
        nop
RestoreHasRect:
        swap.w r0,r7
        extu.w r7,r7 ; dirty width
        extu.w r0,r3 ; dirty height
        mov #0,r0
        mov.l r0,@(12,r4)
        mov.l @(4,r4),r5
        mov.l @(8,r4),r6
        add r5,r7
        mov.w #512,r0
        cmp/gt r0,r7
        bf RestoreXEnd
        mov r0,r7
RestoreXEnd:
        cmp/pz r5
        bt RestoreXStart
        mov #0,r5
RestoreXStart:
        ; Restore aligned pixel groups through the normal framebuffer window.
        ; Zero-valued byte stores are ignored by the 32X VDP.
        mov #-4,r0
        and r0,r5
        add #3,r7
        and r0,r7
        sub r5,r7
        cmp/pl r7
        bf RestoreEmpty
        add r6,r3
        mov.w #240,r0
        cmp/gt r0,r3
        bf RestoreYEnd
        mov r0,r3
RestoreYEnd:
        cmp/pz r6
        bt RestoreYStart
        mov #0,r6
RestoreYStart:
        sub r6,r3
        cmp/pl r3
        bf RestoreEmpty
        mov r6,r0
        shll8 r0
        shll r0
        add r5,r0
        mov.l #$24000200,r2
        add r0,r2
        mov.l #Command,r1
        mov.w @r1,r0
        mov.w #$100,r4
        tst r0,r4
        bt RestoreZeroStart
        ; One 192-pixel texture period is stored per row in SDRAM.
        mov.w #192,r0
RestoreModulo:
        cmp/hs r0,r5
        bf RestoreSource
        sub r0,r5
        bra RestoreModulo
        nop
RestoreSource:
        mov r6,r0
        shll2 r0
        shll2 r0
        shll2 r0
        mov r0,r6
        shll r0
        add r6,r0
        mov.l #BGTexture,r6
        add r0,r6
        mov r6,r4
        add #96,r4
        add #96,r4
        add r5,r6
        mov r6,r0
        add r7,r0
        cmp/hi r4,r0
        bf RestoreTextureNoWrap
RestoreTextureRow:
        mov r6,r1
        mov r7,r5
        shlr2 r5
RestoreTexturePixel:
        mov #4,r0
        cmp/hs r0,r5
        bf RestoreTextureSingle
        mov r1,r0
        add #16,r0
        cmp/hi r4,r0
        bt RestoreTextureSingle
        mov.l @r1+,r0
        mov.l r0,@r2
        mov.l @r1+,r0
        mov.l r0,@(4,r2)
        mov.l @r1+,r0
        mov.l r0,@(8,r2)
        mov.l @r1+,r0
        mov.l r0,@(12,r2)
        add #16,r2
        add #-3,r5
        bra RestoreTextureWrap
        nop
RestoreTextureSingle:
        mov.l @r1+,r0
        mov.l r0,@r2
        add #4,r2
RestoreTextureWrap:
        cmp/hs r4,r1
        bf RestoreTextureCount
        add #-96,r1
        add #-96,r1
RestoreTextureCount:
        dt r5
        bf RestoreTexturePixel
        mov.w #512,r0
        sub r7,r0
        add r0,r2
        mov.w #192,r0
        add r0,r6
        add r0,r4
        dt r3
        bf RestoreTextureRow
        bra RestoreDone
        nop
; Horizontal source offset repeats on each 192-byte row. Whole rectangles
; proven not to wrap need no per-group source-boundary checks.
RestoreTextureNoWrap:
        mov.w #512,r4
        sub r7,r4
        mov r7,r0
        shlr2 r0
        and #3,r0
        shlr2 r7
        shlr2 r7
        shll16 r7
        or r0,r7
RestoreTextureNoWrapRow:
        mov r6,r1
        swap.w r7,r5
        extu.w r5,r5
        tst r5,r5
        bt RestoreTextureNoWrapTail
RestoreTextureNoWrapGroup:
        mov.l @r1+,r0
        mov.l r0,@r2
        mov.l @r1+,r0
        mov.l r0,@(4,r2)
        mov.l @r1+,r0
        mov.l r0,@(8,r2)
        mov.l @r1+,r0
        mov.l r0,@(12,r2)
        add #16,r2
        dt r5
        bf RestoreTextureNoWrapGroup
RestoreTextureNoWrapTail:
        extu.w r7,r5
        tst r5,r5
        bt RestoreTextureNoWrapNext
RestoreTextureNoWrapWord:
        mov.l @r1+,r0
        mov.l r0,@r2
        add #4,r2
        dt r5
        bf RestoreTextureNoWrapWord
RestoreTextureNoWrapNext:
        mov.w #192,r0
        add r0,r6
        add r4,r2
        dt r3
        bf RestoreTextureNoWrapRow
        bra RestoreDone
        nop
RestoreZeroStart:
        mov.l #ObjectArtBank,r1
        mov.l @r1,r0
        mov #4,r1
        cmp/hs r1,r0
        bf RestoreOrdinaryZero
        mov.l #MMGradientRestore,r0
        jmp @r0
        nop
RestoreOrdinaryZero:
        mov.l #$20000000+AutoClearMode,r1
        mov.l @r1,r0
        tst r0,r0
        bt RestoreCpuZero
        mov #64,r0
        cmp/hs r0,r7
        bf RestoreCpuZero
        mov.l #HardwareClearRect,r0
        jmp @r0
        nop
RestoreCpuZero:
        mov r7,r6
        shlr2 r6
        shlr2 r6
        mov r7,r0
        shlr2 r0
        and #3,r0
        mov r0,r1
RestoreZeroRow:
        mov r6,r5
        mov #0,r0
        tst r5,r5
        bt RestoreZeroTail
RestoreZeroGroup:
        mov.l r0,@r2
        mov.l r0,@(4,r2)
        mov.l r0,@(8,r2)
        mov.l r0,@(12,r2)
        add #16,r2
        dt r5
        bf RestoreZeroGroup
RestoreZeroTail:
        mov r1,r5
        tst r5,r5
        bt RestoreZeroNext
RestoreZeroPixel:
        mov.l r0,@r2
        add #4,r2
        dt r5
        bf RestoreZeroPixel
RestoreZeroNext:
        mov.w #512,r0
        sub r7,r0
        add r0,r2
        dt r3
        bf RestoreZeroRow
RestoreDone:
        rts
        nop
        lits

; The HUD occupies three screen strips. Restore their previous positions
; before drawing actors, since parallax may have moved in this bank.
RestoreHud:
        sts.l pr,@-r15
        mov.l #$20000000+HudCounterMask,r1
        mov #15,r0
        mov.l r0,@r1
        mov.l #$20000000+HudReuse,r1
        mov #0,r0
        mov.l r0,@r1
        bsr HudBank
        nop
        mov.l @(12,r4),r0
        tst r0,r0
        bt RestoreFullHud
        bsr HudState
        nop
        mov.l @(48,r4),r1
        cmp/eq r0,r1
        if HudWarningReuseMask
        bt HudRestoreStateReady
        xor r0,r1
        mov #(-1-HudWarningReuseMask),r0
        tst r0,r1
        bf RestoreFullHud
        mov #1,r0
        mov.l r0,@(52,r4)
        else
        bf RestoreFullHud
        endc
HudRestoreStateReady:
        mov.l #$20000000+CameraOffset,r1
        mov.l @r1,r0
        mov #-2,r2
        and r2,r0
        add #16,r0
        mov.l @(4,r4),r2
        cmp/eq r0,r2
        bf RestoreFullHud
        mov.l @(4,r1),r0
        add #8,r0
        mov.l @(8,r4),r2
        cmp/eq r0,r2
        bf RestoreFullHud
        mov.l @(52,r4),r0
        tst r0,r0
        bf RestoreHudDigits
        mov.l @r1,r0
        tst #3,r0
        bf RestoreHudDigits
        bsr HudActorOverlap
        nop
        xor #1,r0
        mov.l #$20000000+HudReuse,r1
        mov.l r0,@r1
RestoreHudDigits:
        mov.l #$20000000+HudReuse,r1
        mov.l @r1,r0
        tst r0,r0
        bt HudOldObjectsChecked
        mov.l #HudObjectsOverlap,r0
        jsr @r0
        nop
        xor #1,r0
        mov.l #$20000000+HudReuse,r1
        mov.l r0,@r1
HudOldObjectsChecked:
        bsr RestoreHudCounters
        nop
        lds.l @r15+,pr
        rts
        nop
RestoreFullHud:
        mov.l r4,@-r15
        bsr RestoreRect
        nop
        mov.l @r15+,r4
        add #16,r4
        mov.l r4,@-r15
        bsr RestoreRect
        nop
        mov.l @r15+,r4
        bsr RestoreRect
        add #16,r4
        lds.l @r15+,pr
        rts
        nop
; Reuse stationary label pixels. Only digit rectangles need erasing when
; the camera alignment, warning colors and character icon are unchanged.
RestoreHudCounters:
        sts.l pr,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        mov.l r11,@-r15
        mov.l r12,@-r15
        mov.l @(4,r4),r8
        mov.l @(8,r4),r9
        mov.l #PrepareHudCounterMask,r0
        jsr @r0
        nop
HudCounterMaskReady:
        mov.l #HudCounterRects,r10
        mov #4,r11
        mov.l #$20000000+HudDirty,r12
RestoreHudCounter:
        mov #4,r0
        sub r11,r0
        mov.l #HudCounterBits,r1
        mov.b @(r0,r1),r0
        mov.l #$20000000+HudCounterMask,r1
        mov.l @r1,r1
        tst r1,r0
        bt HudSkipCounterRestore
        mov r12,r4
        mov.w @r10+,r0
        add r8,r0
        mov.l r0,@(4,r4)
        mov.w @r10+,r0
        add r9,r0
        mov.l r0,@(8,r4)
        mov.l @r10+,r0
        mov.l r0,@(12,r4)
        mov r11,r0
        cmp/eq #4,r0
        bf HudCounterRectReady
        mov r1,r0
        tst #16,r0
        bt HudCounterRectReady
        mov.l @(4,r4),r0
        add #32,r0
        mov.l r0,@(4,r4)
        mov.l #$00280010,r0
        mov.l r0,@(12,r4)
HudCounterRectReady:
        bsr RestoreRect
        nop
        bra HudCounterRestoreNext
        nop
HudSkipCounterRestore:
        add #8,r10
HudCounterRestoreNext:
        dt r11
        bf RestoreHudCounter
        mov.l @r15+,r12
        mov.l @r15+,r11
        mov.l @r15+,r10
        mov.l @r15+,r9
        mov.l @r15+,r8
        lds.l @r15+,pr
        rts
        nop
HudState:
        mov r14,r0
        and #$F0,r0
        mov r0,r2
        mov.l #$20000000+HudFrame,r1
        mov.b @(7,r1),r0
        and #1,r0
        shll8 r0
        shll r0
        or r0,r2
        mov.b @(15,r1),r0
        shll8 r0
        shll2 r0
        or r0,r2
        mov.l #$20000000+Command,r1
        mov.w @r1,r0
        mov.w #$100,r3
        and r3,r0
        or r0,r2
        mov.l #$20000000+CameraOffset,r1
        mov.l @r1,r0
        and #1,r0
        shll8 r0
        shll2 r0
        rts
        or r2,r0
        lits
        cnop 0,4
HudCounterRects:
        dc.w 40,0,72,16
        dc.w 40,16,36,16
        dc.w 48,32,28,16
        dc.w 32,200,20,8

; Conservative overlap with either HUD strip, using each actor's dirty box.
; Check both the old and new boxes before reusing fixed label pixels.
HudActorOverlap:
        mov.l @(4,r4),r7
        mov.l @(8,r4),r2
        mov.l #$20000000+Banks,r5
        mov r13,r0
        shll2 r0
        shll2 r0
        shll2 r0
        add r0,r5
        mov #3,r6
HudActorBox:
        mov.l @(12,r5),r0
        tst r0,r0
        bt HudActorNext
        swap.w r0,r1
        extu.w r1,r1
        mov.l @(4,r5),r0
        add r0,r1
        cmp/gt r7,r1
        bf HudActorNext
        mov r7,r3
        add #44,r3
        cmp/ge r3,r0
        bt HudActorNext
        mov.l @(12,r5),r1
        extu.w r1,r1
        mov.l @(8,r5),r0
        add r0,r1
        cmp/gt r2,r1
        bf HudActorNext
        mov r2,r3
        add #104,r3
        add #104,r3
        cmp/ge r3,r0
        bt HudActorNext
        mov r2,r3
        add #48,r3
        cmp/gt r0,r3
        bt HudActorHit
        add #96,r3
        add #48,r3
        cmp/gt r3,r1
        bt HudActorHit
HudActorNext:
        add #16,r5
        dt r6
        bf HudActorBox
        rts
        mov #0,r0
HudActorHit:
        rts
        mov #1,r0
        lits
HudBank:
        mov.l #$20000000+HudBanks,r4
        mov r13,r0
        shll2 r0
        shll2 r0
        shll2 r0
        rts
        add r0,r4

DrawHud:
        mov r14,r0
        tst #$10,r0
        bf HudBegin
        rts
        nop
HudBegin:
        sts.l pr,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        bsr HudBank
        nop
        bsr HudState
        nop
        mov.l r0,@(48,r4)
        mov #0,r0
        mov.l r0,@(52,r4)
        mov.l #$20000000+CameraOffset,r1
        mov.l @r1,r2
        mov.l @(4,r1),r3
        mov r2,r0
        and #1,r0
        mov #0,r11
        tst r0,r0
        bt HudAligned
        mov.w #704,r11
        add #-1,r2
HudAligned:
        add #16,r2
        add #8,r3
        mov.l r2,@(4,r4)
        mov.l r3,@(8,r4)
        mov.l #$00700010,r0
        mov.l r0,@(12,r4)
        mov r3,r0
        add #16,r0
        mov.l r2,@(20,r4)
        mov.l r0,@(24,r4)
        mov.l #$004C0020,r0
        mov.l r0,@(28,r4)
        add #16,r4
        mov.w #192,r0
        add r3,r0
        mov.l r2,@(20,r4)
        mov.l r0,@(24,r4)
        mov.l #$00440010,r0
        mov.l r0,@(28,r4)
        mov.l #$24020200,r10
        add r2,r10
        shll8 r3
        shll r3
        add r3,r10
        mov r10,r12
        mov.l #$20000000+HudOrigin,r0
        mov.l r10,@r0
        mov.l #$20000000+HudReuse,r1
        mov.l @r1,r0
        tst r0,r0
        bt HudDrawLabels
        add #-16,r4
        bsr HudActorOverlap
        nop
        tst r0,r0
        bf HudDrawLabels
        bra HudDrawNumbers
        nop
HudDrawLabels:
        mov.l #$20000000+HudCounterMask,r1
        mov #15,r0
        mov.l r0,@r1
        bsr BlitHud
        mov #0,r0
        mov.l #$20000000+Command,r1
        mov.w @r1,r0
        mov.w #$100,r1
        tst r1,r0
        mov #3,r7
        bt HudZoneReady
        mov #5,r7
HudZoneReady:
        mov r14,r0
        tst #$40,r0
        mov #1,r0
        bt HudTimeReady
        mov r7,r0
HudTimeReady:
        bsr BlitHud
        nop
        mov.l #$20000000+HudFrame,r1
        mov.b @(15,r1),r0
        tst #2,r0
        bt HudOrdinaryRingsLabel
        mov.l #$4000,r0
        bsr HudAt
        nop
        mov #43,r6
HudBlueRingsCell:
        bsr BlitHudGlyph
        mov r6,r0
        add #8,r10
        add #1,r6
        mov r6,r0
        cmp/eq #49,r0
        bf HudBlueRingsCell
        bra HudRingsLabelDone
        nop
HudOrdinaryRingsLabel:
        mov r14,r0
        tst #$20,r0
        mov #2,r0
        bt HudRingsReady
        mov r7,r0
        add #1,r0
HudRingsReady:
        bsr BlitHud
        nop
HudRingsLabelDone:
        mov.l #$18000,r10
        add r12,r10
        mov r14,r0
        tst #$80,r0
        mov #7,r0
        bt HudLivesReady
        mov #8,r0
HudLivesReady:
        bsr BlitHud
        nop
HudDrawNumbers:
        bsr DrawHudCounters
        nop
        mov.l @r15+,r9
        mov.l @r15+,r8
        lds.l @r15+,pr
        rts
        nop

; Overwrite-window writes leave zero pixels transparent. Green Hill and
; aligned parallax positions can write four pixels at once.
BlitHud:
        mov.l #HudOffsets,r1
        shll r0
        mov.w @(r0,r1),r0
        mov.l #HudPixels,r1
        add r0,r1
        add r11,r1
        mov #16,r3
        mov.w #468,r5
        mov r10,r2
        mov r2,r0
        tst #2,r0
        bf BlitHudRow
        mov.w #512,r4
BlitHudLongRow:
        mov.l @r1+,r0
        mov.l r0,@r2
        mov.l @r1+,r0
        mov.l r0,@(4,r2)
        mov.l @r1+,r0
        mov.l r0,@(8,r2)
        mov.l @r1+,r0
        mov.l r0,@(12,r2)
        mov.l @r1+,r0
        mov.l r0,@(16,r2)
        mov.l @r1+,r0
        mov.l r0,@(20,r2)
        mov.l @r1+,r0
        mov.l r0,@(24,r2)
        mov.l @r1+,r0
        mov.l r0,@(28,r2)
        mov.l @r1+,r0
        mov.l r0,@(32,r2)
        mov.l @r1+,r0
        mov.l r0,@(36,r2)
        mov.l @r1+,r0
        mov.l r0,@(40,r2)
        dt r3
        bf/s BlitHudLongRow
        add r4,r2
        rts
        mov r2,r10
BlitHudRow:
        mov #7,r6
BlitHudWords:
        mov.w @r1+,r0
        mov.w r0,@r2
        mov.w @r1+,r0
        mov.w r0,@(2,r2)
        mov.w @r1+,r0
        mov.w r0,@(4,r2)
        dt r6
        bf/s BlitHudWords
        add #6,r2
        mov.w @r1+,r0
        mov.w r0,@r2
        add #2,r2
        dt r3
        bf/s BlitHudRow
        add r5,r2
        rts
        mov r2,r10
        lits

; Counter values come from the same coherent snapshot as the actor poses.
; The internal score is in tens, with a fixed zero appended on screen.
DrawHudCounters:
        sts.l pr,@-r15
        mov.l #$20000000+HudCounterMask,r0
        mov.l @r0,r0
        tst #1,r0
        bt HudTimeCounter
        mov.l #$20000000+HudFrame,r1
        mov.b @(7,r1),r0
        tst #1,r0
        bf HudDebugCounters
        bsr HudAt
        mov #40,r0
        mov.l #$20000000+HudFrame,r1
        mov.l @r1,r0
        mov #6,r1
        bsr HudDecimal
        mov #0,r3
        bsr BlitHudGlyph
        mov #0,r0
        bra HudTimeCounter
        nop
HudDebugCounters:
        mov.l #$20000000+HudCounterMask,r1
        mov.l @r1,r0
        tst #16,r0
        bf HudDebugYOnly
        bsr HudAt
        mov #40,r0
        mov.l #$20000000+HudFrame,r1
        mov.w @(2,r1),r0
        bsr HudHex
        nop
        mov.l #$20000000+HudFrame,r1
        mov.w @(10,r1),r0
        bsr HudHex
        nop
        mov.w #$1028,r0
        bsr HudAt
        nop
        mov.l #$20000000+HudFrame,r1
        mov.w @r1,r0
        bsr HudHex
        nop
        mov.l #$20000000+HudFrame,r1
        mov.w @(8,r1),r0
        bsr HudHex
        nop
        bra HudTimeCounter
        nop
HudDebugYOnly:
        bsr HudAt
        mov #72,r0
        mov.l #$20000000+HudFrame,r1
        mov.w @(10,r1),r0
        bsr HudHex
        nop
        mov.w #$1048,r0
        bsr HudAt
        nop
        mov.l #$20000000+HudFrame,r1
        mov.w @(8,r1),r0
        bsr HudHex
        nop
HudTimeCounter:
        mov.l #$20000000+HudCounterMask,r0
        mov.l @r0,r0
        tst #2,r0
        bt HudRingCounter
        mov.w #$2028,r0
        bsr HudAt
        nop
        mov.l #$20000000+HudFrame,r1
        mov.b @(13,r1),r0
        extu.b r0,r2
        mov.b @(7,r1),r0
        tst #1,r0
        mov r2,r0
        bt HudMinuteReady
        mov #0,r0
HudMinuteReady:
        mov #1,r1
        bsr HudDecimal
        mov #0,r3
        bsr BlitHudGlyph
        mov #10,r0
        add #8,r10
        mov.l #$20000000+HudFrame,r1
        mov.b @(14,r1),r0
        mov r0,r2
        mov.b @(7,r1),r0
        tst #1,r0
        mov r2,r0
        bt HudSecondsReady
        mov.b @(12,r1),r0
HudSecondsReady:
        extu.b r0,r0
        mov #2,r1
        mov.w #256,r3
        bsr HudDecimal
        nop
HudRingCounter:
        mov.l #$20000000+HudCounterMask,r0
        mov.l @r0,r0
        tst #4,r0
        bt HudLifeCounter
        mov.w #$4030,r0
        bsr HudAt
        nop
        mov.l #$20000000+HudFrame,r1
        mov.w @(4,r1),r0
        extu.w r0,r0
        mov #3,r1
        bsr HudDecimal
        mov #0,r3
HudLifeCounter:
        mov.l #$20000000+HudCounterMask,r0
        mov.l @r0,r0
        tst #8,r0
        bt HudCountersDone
        mov.l #$18028,r0
        bsr HudAt
        nop
        mov r14,r0
        tst #$80,r0
        mov #37,r6
        bt HudNameReady
        mov #39,r6
HudNameReady:
        bsr BlitHudGlyph
        mov r6,r0
        add #8,r10
        mov r6,r0
        bsr BlitHudGlyph
        add #1,r0
        mov r6,r0
        shlr r0
        add #23,r0
        bsr BlitHudGlyph
        add #8,r10
        mov.l #$19020,r0
        bsr HudAt
        nop
        mov.l #$20000000+HudFrame,r1
        mov.b @(6,r1),r0
        extu.b r0,r0
        mov #2,r1
        bsr HudDecimal
        mov #11,r3
HudCountersDone:
        mov.l #RememberHudCounters,r0
        jsr @r0
        nop
        lds.l @r15+,pr
        rts
        nop
HudAt:
        mov.l #$20000000+HudOrigin,r1
        mov.l @r1,r10
        add r0,r10
        tst r11,r11
        bt HudAtDone
        add #1,r10
HudAtDone:
        rts
        nop
        lits

; r0 value, r1 width, r3 font (0 big, 11 small), plus 256 for leading zeros.
HudDecimal:
        sts.l pr,@-r15
        mov r0,r6
        mov r1,r8
        mov r3,r9
        mov.l #HudPowersEnd,r7
        shll2 r1
        sub r1,r7
HudDecimalDigit:
        mov.l @r7+,r4
        mov #0,r3
HudSubtract:
        cmp/hs r4,r6
        bf HudDigitReady
        sub r4,r6
        bra HudSubtract
        add #1,r3
HudDigitReady:
        tst r3,r3
        bt HudLeading
        mov.w #256,r0
        or r0,r9
HudLeading:
        mov.w #256,r0
        tst r0,r9
        bf HudDrawDigit
        mov #1,r0
        cmp/eq r8,r0
        bf HudNextDigit
HudDrawDigit:
        mov r9,r0
        and #255,r0
        bsr BlitHudGlyph
        add r3,r0
HudNextDigit:
        dt r8
        bf/s HudDecimalDigit
        add #8,r10
        lds.l @r15+,pr
        rts
        nop
HudHex:
        sts.l pr,@-r15
        extu.w r0,r6
        shll16 r6
        mov #4,r8
HudHexDigit:
        rotl r6
        rotl r6
        rotl r6
        rotl r6
        mov r6,r0
        and #15,r0
        bsr BlitHudGlyph
        add #21,r0
        dt r8
        bf/s HudHexDigit
        add #8,r10
        lds.l @r15+,pr
        rts
        nop
        lits
        cnop 0,4

HudPowers:
        dc.l 100000,10000,1000,100,10,1
HudPowersEnd:

; Eight pixels per glyph row. No framebuffer reads are required.
BlitHudGlyph:
        shll2 r0
        mov.l #HudGlyphs,r1
        add r0,r1
        mov.w @r1+,r0
        mov.w @r1,r3
        mov.l #HudGlyphPixels,r1
        add r0,r1
        mov r10,r2
        mov r2,r0
        tst #1,r0
        bf HudGlyphByteRow
        tst #2,r0
        bf HudGlyphWordRow
        mov.w #512,r5
        shlr2 r3
HudGlyphLongRow:
        mov.l @r1+,r0
        mov.l r0,@r2
        mov.l @r1+,r0
        mov.l r0,@(4,r2)
        add r5,r2
        mov.l @r1+,r0
        mov.l r0,@r2
        mov.l @r1+,r0
        mov.l r0,@(4,r2)
        add r5,r2
        mov.l @r1+,r0
        mov.l r0,@r2
        mov.l @r1+,r0
        mov.l r0,@(4,r2)
        add r5,r2
        mov.l @r1+,r0
        mov.l r0,@r2
        mov.l @r1+,r0
        mov.l r0,@(4,r2)
        dt r3
        bf/s HudGlyphLongRow
        add r5,r2
        rts
        nop
HudGlyphWordRow:
        mov.w @r1+,r0
        mov.w r0,@r2
        mov.w @r1+,r0
        mov.w r0,@(2,r2)
        mov.w @r1+,r0
        mov.w r0,@(4,r2)
        mov.w @r1+,r0
        mov.w r0,@(6,r2)
        mov.w #512,r5
        dt r3
        bf/s HudGlyphWordRow
        add r5,r2
        rts
        nop
HudGlyphByteRow:
        ; Odd parallax positions still use the exact screen pixel origin.
        ; Unroll the short row: debug coordinates redraw sixteen glyphs,
        ; making a per-pixel branch costly during a full lost-ring burst.
        rept 7
        mov.b @r1+,r0
        mov.b r0,@r2
        add #1,r2
        endr
        mov.b @r1+,r0
        mov.b r0,@r2
        mov.w #505,r5
        dt r3
        bf/s HudGlyphByteRow
        add r5,r2
        rts
        nop
        lits

; Sprite drawing is inverse mapped in Q8 fixed point, around its original origin.
DrawSonic:
        sts.l pr,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        mov.l r11,@-r15
        mov.l r12,@-r15
        mov.l r13,@-r15
        mov.l r14,@-r15
        mov.l #Command,r1
        mov.w @r1,r0
        mov.w #$200,r2
        tst r2,r0
        bt DrawEarlyExit
        and #255,r0
        mov.l #DrawTarget,r2
        mov.l @r2,r2
        tst r2,r2
        bf SelectTails
        mov #94,r2
        cmp/hs r2,r0
        bt DrawEarlyExit
        mov r0,r7
        shll2 r0
        shll2 r0
        mov.l #SonicFrames,r2
        add r0,r2
        mov.l #DrawWork,r6
        mov r7,r0
        and #SonicCacheMask,r0
        mov r0,r1
        shll2 r1
        mov.l #SonicCacheID,r9
        add r1,r9
        shll r0
        mov.l #SonicCacheOffsets,r1
        mov.w @(r0,r1),r0
        extu.w r0,r0
        mov.l #SonicCache,r8
        add r0,r8
        mov.w @(4,r2),r0
        and #1,r0
        add r0,r8
        mov.l r8,@r6
        mov.l @r9,r0
        extu.w r0,r0
        cmp/eq r7,r0
        bt SonicCacheReady
        mov.l r7,@r9
        mov.l #UnpackSonic,r0
        jsr @r0
        nop
SonicCacheReady:
        mov.l #WaterActive,r1
        mov.l @r1,r1
        tst r1,r1
        bt SonicCacheReadyWaterDone
        mov #0,r0
        jsr @r1
        nop
SonicCacheReadyWaterDone:
        mov.l #Command,r1
        bra FrameSelected
        nop
DrawEarlyExit:
        bra DrawDone
        nop
        lits
SelectTails:
        mov #69,r3
        shll r3
        add #1,r3
        cmp/hs r3,r0
        bt DrawEarlyExit
        mov r0,r7
        shll2 r0
        shll2 r0
        mov.l #TailsFrames,r3
        add r0,r3
        mov.l #DrawTarget,r0
        mov.l @r0,r0
        cmp/eq #32,r0
        bt SelectTailEffectCache
        mov r7,r0
        and #TailsCacheMask,r0
        mov r0,r1
        shll2 r1
        mov.l #TailsCacheIDs,r9
        add r1,r9
        shll r0
        mov.l #TailsCacheOffsets,r1
        mov.w @(r0,r1),r0
        extu.w r0,r0
        mov.l #TailsCache,r8
        bra TailsCacheAddressReady
        add r0,r8
SelectTailEffectCache:
        mov r7,r0
        and #3,r0
        mov r0,r1
        shll2 r1
        mov.l #TailEffectIDs,r9
        add r1,r9
        mov.w #424,r1
        mulu.w r1,r0
        sts macl,r0
        mov.l #TailEffectCache,r8
        add r0,r8
TailsCacheAddressReady:
        mov r3,r2
        mov.w @(4,r2),r0
        and #1,r0
        add r0,r8
        mov.l #DrawWork,r6
        mov.l r8,@r6
        mov.l @r9,r0
        extu.w r0,r0
        cmp/eq r7,r0
        bt TailsCacheReady
        mov.l r7,@r9
        bsr UnpackTails
        nop
TailsCacheReady:
        mov.l #WaterActive,r1
        mov.l @r1,r1
        tst r1,r1
        bt TailsCacheReadyWaterDone
        mov.l #DrawTarget,r0
        mov.l @r0,r0
        jsr @r1
        nop
TailsCacheReadyWaterDone:
        mov.l #Command,r1
FrameSelected:
        ; Flat normal-size poses never sample the inverse-mapping row table.
        mov.w @(2,r1),r0
        extu.w r0,r0
        shlr8 r0
        tst r0,r0
        bf ActorNeedsRows
        mov.l #ActorGrowth,r0
        mov.l @r0,r0
        cmp/pz r0
        bf ActorRowsReady
ActorNeedsRows:
        mov.l #ActorRows,r3
        mov.w @(8,r2),r0
        mov r0,r4
        mov.w @(10,r2),r0
        mov r0,r5
        mov.l @r6,r0
        tst r5,r5
        bt ActorRowsReady
ActorRowsBuild:
        mov.l r0,@r3
        add #4,r3
        add r4,r0
        dt r5
        bf ActorRowsBuild
ActorRowsReady:
        mov.w @(8,r2),r0
        extu.w r0,r0
        mov.l r0,@(4,r6)
        tst r0,r0
        bt DrawDoneNear
        mov.w @(10,r2),r0
        extu.w r0,r0
        mov.l r0,@(8,r6)
        mov #0,r0
        mov.l r0,@(60,r6)
        mov.l #ActorGrowth,r3
        mov.l @r3,r3
        cmp/pz r3
        bf GrowthReady
        mov.l #DrawTarget,r0
        mov.l @r0,r0
        cmp/eq r3,r0
        bt GrowthEnabled
        cmp/eq #32,r0
        bf GrowthReady
        mov r3,r0
        cmp/eq #16,r0
        bf GrowthReady
GrowthEnabled:
        mov.l #ActorScaleMode,r0
        mov.l @r0,r0
        mov.l r0,@(60,r6)
GrowthReady:
        mov.w @(2,r1),r0
        extu.w r0,r0
        shlr8 r0
        shll r0
        mov.l #Sine,r3
        add r0,r3
        mov.w @r3,r4
        mov #64,r0
        shll r0
        add r0,r3
        mov.l #SineEnd,r5
        cmp/hs r5,r3
        bf CosReady
        mov #2,r0
        shll8 r0
        sub r0,r3
CosReady:
        mov.w @r3,r5
        mov.l @(60,r6),r0
        tst r0,r0
        bt GrowthCosReady
        cmp/pz r0
        bt GrowthDouble
        shll r4
        shll r5
        bra GrowthCosReady
        nop
GrowthDouble:
        shar r4
        shar r5
GrowthCosReady:
        mov r5,r11
        mov r4,r12
        neg r12,r12
        mov r4,r7
        mov.w @(2,r1),r0
        tst #1,r0
        bt FacingReady
        neg r11,r11
        neg r7,r7
FacingReady:
        mov.l @(60,r6),r0
        tst r0,r0
        bt GrowthFacingReady
        mov.w @(2,r1),r0
        tst #32,r0
        bt GrowthFacingReady
        neg r12,r12
        neg r5,r5
GrowthFacingReady:
        mov.l r11,@(20,r6)
        mov.l r7,@(28,r6)
        mov.l r5,@(32,r6)
        bra DrawSetup
        nop
DrawDoneNear:
        bra DrawDone
        nop
DrawSetup:
        mov.l r2,@(56,r6) ; frame descriptor, used for the flat-frame bounds
        mov.w @(2,r1),r0
        extu.w r0,r0
        shlr8 r0
        tst r0,r0
        bf RotationBoundsStart
        mov.l @(60,r6),r3
        tst r3,r3
        bt FlatBounds
RotationBoundsStart:
        mov.l #ComputeRotationBounds,r3
        jsr @r3
        nop
        mov.l @(60,r6),r0
        tst r0,r0
        bt GrowthBoundsReady
        mov.w @(2,r1),r0
        tst #32,r0
        bt GrowthScaleBounds
        mov.l @(24,r6),r0
        neg r0,r0
        mov.l @(36,r6),r3
        sub r3,r0
        mov.l r0,@(24,r6)
GrowthScaleBounds:
        mov.l @(60,r6),r0
        cmp/pz r0
        bt GrowthExpandBounds
        mov.l @(20,r6),r0
        shar r0
        mov.l r0,@(20,r6)
        mov.l @(24,r6),r0
        shar r0
        mov.l r0,@(24,r6)
        mov.l @(52,r6),r0
        add #2,r0
        shlr r0
        mov.l r0,@(52,r6)
        mov.l @(36,r6),r0
        add #2,r0
        shlr r0
        mov.l r0,@(36,r6)
        bra GrowthBoundsReady
        nop
GrowthExpandBounds:
        mov.l @(20,r6),r0
        shll r0
        mov.l r0,@(20,r6)
        mov.l @(24,r6),r0
        shll r0
        mov.l r0,@(24,r6)
        mov.l @(52,r6),r0
        shll r0
        mov.l r0,@(52,r6)
        mov.l @(36,r6),r0
        shll r0
        mov.l r0,@(36,r6)
GrowthBoundsReady:
        bra BoundsReady
        nop
        lits
FlatBounds:
        mov #0,r0
        mov.l r0,@(20,r6)
        mov.l r0,@(24,r6)
BoundsReady:
        mov.l @(20,r6),r0
        muls.w r0,r11
        sts macl,r9
        mov.l @(24,r6),r0
        muls.w r0,r7
        sts macl,r3
        add r3,r9
        mov.w @(2,r1),r0
        tst #1,r0
        bt NoMirrorOrigin
        mov #64,r0
        shll2 r0
        mov.l @(60,r6),r3
        tst r3,r3
        bt GrowthMirrorBias
        cmp/pz r3
        bt GrowthMirrorExpand
        shll r0
        bra GrowthMirrorBias
        nop
GrowthMirrorExpand:
        shlr r0
GrowthMirrorBias:
        sub r0,r9
NoMirrorOrigin:
        mov.l @(20,r6),r0
        muls.w r0,r12
        sts macl,r10
        mov.l @(24,r6),r0
        muls.w r0,r5
        sts macl,r3
        add r3,r10
        mov.l @(60,r6),r0
        tst r0,r0
        bt GrowthYOriginReady
        mov.w @(2,r1),r0
        tst #32,r0
        bt GrowthYOriginReady
        mov #64,r0
        shll r0
        mov.l @(60,r6),r3
        cmp/pz r3
        bt GrowthYBiasReady
        shll2 r0
GrowthYBiasReady:
        sub r0,r10
GrowthYOriginReady:
        mov.w @(4,r2),r0
        shll8 r0
        sub r0,r9
        mov.w @(6,r2),r0
        shll8 r0
        sub r0,r10
        mov.l r9,@(12,r6)
        mov.l r10,@(16,r6)
        mov.w @(4,r1),r0
        mov.l @(20,r6),r3
        add r3,r0
        mov.l r0,@(40,r6)
        mov.w @(6,r1),r0
        mov.l @(24,r6),r3
        add r3,r0
        mov.l r0,@(44,r6)
        mov.l #CameraOffset,r2
        mov.l @(40,r6),r0
        mov.l @r2,r3
        add r0,r3
        mov.l @(44,r6),r0
        mov.l @(4,r2),r5
        add r0,r5
        shll8 r5
        shll r5
        add r3,r5
        mov.l #$24020200,r8
        add r5,r8
        mov.l r8,@(48,r6)
        mov.l @(60,r6),r0
        tst r0,r0
        bf DrawStart
        tst r12,r12
        bf DrawStart
        mov.l @(32,r6),r0
        cmp/pl r0 ; angle $80 also has sine zero
        bf DrawStart
        ; Flat frames only need to visit the cropped source rectangle.
        mov.l @(56,r6),r2
        mov.w @(4,r2),r0
        mov r0,r3
        mov.l @(4,r6),r1
        mov.l r1,@(52,r6)
        mov #0,r0
        cmp/pz r11
        bt FlatXReady
        neg r3,r3
        sub r1,r3
        mov r1,r0
        add #-1,r0
        shll8 r0
FlatXReady:
        mov.l r0,@(12,r6)
        mov #0,r0
        mov.l r0,@(16,r6)
        mov.l @(40,r6),r0
        add r3,r0
        mov.l r0,@(40,r6)
        mov.l #Command,r1
        mov.w @(2,r1),r0
        tst #32,r0
        mov.w @(6,r2),r0
        bt FlatYReady
        neg r0,r0
        mov.l @(8,r6),r1
        sub r1,r0
FlatYReady:
        mov.l @(44,r6),r1
        add r0,r1
        mov.l r1,@(44,r6)
        shll8 r0
        shll r0
        add r3,r0
        add r0,r8
        mov.l r8,@(48,r6)
        mov.l @(8,r6),r0
        mov.l r0,@(36,r6)
DrawStart:
        mov.l #CacheRotatedActor,r0
        jsr @r0
        nop
        mov.l #ActorMaskCache,r1
        mov #-1,r0
        mov.l r0,@r1
        mov.l #Banks,r4
        ; The caller bank number is saved r13, at stack offset +4.
        mov.l @(4,r15),r0
        shll2 r0
        shll2 r0
        shll2 r0
        add r0,r4
        mov.l #DrawTarget,r0
        mov.l @r0,r0
        add r0,r4
        mov.l #CameraOffset,r2
        mov.l @(40,r6),r0
        mov.l @r2,r1
        add r1,r0
        mov.l r0,@(4,r4)
        mov.l @(44,r6),r0
        mov.l @(4,r2),r1
        add r1,r0
        mov.l r0,@(8,r4)
        mov.l @(52,r6),r0
        shll16 r0
        mov.l @(36,r6),r1
        or r1,r0
        mov.l r0,@(12,r4)
        mov.l @(44,r6),r14
        mov.l @(60,r6),r5
        mov.l r5,@-r15
        mov.l #SelectActorMaskReader,r0
        jsr @r0
        nop
        mov.l @r15+,r5
        tst r5,r5
        bf DrawRow
        tst r12,r12
        bf DrawRow
        mov.l @(32,r6),r0
        cmp/pl r0
        bf DrawRow
        bra DrawFlat
        nop
DrawRow:
        cmp/pz r14
        bf NextRotatedRow
        mov.w #224,r0
        cmp/ge r0,r14
        bf RotatedOnScreen
        bra DrawDone
        nop
RotatedOnScreen:
        mov.l @(40,r6),r13
        mov.l @(12,r6),r9
        mov.l @(16,r6),r10
        mov.l @(48,r6),r8
        mov.l @(52,r6),r7
        cmp/pz r13
        bt RotatedClipRight
        add r13,r7
        cmp/pl r7
        bf NextRotatedRow
        sub r13,r8
        muls.w r13,r11
        sts macl,r0
        sub r0,r9
        muls.w r13,r12
        sts macl,r0
        sub r0,r10
        mov #0,r13
RotatedClipRight:
        mov.w #320,r0
        sub r13,r0
        cmp/pl r0
        bf NextRotatedRow
        cmp/gt r0,r7
        bf RotatedSpan
        mov r0,r7
RotatedSpan:
        mov.l #$20000000+SuperPaletteState,r0
        mov.l @r0,r0
        tst r0,r0
        bt RotatedSourceClipped
        mov.l @(4,r6),r2
        shll8 r2
        mov.l @(8,r6),r3
        shll8 r3
        mov.l #$20000120,r1 ; metadata+288, uncached resident helper
        add r1,r0
        jsr @r0
        nop
        cmp/pl r7
        bf NextRotatedRow
RotatedSourceClipped:
        bsr BeginMaskSpan
        nop
        ; SuperTrimSpan already bounded the complete source row, including
        ; all remaining terrain-mask chunks. Activation occurs while parked.
        mov.l #$20000000+SuperPaletteState,r0
        mov.l @r0,r0
        tst r0,r0
SuperInsideBranch:
        bf SuperInsideSource
        ; U and V advance linearly. If both endpoints lie inside the crop,
        ; the complete span can omit its per-pixel bounds checks.
        mov.l @(4,r6),r2
        shll8 r2
        cmp/hs r2,r9
        bt RotatedCheckedSpan
        mov.l @(8,r6),r3
        shll8 r3
        cmp/hs r3,r10
        bt RotatedCheckedSpan
        mov r5,r1
        add #-1,r1
        muls.w r11,r1
        sts macl,r0
        add r9,r0
        cmp/hs r2,r0
        bt RotatedCheckedSpan
        muls.w r12,r1
        sts macl,r0
        add r10,r0
        cmp/hs r3,r0
        bt RotatedCheckedSpan
SuperInsideSource:
        mov.l #ActorRows,r2
DrawInsidePixel:
        shll r4
        bt SkipInsidePixel
        mov r10,r0
        shlr8 r0
        shll2 r0
        mov.l @(r0,r2),r6
        mov r9,r0
        shlr8 r0
        mov.b @(r0,r6),r0
        mov.b r0,@r8
SkipInsidePixel:
        add r11,r9
        add r12,r10
        add #1,r8
        add #1,r13
        dt r5
        bf DrawInsidePixel
        bra RotatedSpanDone
        nop
RotatedCheckedSpan:
        ; Keep crop metadata in registers throughout this terrain span.
        ; r6 is scratch until the span ends, avoiding three SDRAM reads
        ; for every sampled pixel.
        mov.l @(4,r6),r2
        mov.l @(8,r6),r3
        mov.l #ActorRows,r1
DrawPixel:
        shll r4
        bt SkipPixel
        mov r9,r0
        shlr8 r0
        extu.b r0,r0 ; negative coordinates become >=128, outside the crop
        cmp/hs r2,r0
        bt SkipPixel
        mov r0,r6
        mov r10,r0
        shlr8 r0
        extu.b r0,r0
        cmp/hs r3,r0
        bt SkipPixel
        shll2 r0
        mov.l @(r0,r1),r0
        add r6,r0
        mov.b @r0,r0
        mov.b r0,@r8
SkipPixel:
        add r11,r9
        add r12,r10
        add #1,r8
        add #1,r13
        dt r5
        bf DrawPixel
RotatedSpanDone:
        mov.l #DrawWork,r6
        tst r7,r7
        bf RotatedSourceClipped
NextRotatedRow:
        mov.l @(12,r6),r0
        mov.l @(28,r6),r1
        add r1,r0
        mov.l r0,@(12,r6)
        mov.l @(16,r6),r0
        mov.l @(32,r6),r1
        add r1,r0
        mov.l r0,@(16,r6)
        mov.l @(48,r6),r0
        mov.w #512,r1
        add r1,r0
        mov.l r0,@(48,r6)
        add #1,r14
        mov.l @(36,r6),r0
        add #-1,r0
        mov.l r0,@(36,r6)
        tst r0,r0
        bt RotatedRowsComplete
        bra DrawRow
        nop
RotatedRowsComplete:
DrawDone:
        mov.l @r15+,r14
        mov.l @r15+,r13
        mov.l @r15+,r12
        mov.l @r15+,r11
        mov.l @r15+,r10
        mov.l @r15+,r9
        mov.l @r15+,r8
        lds.l @r15+,pr
        rts
        nop
        lits

; At angle zero the crop is already in display order, so advance a source
; pointer directly. The mirrored case reads each row backwards.
; Frame+12 is a resident normal/H row-alpha view for selected spring poses.
; Cached BBZ rotations also enter DrawFlat, so reject original nonzero angles.
; Caller has already rejected half/double scaling; DrawWork+60 is now a mask
; reader function, not the earlier growth-mode value.
DrawFlat:
        mov.l @(56,r6),r0
        mov.l @(12,r0),r12
        tst r12,r12
        bt SpringTrimPrepared
        mov.l #Command,r1
        mov.w @(2,r1),r0
        extu.w r0,r0
        mov r0,r1
        shlr8 r1
        tst r1,r1
        bf SpringTrimDisabled
        tst #32,r0
        bf SpringTrimDisabled
        tst #1,r0
        bt SpringTrimViewReady
        mov.l @(8,r6),r0
        mov r0,r1
        shll r0
        add r1,r0
        add r0,r12
SpringTrimViewReady:
        mov.l @(40,r6),r0
        cmp/pz r0
        bf SpringTrimDisabled
        mov.l @(52,r6),r1
        add r1,r0
        mov.w #320,r1
        cmp/gt r1,r0
        bt SpringTrimDisabled
        mov.l @(44,r6),r0
        cmp/pz r0
        bf SpringTrimDisabled
        mov.l @(36,r6),r1
        add r1,r0
        mov.w #224,r1
        cmp/gt r1,r0
        bf SpringTrimPrepared
SpringTrimDisabled:
        mov #0,r12
SpringTrimPrepared:
        mov.l @r6,r9
        mov.l @(12,r6),r0
        shlr8 r0
        add r0,r9
        mov.l r12,@(12,r6) ; flat U-start is consumed; now the row-alpha cursor.
        mov.l @(4,r6),r3
        mov.l #Command,r1
        mov.w @(2,r1),r0
        tst #32,r0
        bt FlatStrideReady
        mov.l @(36,r6),r0
        add #-1,r0
        mulu.w r3,r0
        sts macl,r0
        add r0,r9
        neg r3,r3
FlatStrideReady:
        mov.l r3,@(20,r6)
        mov #1,r10
        cmp/pz r11
        bf FlatBranchNear1
        bra FlatRow
        nop
FlatBranchNear1:
        mov #-1,r10
FlatRow:
        mov.l @(52,r6),r7
        cmp/pz r14
        bt FlatBranchNear2
        bra FlatNextRow
        nop
FlatBranchNear2:
        mov.w #224,r0
        cmp/ge r0,r14
        bf FlatBranchNear3
        bra DrawFlatDone
        nop
FlatBranchNear3:
        mov.l @(40,r6),r13
        mov.l @(48,r6),r8
        mov r9,r11
        mov.l @(12,r6),r12
        tst r12,r12
        bt SpringTrimRowReady
        mov.b @r12+,r0
        add r0,r13
        add r0,r8
        mov.b @r12+,r0
        add r0,r11
        mov.b @r12+,r7
        mov.l r12,@(12,r6)
SpringTrimRowReady:
        ; Clip once per row. Each span then shares a 16-pixel terrain mask.
        cmp/pz r13
        bt FlatClipRight
        add r13,r7
        cmp/pl r7
        bt FlatBranchNear4
        bra FlatNextRow
        nop
FlatBranchNear4:
        sub r13,r8
        muls.w r13,r10
        sts macl,r0
        sub r0,r11
        mov #0,r13
        bra FlatClipRight
        nop
        lits
FlatClipRight:
        mov #80,r0
        shll2 r0
        sub r13,r0
        cmp/pl r0
        bt FlatBranchNear5
        bra FlatNextRow
        nop
FlatBranchNear5:
        cmp/gt r0,r7
        bf FlatSpan
        mov r0,r7
FlatSpan:
        bsr BeginMaskSpan
        nop
        tst r4,r4
        bf FlatHasMask
        bra FlatClearSpan
        nop
FlatHasMask:
        mov.l #$55555555,r0
        cmp/eq r4,r0
        bt FlatCheckerMask
        mov.l #$AAAAAAAA,r0
        cmp/eq r4,r0
        bf FlatOrdinaryMask
FlatCheckerMask:
        mov.l #TryFlatCheckerSpan,r0
        jsr @r0
        nop
        bra FlatSpanDone
        nop
FlatOrdinaryMask:
        mov #-1,r0
        cmp/eq r4,r0
        bt FlatSkipSolidSpan
        mov.l #$FFFF0000,r0
        cmp/eq r4,r0
        bf FlatPartialMask
        mov #16,r0
        cmp/gt r0,r5
        bt FlatPartialMask
        bra FlatSkipSolidSpan
        nop
FlatPartialMask:
        mov.l #TryFlatCheckerSpan,r0
        jsr @r0
        nop
        tst r0,r0
        bt FlatOrdinaryPartialMask
        bra FlatSpanDone
        nop
FlatOrdinaryPartialMask:
        mov #1,r0
        cmp/eq r10,r0
        bf FlatMirrorSpan
        mov r11,r0
        xor r8,r0
        tst #1,r0
        bt FlatPairAligned
        bra FlatUnalignedSpan
        nop
FlatPairAligned:
        mov r8,r0
        tst #1,r0
        bt FlatMaskedPairs
        shll r4
        bt FlatMaskedPrefixSkip
        mov.b @r11,r0
        mov.b r0,@r8
FlatMaskedPrefixSkip:
        add #1,r11
        add #1,r8
        add #1,r13
        add #-1,r5
FlatMaskedPairs:
        mov r5,r1
        shlr r1
        tst r1,r1
        bt FlatMaskedTail
        mov #2,r0
        cmp/ge r0,r1
        bf FlatMaskedLastPair
        mov.l #FlatQuadMasks,r2
FlatMaskedQuad:
        mov r4,r0
        shlr16 r0
        shlr8 r0
        shlr2 r0
        shlr2 r0
        shll2 r0
        mov.l @(r0,r2),r3
        mov r3,r0
        shlr16 r0
        mov.w @r11+,r6
        and r0,r6
        mov.w r6,@r8
        mov.w @r11+,r6
        and r3,r6
        mov r6,r0
        mov.w r0,@(2,r8)
        shll2 r4
        shll2 r4
        add #4,r8
        add #4,r13
        add #-2,r1
        mov #2,r0
        cmp/ge r0,r1
        bt FlatMaskedQuad
        mov.l #DrawWork,r6
        tst r1,r1
        bt FlatMaskedTail
FlatMaskedLastPair:
        mov.l #FlatPairMasks,r2
FlatMaskedPair:
        mov #0,r0
        shll r4
        rotcl r0
        shll r4
        rotcl r0
        shll r0
        mov.w @(r0,r2),r0
        mov.w @r11+,r3
        and r0,r3
        mov.w r3,@r8
        add #2,r8
        add #2,r13
        dt r1
        bf FlatMaskedPair
FlatMaskedTail:
        mov r5,r0
        and #1,r0
        tst r0,r0
        bf FlatHasTail
        bra FlatSpanDone
        nop
FlatHasTail:
        mov #1,r5
        bra FlatPixel
        nop
FlatSkipSolidSpan:
        muls.w r10,r5
        sts macl,r0
        add r0,r11
        add r5,r8
        add r5,r13
        bra FlatSpanDone
        nop
FlatMirrorSpan:
        ; A backwards source pair becomes one aligned framebuffer word.
        mov r11,r0
        xor r8,r0
        tst #1,r0
        bt FlatUnalignedSpan
        mov r8,r0
        tst #1,r0
        bt FlatMirrorPairs
        shll r4
        bt FlatMirrorPrefixSkip
        mov.b @r11,r0
        mov.b r0,@r8
FlatMirrorPrefixSkip:
        add #-1,r11
        add #1,r8
        add #1,r13
        add #-1,r5
FlatMirrorPairs:
        mov r5,r1
        shlr r1
        tst r1,r1
        bt FlatMaskedTail
        mov.l #FlatPairMasks,r2
FlatMirrorPair:
        mov #0,r0
        shll r4
        rotcl r0
        shll r4
        rotcl r0
        shll r0
        mov.w @(r0,r2),r3
        add #-1,r11
        mov.w @r11,r0
        swap.b r0,r0
        and r3,r0
        mov.w r0,@r8
        add #-1,r11
        add #2,r8
        add #2,r13
        dt r1
        bf FlatMirrorPair
        bra FlatMaskedTail
        nop
FlatUnalignedSpan:
        mov r8,r0
        tst #1,r0
        bt FlatUnalignedPairs
        shll r4
        bt FlatUnalignedSkip
        mov.b @r11,r0
        mov.b r0,@r8
FlatUnalignedSkip:
        add r10,r11
        add #1,r8
        add #1,r13
        add #-1,r5
FlatUnalignedPairs:
        mov r5,r1
        shlr r1
        tst r1,r1
        bt FlatMaskedTail
        mov.l #FlatPairMasks,r2
FlatUnalignedPair:
        ; Sparse foreground masks need only the visible source bytes. The
        ; overwrite window retains masked pixels without read/modify/write.
        shll r4
        bt FlatUnalignedFirstMasked
        mov.b @r11,r0
        mov.b r0,@r8
FlatUnalignedFirstMasked:
        add r10,r11
        shll r4
        bt FlatUnalignedSecondMasked
        mov.b @r11,r0
        mov.b r0,@(1,r8)
FlatUnalignedSecondMasked:
        add r10,r11
        add #2,r8
        add #2,r13
        dt r1
        bf FlatUnalignedPair
        mov.l #DrawWork,r6
        bra FlatMaskedTail
        nop
FlatPixel:
        shll r4
        bt FlatSkipPixel
        mov.b @r11,r0
        mov.b r0,@r8
FlatSkipPixel:
        add r10,r11
        add #1,r8
        add #1,r13
        dt r5
        bf FlatPixel
        bra FlatSpanDone
        nop
FlatClearSpan:
        add r5,r13
        mov #1,r0
        cmp/eq r10,r0
        bf FlatReverseBytes
        mov r11,r0
        xor r8,r0
        tst #1,r0
        bf FlatClearBytes
        mov r8,r0
        tst #1,r0
        bt FlatClearWords
        mov.b @r11+,r0
        mov.b r0,@r8
        add #1,r8
        add #-1,r5
FlatClearWords:
        mov r11,r0
        xor r8,r0
        tst #2,r0
        bf FlatOnlyWords
        mov r8,r0
        tst #2,r0
        bt FlatLongAligned
        mov #2,r0
        cmp/hs r0,r5
        bf FlatOnlyWords
        mov.w @r11+,r0
        mov.w r0,@r8
        add #2,r8
        add #-2,r5
FlatLongAligned:
        mov r5,r4
        shlr2 r4
        tst r4,r4
        bt FlatOnlyWords
        mov r4,r3
        shlr2 r3
        tst r3,r3
        bt FlatClearLongTail
FlatClearLongGroup:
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
        bf FlatClearLongGroup
FlatClearLongTail:
        mov r4,r0
        and #3,r0
        mov r0,r4
        tst r4,r4
        bt FlatClearLongDone
FlatClearLong:
        mov.l @r11+,r0
        mov.l r0,@r8
        add #4,r8
        dt r4
        bf FlatClearLong
FlatClearLongDone:
        mov r5,r0
        and #3,r0
        mov r0,r5
FlatOnlyWords:
        mov r5,r4
        shlr r4
        tst r4,r4
        bt FlatClearTail
FlatClearWord:
        mov.w @r11+,r0
        mov.w r0,@r8
        add #2,r8
        dt r4
        bf FlatClearWord
FlatClearTail:
        mov r5,r0
        and #1,r0
        tst r0,r0
        bt FlatSpanDone
        mov.b @r11+,r0
        mov.b r0,@r8
        add #1,r8
        bra FlatSpanDone
        nop
; Reverse contiguous bytes through aligned source words, preserving every
; zero byte through the overwrite window. The even source path carries the
; previous word's high byte, so each output pair needs one SDRAM word read.
FlatReverseBytes:
        mov r8,r0
        tst #1,r0
        bt FlatReversePairs
        mov.b @r11,r0
        mov.b r0,@r8
        add #-1,r11
        add #1,r8
        add #-1,r5
FlatReversePairs:
        mov r5,r4
        shlr r4
        tst r4,r4
        bt FlatClearByteTail
        mov r11,r0
        tst #1,r0
        bt FlatReverseEven
        add #-1,r11
FlatReverseWord:
        mov.w @r11,r0
        swap.b r0,r0
        mov.w r0,@r8
        add #-2,r11
        add #2,r8
        dt r4
        bf FlatReverseWord
        add #1,r11
        bra FlatClearByteTail
        nop
FlatReverseEven:
        mov.b @r11,r0
        shll8 r0
        mov r0,r3
FlatReverseCarry:
        add #-2,r11
        mov.w @r11,r0
        mov r0,r2
        extu.b r0,r0
        or r3,r0
        mov.w r0,@r8
        mov r2,r3
        shlr8 r3
        shll8 r3
        add #2,r8
        dt r4
        bf FlatReverseCarry
        bra FlatClearByteTail
        nop
FlatClearBytes:
        ; No occlusion bits: combine unaligned/mirrored byte pairs directly,
        ; avoiding the masked-pair lookup for every pair of visible pixels.
        mov r8,r0
        tst #1,r0
        bt FlatClearBytePairs
        mov.b @r11,r0
        mov.b r0,@r8
        add r10,r11
        add #1,r8
        add #-1,r5
FlatClearBytePairs:
        mov r5,r4
        shlr r4
        tst r4,r4
        bt FlatClearByteTail
FlatClearBytePair:
        mov.b @r11,r0
        shll8 r0
        mov r0,r3
        add r10,r11
        mov.b @r11,r0
        extu.b r0,r0
        or r3,r0
        mov.w r0,@r8
        add r10,r11
        add #2,r8
        dt r4
        bf FlatClearBytePair
FlatClearByteTail:
        mov r5,r0
        tst #1,r0
        bt FlatSpanDone
        mov.b @r11,r0
        mov.b r0,@r8
        add r10,r11
        add #1,r8
        bra FlatSpanDone
        nop
FlatSpanDone:
        tst r7,r7
        bt FlatRowComplete
        bra FlatSpan
        nop
FlatRowComplete:
FlatNextRow:
        mov.l @(20,r6),r0
        add r0,r9
        mov.l @(48,r6),r0
        mov.w #512,r1
        add r1,r0
        mov.l r0,@(48,r6)
        add #1,r14
        mov.l @(36,r6),r0
        add #-1,r0
        mov.l r0,@(36,r6)
        tst r0,r0
        bt FlatBranchNear6
        bra FlatRow
        nop
FlatBranchNear6:
DrawFlatDone:
        bra DrawDone
        nop
        lits

; Return r4 with the next span's mask, r5 with its pixel count, and
; subtract that count from the remaining visible pixels in r7.
BeginMaskSpan:
        mov.l #ActorSpanReader,r0
        mov.l @r0,r0
        jmp @r0
        nop
BeginClearSpan:
        mov #0,r4
        mov r7,r5
        rts
        mov #0,r7
BeginTerrainSpan:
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
        mov.l #Command,r1
        mov.w @(12,r1),r0
        add r13,r0
        and #15,r0
        mov #16,r5
        sub r0,r5
        cmp/gt r7,r5
        bf MaskSpanSize
        mov r7,r5
MaskSpanSize:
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

UnpackTails:
        mov.w @(8,r2),r0
        mov r0,r4
        mov.w @(10,r2),r0
        mulu.w r4,r0
        sts macl,r4
        add #1,r4
        shlr r4
        tst r4,r4
        bt UnpackDone
        mov.l @r2,r3
        mov.w #224,r5
        mov.l #UnpackSpriteRLE,r0
        jmp @r0
        nop
UnpackDone:
        rts
        nop
        lits

; High-priority, nontransparent native foreground pixels occlude low Sonic.
; r13/r14 = screen position. Return the block row in DrawWork+56.
; Only r0-r5/r7 are scratch.
LoadTerrainMaskRow:
        mov.l #Command,r1
        mov.w @(2,r1),r0
        tst #4,r0
        bf MaskRowDone
        mov.w @(12,r1),r0
        extu.w r0,r3
        add r13,r3
        cmp/pz r3
        bf MaskRowDone
        mov.w @(14,r1),r0
        extu.w r0,r4
        add r14,r4
        cmp/pz r4
        bf MaskRowDone
        mov r4,r0
        shlr2 r0
        shlr2 r0
        mov.l #ActorMaskCache,r1
        mov.l @r1,r2
        cmp/eq r2,r0
        bt ActorMaskCacheRow
        mov.l r0,@r1
        mov r1,r2
        add #4,r2
        mov #16,r5
        mov #-1,r0
ActorInvalidateMasks:
        mov.l r0,@r2
        add #4,r2
        dt r5
        bf ActorInvalidateMasks
ActorMaskCacheRow:
        mov r3,r0
        and #240,r0
        shlr2 r0
        add #4,r0
        mov.l @(r0,r1),r2
        cmp/pz r2
        bt ActorMaskCachedPattern
        mov.l #ActiveOcclusionLayout,r2
        mov.l @r2,r2
        mov.l @(4,r2),r7
        mov r3,r0
        shlr2 r0
        shlr2 r0
        shlr2 r0
        shlr r0
        mov.w @r2,r1
        cmp/hs r1,r0
        bt MaskRowDone
        mov r0,r5
        mov r4,r0
        shlr2 r0
        shlr2 r0
        shlr2 r0
        shlr r0
        mov r0,r1
        mov.w @(2,r2),r0
        cmp/hs r0,r1
        bt MaskRowDone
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
MaskIndexReady:
        shll2 r2
        shll2 r2
        shll r2
        add r5,r2
        mov r3,r0
        and #240,r0
        shlr2 r0
        add #4,r0
        mov.l #ActorMaskCache,r1
        mov.l r2,@(r0,r1)
ActorMaskCachedPattern:
        mov r4,r0
        and #15,r0
        shll r0
        mov.w @(r0,r2),r0
ActorMaskStoreRow:
        extu.w r0,r0
        mov.l r0,@(56,r6)
MaskRowDone:
        rts
        nop
        lits
LoadBBZCombinedMaskRow:
        sts.l pr,@-r15
        bsr LoadTerrainMaskRow
        nop
        lds.l @r15+,pr
LoadBBZWallMaskRow:
        mov.l #Command,r1
        mov.w @(2,r1),r0
        tst #4,r0
        bf BBZWallMaskDone
        mov.w @(12,r1),r0
        extu.w r0,r3
        add r13,r3
        mov.w @(14,r1),r0
        extu.w r0,r4
        add r14,r4
        mov.l #$20000000+BBZWallCount,r0
        mov.l @r0,r7
        tst r7,r7
        bt BBZWallMaskDone
        mov.l #$20000000+BBZWallEntries,r2
BBZWallMaskEntry:
        mov.w @r2,r1
        mov r3,r0
        sub r1,r0
        mov #64,r1
        shll r1
        cmp/hs r1,r0
        bt BBZWallMaskNext
        mov r0,r5
        mov.w @(2,r2),r0
        mov r0,r1
        mov r4,r0
        sub r1,r0
        mov #64,r1
        cmp/hs r1,r0
        bt BBZWallMaskNext
        mov r0,r3
        mov.w @(4,r2),r0
        extu.w r0,r0
        mov.l #WallMaskBase,r1
        mov.l @r1,r1
        add r0,r1
BBZWallMaskSelected:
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
        bra BBZWallMaskDone
        nop
BBZWallMaskNext:
        add #6,r2
        dt r7
        bf BBZWallMaskEntry
BBZWallMaskDone:
        rts
        nop
        lits
BBZWallCount: dc.l 0
BBZWallEntries: dcb.w 128*3,0
        cnop 0,4
MaskBits:
        dc.w $8000,$4000,$2000,$1000,$0800,$0400,$0200,$0100
        dc.w $0080,$0040,$0020,$0010,$0008,$0004,$0002,$0001

BuildLines:
        mov r9,r3
        shll8 r3
        mov.w #$100,r0
        add r0,r3
        mov r8,r0
        shlr r0
        add r0,r3
        mov.l #LineStarts,r1
        mov r13,r0
        shll2 r0
        add r0,r1
        mov.l @r1,r0
        cmp/eq r3,r0
        bt LinesDone
        mov.l r3,@r1
        mov.l #$24000000,r1
        mov.w #224,r2
        mov.w #256,r0
LineLoop:
        mov.w r3,@r1
        add #2,r1
        add r0,r3
        dt r2
        bf LineLoop
LinesDone:
        rts
        nop
        lits
WaitVBlank:
        mov.l #$2000410A,r1
WaitBlank:
        mov.b @r1,r0
        tst #$80,r0
        bt WaitBlank
        rts
        nop
        lits
SwapBuffer:
        mov.l #$2000410A,r1
        mov r13,r0
        xor #1,r0
        mov r0,r13
        mov.w r0,@r1
        sts.l pr,@-r15
        mov.l #BossPipeArmQueued,r0
        jsr @r0
        nop
        lds.l @r15+,pr
        mov.l #$20000000+QueuedFrame,r2
        mov.l r14,@r2 ; slave publishes the matching sequence on COMM10
WaitSwap:
        mov.w @r1,r0
        and #1,r0
        cmp/eq r13,r0
        bf WaitSwap
        sts.l pr,@-r15
        mov.l #PlayerBankCommitPalette,r0
        jsr @r0
        nop
        lds.l @r15+,pr
        sts.l pr,@-r15
        mov.l #BossPipePaletteCommit,r0
        jsr @r0
        nop
        lds.l @r15+,pr
        mov.l #PresentedFrames,r1
        mov.l @r1,r0
        add #1,r0
        mov.l r0,@r1
        rts
        nop
        lits
        cnop 0,4
PackedFrame: dcb.l 4,0
QueuedFrame: dc.l -1
Command: dcb.l 4,0
LevelLayout: dc.l 0
ActiveOcclusionLayout: dc.l 0
ActorGrowth: dc.l -1
ActorScaleMode: dc.l 1
BBZWallFlags: dc.l 0
TailsCommands: dcb.l 4,0
DrawTarget: dc.l 0
CameraOffset: dcb.l 2,0
Banks: dcb.l 32,0
HudBanks: dcb.l 32,0
StageCommitted: dc.l 0
StageFrame: dc.l 0
HudCommitted: dcb.l 3,0
HudFrame: dcb.l 4,0
HudOrigin: dc.l 0
HudDirty: dcb.l 4,0
HudReuse: dc.l 0
LineStarts: dc.l -1,-1
DrawWork: dcb.l 16,0
Sine: incbin "32x/generated/sine.bin"
SineEnd:
        include "32x/generated/sonic-frames.asm"
SonicPixels: incbin "32x/generated/sonic-pixels.bin"
        cnop 0,4
        include "32x/generated/tails-frames.asm"
TailsPixels: incbin "32x/generated/tails-pixels.bin"
        cnop 0,4
TailsCacheIDs: dcb.l TailsCacheSlots,-1
TailsCache: dcb.b TailsCacheBytes,0
BBZWallMasks: incbin "32x/generated/bbz-wall-masks.bin"
        cnop 0,4
        include "32x/generated/stage-mask-sources.asm"
OcclusionLayouts:
MaskPatterns:
StageMaskChunks:
StageMaskSpace: dcb.b StageMaskBytes,0
        cnop 0,4
BGPalette: incbin "32x/generated/ttz-palette.bin"
        include "32x/generated/bbz-bank-size.asm"
BGTexture: incbin "32x/generated/ttz-texture.bin"
        ; The enlarged boss allocation is SDRAM-only. The ordinary BBZ ROM
        ; image and its transition copy retain BBZResidentBytes=70720.
        dcb.b RenderResidentBytes-46080,0
HudOffsets: include "32x/generated/hud-label-offsets.asm"
        cnop 0,4
HudPixels: incbin "32x/generated/hud-labels.bin"
HudGlyphs: include "32x/generated/hud-glyphs.asm"
        cnop 0,4
HudGlyphPixels: incbin "32x/generated/hud-glyphs.bin"
        cnop 0,4

        cnop 0,4
ObjectWorkerStatus: dc.l 0
ObjectBank: dc.l 0
ObjectRectCountPointer: dc.l 0
ObjectCommittedCount: dc.l 0
ObjectFrameCount: dc.l 0
ObjectCommitted: dcb.b 768,0
ObjectFrame: dcb.b 768,0
ObjectRectCounts: dcb.l 2,0
ObjectRects: dcb.b 3072,0
ObjectRestoreScratch: dcb.l 4,0
ObjectWork: dcb.l 24,0
        include "32x/generated/object-frames.asm"
ObjectPixels: incbin "32x/generated/object-pixels.bin"
        cnop 0,4
        include "32x/generated/signpost-layout.asm"
SignpostPortraits: incbin "32x/generated/signpost-default.bin"
        cnop 0,4

ObjectPriority: dc.l 0
RingPhase: dc.l 0
        include "32x/objects-sh2.asm"

        cnop 0,4
ActorMaskCache: dcb.l 17,-1

        cnop 0,4
PlayerWaterPlans: dc.l 0
PlayerBankDirty: dc.l 0
SonicCacheID: dcb.l SonicCacheSlots,-1
SonicCache: dcb.b SonicCacheBytes,0
        include "32x/sonic-unpack.asm"
        cnop 0,4

        include "32x/player-bank-live.asm"
        include "32x/object-bank.asm"
        include "32x/mm-gradient-hooks.asm"
        cnop 0,4

        cnop 0,4
ObjectOverlayPass: dc.l 0

 ; Chaotix's native tile priority orders its MD planes; it does not place
 ; ordinary terrain over its foreground 32X sprites. Keep only 32X wall masks.
NoTerrainMaskRow:
        rts
        nop

SelectActorMaskReader:
        mov.l #LoadTerrainMaskRow,r5
        mov.l #LevelLayout,r0
        mov.l @r0,r0
        cmp/eq #4,r0
        bf ActorBBZMaskReaderSelected
        mov.l #NoTerrainMaskRow,r5
        mov.l #Command,r1
        mov.w @(12,r1),r0
        mov.w #$3FFF,r2
        and r0,r2
        mov.l @(40,r6),r0
        add r0,r2
        mov.w @(14,r1),r0
        mov.w #$FFF,r3
        and r0,r3
        add r14,r3
        mov.l @(52,r6),r0
        mov.l @(36,r6),r1
        sts.l pr,@-r15
        mov.l #WallBoundsOverlap,r4
        jsr @r4
        nop
        lds.l @r15+,pr
        mov.l #NoTerrainMaskRow,r5
        tst r0,r0
        bt ActorBBZMaskReaderSelected
        mov.l #LoadBBZWallMaskRow,r5
ActorBBZMaskReaderSelected:
        mov.l #ActorTerrainReader,r0
        mov.l r5,@r0
        mov.l #ShieldAlphaPointer,r0
        mov.l @r0,r0
        tst r0,r0
        bt ActorNoShieldReader
        ; Only actors intersecting the foreground sphere need its alpha mask.
        mov.l #Command,r1
        mov.w @(12,r1),r0
        mov.w #$3FFF,r2
        and r0,r2
        mov.l @(40,r6),r0
        add r0,r2
        mov.l #ShieldWorldX,r3
        mov.l @r3,r0
        sub r0,r2
        mov #64,r0
        cmp/ge r0,r2
        bt ActorNoShieldReader
        mov.l @(52,r6),r0
        add r0,r2
        cmp/pl r2
        bf ActorNoShieldReader
        mov.w @(14,r1),r0
        mov.w #$FFF,r2
        and r0,r2
        add r14,r2
        mov.l @(4,r3),r0
        sub r0,r2
        mov #48,r0
        cmp/ge r0,r2
        bt ActorNoShieldReader
        mov.l @(36,r6),r0
        add r0,r2
        cmp/pl r2
        bf ActorNoShieldReader
        mov.l #LoadActorWithShield,r5
        mov.l #ActorTerrainReader,r0
        mov.l @r0,r0
        mov.l #NoTerrainMaskRow,r1
        cmp/eq r1,r0
        bf ActorNoShieldReader
        mov.l #LoadShieldOnly,r5
        mov.l #Command,r1
        mov.l #ShieldWorldX,r2
        mov.l #ActorShieldOffset,r3
        mov.w @(12,r1),r0
        extu.w r0,r0
        mov.l @r2,r4
        sub r4,r0
        if ShieldRunRowsValid
        mov.l #ShieldAlignedKey,r4
        mov.l @(4,r4),r4
        sub r4,r0
        endc
        mov.l r0,@r3
        mov.w @(14,r1),r0
        extu.w r0,r0
        mov.l @(4,r2),r4
        sub r4,r0
        mov.l r0,@(4,r3)
ActorNoShieldReader:
        mov.l r5,@(60,r6)
        mov.l #BeginTerrainSpan,r0
        mov.l #NoTerrainMaskRow,r1
        cmp/eq r1,r5
        bf ActorSpanMaybeShield
        mov.l #BeginClearSpan,r0
        bra ActorSpanStore
        nop
ActorSpanMaybeShield:
        mov.l #LoadShieldOnly,r1
        cmp/eq r1,r5
        bf ActorSpanStore
        mov.l #BeginShieldSpan,r0
ActorSpanStore:
        mov.l #ActorSpanReader,r1
        mov.l r0,@r1
        if ShieldRunRowsValid
        mov.l #ActorShieldOffset,r1
        mov.l @(4,r1),r2
        shll r2
        mov.l #ShieldAlphaPointer,r3
        mov.l @r3,r3
        mov.w #480,r0
        add r0,r3
        add r2,r3
        mov.l r3,@(8,r1)
        endc
        rts
        nop
        lits
        cnop 0,4

        include "32x/shield-mask.asm"
        include "32x/checker-span.asm"
        cnop 0,4

PresentedFrames: dc.l 0

        include "32x/parallel-hud.asm"
        cnop 0,4

FlatPairMasks: dc.w $FFFF,$FF00,$00FF,0
        cnop 0,4

ActorSpanReader: dc.l BeginTerrainSpan
ActorRows: dcb.l 64,0
        cnop 0,4

TailEffectIDs: dcb.l 4,-1
TailEffectCache: dcb.b 1696,0
        cnop 0,4


        include "32x/rotation-cache.asm"
        cnop 0,4

FlatQuadMasks:
        dc.l $FFFFFFFF,$FFFFFF00,$FFFF00FF,$FFFF0000,$FF00FFFF,$FF00FF00,$FF0000FF,$FF000000,$00FFFFFF,$00FFFF00,$00FF00FF,$00FF0000,$0000FFFF,$0000FF00,$000000FF,$00000000


        include "32x/boss-frame-pipeline.asm"
        include "32x/boss-fifo-tail.asm"

FrameStillCurrent:
        mov.l #$20004028,r1
        mov.w @r1,r0
        cmp/eq r14,r0
        bt FrameCurrent
        mov.w #$4000,r1
        xor r1,r0
        cmp/eq r14,r0
        bf FrameObsolete
        mov.l #$2000410A,r1
        mov.b @r1,r0
        tst #$80,r0
        bt FrameObsolete
FrameCurrent:
        rts
        mov #1,r0
FrameObsolete:
        rts
        mov #0,r0
        lits
        cnop 0,4

        include "32x/sprite-rle.asm"
        cnop 0,4

        include "32x/cap-masks.asm"

        include "32x/hud-counter-cache.asm"

        include "32x/rotation-bounds.asm"

        cnop 0,4
ShieldPixels: dcb.b 2304,0
; Only legacy bank0 uses this decoder buffer; its background ends at46080.
CommonRLEPixels: equ BGTexture+46080

        include "32x/animated-masks.asm"

        include "32x/wall-masks.asm"


        include "32x/object-buckets.asm"

        include "32x/lift-palette.asm"

        include "32x/mirrored-object.asm"

        include "32x/early-clear.asm"
        include "32x/object-unmasked.asm"
        include "32x/object-small-mask.asm"

        include "32x/water-palette.asm"
        include "32x/super-palette.asm"
