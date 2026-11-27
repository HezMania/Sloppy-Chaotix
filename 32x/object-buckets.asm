; Stable priority buckets replace sixteen scans through every submitted record.
BucketObjectFrame:
        mov.l #ObjectBucketHeads,r1
        mov #16,r2
        mov #0,r0
ObjectBucketClear:
        mov.l r0,@r1
        add #4,r1
        dt r2
        bf ObjectBucketClear
        mov.l #$20000000+ObjectFrameCount,r0
        mov.l @r0,r7
        mov.l #$20000000+ObjectFrame,r5
        mov.l #ObjectBucketNodes,r4
        tst r7,r7
        bt ObjectBucketsDone
ObjectBucketNext:
        mov.w @(4,r5),r0
        mov.w #$C000,r2
        and r0,r2
        mov.w #$C000,r3
        cmp/eq r3,r2
        bf ObjectBucketSprite
        mov.w #$400,r2
        tst r2,r0
        bt ObjectBucketRope
        mov.l #ObjectArtBank,r2
        mov.l @r2,r2
        mov #9,r3
        cmp/hs r3,r2
        bt ObjectBucketEgg
        mov #3,r3
        cmp/eq r3,r2
        bt ObjectBucketMesh
        mov #8,r3
        cmp/eq r3,r2
        bt ObjectBucketWorld
        mov #6,r3
        cmp/hs r3,r2
        bt ObjectBucketMesh
ObjectBucketRope:
        tst #1,r0
        bf ObjectBucketSkip
ObjectBucketMesh:
        bra ObjectBucketInsert
        mov #12,r0
ObjectBucketWorld:
        extu.b r0,r3
        mov #-86,r2
        extu.b r2,r2 ; First World overlay selector170.
        cmp/hs r2,r3
        bt ObjectBucketSprite
        shlr8 r0
        shlr r0
        and #28,r0 ; Thumbnail views retain native priority in the back pass.
        bra ObjectBucketInsert
        nop
ObjectBucketEgg:
        mov r0,r3
        extu.b r3,r3
        mov #36,r2
        cmp/eq r2,r3
        bf ObjectBucketNotParticles
        bra ObjectBucketInsert
        mov #32,r0 ; Particle owner pass follows actors and all object layers.
ObjectBucketNotParticles:
        mov #32,r2
        cmp/eq r2,r3
        bt ObjectBucketWorld
        shlr8 r0
        shlr r0
        and #28,r0
        ; Egg encounter sprites retain source depth in the back pass.
        bra ObjectBucketInsert
        nop
ObjectBucketSprite:
        shlr8 r0
        shlr r0
        and #60,r0
ObjectBucketInsert:
        mov.l #ObjectBucketHeads,r1
        add r0,r1
        mov.l @r1,r0
        mov.w r0,@(2,r4) ; Next node index+1; zero terminates the list.
        mov.l #$20000000+ObjectFrame,r2
        mov r5,r3
        sub r2,r3
        mov.w r3,@r4 ; Byte offset within the immutable768-byte frame.
        mov r4,r0
        mov.l #ObjectBucketNodes,r2
        sub r2,r0
        shlr2 r0
        add #1,r0
        mov.l r0,@r1
        add #4,r4
ObjectBucketSkip:
        add #6,r5
        dt r7
        bf ObjectBucketNext
ObjectBucketsDone:
        rts
        nop
        lits
ObjectBucketHeads: dcb.l 16,0
;128 nodes, each{recordOffset.u16,nextIndexPlus1.u16}. No draw capacity change.
ObjectBucketNodes: dcb.l 128,0

        cnop 0,4
ObjectBucketsReady: dc.l 0
