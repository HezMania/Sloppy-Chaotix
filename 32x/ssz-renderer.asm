; SSZ uses lossless resident RLE, decoded only when a different raw pose is needed.
; Its ordinary 32X sprites are in front of native terrain, so the inactive
; 22,528-byte native-mask bank plus unused tail of the resident art bank form a
; packed multi-pose cache. A full cache wraps as a unit; up to 64 immutable
; decoded sources coexist without size-class thrash. Rotation RAM is untouched.
        include "32x/generated/ssz-bank-layout.asm"
SSZResolvePrimitive:
        sts.l pr,@-r15
        mov.l r1,@-r15
        mov.w #$7FFF,r2
        and r2,r0
        shll2 r0
        shll2 r0
        mov r0,r2
        mov.l #BGTexture,r1
        mov.l @(4,r1),r0
        add r0,r2
        add r1,r2
        mov.l r2,@-r15
        mov.l @r2,r9
        add r1,r9
        mov.w @(4,r2),r0
        mov r0,r3
        mov.w @(6,r2),r0
        mov r0,r4
        bsr SSZDecodePose
        nop
        mov.l @r15+,r2
        mov.l @r15+,r1
        mov.w @(8,r2),r0
        mov r0,r3
        mov.w @(10,r2),r0
        mov r0,r4
        mov.w @(12,r2),r0
        mov.w #256,r5
        cmp/eq r5,r0
        mov #0,r12
        bt SSZPrimitiveReady
        mov r0,r7
        mov.l #SSZVerticalDescriptor,r5
        mov.l r9,@r5
        mov r3,r0
        mov.w r0,@(4,r5)
        mov r7,r0
        mov.w r0,@(6,r5)
        mov.w @(14,r2),r0
        mov.l r0,@(8,r5)
        mov r5,r9
        mov #1,r12
SSZPrimitiveReady:
        mov.l r3,@(4,r6)
        mov.l r4,@(8,r6)
        lds.l @r15+,pr
        rts
        nop
        lits

SSZDecodePose:
        mulu.w r3,r4
        sts macl,r2
        mov.l #SSZCachedCount,r5
        mov.l @r5,r10
        mov.l #SSZCachedSources,r5
        tst r10,r10
        bt SSZCacheReset
SSZCacheSearch:
        mov.l @r5,r0
        cmp/eq r9,r0
        bf SSZCacheSearchNext
        bra SSZCacheFound
        nop
SSZCacheSearchNext:
        add #8,r5
        dt r10
        bf SSZCacheSearch
SSZCacheMiss:
        mov.l #SSZCachedEnd,r5
        mov.l @r5,r8
        mov r8,r0
        add r2,r0
        mov.l #SSZCacheFirstBytes,r10
        mov.l @r10,r10
        cmp/hs r10,r8
        bt SSZCacheGapProbe
        cmp/hi r10,r0
        bf SSZCacheSizeReady
        mov.l #SSZCacheFirstEnd,r5
        mov.l r8,@r5
        mov r10,r8
        bra SSZCacheTailProbe
        nop
SSZCacheGapProbe:
        mov.l #SSZCacheFirstEnd,r5
        mov.l @r5,r0
        add r2,r0
        cmp/hi r10,r0
        bt SSZCacheTailProbe
        mov.l @r5,r8
        bra SSZCacheSizeReady
        nop
SSZCacheTailProbe:
        mov r8,r0
        add r2,r0
        mov.l #SSZCacheCapacity,r10
        mov.l @r10,r10
        cmp/hi r10,r0
        bf SSZCacheSizeReady
        ; Only the CTTZ boss retains non-overwritten poses on a cursor wrap.
        ; Both spans have monotone cursors. Every old block whose start is
        ; crossed is removed below, so no retained block straddles a cursor.
        mov.l #$20000000+ObjectArtBank,r5
        mov.l @r5,r0
        cmp/eq #13,r0
        bf SSZCacheReset
        mov #0,r8
        mov.l #SSZCacheFirstEnd,r5
        mov.l r8,@r5
        mov.l #SSZCachedEnd,r5
        mov.l r8,@r5
        bra SSZCacheMiss
        nop
SSZCacheSizeReady:
        mov.l #SSZCachedCount,r5
        mov.l @r5,r10
        mov #64,r0
        cmp/hs r0,r10
        bf SSZCacheAllocate
SSZCacheReset:
        mov #0,r8
        mov #0,r10
        mov.l #SSZCachedCount,r5
        mov.l r8,@r5
        mov.l #SSZCachedEnd,r5
        mov.l r8,@r5
        mov.l #SSZCacheFirstEnd,r5
        mov.l r8,@r5
        bra SSZCacheMiss
        nop
SSZCacheAllocate:
        mov.l #SSZCachedCount,r5
        mov r10,r0
        add #1,r0
        mov.l r0,@r5
        shll2 r10
        shll r10
        mov.l #SSZCachedSources,r5
        add r10,r5
        mov.l r9,@r5
        mov.l #SSZCacheFirstBase,r0
        mov.l @r0,r0
        mov.l #SSZCacheFirstBytes,r10
        mov.l @r10,r10
        cmp/hs r10,r8
        bf SSZCacheAddressReady
        mov.l #SSZCacheTailOffset,r0
        mov.l @r0,r0
        mov.l #BGTexture,r10
        add r10,r0
        mov.l #SSZCacheFirstBytes,r10
        mov.l @r10,r10
        sub r10,r0
SSZCacheAddressReady:
        add r8,r0
        mov.l r0,@(4,r5)
        mov.l #$20000000+ObjectArtBank,r7
        mov.l @r7,r7
        mov #13,r11
        cmp/eq r11,r7
        bf SSZCacheRetained
        mov.l r0,@-r15
        mov.l r1,@-r15
        mov.l r10,@-r15
        mov r0,r11
        add r2,r11
        mov.l #SSZCachedCount,r5
        mov.l @r5,r10
        mov r10,r12
        shll2 r12
        shll r12
        mov.l #SSZCachedSources,r5
        add r5,r12
SSZCacheRetainScan:
        cmp/hs r12,r5
        bt SSZCacheRetainDone
        mov.l @r5,r1
        cmp/eq r9,r1
        bt SSZCacheRetainNext
        mov.l @(4,r5),r7
        cmp/hs r0,r7
        bf SSZCacheRetainNext
        cmp/hs r11,r7
        bt SSZCacheRetainNext
        ; Swap-delete removes only metadata, never copies decoded artwork.
        add #-8,r12
        mov.l @r12,r1
        mov.l r1,@r5
        mov.l @(4,r12),r1
        mov.l r1,@(4,r5)
        add #-1,r10
        bra SSZCacheRetainScan
        nop
SSZCacheRetainNext:
        add #8,r5
        bra SSZCacheRetainScan
        nop
SSZCacheRetainDone:
        mov.l #SSZCachedCount,r5
        mov.l r10,@r5
        mov.l @r15+,r10
        mov.l @r15+,r1
        mov.l @r15+,r0
SSZCacheRetained:
        add r2,r8
        add #3,r8
        mov #-4,r5
        and r5,r8
        cmp/hi r10,r8
        bt SSZCacheStoreEnd
        mov.l #SSZCacheFirstEnd,r5
        mov.l r8,@r5
        mov.l #SSZCachedEnd,r5
        mov.l @r5,r10
        cmp/hs r8,r10
        bt SSZCacheEndReady
SSZCacheStoreEnd:
        mov.l #SSZCachedEnd,r5
        mov.l r8,@r5
SSZCacheEndReady:
        mov r0,r8
        mov.l #MirroredObjectSource,r5
        mov #0,r0
        mov.l r0,@r5
        mov.l r0,@(8,r5)
SSZDecodeInto:
        mov r8,r11
        mov r9,r7
        cmp/pz r7
        bt SSZSourceAddressReady
        mov.l #$00FFFFFF,r0
        and r0,r7
        mov.l #$06000000,r0
        or r0,r7 ; tagged water keys always reference resident SDRAM
SSZSourceAddressReady:
        mov #0,r12
        mov.b @r7+,r0
        mov #5,r5
        cmp/hs r5,r0
        bf SSZStageCodec
        mov.l #CommonLZDecode,r5
        jmp @r5
        nop
SSZStageCodec:
        mov #3,r5
        cmp/hs r5,r0
        bf SSZLegacyCodec
        mov r0,r12
        mov.l #BGTexture,r5
        mov.l @(52,r5),r0
        add r5,r0
        jmp @r0
        nop
SSZLegacyCodec:
        tst r0,r0
        bt SSZRLEToken
        mov r7,r12
        cmp/eq #2,r0
        bf SSZPalette16
        add #-12,r7
SSZPalette16:
        add #16,r7
        shlr r2
SSZRLEToken:
        mov.b @r7+,r0
        extu.b r0,r0
        mov r0,r5
        and #127,r0
        add #1,r0
        mov r0,r10
        sub r10,r2
        mov r5,r0
        tst #128,r0
        bf SSZRLELiteral
        mov.b @r7+,r0
SSZRLERun:
        mov.b r0,@r11
        add #1,r11
        dt r10
        bf SSZRLERun
        bra SSZRLENext
        nop
SSZRLELiteral:
        mov.b @r7+,r0
        mov.b r0,@r11
        add #1,r11
        dt r10
        bf SSZRLELiteral
SSZRLENext:
        tst r2,r2
        bf SSZRLEToken
        tst r12,r12
        bt SSZDecodedFinish
        ; Expand local four-bit colors backwards in the same decoded cache
        ; allocation. Unread packed bytes are never overwritten.
        mulu.w r3,r4
        sts macl,r2
        mov r8,r10
        add r2,r10
        shlr r2
        mov r8,r11
        add r2,r11
SSZExpandPairs:
        add #-1,r11
        mov.b @r11,r0
        extu.b r0,r5
        and #15,r0
        mov.b @(r0,r12),r0
        add #-1,r10
        mov.b r0,@r10
        mov r5,r0
        shlr2 r0
        shlr2 r0
        mov.b @(r0,r12),r0
        add #-1,r10
        mov.b r0,@r10
        dt r2
        bf SSZExpandPairs
SSZDecodedFinish:
        cmp/pz r9
        bt SSZCacheHit
        ; Tint only a newly decoded wet variant; dry and wet keys coexist.
        sts.l pr,@-r15
        mov #-1,r12
        mov.l #WaterSelectRing,r0
        jsr @r0
        nop
        lds.l @r15+,pr
SSZCacheHit:
        mov r8,r9
        rts
        nop
SSZCacheFound:
        mov.l @(4,r5),r9
        rts
        nop
        lits
SSZCachedCount: dc.l 0
SSZCachedEnd: dc.l 0
SSZCachedSources: dcb.l 128,0
; First-fit backfill retains small poses in the gap before the split RAM span.
SSZCacheFirstEnd: dc.l 0
SSZCacheFirstBase: dc.l StageMaskSpace
SSZCacheFirstBytes: dc.l 22528
SSZCacheTailOffset: dc.l SSZPackedBytes
SSZCacheCapacity: dc.l 22528+SSZTailCacheBytes
SSZVerticalDescriptor: dcb.l 3,0

SSZUpdatePalette:
        mov.l #StageFrame,r0
        mov.l @r0,r4
        ; World Entrance owns a source-exact dynamic extended palette.
        ; Read its zone nibble without consuming the full frame/key argument.
        mov.b @r0,r0
        and #15,r0 ; World Entrance and all boss banks own dynamic palettes
        mov #8,r1
        cmp/hs r1,r0
        bf WorldPaletteReady
        mov.l #BGTexture,r1
        mov.l @(40,r1),r0
        add r1,r0
        jmp @r0
        nop
WorldPaletteReady:
        shlr16 r4
        mov.l #SSZPaletteState,r1
        mov.l @r1,r0
        cmp/eq r4,r0
        bt SSZPaletteDone
        mov.l r4,@r1
        mov r4,r0
        and #255,r0
        add #-1,r0
        shll2 r0
        mov r4,r3
        shlr8 r3
        shlr2 r3
        shlr2 r3
        mov #3,r1
        and r1,r3
        add r3,r0
        mov.l #ObjectArtBank,r1
        mov.l @r1,r1
        mov #6,r3
        cmp/eq r3,r1
        bt CTTZPaletteIndirect
        mov r0,r3
        shll r0
        add r3,r0
        shll2 r0
        shll2 r0
        shll2 r0 ; Exact palette stride192 =3*64.
        mov.l #BGTexture,r1
        mov.l @(8,r1),r3
        add r3,r1
        add r0,r1
        bra SSZPaletteCopy
        nop
CTTZPaletteIndirect:
        shll2 r0
        mov.l #BGTexture,r1
        mov.l @(8,r1),r3
        add r1,r3
        mov.l @(r0,r3),r0
        add r0,r1
SSZPaletteCopy:
        mov.l #$20000000+BossPaletteTarget,r2
        mov.l @r2,r2
        mov #96,r3
SSZPaletteWord:
        mov.w @r1+,r0
        mov.w r0,@r2
        add #2,r2
        dt r3
        bf SSZPaletteWord
SSZPaletteDone:
        rts
        nop
        lits
SSZPaletteState: dc.l -1

        include "32x/common-lz.asm"
