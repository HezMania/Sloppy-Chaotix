; Chaotix Techno Tower; independent of the Crackers Legacy Tower slot.
CTTZ_VariantOffsetImpl:
        moveq #0,d0
        move.b (v_act).w,d0
        lsl.w #3,d0
        move.w (v_cttz_time).w,d1
        andi.w #6,d1
        cmpi.w #6,d1
        beq.s @night
        clr.w d1
        bra.s @variant
@night:
        moveq #4,d1
@variant:
        add.w d1,d0
        rts
        include "_inc/CTTZ Tables.asm"
CTTZ_GetHeaderImpl:
        bsr.w CTTZ_VariantOffsetImpl
        lsl.w #2,d0
        lea (CTTZ_Headers).l,a2
        adda.w d0,a2
        rts
CTTZ_LoadArtImpl:
        movem.l d0-d7/a0-a6,-(sp)
        lea (CTTZ_SharedArt).l,a0
        locVRAM 0
        jsr (NemDec).l
        bsr.w CTTZ_VariantOffsetImpl
        lea (CTTZ_Art).l,a0
        movea.l (a0,d0.w),a0
        locVRAM (CTTZ_SharedArtTiles*32)
        jsr (NemDec).l
        move.w (v_cttz_time).w,d0
        andi.w #6,d0
        cmpi.w #6,d0
        bne.s @artReady
        moveq #0,d0
        move.b (v_act).w,d0
        lsl.w #2,d0
        lea (CTTZ_NightArtPatches).l,a0
        movea.l (a0,d0.w),a0
        lea (vdp_data_port).l,a1
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
@nightTile:
        moveq #0,d0
        move.w (a0)+,d0
        cmpi.w #$FFFF,d0
        beq.s @artReady
        move.w d0,d1
        andi.w #$3FFF,d0
        swap d0
        lsr.w #8,d1
        lsr.w #6,d1
        move.w d1,d0
        ori.l #$40000000,d0
        move.l d0,(vdp_control_port).l
        rept 8
        move.l (a0)+,(a1)
        endr
        bra.s @nightTile
@artReady:
        movem.l (sp)+,d0-d7/a0-a6
        rts
CTTZ_UnpackChunks:
        lea (v_128x128).l,a1
        jsr (KosDec).l
        move.w (v_cttz_time).w,d0
        andi.w #6,d0
        cmpi.w #6,d0
        bne.s @done
        moveq #0,d0
        move.b (v_act).w,d0
        lsl.w #2,d0
        lea (CTTZ_NightChunkPatches).l,a0
        movea.l (a0,d0.w),a0
        lea (v_128x128).l,a1
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
@patch:
        move.w (a0)+,d0
        cmpi.w #$FFFF,d0
        beq.s @done
        move.w (a0)+,(a1,d0.w)
        bra.s @patch
@done:
        rts
CTTZ_GetObjectListImpl:
        moveq #0,d0
        move.b (v_act).w,d0
        lsl.w #4,d0
        move.w (v_cttz_time).w,d1
        andi.w #6,d1
        add.w d1,d1
        add.w d1,d0
        lea (CTTZ_ObjectLists).l,a0
        movea.l (a0,d0.w),a0
        rts
; Existing Kosinski decoder is used only during stage transitions.
Transition_LoadLayouts:
        movea.l (a3)+,a0
        lea (v_lvllayout).w,a1
        jsr (KosDec).l
        movea.l (a3),a0
        lea (v_loopregions).w,a1
        jmp (KosDec).l
        include "_inc/CTTZ Scenery.asm"
