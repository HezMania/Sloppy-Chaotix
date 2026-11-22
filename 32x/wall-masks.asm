; Derive foreground-wall positions and fade poses from the coherent object frame.
CollectWallMasks:
        mov.l r2,@-r15
        mov.l #$20000000+BBZWallCount,r1
        mov #0,r0
        mov.l r0,@r1
        mov.l #ObjectArtBank,r4
        mov.l @r4,r0
        cmp/eq #1,r0
        bt CollectBBZWalls
        cmp/eq #2,r0
        bf CollectCheckAA
        mov #2,r7
        bra CollectAAWalls
        nop
CollectCheckAA:
        cmp/eq #3,r0
        mov #1,r7
        bt CollectAAWalls
        cmp/eq #6,r0
        bf CollectWallsDone
        bra CollectCTTZWalls
        nop
CollectBBZWalls:
        mov.l #$20000000+BBZWallEntries,r5
        mov.l #$20000000+ObjectFrameCount,r0
        mov.l @r0,r4
        mov.l #$20000000+ObjectFrame,r3
        tst r4,r4
        bt CollectWallsDone
CollectWallNext:
        mov.w @(4,r3),r0
        cmp/pz r0
        bf CollectWallSkip
        and #255,r0
        add #-93,r0
        mov #1,r2
        cmp/hi r2,r0
        bt CollectWallSkip
        shll8 r0
        shll2 r0
        mov.w r0,@(4,r5)
        mov.w @r3,r0
        add #-64,r0
        mov.w r0,@r5
        mov.w @(2,r3),r0
        add #-32,r0
        mov.w r0,@(2,r5)
        add #6,r5
        mov.l @r1,r0
        add #1,r0
        mov.l r0,@r1
CollectWallSkip:
        add #6,r3
        dt r4
        bf CollectWallNext
CollectWallsDone:
        mov.l @r15+,r2
        rts
        nop
        lits

; AA008's own original 128x64 arch art supplies the occluder. Its hit flag is
; published as bit10, so only actors currently behind the arch are masked.
CollectAAWalls:
        mov.l #$20000000+BBZWallEntries,r5
        mov.l #$20000000+ObjectFrameCount,r0
        mov.l @r0,r4
        mov.l #$20000000+ObjectFrame,r3
        tst r4,r4
        bt CollectWallsDone
CollectAAWallNext:
        mov.w @(4,r3),r0
        mov.w #$C4FF,r2
        and r2,r0
        mov.w #$8400,r2
        cmp/eq r2,r0
        bf CollectAAWallSkip
        mov.w @r3,r0
        add #-64,r0
        mov.w r0,@r5
        mov.w @(2,r3),r0
        mov #2,r2
        cmp/eq r2,r7
        bf CollectArchTopReady
        add #-32,r0
CollectArchTopReady:
        add #-32,r0
        mov.w r0,@(2,r5)
        mov #0,r0
        mov.w r0,@(4,r5)
        add #6,r5
        mov.l @r1,r0
        add #1,r0
        mov.l r0,@r1
        mov #2,r2
        cmp/eq r2,r7
        bf CollectAAWallSkip
        mov.w @r3,r0
        add #-64,r0
        mov.w r0,@r5
        mov.w @(2,r3),r0
        mov.w r0,@(2,r5)
        mov.w #1024,r0
        mov.w r0,@(4,r5)
        add #6,r5
        mov.l @r1,r0
        add #1,r0
        mov.l r0,@r1
CollectAAWallSkip:
        add #6,r3
        dt r4
        bf CollectAAWallNext
        bra CollectWallsDone
        nop
        lits

; Four padded 128x64 masks retain every pixel of CTTZ's 138x105 arch.
CollectCTTZWalls:
        mov.l #$20000000+BBZWallEntries,r5
        mov.l #$20000000+ObjectFrameCount,r0
        mov.l @r0,r4
        mov.l #$20000000+ObjectFrame,r3
        tst r4,r4
        bt CollectCTTZDone
CollectCTTZNext:
        mov.w @(4,r3),r0
        mov.w #$C4FF,r2
        and r2,r0
        mov.w #$8400,r2
        cmp/eq r2,r0
        bf CollectCTTZSkip
        mov.l @r1,r0
        mov #124,r2
        cmp/hi r2,r0
        bt CollectCTTZSkip
        mov.w @r3,r2
        add #-68,r2
        mov.w @(2,r3),r0
        mov r0,r7
        add #-51,r7
        mov r2,r0
        mov.w r0,@r5
        mov r7,r0
        mov.w r0,@(2,r5)
        mov #0,r0
        mov.w r0,@(4,r5)
        add #6,r5
        mov r2,r0
        add #64,r0
        add #64,r0
        mov.w r0,@r5
        mov r7,r0
        mov.w r0,@(2,r5)
        mov.w #1024,r0
        mov.w r0,@(4,r5)
        add #6,r5
        mov r2,r0
        mov.w r0,@r5
        mov r7,r0
        add #64,r0
        mov.w r0,@(2,r5)
        mov.w #2048,r0
        mov.w r0,@(4,r5)
        add #6,r5
        mov r2,r0
        add #64,r0
        add #64,r0
        mov.w r0,@r5
        mov r7,r0
        add #64,r0
        mov.w r0,@(2,r5)
        mov.w #3072,r0
        mov.w r0,@(4,r5)
        add #6,r5
        mov.l @r1,r0
        add #4,r0
        mov.l r0,@r1
CollectCTTZSkip:
        add #6,r3
        dt r4
        bf CollectCTTZNext
CollectCTTZDone:
        bra CollectWallsDone
        nop
        lits

WallMaskBase: dc.l BBZWallMasks

; r2/r3 = world left/top, r0/r1 = extent. Only select combined masks on overlap.
WallBoundsOverlap:
        add r2,r0
        add r3,r1
        mov.l #$20000000+BBZWallCount,r4
        mov.l @r4,r7
        mov.l #$20000000+BBZWallEntries,r4
        tst r7,r7
        bt WallBoundsClear
WallBoundsNext:
        mov.w @r4,r5
        cmp/ge r0,r5
        bt WallBoundsSkip
        add #64,r5
        add #64,r5
        cmp/gt r2,r5
        bf WallBoundsSkip
        add #2,r4
        mov.w @r4,r5
        add #-2,r4
        cmp/ge r1,r5
        bt WallBoundsSkip
        add #64,r5
        cmp/gt r3,r5
        bf WallBoundsSkip
        rts
        mov #1,r0
WallBoundsSkip:
        add #6,r4
        dt r7
        bf WallBoundsNext
WallBoundsClear:
        rts
        mov #0,r0
        lits
