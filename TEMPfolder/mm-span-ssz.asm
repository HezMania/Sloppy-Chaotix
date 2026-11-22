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
        mov r2,r12
        add #14,r12
        mov.w @r12,r12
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
        lds.l @r15+,pr
        rts
        mov.l r4,@(8,r6)
        lits

SSZDecodePose:
        mulu.w r3,r4
        sts macl,r2
        mov.l #SSZCachedCount,r5
        mov.l @r5,r10
        mov.l #SSZCachedSources,r5
        tst r10,r10
        bt SSZCacheMiss
SSZCacheSearch:
        mov.l @r5,r0
        cmp/eq r9,r0
        bt SSZCacheFound
        add #8,r5
        dt r10
        bf SSZCacheSearch
SSZCacheMiss:
        mov.l #SSZCachedEnd,r5
        mov.l @r5,r8
        mov r8,r0
        add r2,r0
        mov.w #22528,r10
        cmp/hs r10,r8
        bt SSZCacheTailProbe
        cmp/hi r10,r0
        bf SSZCacheSizeReady
        mov r10,r8
        mov r8,r0
        add r2,r0
SSZCacheTailProbe:
        mov.l #SSZCacheCapacity,r10
        mov.l @r10,r10
        cmp/hi r10,r0
        bt SSZCacheReset
SSZCacheSizeReady:
        mov.l #SSZCachedCount,r5
        mov.l @r5,r10
        mov #64,r0
        cmp/hs r0,r10
        bf SSZCacheAllocate
SSZCacheReset:
        mov #0,r8
        mov #0,r10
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
        mov.l #StageMaskSpace,r0
        mov.w #22528,r10
        cmp/hs r10,r8
        bf SSZCacheAddressReady
        mov.l #SSZCacheTailOffset,r0
        mov.l @r0,r0
        mov.l #BGTexture-22528,r10
        add r10,r0
SSZCacheAddressReady:
        add r8,r0
        mov.l r0,@(4,r5)
        add r2,r8
        add #3,r8
        mov #-4,r5
        and r5,r8
        mov.l #SSZCachedEnd,r5
        mov.l r8,@r5
        mov r0,r8
        mov.l #MirroredObjectSource,r5
        mov #0,r0
        mov.l r0,@r5
        mov r8,r11
        mov r9,r7
        mov #0,r12
        mov.b @r7+,r0
        tst r0,r0
        bt SSZRLEToken
        mov r7,r12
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
        bt SSZCacheHit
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
SSZCacheTailOffset: dc.l SSZPackedBytes
SSZCacheCapacity: dc.l 22528+SSZTailCacheBytes
SSZVerticalDescriptor: dcb.l 3,0

SSZUpdatePalette:
        mov.l #StageFrame,r0
        mov.l @r0,r4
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
        mov r0,r3
        shll2 r0
        shll2 r0
        shll2 r0
        shll r0
        shll2 r3
        shll2 r3
        shll2 r3
        add r3,r0
        mov.l #BGTexture,r1
        mov.l @(8,r1),r3
        add r3,r1
        add r0,r1
        mov.l #$20004200,r2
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

