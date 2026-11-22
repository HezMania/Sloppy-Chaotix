; MM primary-solid class proves a decorative chunk contains no floor or wall.
        if MM_ChunkPrimaryAllClassified
MM_CheckBGFloorEmpty:
        bclr #31,d6
        cmpi.w #12,d5
        bne.w MM_BGClassDone
        move.w d2,d0
        sub.w (v_mm_motion+2).w,d0
        andi.w #$70,d0
        beq.w MM_BGClassDone
        cmpi.w #$70,d0
        beq.w MM_BGClassDone
        bra.w MM_CheckBGClass
MM_CheckBGWallEmpty:
        bclr #31,d6
        cmpi.w #13,d5
        bne.w MM_BGClassDone
        move.w d3,d0
        sub.w (v_mm_motion).w,d0
        andi.w #$70,d0
        beq.w MM_BGClassDone
        cmpi.w #$70,d0
        beq.w MM_BGClassDone
        bra.w MM_CheckBGClass
MM_CheckBGClass:
        move.w d2,d0
        sub.w (v_mm_motion+2).w,d0
        move.w (v_lvllayout+6).w,d1
        lsl.w #7,d1
        cmp.w d1,d0
        bhs.s MM_BGClassEmpty
        move.w d3,d1
        sub.w (v_mm_motion).w,d1
        lsr.w #7,d1
        cmp.w (v_lvllayout+2).w,d1
        bhs.s MM_BGClassEmpty
        lsr.w #5,d0
        andi.w #$7C,d0
        lea (v_lvllayout+10).w,a2
        movea.w (a2,d0.w),a1
        moveq #0,d0
        move.b (a1,d1.w),d0
        bmi.s MM_BGClassDone
MM_BGClassEmpty:
        bset #31,d6
MM_BGClassDone:
        rts
        endc
