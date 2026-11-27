; Lost rings only consume D1. Keep both MM solid planes and the exact signed
; distance, while avoiding angle writes, actor-plane dispatch and register saves.
; A0 is the ring; D7/A5/A6 are preserved. Both queries use the primary index.
MM_RingFloorDist:
        move.w obX(a0),d3
        move.w obY(a0),d2
        addq.w #8,d2
        if MM_RingHeightOffsetsCached
        lea ($FF6400).l,a2
        else
        movea.l (v_collindex).w,a2
        endc
        lea (CollArray1).l,a4
        lea (v_lvllayout+8).w,a3
        moveq #0,d6
        bsr.w MM_RingPlaneFloor
        tst.b (v_egg_encounter).w
        beq.s @bothPlanes
        tst.w d1
        rts
@bothPlanes:
        move.w d1,-(sp)
        sub.w (v_mm_motion).w,d3
        sub.w (v_mm_motion+2).w,d2
        lea (v_lvllayout+10).w,a3
        moveq #1,d6
        bsr.w MM_RingPlaneFloor
        cmp.w (sp),d1
        blt.s @background
        move.w (sp),d1
@background:
        addq.l #2,sp
        move.w obX(a0),d3
        move.w obY(a0),d2
        addq.w #8,d2
        tst.w d1
        rts
MM_RingPlaneFloor:
        bsr.w MM_RingHeight
        tst.w d5
        bpl.s @height
        ; A whole noncolliding chunk also has an empty tile below unless
        ; this query reaches its last block row. Preserve the exact distance.
        move.w d2,d1
        andi.w #$70,d1
        cmpi.w #$70,d1
        beq.s @height
        move.w d2,d1
        andi.w #15,d1
        moveq #31,d0
        sub.w d1,d0
        move.w d0,d1
        rts
@height:
        tst.w d0
        beq.s @below
        bmi.s @negative
        cmpi.w #16,d0
        beq.s @above
        move.w d2,d1
        andi.w #15,d1
        add.w d1,d0
        moveq #15,d1
        sub.w d0,d1
        rts
@negative:
        move.w d2,d1
        andi.w #15,d1
        add.w d0,d1
        bpl.s @below
@above:
        subi.w #16,d2
        bsr.w MM_RingFloorSecond
        addi.w #16,d2
        subi.w #16,d1
        rts
@below:
        addi.w #16,d2
        bsr.w MM_RingFloorSecond
        subi.w #16,d2
        addi.w #16,d1
        rts
MM_RingFloorSecond:
        bsr.w MM_RingHeightAdjacent
        move.w d2,d1
        andi.w #15,d1
        tst.w d0
        beq.s @blank
        bmi.s @negative
        add.w d1,d0
        moveq #15,d1
        sub.w d0,d1
        rts
@negative:
        add.w d1,d0
        bpl.s @blank
        not.w d1
        rts
@blank:
        moveq #15,d0
        sub.w d1,d0
        move.w d0,d1
        rts
; Read the exact signed height directly from the native S3K block word.
; Rings always use primary solidity (bit12), H/V flips10/11 and common indices.
MM_RingHeightAdjacent:
        move.w d2,d0
        andi.w #$70,d0
        beq.s MM_RingHeight
        cmpi.w #$70,d0
        beq.s MM_RingHeight
        move.w d5,d4
        bmi.w MM_RingHeightBlank
        bra.w MM_RingHeightBlock
MM_RingHeight:
        moveq #-1,d5
        tst.b d6
        beq.s MM_RingHeightX
        move.w -4(a3),d0
        lsl.w #7,d0
        cmp.w d0,d2
        bhs.w MM_RingHeightBlank
MM_RingHeightX:
        move.w d3,d0
        lsr.w #7,d0
        tst.b d6
        bne.s MM_RingHeightWidth
        andi.w #$FF,d0
MM_RingHeightWidth:
        cmp.w -8(a3),d0
        bhs.w MM_RingHeightBlank
        move.w d2,d4
        lsr.w #5,d4
        andi.w #$7C,d4
        movea.w (a3,d4.w),a1
        moveq #0,d4
        move.b (a1,d0.w),d4
        if MM_ChunkTopClassified
        bpl.s MM_RingHeightBlank
        else
        beq.s MM_RingHeightBlank
        endc
        cmpi.b #1,(v_egg_encounter).w
        bne.s MM_RingHeightNormalChunk
        exg d1,d4
        bsr.w MM_EggCollisionChunk
        exg d1,d4
MM_RingHeightNormalChunk:
        lsl.w #7,d4
        move.w d4,d5
MM_RingHeightBlock:
        move.w d2,d0
        andi.w #$70,d0
        add.w d0,d4
        move.w d3,d0
        lsr.w #3,d0
        andi.w #$E,d0
        add.w d0,d4
        lea (v_128x128).l,a1
        move.w (a1,d4.w),d4
        btst #12,d4
        beq.s MM_RingHeightBlank
        move.w d4,d0
        andi.w #$3FF,d0
        if MM_RingHeightOffsetsCached
        add.w d0,d0
        move.w (a2,d0.w),d1
        beq.s MM_RingHeightBlank
        else
        moveq #0,d1
        move.b (a2,d0.w),d1
        beq.s MM_RingHeightBlank
        lsl.w #4,d1
        endc
        move.w d3,d0
        btst #10,d4
        beq.s MM_RingHeightNoHorizontalFlip
        not.w d0
MM_RingHeightNoHorizontalFlip:
        andi.w #15,d0
        add.w d0,d1
        move.b (a4,d1.w),d0
        ext.w d0
        btst #11,d4
        beq.s MM_RingHeightDone
        neg.w d0
MM_RingHeightDone:
        rts
MM_RingHeightBlank:
        moveq #0,d0
        rts

