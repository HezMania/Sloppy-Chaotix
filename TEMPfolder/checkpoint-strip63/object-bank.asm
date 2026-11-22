        include "32x/generated/mm-bank-layout.asm"
; Transition-only ROM transfers: TTZ/BBZ/SSZ/AA/MM share the resident art RAM.
; Normal gameplay sprite reads remain entirely in SDRAM.
SwitchObjectBank:
        sts.l pr,@-r15
        mov.l r2,@-r15
        mov.l #StageFrame,r0
        mov.l @r0,r0
        shlr16 r0
        shlr8 r0
        and #15,r0
        cmp/eq #5,r0
        bf ObjectCheckAAStage
        mov #4,r4
        mov.l #StageFrame,r0
        mov.l @r0,r0
        shlr16 r0
        shlr8 r0
        shlr2 r0
        shlr2 r0
        and #3,r0
        cmp/eq #3,r0
        bf ObjectBankSelected
        mov #5,r4
        bra ObjectBankSelected
        nop
ObjectCheckAAStage:
        cmp/eq #4,r0
        bf ObjectCheckSSZStage
        mov #3,r4
        bra ObjectBankSelected
        nop
ObjectCheckSSZStage:
        cmp/eq #3,r0
        bf ObjectOrdinaryStage
        mov #2,r4
        bra ObjectBankSelected
        nop
ObjectOrdinaryStage:
        mov.l #LevelLayout,r0
        mov.l @r0,r4
        mov r4,r0
        cmp/eq #4,r0
        bf StageKeyReady
        mov.l #StageFrame,r0
        mov.l @r0,r0
        shlr16 r0
        add #-1,r0
        and #255,r0
        add r0,r4
StageKeyReady:
        mov.l #StageLevelBank,r1
        mov.l @r1,r0
        cmp/eq r4,r0
        bt StageMaskReady
        mov.l r4,@r1
        mov r4,r0
        shll2 r0
        shll2 r0
        mov.l #StageMaskSources,r1
        add r0,r1
        mov.l @r1+,r0
        mov.l @r1+,r3
        mov.l @r1+,r5
        mov.l r0,@-r15
        mov.l @r1,r7
        mov.l #StageAnimationPatches,r1
        tst r7,r7
        bt StageNoAnimationPatch
        mov.l #StageMaskSpace,r0
        add r0,r7
StageNoAnimationPatch:
        mov.l r7,@r1
        mov.l #StageAnimationState,r1
        mov #-1,r0
        mov.l r0,@r1
        tst r5,r5
        bt StageNoCapPatch
        mov.l #StageMaskSpace,r1
        add r1,r5
StageNoCapPatch:
        mov.l #StageCapPatches,r1
        mov.l r5,@r1
        mov.l #StageCapsState,r1
        mov #-1,r5
        mov.l r5,@r1
        mov.l @r15+,r0
        mov r0,r1
        mov.l #StageMaskSpace,r2
StageMaskLong:
        mov.l @r1+,r0
        mov.l r0,@r2
        add #4,r2
        dt r3
        bf StageMaskLong
        mov.l #StageMaskSpace,r2
        mov.l @(4,r2),r0
        add r2,r0
        mov.l r0,@(4,r2)
        mov.l @(8,r2),r0
        add r2,r0
        mov.l r0,@(8,r2)
        mov.l @(12,r2),r0
        add r2,r0
        mov.l r0,@(12,r2)
        mov.l #StageMaskBank,r1
        mov.l @r1,r0
        add #1,r0
        mov.l r0,@r1
        ; Both processors may have cached the previous level's mask table.
        mov.l #$FFFFFE92,r1
        mov #$11,r0
        mov.b r0,@r1
StageMaskReady:
        mov.l #UpdateAnimatedMasks,r0
        jsr @r0
        nop
        mov.l #UpdateCapMasks,r0
        jsr @r0
        nop
        mov.l #LevelLayout,r0
        mov.l @r0,r0
        cmp/eq #4,r0
        mov #0,r4
        bf ObjectBankSelected
        mov #1,r4
ObjectBankSelected:
        mov.l #ObjectArtBank,r1
        mov.l @r1,r0
        cmp/eq r4,r0
        bt ObjectBankDone
        mov.l r4,@r1
        mov.l #RotationCacheIDs,r1
        mov #-1,r0
        mov.l r0,@r1
        mov.l r0,@(4,r1)
        mov r4,r0
        mov #2,r1
        cmp/hs r1,r0
        bt ObjectBankSSZ
        tst r4,r4
        bt ObjectBankTTZ
        mov.l #$02160000,r1
        mov.l #BBZBankPalette,r5
        mov.l #BBZResidentBytes/4,r3
        bra ObjectBankCopy
        nop
ObjectBankSSZ:
        mov.l #StageLevelBank,r1
        mov #-1,r0
        mov.l r0,@r1
        mov.l #SSZPaletteState,r1
        mov.l r0,@r1
        mov #0,r0
        mov.l #SSZCachedCount,r1
        mov.l r0,@r1
        mov.l #SSZCachedEnd,r1
        mov.l r0,@r1
        mov.l #BBZWallCount,r1
        mov #0,r0
        mov.l r0,@r1
        mov.l #BBZWallFlags,r1
        mov.l r0,@r1
        mov.l #StageMaskBank,r1
        mov.l @r1,r0
        add #1,r0
        mov.l r0,@r1
        mov r4,r0
        add #-2,r0
        shll2 r0
        mov.l #ObjectResidentSources,r1
        mov.l @(r0,r1),r1
        mov.l #BGPalette,r5
        mov.l #64576/4,r3
        bra ObjectBankCopy
        nop
ObjectBankTTZ:
        mov.l #$020A0000+BGTexture-$06000000,r1
        mov.l #BGPalette,r5
        mov.l #11520,r3
ObjectBankCopy:
        mov.l #BBZTimePaletteState,r0
        mov #-1,r4
        mov.l r4,@r0
        mov.l #BBZLiftPaletteState,r0
        mov #-1,r4
        mov.l r4,@r0
        mov.l #BGTexture,r2
ObjectBankLong:
        mov.l @r1+,r0
        mov.l r0,@r2
        add #4,r2
        dt r3
        bf ObjectBankLong
        mov.l #ObjectArtBank,r0
        mov.l @r0,r0
        mov #4,r1
        cmp/hs r1,r0
        bf ObjectBankNoBackdrop
        mov.l #BGTexture,r1
        mov.l @(32,r1),r0
        add r1,r0
        mov.l #StageMaskSpace,r2
        mov.l #StageFrame,r4
        mov.l @r4,r4
        jsr @r0
        nop
        mov.l #BGPalette,r5
ObjectBankNoBackdrop:
        mov.l #ObjectArtBank,r0
        mov.l @r0,r0
        mov #2,r1
        cmp/hs r1,r0
        bf ObjectBankPaletteCopy
ObjectResidentCacheLayout:
        mov.l #BGTexture,r0
        mov.l @(28,r0),r0
        mov.l #SSZCacheTailOffset,r1
        mov.l r0,@r1
        mov.l #22528+64576,r1
        sub r0,r1
        mov.l #SSZCacheCapacity,r0
        mov.l r1,@r0
ObjectBankPaletteCopy:
        mov.l #BBZWallMasks,r0
        mov.l #ObjectArtBank,r1
        mov.l @r1,r1
        mov #2,r3
        cmp/hs r3,r1
        bf ObjectWallBaseReady
        mov.l #BGTexture,r0
        mov.l @(44,r0),r1
        add r1,r0
ObjectWallBaseReady:
        mov.l #WallMaskBase,r1
        mov.l r0,@r1
        mov.l #$20004200,r2
        mov #64,r3
ObjectBankColor:
        mov.w @r5+,r0
        mov.w r0,@r2
        add #2,r2
        dt r3
        bf ObjectBankColor
ObjectBankDone:
        mov.l #ObjectArtBank,r1
        mov.l @r1,r0
        mov #2,r1
        cmp/hs r1,r0
        bf ObjectBBZPalette
ObjectResidentPalette:
        mov.l #SSZUpdatePalette,r0
        jsr @r0
        nop
        bra ObjectBankReturn
        nop
ObjectBBZPalette:
        mov.l #UpdateBBZTimePalette,r0
        jsr @r0
        nop
        mov.l #UpdateLiftPalette,r0
        jsr @r0
        nop
ObjectBankReturn:
        mov.l @r15+,r2
        lds.l @r15+,pr
        rts
        nop
        lits

; All six original RGB555 sets are resident. Only a stage/time change writes
; the 64 palette entries; no cartridge art or palette reads during gameplay.
UpdateBBZTimePalette:
        mov.l #LevelLayout,r0
        mov.l @r0,r0
        cmp/eq #4,r0
        bf BBZTimePaletteDone
        mov.l #StageFrame,r0
        mov.l @r0,r0
        shlr16 r0
        mov.l #BBZTimePaletteState,r1
        mov.l @r1,r3
        cmp/eq r3,r0
        bt BBZTimePaletteDone
        mov.l r0,@r1
        mov r0,r4
        shlr8 r4
        shlr2 r4
        shlr2 r4
        and #255,r0
        add #-1,r0
        shll2 r0
        add r4,r0
        mov.l #BBZTimePaletteIDs,r1
        mov.b @(r0,r1),r0
        shll2 r0
        shll2 r0
        shll2 r0
        shll r0
        mov.l #BBZTimePalettes,r1
        add r0,r1
        mov.l #BBZActivePalette,r0
        mov.l r1,@r0
        mov.l #$20004200,r2
        mov #64,r3
BBZTimePaletteCopy:
        mov.w @r1+,r0
        mov.w r0,@r2
        add #2,r2
        dt r3
        bf BBZTimePaletteCopy
        mov.l #BBZLiftPaletteState,r0
        mov #-1,r1
        mov.l r1,@r0
BBZTimePaletteDone:
        rts
        nop
        lits
BBZTimePaletteState: dc.l -1
BBZActivePalette: dc.l BBZBankPalette
ObjectResidentSources: dc.l $023E0000,$020F0000,$02000000+MMBankROM,$02000000+MMBankROM
ObjectArtBank: dc.l 0
StageMaskBank: dc.l 0
StageLevelBank: dc.l -1
StageCapPatches: dc.l 0
StageCapsState: dc.l -1
