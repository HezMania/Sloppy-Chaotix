; Fixed-radius primary-plane floor solver for resident Chaotix boss terrain.
; Derived from the already proven MM solver, preserving exact signed distance.
; Rings are never player collision-plane actors. D7/A5/A6 remain unchanged.
CB_RingFloorDist:
        ; Original Kai's entire 1024-entry primary index is zero. The generic
        ; solver therefore sees two empty tiles for every X/flip/block word.
        ; Keep the pointer guard: replacement/synthetic indices use the full
        ; solver below. The resource/parity fixture verifies all1024 bytes.
        cmpi.b #7,(v_egg_encounter).w
        bne.s CB_RingFloorNative
        cmpi.l #CB_Kai_Primary,(v_collindex).w
        bne.s CB_RingFloorNative
        move.w obY(a0),d0
        addq.w #8,d0
        andi.w #15,d0
        moveq #31,d1
        sub.w d0,d1
        rts
CB_RingFloorNative:
        move.w obX(a0),d3
        move.w obY(a0),d2
        addq.w #8,d2
        movea.l (v_collindex).w,a2
        lea (CollArray1).l,a4
        lea (v_lvllayout+8).w,a3
        moveq #0,d6
CB_RingPlaneFloor:
        bsr.w CB_RingHeight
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
        bsr.w CB_RingFloorSecond
        addi.w #16,d2
        subi.w #16,d1
        rts
@below:
        addi.w #16,d2
        bsr.w CB_RingFloorSecond
        subi.w #16,d2
        addi.w #16,d1
        rts
CB_RingFloorSecond:
        bsr.w CB_RingHeightAdjacent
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
CB_RingHeightAdjacent:
        move.w d2,d0
        andi.w #$70,d0
        beq.s CB_RingHeight
        cmpi.w #$70,d0
        beq.s CB_RingHeight
        move.w d5,d4
        bmi.w CB_RingHeightBlank
        bra.w CB_RingHeightBlock
CB_RingHeight:
        moveq #-1,d5
        tst.b d6
        beq.s CB_RingHeightX
        move.w -4(a3),d0
        lsl.w #7,d0
        cmp.w d0,d2
        bhs.w CB_RingHeightBlank
CB_RingHeightX:
        move.w d3,d0
        lsr.w #7,d0
        tst.b d6
        bne.s CB_RingHeightWidth
        andi.w #$FF,d0
CB_RingHeightWidth:
        cmp.w -8(a3),d0
        bhs.w CB_RingHeightBlank
        move.w d2,d4
        lsr.w #5,d4
        andi.w #$7C,d4
        cmpi.b #id_AA,(v_zone).w
        bne.s @rowReady
        move.w d2,d4
        lsr.w #5,d4
        andi.w #$FC,d4
@rowReady:
        movea.w (a3,d4.w),a1
        moveq #0,d4
        move.b (a1,d0.w),d4
        beq.w CB_RingHeightBlank
        lsl.w #7,d4
        move.w d4,d5
CB_RingHeightBlock:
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
        beq.w CB_RingHeightBlank
        move.w d4,d0
        andi.w #$3FF,d0
        moveq #0,d1
        move.b (a2,d0.w),d1
        beq.w CB_RingHeightBlank
        lsl.w #4,d1
        move.w d3,d0
        btst #10,d4
        beq.s CB_RingHeightNoHorizontalFlip
        not.w d0
CB_RingHeightNoHorizontalFlip:
        andi.w #15,d0
        add.w d0,d1
        move.b (a4,d1.w),d0
        ext.w d0
        btst #11,d4
        beq.s CB_RingHeightDone
        neg.w d0
CB_RingHeightDone:
        rts
CB_RingHeightBlank:
        moveq #0,d0
        rts
