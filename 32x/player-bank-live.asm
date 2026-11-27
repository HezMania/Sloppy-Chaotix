PlayerBankRefresh:
        mov.l #$20000000+PlayerBankDirty,r1
        mov.l @r1,r0
        tst r0,r0
        bt PlayerBankRefreshDone
        mov r0,r3
        mov #0,r0
        mov.l r0,@r1
        mov.l #$FFFFFE92,r1
        mov #$11,r0
        mov.b r0,@r1
        ; A same-level character replacement also changes CLUT ownership.
        ; Reinitialize the resident level bank once at this transition so its
        ; palette program and hardware palette cannot retain the old actor.
        mov r3,r0
        cmp/eq #3,r0
        bf PlayerBankWorldRefresh
        mov.l #PlayerPalettePending,r1
        mov.l r3,@r1
        bra PlayerBankInvalidateActors
        nop
PlayerBankWorldRefresh:
        cmp/eq #2,r0
        bf PlayerBankOrdinaryRefresh
        mov.l #PlayerPalettePending,r1
        mov #1,r0
        mov.l r0,@r1
        bra PlayerBankInvalidateActors
        nop
PlayerBankOrdinaryRefresh:
        mov.l #ObjectArtBank,r1
        mov #-1,r0
        mov.l r0,@r1
PlayerBankInvalidateActors:
        mov.l #SonicCacheID,r1
        mov #4,r2 ; Generated SonicCacheSlots is four; keep boot immediate.
        mov #-1,r0
PlayerBankInvalidate:
        mov.l r0,@r1
        add #4,r1
        dt r2
        bf PlayerBankInvalidate
        mov.l #TailsCacheIDs,r1
        mov #4,r2 ; Generated TailsCacheSlots is four; keep boot immediate.
PlayerBankInvalidateTails:
        mov.l r0,@r1
        add #4,r1
        dt r2
        bf PlayerBankInvalidateTails
        mov.l #TailEffectIDs,r1
        mov.l r0,@r1
        mov.l r0,@(4,r1)
        mov.l r0,@(8,r1)
        mov.l r0,@(12,r1)
        mov.l #RotationCacheIDs,r1
        mov.l r0,@r1
        mov.l r0,@(4,r1)
        mov.l #HudBanks,r1
        mov.l r0,@(48,r1)
        add #64,r1
        mov.l r0,@(48,r1)
        mov.l #PlayerBankFinishRefresh,r0
        jmp @r0
        nop
PlayerBankRefreshDone:
        rts
        nop
        lits

; A one-shot actor-bank handoff retains the front bitmap and level state.
; No artwork is fetched from cartridge after the bank transaction completes.
PlayerBankCommitPalette:
        mov.l #PlayerPalettePending,r1
        mov.l @r1,r0
        tst r0,r0
        bt PlayerPaletteDone
        cmp/eq #3,r0
        bf PlayerPaletteWorld
        mov #0,r0
        mov.l r0,@r1
        mov.l #$20000000+PlayerBankLive,r1
        mov.l r0,@r1
        mov.l #SuperPaletteRestore,r0
        jmp @r0
        nop
PlayerPaletteWorld:
        mov #0,r0
        mov.l r0,@r1
        mov.l #$20000000+PlayerBankLive,r1
        mov.l r0,@r1
        sts.l pr,@-r15
        ; Commit at the buffer switch, keeping the old picture's old colors.
        mov.l #BGPalette,r1
        mov.l #$20000000+BossPaletteTarget,r2
        mov.l @r2,r2
        mov.w #256,r3
PlayerPaletteCopy:
        mov.w @r1+,r0
        mov.w r0,@r2
        add #2,r2
        dt r3
        bf PlayerPaletteCopy
        ; The World program restores its own colors without reloading its bank
        ; or resetting any native scenery animation/roulette state.
        mov.l #BGTexture,r1
        mov.l @(56,r1),r2
        add r1,r2
        mov #-1,r0
        mov.l r0,@r2
        mov.l r0,@(8,r2)
        mov.l @(40,r1),r0
        add r1,r0
        mov.l #StageFrame,r4
        mov.l @r4,r4
        jsr @r0
        nop
        lds.l @r15+,pr
PlayerPaletteDone:
        rts
        nop
        lits
PlayerBankFinishRefresh:
        mov.l #PlayerPalettePending,r1
        mov.l @r1,r0
        tst r0,r0
        bt PlayerBankFinishOrdinary
        cmp/eq #3,r0
        bt PlayerBankFinishOrdinary
        ; Live actor changes must retire both old bitmap generations. Retain
        ; the visible bank until the ordinary PrepareBuffer path clears and
        ; redraws its hidden replacement, then repeat for the other bank.
        mov.l #Banks,r1
        mov #-1,r0
        mov.l r0,@r1
        add #64,r1
        mov.l r0,@r1
        mov.l #HudBanks,r1
        mov.l r0,@r1
        add #64,r1
        mov.l r0,@r1
        ; Object decode views can refer into shared transition scratch/cache
        ; ranges. Purge those views without reloading the resident World bank.
        mov.l #$20000000+SlaveArtBank,r1
        mov.l r0,@r1
        mov #0,r0
        mov.l #$20000000+SSZCachedCount,r1
        mov.l r0,@r1
        mov.l #$20000000+SSZCachedEnd,r1
        mov.l r0,@r1
        mov.l #$20000000+MirroredObjectSource,r1
        mov.l r0,@r1
        mov.l r0,@(8,r1)
PlayerBankFinishOrdinary:
        ; Same-stage retries may retain the water compositor. Its palette key
        ; must be reloaded when the selected actor bank's CLUT ownership changes.
        mov.l #StageFrame,r1
        mov.l @r1,r0
        shlr16 r0
        mov.w #$7FF,r1
        and r1,r0
        mov.w #$502,r1
        cmp/eq r1,r0
        bf PlayerBankFinishDone
        mov.l #StageMaskSpace+22400,r1
        mov #0,r0
        mov.l r0,@r1
        mov.l r0,@(4,r1)
PlayerBankFinishDone:
        rts
        nop
        lits
        cnop 0,4
PlayerBankLive: dc.l 0
PlayerPalettePending: dc.l 0


; Transition-only bank segments: positive counts copy longs, -1 patches words,
; -2 expands a resident actor's sixteen nibble-to-CLUT entries into pair words.
PlayerBankTransfer:
        cmp/pz r6
        bf PlayerBankSpecial
PlayerBankTransferLong:
        mov.l @r5+,r0
        mov.l r0,@r4
        add #4,r4
        dt r6
        bf PlayerBankTransferLong
        bra PlayerBankTransferDone
        nop
PlayerBankSpecial:
        mov r6,r0
        cmp/eq #-3,r0
        bt PlayerBankLZ
        cmp/eq #-1,r0
        bf PlayerBankPairs
PlayerBankPatchWord:
        mov.w @r5+,r0
        cmp/eq #-1,r0
        bt PlayerBankTransferDone
        mov r4,r6
        add r0,r6
        mov.w @r5+,r0
        mov.w r0,@r6
        bra PlayerBankPatchWord
        nop
PlayerBankPairs:
        mov #0,r6
PlayerBankPairLoop:
        mov r6,r0
        shlr2 r0
        shlr2 r0
        mov.b @(r0,r5),r1
        extu.b r1,r1
        shll8 r1
        mov r6,r0
        and #15,r0
        mov.b @(r0,r5),r0
        extu.b r0,r0
        or r1,r0
        mov.w r0,@r4
        add #2,r4
        add #1,r6
        mov.w #256,r0
        cmp/eq r0,r6
        bf PlayerBankPairLoop
PlayerBankTransferDone:
        mov.l #PlayerBankSegment,r0
        jmp @r0
        nop
        lits

; A transition-only whole-bank LZ4 block: long decoded length then tokens.
; Reuse the resident common decoder; never decode cartridge art per frame.
PlayerBankLZ:
        sts.l pr,@-r15
        mov.l r3,@-r15
        mov.l r7,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r11,@-r15
        mov.l @r5+,r2
        mov r5,r7
        mov r4,r11
        mov.l #CommonLZToken,r0
        jsr @r0
        nop
        mov.l @r15+,r11
        mov.l @r15+,r9
        mov.l @r15+,r8
        mov.l @r15+,r7
        mov.l @r15+,r3
        lds.l @r15+,pr
        bra PlayerBankTransferDone
        nop
        lits

PlayerBankBeginTransfer:
        mov r1,r7
        mov.l #$20004020,r3
        mov.l @r3,r3
        mov.l @(8,r3),r0
        cmp/pz r0
        bf PlayerBankBeginReady
        mov.l #PlayerBankClearTails,r0
        jsr @r0
        nop
        mov.l #SonicCache,r1
        mov.w #SonicCacheBytes/4,r2
        mov.l #PlayerBankBootClearLoop,r3
        jsr @r3
        mov #0,r0
PlayerBankBeginReady:
        mov r7,r1
        mov.l #$20004020,r3
        mov.l @r3,r3
        mov.l #PlayerBankSegment,r0
        jmp @r0
        nop
        lits

; Complete either art ($6011) or palette ($6013) without reusing an old ACK.
PlayerBankCopiedResident:
        mov r7,r1
        mov.l #$20000000+PlayerBankDirty,r4
        mov.l #$20000000+PlayerBankLive,r0
        mov.l @r0,r0
        tst r0,r0
        bf PlayerBankDirtyReady
        mov #1,r0
PlayerBankDirtyReady:
        mov.l r0,@r4
        mov.l #$FFFFFE92,r4
        mov #$11,r0
        mov.b r0,@r4
        mov.w @r1,r2 ; Echo the actual art or palette transaction command.
        mov.l #SlaveHudAck,r0
        jmp @r0
        nop
        lits
