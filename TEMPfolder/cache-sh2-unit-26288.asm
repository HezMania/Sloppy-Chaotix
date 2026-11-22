 org $0603F200
SSZCachedCount: equ $6038268
SSZCachedEnd: equ $603826C
SSZCachedSources: equ $6038270
SSZCacheFirstEnd: equ $6038470
SSZCacheFirstBase: equ $6038474
SSZCacheFirstBytes: equ $6038478
SSZCacheTailOffset: equ $603847C
SSZCacheCapacity: equ $6038480
MirroredObjectSource: equ $603DB58
ObjectArtBank: equ $603A6D4
Entry:
 mov.w #$F0,r0
 ldc r0,sr
 mov.l #$FFFFFE92,r1
 mov #$11,r0
 mov.b r0,@r1
 mov.l #$60206E0,r6
TestLoop:
 mov #0,r14
 mov.l @r6,r9
 mov #-1,r0
 cmp/eq r0,r9
 bf NotDone
 bra TestDone
 nop
NotDone:
 tst r9,r9
 bt Reset
 mov.l @(4,r6),r4
 mov #1,r3
 mov.l #$6038034,r0
 jsr @r0
 nop
 mov.l r9,@(12,r6)
 mov.l #$0603FF00,r0
 cmp/eq r0,r15
 bt StackOK
 mov #6,r14
 bra SaveResult
 nop
StackOK:
 bsr Validate
 nop
 bra SaveResult
 nop
Reset:
 mov.l #SSZCacheFirstBytes,r0
 mov.l @(4,r6),r1
 mov.l r1,@r0
 mov.l @(8,r6),r2
 add r1,r2
 mov.l #SSZCacheCapacity,r0
 mov.l r2,@r0
 mov.l #SSZCacheFirstBase,r0
 mov.l @(16,r6),r1
 mov.l r1,@r0
 mov.l #SSZCacheTailOffset,r0
 mov.l @(20,r6),r1
 mov.l r1,@r0
 mov.l #$20000000+ObjectArtBank,r0
 mov.l @(12,r6),r1
 mov.l r1,@r0
 mov #0,r1
 mov.l #SSZCachedCount,r0
 mov.l r1,@r0
 mov.l #SSZCachedEnd,r0
 mov.l r1,@r0
 mov.l #SSZCacheFirstEnd,r0
 mov.l r1,@r0
SaveResult:
 mov.l #SSZCachedCount,r0
 mov.l @r0,r1
 mov.l r1,@(16,r6)
 mov.l #SSZCachedEnd,r0
 mov.l @r0,r1
 mov.l r1,@(20,r6)
 mov.l #SSZCacheFirstEnd,r0
 mov.l @r0,r1
 mov.l r1,@(24,r6)
 mov.l r14,@(28,r6)
 tst r14,r14
 bf TestDone
 add #32,r6
 bra TestLoop
 nop
 lits
Validate:
 mov.l #SSZCachedCount,r0
 mov.l @r0,r5
 mov #64,r0
 cmp/hi r0,r5
 bf CountOK
 mov #1,r14
 rts
 nop
CountOK:
 tst r5,r5
 bt ValidDone
 mov.l #SSZCachedSources,r7
EntryLoop:
 mov.l @r7,r1
 mov.l #$60196E4,r0
 cmp/hs r0,r1
 bf BadKey
 mov.l #$6019F1F,r0
 cmp/hs r0,r1
 bt BadKey
 mov r1,r0
 add #-4,r0
 mov.w @r0,r2
 extu.w r2,r2
 mov.w @(2,r0),r0
 extu.b r0,r4
 mov.l @(4,r7),r8
 mov r8,r0
 tst #3,r0
 bf BadPointer
 mov r8,r3
 add r2,r3
 mov.l #SSZCacheFirstBase,r0
 mov.l @r0,r10
 cmp/hs r10,r8
 bf TailBounds
 mov.l #SSZCacheFirstBytes,r0
 mov.l @r0,r11
 add r10,r11
 cmp/hi r11,r3
 bf DataCheck
TailBounds:
 mov.l #SSZCacheTailOffset,r0
 mov.l @r0,r10
 mov.l #$60176E0,r0
 add r0,r10
 cmp/hs r10,r8
 bf BadPointer
 mov.l #SSZCacheCapacity,r0
 mov.l @r0,r11
 mov.l #SSZCacheFirstBytes,r0
 mov.l @r0,r1
 sub r1,r11
 add r10,r11
 cmp/hi r11,r3
 bt BadPointer
DataCheck:
 tst r2,r2
 bt BadKey
 mov r8,r3
PixelCheck:
 mov.b @r3+,r0
 extu.b r0,r0
 cmp/eq r4,r0
 bf BadPixel
 dt r2
 bf PixelCheck
 add #8,r7
 dt r5
 bf EntryLoop
ValidDone:
 rts
 nop
BadKey:
 mov #2,r14
 rts
 nop
BadPointer:
 mov #3,r14
 rts
 nop
BadPixel:
 mov #4,r14
 rts
 nop
 lits
TestDone:
 mov.l #$2603F6E0,r0
 mov #1,r1
 mov.l r1,@r0
Halt: bra Halt
 nop
Slave:
 mov.w #$F0,r0
 ldc r0,sr
 bra Halt
 nop
 lits
