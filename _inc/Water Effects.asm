; S3K-format controllers; artwork resides in the MM 32X bank.
Water_StartEffects:
        movem.l d0-d7/a0-a6,-(sp)
        jsr (FindFreeObj).l
        bne.s @countdowns
        move.l #Water_Surface,(a1)
@countdowns:
        moveq #0,d7
@counter:
        jsr (FindFreeObj).l
        bne.s @spawners
        move.l #Water_Countdown,(a1)
        move.b d7,obSubtype(a1)
        addq.w #1,d7
        cmpi.w #2,d7
        blo.s @counter
@spawners:
        lea Water_SpawnerPositions(pc),a2
        moveq #1,d7
@source:
        jsr (FindFreeObj).l
        bne.s @done
        move.l #Water_Spawner,(a1)
        move.w (a2)+,obX(a1)
        move.w (a2)+,obY(a1)
        dbf d7,@source
@done:
        movem.l (sp)+,d0-d7/a0-a6
        rts
Water_SpawnerPositions:
        dc.w $0AF0,$07B0,$05D0,$07B0

Water_EffectInit:
        tst.b obRoutine(a0)
        bne.s @done
        jsr (MM_Init).l
        move.w #$80,obPriority(a0)
        move.b #32,obActWid(a0)
@done: rts

Water_Surface:
        bsr.s Water_EffectInit
        tst.b (f_water).w
        beq.w DeleteObject
        move.w (v_screenposx).w,d0
        addi.w #160,d0
        move.w d0,obX(a0)
        move.w (v_waterpos1).w,obY(a0)
        move.b #160,obActWid(a0)
        move.w (v_framecount).w,d0
        lsr.w #3,d0
        divu.w #3,d0
        swap d0
        addi.b #MM_WaterSurface_0,d0
        move.b d0,obFrame(a0)
        jmp (Mars_QueueMMObject).l

Water_MakeSplash:
        movem.l d0-d7/a0-a6,-(sp)
        jsr (FindFreeObj).l
        bne.s @done
        move.l #Water_Splash,(a1)
        move.w obX(a0),obX(a1)
        move.w (v_waterpos1).w,obY(a1)
        move.b #MM_WaterSplash_0,obFrame(a1)
@done:
        movem.l (sp)+,d0-d7/a0-a6
        rts
Water_Splash:
        bsr.w Water_EffectInit
        tst.b (f_water).w
        beq.w DeleteObject
        addq.b #1,$30(a0)
        cmpi.b #4,$30(a0)
        blo.s @draw
        clr.b $30(a0)
        addq.b #1,obFrame(a0)
        cmpi.b #MM_WaterSplash_6,obFrame(a0)
        bhi.w DeleteObject
@draw: jmp (Mars_QueueMMObject).l

Water_Spawner:
        bsr.w Water_EffectInit
        tst.b (f_water).w
        beq.w DeleteObject
        move.w obX(a0),d0
        sub.w (v_screenposx).w,d0
        addi.w #192,d0
        cmpi.w #704,d0
        bhs.s @done
        move.w obY(a0),d0
        sub.w (v_screenposy).w,d0
        addi.w #192,d0
        cmpi.w #608,d0
        bhs.s @done
        move.w obY(a0),d0
        cmp.w (v_waterpos1).w,d0
        ble.s @done
        move.w (v_framecount).w,d0
        lsr.w #3,d0
        andi.w #1,d0
        addi.b #MM_WaterSpawner_0,d0
        move.b d0,obFrame(a0)
        addq.w #1,$30(a0)
        cmpi.w #96,$30(a0)
        blo.s @draw
        clr.w $30(a0)
        addq.b #1,$32(a0)
        moveq #0,d6
        cmpi.b #3,$32(a0)
        blo.s @emit
        clr.b $32(a0)
        moveq #1,d6
@emit:
        bsr.w Water_EmitBubble
@draw: jmp (Mars_QueueMMObject).l
@done: rts

; A0 emitter, D6 = 0 cosmetic / 1 breathable. Preserves the emitter's registers.
Water_EmitBubble:
        movem.l d0-d7/a0-a6,-(sp)
        jsr (FindFreeObj).l
        bne.s @done
        move.l #Water_Bubble,(a1)
        move.w obX(a0),obX(a1)
        move.w obY(a0),obY(a1)
        subi.w #8,obY(a1)
        move.b d6,obSubtype(a1)
@done:
        movem.l (sp)+,d0-d7/a0-a6
        rts

Water_Bubble:
        tst.b obRoutine(a0)
        bne.s @move
        bsr.w Water_EffectInit
        move.w obX(a0),$32(a0)
        move.w #-$80,obVelY(a0)
        tst.b obSubtype(a0)
        beq.s @move
        move.w #-$100,obVelY(a0)
@move:
        tst.b (f_water).w
        beq.w DeleteObject
        addq.w #1,$30(a0)
        jsr (SpeedToPos).l
        moveq #0,d0
        ; Local triangle wave keeps bubbles moving without enabling the
        ; unrelated global platform-oscillator updater throughout MM.
        move.w $30(a0),d0
        andi.w #63,d0
        cmpi.w #32,d0
        blo.s @wobble
        eori.w #63,d0
@wobble:
        lsr.w #2,d0
        subq.w #4,d0
        add.w $32(a0),d0
        move.w d0,obX(a0)
        move.w obY(a0),d0
        cmp.w (v_waterpos1).w,d0
        ble.w DeleteObject
        move.w $30(a0),d0
        lsr.w #3,d0
        cmpi.w #4,d0
        bls.s @small
        moveq #4,d0
@small:
        addi.b #MM_WaterBubble_0,d0
        move.b d0,obFrame(a0)
        tst.b obSubtype(a0)
        beq.s @draw
        cmpi.w #16,$30(a0)
        blo.s @draw
        move.b #MM_WaterAirBubble,obFrame(a0)
        lea (v_player).w,a2
        lea (v_airbyte).w,a3
        lea (v_water_tick).w,a4
        bsr.s Water_TryAir
        tst.b $38(a0)
        bne.w DeleteObject
        btst #0,(v_playermode+1).w
        beq.s @draw
        lea (v_tails).w,a2
        lea (v_wtr_routine).w,a3
        lea (v_water_tick2).w,a4
        bsr.s Water_TryAir
        tst.b $38(a0)
        bne.w DeleteObject
@draw: jmp (Mars_QueueMMObject).l

Water_TryAir:
        cmpi.b #6,obRoutine(a2)
        bhs.s @done
        tst.w (v_debuguse).w
        bne.s @done
        move.w obX(a2),d0
        sub.w obX(a0),d0
        addi.w #16,d0
        cmpi.w #32,d0
        bhs.s @done
        move.w obY(a2),d0
        moveq #0,d1
        move.b obHeight(a2),d1
        sub.w d1,d0
        sub.w obY(a0),d0
        addi.w #16,d0
        cmpi.w #32,d0
        bhs.s @done
        cmpa.w #v_player,a2
        bne.s @refill
        cmpi.b #12,(a3)
        bhi.s @refill
        move.l a3,-(sp)
        bsr.w Water_RestoreMusic
        movea.l (sp)+,a3
@refill:
        move.b #30,(a3)
        move.b #60,(a4)
        move.b #1,$38(a0)
        move.w #sfx_Bubble,d0
        jsr (PlaySound_Special).l
@done: rts

Water_Countdown:
        bsr.w Water_EffectInit
        tst.b (f_water).w
        beq.w DeleteObject
        tst.w (v_debuguse).w
        bne.w @done
        lea (v_player).w,a2
        moveq #0,d4
        move.b (v_airbyte).w,d4
        moveq #0,d5
        move.b (v_water_tick).w,d5
        tst.b obSubtype(a0)
        beq.s @actor
        btst #0,(v_playermode+1).w
        beq.w @done
        lea (v_tails).w,a2
        move.b (v_wtr_routine).w,d4
        move.b (v_water_tick2).w,d5
@actor:
        cmpi.b #6,obRoutine(a2)
        bhs.w @done
        btst #6,obStatus(a2)
        beq.w @done
        move.w obX(a2),obX(a0)
        move.w obY(a2),obY(a0)
        moveq #0,d0
        move.b obHeight(a2),d0
        sub.w d0,obY(a0)
        subi.w #8,obY(a0)
        move.w (v_framecount).w,d0
        andi.w #$3F,d0
        bne.s @number
        moveq #0,d6
        bsr.w Water_EmitBubble
@number:
        tst.w d4
        beq.s @done
        cmpi.w #12,d4
        bhi.s @done
        moveq #60,d0
        sub.w d5,d0
        btst #0,d4
        beq.s @phase
        addi.w #60,d0
@phase:
        move.w d0,d1
        lsr.w #2,d1
        sub.w d1,obY(a0)
        addi.w #12,obX(a0)
        cmpi.w #15,d0
        bhs.s @digit
        divu.w #3,d0
        addi.b #MM_WaterBubble_0,d0
        move.b d0,obFrame(a0)
        bra.s @draw
@digit:
        subq.w #1,d4
        lsr.w #1,d4
        cmpi.w #30,d0
        bhs.s @orange
        add.b #MM_WaterOutline_0,d4
        bra.s @frame
@orange:
        add.b #MM_WaterNumber_0,d4
@frame: move.b d4,obFrame(a0)
@draw: jmp (Mars_QueueMMObject).l
@done: rts
