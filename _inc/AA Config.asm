AA_VariantOffset:
        moveq #0,d0
        move.b (v_act).w,d0
        lsl.w #3,d0
        rts
        include "_inc/AA Tables.asm"
AA_GetHeader:
        bsr.w AA_VariantOffset
        lsl.w #2,d0
        lea (AA_Headers).l,a2
        adda.w d0,a2
        rts
AA_LoadArt:
        movem.l d0-d7/a0-a6,-(sp)
        bsr.w AA_VariantOffset
        lea (AA_Art).l,a0
        movea.l (a0,d0.w),a0
        locVRAM 0
        jsr (NemDec).l
        movem.l (sp)+,d0-d7/a0-a6
        rts
AA_GetObjectList:
        moveq #0,d0
        move.b (v_act).w,d0
        lsl.w #4,d0
        move.w (v_aa_time).w,d1
        andi.w #6,d1
        add.w d1,d1
        add.w d1,d0
        lea (AA_ObjectLists).l,a0
        movea.l (a0,d0.w),a0
        rts
        include "_inc/AA Scenery.asm"
