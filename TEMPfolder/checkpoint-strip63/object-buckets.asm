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
        mov #3,r3
        cmp/eq r3,r2
        bt ObjectBucketMesh
ObjectBucketRope:
        tst #1,r0
        bf ObjectBucketSkip
ObjectBucketMesh:
        bra ObjectBucketInsert
        mov #12,r0
ObjectBucketSprite:
        shlr8 r0
        shlr r0
        and #60,r0
ObjectBucketInsert:
        mov.l #ObjectBucketHeads,r1
        add r0,r1
        mov.l @r1,r0
        mov.l r5,@r4
        mov.l r0,@(4,r4)
        mov.l r4,@r1
        add #8,r4
ObjectBucketSkip:
        add #6,r5
        dt r7
        bf ObjectBucketNext
ObjectBucketsDone:
        rts
        nop
        lits
ObjectBucketHeads: dcb.l 16,0
ObjectBucketNodes: dcb.l 256,0
