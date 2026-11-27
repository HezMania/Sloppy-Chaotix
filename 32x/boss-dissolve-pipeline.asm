; Original mode5 pixel debris. Slave owns RNG, pool and full-screen overlay.
; Source pixel traversal and stable particle ordering are retained exactly.
BossDissolveInit:
        sts.l pr,@-r15
        mov.l r0,@-r15
        mov.l r1,@-r15
        mov.l r2,@-r15
        mov.l r3,@-r15
        mov.l r4,@-r15
        mov.l r5,@-r15
        mov.l r6,@-r15
        mov.l r7,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        mov.l r11,@-r15
        mov.l r12,@-r15
        mov.l r13,@-r15
        mov.l r14,@-r15
        mov r7,r2
        bsr BDP_Header
        nop
        mov.l #BossParticlePoolAddress,r0
        mov.l r0,@r1
        mov.l @(44,r2),r0
        add r2,r0
        mov.l #$20000000,r3
        or r3,r0
        add #127,r0
        add #1,r0
        mov.l r0,@(4,r1)
        mov.l @(32,r2),r0
        add r2,r0
        mov.l #BossDissolveDataOffset-EggBankInit,r3
        add r3,r0
        mov.l @r0,r0
        add r2,r0
        mov.l r0,@(16,r1)
        mov.w #512,r3
        add r3,r0
        mov.l r0,@(12,r1)
        add r3,r0
        mov.l r0,@(20,r1)
        mov #0,r0
        mov.l r0,@(52,r1)
        bsr BD_Init
        nop
        mov.l @r15+,r14
        mov.l @r15+,r13
        mov.l @r15+,r12
        mov.l @r15+,r11
        mov.l @r15+,r10
        mov.l @r15+,r9
        mov.l @r15+,r8
        mov.l @r15+,r7
        mov.l @r15+,r6
        mov.l @r15+,r5
        mov.l @r15+,r4
        mov.l @r15+,r3
        mov.l @r15+,r2
        mov.l @r15+,r1
        mov.l @r15+,r0
        lds.l @r15+,pr
        rts
        nop
        lits

; R2=resident bank; return R1=shared uncached particle header.
BDP_Header:
        mov.l @(44,r2),r1
        add r2,r1
        mov.l #$20000000,r0
        or r0,r1
        rts
        add #16,r1
        lits
; Cache controls use the decoder's cached alias. R2=bank, R3=first bytes,
; R5=first base. Reset logical cursors when changing pool ownership.
BDP_Cache:
        mov.l #BossCacheFirstBaseAddress,r0
        mov.l r5,@r0
        mov.l #BossCacheFirstBytesAddress,r0
        mov.l r3,@r0
        mov.l @(28,r2),r5
        mov.l #BossResidentCapacity,r0
        sub r5,r0
        add r3,r0
        mov.l #BossCacheCapacityAddress,r5
        mov.l r0,@r5
        mov #0,r0
        mov.l #BossCacheCountAddress,r5
        mov.l r0,@r5
        mov.l #BossCacheEndAddress,r5
        mov.l r0,@r5
        mov.l #BossCacheFirstEndAddress,r5
        rts
        mov.l r0,@r5
        lits

BossDissolveSpawn:
        mov.l r2,@-r15
        mov.l r3,@-r15
        mov.l r4,@-r15
        mov.l r5,@-r15
        mov.l r6,@-r15
        mov.l r7,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        mov.l r11,@-r15
        mov.l r12,@-r15
        mov.l r13,@-r15
        mov.l r14,@-r15
        mov r1,r10
        mov.l @(56,r14),r7
        mov.l #EggBankOffset,r0
        add r7,r0
        mov.l @r0,r0
        mov r7,r2
        sub r0,r2
        bsr BDP_Header
        nop
        mov r1,r14
        mov.l @(8,r14),r0
        mov.w #2048,r3
        cmp/hs r3,r0
        bf BDP_SpawnHasCapacity
        bra BDP_SpawnExit
        nop
BDP_SpawnHasCapacity:
        mov.l @(52,r14),r0
        tst r0,r0
        bf BDP_Reserved
        mov #1,r0
        mov.l r0,@(52,r14)
        mov.l #BossParticlePoolAddress+16384,r5
        mov.w #5632,r3
        bsr BDP_Cache
        nop
BDP_Reserved:
        mov.l @(40,r6),r0
        mov.l r0,@(24,r14)
        mov.l @(44,r6),r0
        mov.l r0,@(28,r14)
        add #-6,r10
        mov.w @r10+,r0
        extu.w r0,r0
        shll2 r0
        mov.l @r2,r1
        add r2,r1
        mov.l @(r0,r1),r1
        add r2,r1
        mov.w @r10,r0
        mov.l r0,@(44,r14)
        mov.w @(2,r1),r0
        mov.l @(44,r14),r5
        mov #1,r3
        tst r3,r5
        bt BDP_AnchorX
        neg r0,r0
        add #-1,r0
BDP_AnchorX:
        mov.l @(24,r14),r3
        add r3,r0
        mov.l r0,@(24,r14)
        mov.w @(4,r1),r0
        mov #2,r3
        tst r3,r5
        bt BDP_AnchorY
        neg r0,r0
        add #-1,r0
BDP_AnchorY:
        mov.l @(28,r14),r3
        add r3,r0
        mov.l r0,@(28,r14)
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
        mov.l r0,@(32,r14)
        mov.w @(6,r1),r0
        mov r0,r4
        mov.l r0,@(36,r14)
        if BossRowCodec
        mov #0,r0
        mov.l r0,@(40,r14)
        endif
        mov.w @(14,r1),r0
        cmp/eq #4,r0
        bf BDP_NotRaw
        mov r9,r13
        bra BDP_RowsReady
        nop
BDP_NotRaw:
        if BossRowCodec
        cmp/eq #3,r0
        bt BDP_RowStream
        cmp/eq #5,r0
        bf BDP_NotRowCodec
BDP_RowStream:
        mov.l r9,@(48,r14)
        mov.l r0,@(40,r14)
        mov #0,r0
        mov.l r0,@(56,r14)
        bra BDP_RowsReady
        nop
BDP_NotRowCodec:
        endif
        cmp/eq #2,r0
        bf BDP_PixelStream
        mov.w @r9,r0
        extu.w r0,r0
        add r0,r9 ; monochrome prefix precedes the unchanged compressed pixels
BDP_PixelStream:
        mov.l #EggDecodePoseAddress,r0
        jsr @r0
        nop
        mov r9,r13
BDP_RowsReady:
        mov.l @(36,r14),r11
        mov #1,r10
        mov.l @(44,r14),r0
        tst #1,r0
        bt BDP_Row
        mov #-1,r10
BDP_Row:
        if BossRowCodec
        mov.l @(40,r14),r0
        tst r0,r0
        bt BDP_RowDecoded
        cmp/eq #5,r0
        bt BDP_RawRow
        mov.l r11,@-r15
        mov.l @(48,r14),r1
        mov.l @(56,r14),r2
        mov.l @(32,r14),r3
        mov.l #BossDecodeIndexedRow,r0
        mov.l @(32,r15),r5 ; original private kernel base, below saved row count
        add r5,r0
        jsr @r0
        nop
        mov r11,r13
        mov.l @r15+,r11
        bra BDP_RowAdvance
        nop
BDP_RawRow:
        mov.l @(48,r14),r13
        mov.l @(56,r14),r0
        shll r0
        mov.w @(r0,r13),r0
        extu.w r0,r0
        add r0,r13
BDP_RowAdvance:
        mov.l @(56,r14),r0
        add #1,r0
        mov.l r0,@(56,r14)
BDP_RowDecoded:
        endif
        mov.l @(32,r14),r12
        mov.l @(24,r14),r3
        mov.l @(28,r14),r4
BDP_Pixel:
        mov.b @r13+,r2
        extu.b r2,r2
        mov r14,r1
        bsr BD_SpawnPixel
        nop
        mov.l @(8,r14),r0
        mov.w #2048,r1
        cmp/hs r1,r0
        bt BDP_SpawnExit
        add r10,r3
        dt r12
        bf BDP_Pixel
        mov.l @(28,r14),r0
        mov #1,r1
        mov.l @(44,r14),r2
        mov r2,r5
        mov #2,r2
        tst r2,r5
        bt BDP_NextRow
        mov #-1,r1
BDP_NextRow:
        add r1,r0
        mov.l r0,@(28,r14)
        dt r11
        bf BDP_Row
BDP_SpawnExit:
        mov.l @r15+,r14
        mov.l @r15+,r13
        mov.l @r15+,r12
        mov.l @r15+,r11
        mov.l @r15+,r10
        mov.l @r15+,r9
        mov.l @r15+,r8
        mov.l @r15+,r7
        mov.l @r15+,r6
        mov.l @r15+,r5
        mov.l @r15+,r4
        mov.l @r15+,r3
        mov.l @r15+,r2
        mov.l #KReturn,r0
        add r7,r0
        jmp @r0
        nop
        lits

BossDissolveTick:
        mov.l r2,@-r15
        mov.l r3,@-r15
        mov.l r4,@-r15
        mov.l r5,@-r15
        mov.l r6,@-r15
        mov.l r7,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        mov.l r11,@-r15
        mov.l r12,@-r15
        mov.l r13,@-r15
        mov.l r14,@-r15
        mov.l @r14,r3 ; original frame origin saved by EggSpecial
        mov.l @(48,r14),r4
        mov.l #EggBucketsReadyAddress,r0
BDP_Wait:
        ; Observe a second live mailbox so an emulator's repeated-read idle
        ; heuristic cannot suspend this private synchronization barrier.
        mov.l #BossObjectWorkerStatusAddress,r1
        mov.l @r1,r1
        mov.l @r0,r1
        mov #2,r2
        cmp/eq r2,r1
        bf BDP_Wait
        mov.l @(56,r14),r7
        mov.l #EggBankOffset,r0
        add r7,r0
        mov.l @r0,r0
        mov r7,r2
        sub r0,r2
        bsr BDP_Header
        nop
        mov r1,r14
        mov.l @(8,r14),r12
        tst r12,r12
        bf BDP_NonEmpty
        bra BDP_Empty
        nop
BDP_NonEmpty:
        mov r3,r0
        mov.l r0,@(40,r14)
        mov.l r6,@(44,r14)
        mov.l r4,@(48,r14)
        mov.w #320,r4
        mov.w #224,r6
        mov #-1,r7
        mov #-1,r13
        mov.l @r14,r10
        mov r10,r11
BDP_Update:
        mov.w @(6,r10),r0
        extu.w r0,r0
        mov r0,r5
        shlr8 r0
        shlr r0
        mov r0,r2
        mov r5,r0
        shlr2 r0
        shlr r0
        and #63,r0
        add #32,r0
        cmp/hi r0,r2
        bt BDP_Cull
        include "32x/boss-dissolve-position-inline.asm"
        cmp/pz r0
        bf BDP_Cull
        cmp/pz r3
        bf BDP_Cull
        mov.w #320,r1
        cmp/hs r1,r0
        bt BDP_Cull
        mov.w #224,r1
        cmp/hs r1,r3
        bt BDP_Cull
        cmp/ge r4,r0
        bt BDP_MinY
        mov r0,r4
BDP_MinY:
        cmp/ge r6,r3
        bt BDP_MaxX
        mov r3,r6
BDP_MaxX:
        cmp/gt r7,r0
        bf BDP_MaxY
        mov r0,r7
BDP_MaxY:
        cmp/gt r13,r3
        bf BDP_Draw
        mov r3,r13
BDP_Draw:
        shll8 r3
        shll r3
        add r0,r3
        mov.l @(40,r14),r1
        add r1,r3
        mov.b @(4,r10),r0
        mov.b r0,@r3
        mov.l @r10,r0
        mov.l r0,@r11
        mov.l @(4,r10),r0
        mov.l r0,@(4,r11)
        mov.w @(6,r10),r0
        extu.w r0,r0
        mov.w #512,r1
        add r1,r0
        mov.w r0,@(6,r11)
        add #8,r11
BDP_Cull:
        add #8,r10
        dt r12
        bf BDP_Update
        mov.l r4,@(24,r14)
        mov.l r6,@(28,r14)
        mov.l r7,@(32,r14)
        mov.l r13,@(36,r14)
        mov.l @r14,r0
        mov r11,r1
        sub r0,r1
        shlr2 r1
        shlr r1
        mov.l r1,@(8,r14)
        tst r1,r1
        bf BDP_Dirty
        mov #0,r0
        mov.l r0,@(52,r14)
        mov.l @(28,r15),r7
        ; R7 remains the private kernel base; recover resident bank.
        mov.l #EggBankOffset,r0
        add r7,r0
        mov.l @r0,r0
        mov r7,r2
        sub r0,r2
        mov.l #BossParticlePoolAddress,r5
        mov.w #22016,r3
        bsr BDP_Cache
        nop
BDP_Dirty:
        mov.l @(32,r14),r0
        cmp/pz r0
        bf BDP_TickExit
        mov.l @(44,r14),r6
        mov.l @(20,r6),r1
        mov.l @(24,r14),r0
        mov.l r0,@r1
        mov.l @(32,r14),r2
        sub r0,r2
        add #1,r2
        mov.l @(28,r14),r0
        mov.l r0,@(4,r1)
        mov.l @(36,r14),r3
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
        bra BDP_TickExit
        nop
BDP_Empty:
        mov.l @(52,r14),r0
        tst r0,r0
        bt BDP_TickExit
        mov #0,r0
        mov.l r0,@(52,r14)
        mov.l @(28,r15),r7
        mov.l #EggBankOffset,r0
        add r7,r0
        mov.l @r0,r0
        mov r7,r2
        sub r0,r2
        mov.l #BossParticlePoolAddress,r5
        mov.w #22016,r3
        bsr BDP_Cache
        nop
BDP_TickExit:
        mov.l @r15+,r14
        mov.l @r15+,r13
        mov.l @r15+,r12
        mov.l @r15+,r11
        mov.l @r15+,r10
        mov.l @r15+,r9
        mov.l @r15+,r8
        mov.l @r15+,r7
        mov.l @r15+,r6
        mov.l @r15+,r5
        mov.l @r15+,r4
        mov.l @r15+,r3
        mov.l @r15+,r2
        mov.l #KReturn,r0
        add r7,r0
        jmp @r0
        nop
        lits
        cnop 0,4
BossDissolveDataOffset:
        dc.l 0
        include "32x/boss-dissolve-kernel.asm"
