; Two current rotated poses occupy the otherwise unused end of the BBZ art bank.
; Repeated physics poses blit byte pixels instead of repeating inverse mapping.
CacheRotatedActor:
        ; A changing Super pose and its larger partner are cheaper through
        ; the resident clipped-row path than a cache-fill plus a second blit.
        mov.l #$20000000+SuperPaletteState,r0
        mov.l @r0,r0
        tst r0,r0
        bf RotationCacheExit
        mov.l #LevelLayout,r0
        mov.l @r0,r0
        cmp/eq #4,r0
        bf RotationCacheExit
        mov.l @(60,r6),r0
        tst r0,r0
        bf RotationCacheExit
        tst r12,r12
        bt RotationCacheExit
        mov.l #DrawTarget,r0
        mov.l @r0,r0
        cmp/eq #32,r0
        bt RotationCacheExit
        mov r0,r3
        shlr2 r0
        mov.l #RotationCacheIDs,r2
        add r0,r2
        mov.l @(52,r6),r0
        add #1,r0
        mov #-2,r4
        and r4,r0
        mov r0,r4
        mov.l @(36,r6),r0
        mulu.w r4,r0
        sts macl,r0
        mov.w #3072,r5
        cmp/hi r5,r0
        bt RotationCacheExit
        mov r3,r0
        mov r0,r5
        shll2 r0
        shll2 r0
        shll2 r0
        shll2 r5
        shll2 r5
        shll2 r5
        shll r5
        add r5,r0
        mov.l #BGTexture+BossArtCapacity,r5
        add r0,r5
        mov.l #Command,r1
        mov.l @r1,r0
        mov.l @r2,r3
        cmp/eq r3,r0
        bt RotationCacheReady
        mov.l r0,@r2
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        mov.l r13,@-r15
        mov.l r14,@-r15
        mov.l r4,@-r15
        mov.l r5,@-r15
        mov r5,r8
        mov.l @(4,r6),r4
        mov.l @(8,r6),r5
        shll8 r4
        shll8 r5
        mov.l #ActorRows,r3
        mov.l @(36,r6),r14
RotationCacheRow:
        mov.l @(12,r6),r9
        mov.l @(16,r6),r10
        mov.l @(52,r6),r13
RotationCachePixel:
        cmp/hs r4,r9
        bt RotationCacheTransparent
        cmp/hs r5,r10
        bt RotationCacheTransparent
        mov r10,r0
        shlr8 r0
        shll2 r0
        mov.l @(r0,r3),r1
        mov r9,r0
        shlr8 r0
        mov.b @(r0,r1),r0
        bra RotationCacheStore
        nop
RotationCacheTransparent:
        mov #0,r0
RotationCacheStore:
        mov.b r0,@r8
        add #1,r8
        add r11,r9
        add r12,r10
        dt r13
        bf RotationCachePixel
        mov.l @(52,r6),r0
        and #1,r0
        add r0,r8
        mov.l @(12,r6),r0
        mov.l @(28,r6),r1
        add r1,r0
        mov.l r0,@(12,r6)
        mov.l @(16,r6),r0
        mov.l @(32,r6),r1
        add r1,r0
        mov.l r0,@(16,r6)
        dt r14
        bf RotationCacheRow
        mov.l @r15+,r5
        mov.l @r15+,r4
        mov.l @r15+,r14
        mov.l @r15+,r13
        mov.l @r15+,r10
        mov.l @r15+,r9
        mov.l @r15+,r8
RotationCacheReady:
        mov.l r5,@r6
        mov.l r4,@(4,r6)
        mov.l r4,@(20,r6)
        mov #0,r0
        mov.l r0,@(12,r6)
        mov.l r0,@(16,r6)
        mov.l r0,@(28,r6)
        mov #0,r12
        mov.w #256,r11
        mov.l r11,@(32,r6)
        mov.l #Command,r1
RotationCacheExit:
        rts
        nop
        lits
        cnop 0,4
RotationCacheIDs: dc.l -1,-1
