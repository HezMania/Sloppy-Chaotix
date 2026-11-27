; Player selection and Sonic 2 Tails integration.
Players_LevelInit:
        jsr (Super_ResetLevel).l
        clr.b (v_blue_ring).w
        jsr (BBZ_LevelInit).l
        cmpi.b #id_AA,(v_zone).w
        bne.s @aaEffectsReady
        jsr (AA_RestoreCheckpointState).l
@aaEffectsReady:
        lea (v_ssz_scenery).w,a1
        moveq #0,d0
        moveq #7,d1
@clearScenery:
        move.l d0,(a1)+
        dbf d1,@clearScenery
        cmpi.b #id_SSZ,(v_zone).w
        bne.s @scrollStateReady
        lea (v_ssz_scrollstate).w,a1
        moveq #55,d1
@clearScrollState:
        move.l d0,(a1)+
        dbf d1,@clearScrollState
@scrollStateReady:
        clr.w (v_spindelay).w
        lea (v_tailscpu).w,a1
        moveq #0,d0
        moveq #15,d1
@clear:
        move.l d0,(a1)+
        dbf d1,@clear
        ; Seed both history rings at the new spawn, avoiding stale targets after retries.
        lea (v_tracksonic).w,a1
        lea (v_playerhistory).w,a2
        moveq #0,d0
        move.w (v_player+obX).w,d0
        swap d0
        move.w (v_player+obY).w,d0
        moveq #63,d1
@history:
        move.l d0,(a1)+
        clr.l (a2)+
        dbf d1,@history
        clr.w (v_trackpos).w
        move.b #$FF,(v_tailsframe).w
        move.b #$FF,(v_tailframe).w
        move.b #$FF,(v_dustframe).w
        move.l #SpinDust,(v_objspace+18*object_size).w
        cmpi.w #4,(v_playermode).w
        beq.s @done
        tst.w (v_playermode).w
        beq.s @done
        cmpi.b #id_BBZ,(v_zone).w
        bhs.s @paletteReady
        lea (Player_Palette).l,a1
        lea (v_pal_dry_dup).w,a2
        moveq #7,d0
@palette:
        move.l (a1)+,(a2)+
        dbf d0,@palette
@paletteReady:
        move.l #TailsTail,(v_tails_tail).w
        btst #0,(v_playermode+1).w
        beq.s @soloTails
        move.l #SpinDust,(v_objspace+19*object_size).w
        move.b #1,(v_objspace+19*object_size+obSubtype).w
        move.l #TailsFollower,(v_tails).w
        move.w (v_player+obX).w,(v_tails+obX).w
        subi.w #$20,(v_tails+obX).w
        move.w (v_player+obY).w,(v_tails+obY).w
        btst #1,(v_playermode+1).w
        beq.s @done
@soloTails:
        move.w sr,-(sp)
        disable_ints
        locVRAM $FA80
        lea (Nem_TailsLives).l,a0
        jsr (NemDec).l
        move.w (sp)+,sr
@done:
        jmp (Combi_InitParty).l

TailsFollower:
TailsFollowerCore:
        tst.b obRoutine(a0)
        bne.s TailsFollower_Control
        move.b #2,obRoutine(a0)
        move.b #1,obSubtype(a0)
        move.b #$F,obHeight(a0)
        move.b #9,obWidth(a0)
        move.w #2*$80,obPriority(a0)
        move.b #$18,obActWid(a0)
        move.b #4,obRender(a0)
        jsr (Combi_InitFollowerSpecies).l
@speciesReady:
        bsr.w Player_RestoreMap
TailsFollower_Control:
        bsr.w Tails_CarryPlatform
        tst.w (v_debuguse).w
        bne.w @exit
        move.w (v_jpadhold2).w,-(sp)
        move.w (v_lookshift).w,-(sp)
        move.l (v_sonspeedmax).w,-(sp)
        move.w (v_sonspeeddec).w,-(sp)
        move.w #$600,(v_sonspeedmax).w
        move.w #$C,(v_sonspeedacc).w
        move.w #$80,(v_sonspeeddec).w
        btst #6,obStatus(a0)
        beq.s @waterSpeedReady
        lsr (v_sonspeedmax).w
        lsr (v_sonspeedacc).w
        lsr (v_sonspeeddec).w
@waterSpeedReady:
        jsr (Super_Physics).l
        move.w (v_pad2).w,(v_tailsinput).w
        tst.w (v_bbz_effects+10).w
        bne.w @capturedInput
        jsr (TailsCPU_Control).l
@capturedInput:
        move.w (v_tailsinput).w,(v_jpadhold2).w
        cmpi.b #4,obRoutine(a0)
        bne.w @normal
        jsr (ObjectFall).l
        btst #6,obStatus(a0)
        beq.s @hurtWaterReady
        subi.w #$28,obVelY(a0)
@hurtWaterReady:
        bsr.w Sonic_HurtStop
        bra.w @display
@normal:
        tst.w (v_bbz_effects+10).w
        bne.w @display
        tst.b $33(a0)
        bne.w @display
        if Hybrid32X
        jsr (Super_Physics).l
        tst.b d0
        bne.w @display
        jsr (Knuckles_Physics).l
        tst.b d0
        bne.s @afterMovement
        endc
        moveq #0,d0
        move.b obStatus(a0),d0
        andi.w #6,d0
        lea @modes(pc),a1
        move.w (a1,d0.w),d1
        jsr (a1,d1.w)
@afterMovement:
        bsr.w Sonic_Loops
        tst.w flashtime(a0)
        bne.w @display
        jsr (ReactToItem).l
@display:
        bsr.w Sonic_Water
        cmpi.b #id_CTZ,(v_zone).w
        bne.s @cttzConveyorReady
        jsr (CTTZ_ConveyorActor).l
@cttzConveyorReady:
        move.b (v_anglebuffer).w,$3A(a0)
        move.b ($FFFFF76A).w,$3B(a0)
        bsr.w Sonic_Animate
        bsr.w Sonic_LoadGfx
        tst.w flashtime(a0)
        beq.w @draw
        subq.w #1,flashtime(a0)
        btst #2,flashtime+1(a0)
        bne.w @restore
@draw:
        jsr (DisplaySprite).l
@restore:
        move.w (sp)+,(v_sonspeeddec).w
        move.l (sp)+,(v_sonspeedmax).w
        move.w (sp)+,(v_lookshift).w
        move.w (sp)+,(v_jpadhold2).w
@exit:
        rts
@modes: dc.w Sonic_MdNormal-@modes,Sonic_MdJump-@modes,Sonic_MdRoll-@modes,Sonic_MdJump2-@modes

; The shared movement uses S1 hurt IDs; translate those at the animation boundary.
Tails_PlayerAnimate:
        tst.b obSpinDash(a0)
        bne.s @spin
        cmpi.b #id_Hurt,obAnim(a0)
        beq.s @hurt
        jmp (Tails_Animate).l
@hurt:
        move.b obAnim(a0),-(sp)
        move.b #25,obAnim(a0)
        bra.s @animate
@spin:
        move.b obAnim(a0),-(sp)
        move.b #9,obAnim(a0)
@animate:
        jsr (Tails_Animate).l
        move.b (sp)+,obAnim(a0)
        rts

Tails_LoadGfx:
        if Hybrid32X
        cmpi.b #id_Level,(v_gamemode).w
        beq.s @done
        endc
        moveq #0,d0
        move.b obFrame(a0),d0
        cmp.b (v_tailsframe).w,d0
        beq.s @done
        move.b d0,(v_tailsframe).w
        lea (v_tailsgfx).w,a3
        bsr.w Tails_ReadDPLC
        move.b #1,(f_tailsgfx).w
@done:
        rts

Tails_ReadDPLC:
        move.l d7,-(sp)
        lea (TailsDynPLC).l,a2
        add.w d0,d0
        adda.w (a2,d0.w),a2
        move.w (a2)+,d7
        subq.w #1,d7
        bmi.s @done
@entry:
        moveq #0,d0
        move.w (a2)+,d0
        move.w d0,d1
        lsr.w #8,d1
        lsr.w #4,d1
        move.w d1,d6
        andi.l #$FFF,d0
        lsl.l #5,d0
        lea (Art_Tails).l,a1
        adda.l d0,a1
        if Hybrid32X
        jsr (Mars_MapA1).l
        endc
@tile:
        movem.l (a1)+,d0-d5/a4-a5
        movem.l d0-d5/a4-a5,(a3)
        lea $20(a3),a3
        dbf d6,@tile
        dbf d7,@entry
@done:
        move.l (sp)+,d7
        rts

TailsTail:
        tst.w (v_debuguse).w
        bne.w @done
        lea (v_player).w,a2
        tst.b obSubtype(a2)
        bne.s @parent
        btst #0,(v_playermode+1).w
        beq.s @parent
        lea (v_tails).w,a2
@parent:
        tst.l (a2)
        beq.w @done
        move.l #Map_Tails,obMap(a0)
        move.w #$5E0,obGfx(a0)
        move.w obPriority(a2),obPriority(a0)
        move.l obX(a2),obX(a0)
        move.l obY(a2),obY(a0)
        move.b obStatus(a2),obStatus(a0)
        move.b obRender(a2),obRender(a0)
        move.b #$18,obActWid(a0)
        moveq #0,d0
        move.b obAnim(a2),d0
        tst.b obSpinDash(a2)
        beq.s @choose
        moveq #9,d0
@choose:
        cmp.b $30(a0),d0
        beq.s @animate
        move.b d0,$30(a0)
        clr.b obAniFrame(a0)
        clr.b obTimeFrame(a0)
        clr.b $31(a0) ; first look-up flick has not completed
@animate:
        cmpi.b #id_Roll,d0
        beq.s @direction
        moveq #0,d1
        cmpi.b #id_Wait,d0
        beq.s @swish
        cmpi.b #id_Duck,d0
        beq.s @swish
        cmpi.b #id_LookUp,d0
        beq.s @swish
        cmpi.b #9,d0
        beq.s @spin
        cmpi.b #id_Stop,d0
        bne.w @frame
        lea @skid(pc),a1
        moveq #2,d2
        moveq #3,d1
        bra.s @sequence
@swish:
        moveq #7,d2 ; Sonic 2 swish: eight frames per image
        cmpi.b #id_LookUp,d0
        bne.s @swishTimingDone
        tst.b $31(a0)
        bne.s @swishTimingDone
        moveq #3,d2 ; look up flicks once before returning to the slower swish
@swishTimingDone:
        lea @swishframes(pc),a1
        moveq #4,d1
        bra.s @sequence
@spin:
        moveq #2,d2
        lea @spinframes(pc),a1
        moveq #3,d1
@sequence:
        subq.b #1,obTimeFrame(a0)
        bpl.w @frame
        move.b d2,obTimeFrame(a0)
        moveq #0,d0
        move.b obAniFrame(a0),d0
        move.b (a1,d0.w),obFrame(a0)
        addq.b #1,obAniFrame(a0)
        cmp.b obAniFrame(a0),d1
        bhs.w @load
        clr.b obAniFrame(a0)
        move.b #1,$31(a0)
        bra.w @load
@direction:
        move.w obVelX(a2),d1
        move.w obVelY(a2),d2
        jsr (CalcAngle).l
        btst #0,obStatus(a0)
        bne.s @flip
        not.b d0
        bra.s @angle
@flip:
        addi.b #$80,d0
@angle:
        addi.b #$10,d0
        moveq #0,d1
        tst.b d0
        bpl.s @quadrant
        moveq #3,d1
@quadrant:
        andi.b #$FC,obRender(a0)
        move.b obStatus(a0),d2
        andi.b #1,d2 ; airborne status must not become a vertical sprite flip
        eor.b d2,d1
        andi.b #3,d1
        or.b d1,obRender(a0)
        lsr.b #3,d0
        andi.b #$C,d0
        move.b (v_framebyte).w,d1
        lsr.b #2,d1
        andi.b #3,d1
        add.b d1,d0
        addi.b #$49,d0
        move.b d0,obFrame(a0)
        bra.w @load
@frame:
        tst.w d1
        bne.s @load
        cmpi.b #id_Wait,$30(a0)
        beq.s @load
        cmpi.b #id_Duck,$30(a0)
        beq.s @load
        cmpi.b #id_LookUp,$30(a0)
        beq.s @load
        cmpi.b #9,$30(a0)
        beq.s @load
        cmpi.b #id_Stop,$30(a0)
        beq.s @load
        clr.b obFrame(a0)
@load:
        if Hybrid32X
        cmpi.b #id_Level,(v_gamemode).w
        beq.s @draw
        endc
        moveq #0,d0
        move.b obFrame(a0),d0
        cmp.b (v_tailframe).w,d0
        beq.s @draw
        move.b d0,(v_tailframe).w
        lea (v_tailgfx).w,a3
        bsr.w Tails_ReadDPLC
        move.b #1,(f_tailgfx).w
@draw:
        jsr (DisplaySprite).l
@done:
        rts
@swishframes: dc.b 9,$A,$B,$C,$D
@spinframes: dc.b $81,$82,$83,$84
@skid: dc.b $87,$88,$89,$8A
        even

Players_VBlank:
        jsr (BBZ_VBlankObjects).l
        tst.b (f_dustgfx).w
        beq.s @body
        writeVRAM v_dustgfx,$1C0,$BE00
        clr.b (f_dustgfx).w
@body:
        tst.b (f_tailsgfx).w
        beq.s @tail
        writeVRAM v_tailsgfx,$400,$B800
        clr.b (f_tailsgfx).w
@tail:
        tst.b (f_tailgfx).w
        beq.s @done
        writeVRAM v_tailgfx,$200,$BC00
        clr.b (f_tailgfx).w
@done:
        rts

        include "_incObj/Tails Animate.asm"
        include "_incObj/Tails CPU.asm"
        include "_incObj/Player Leader Swap.asm"
        include "_anim/Tails.asm"
; Auxiliary directional tail animation used by the original interpreter.
Obj05Ani_Directional: dc.b $FC,$49,$4A,$4B,$4C,$FF
        even

Tails_Hurt:
        jsr (Super_IsActor).l
        tst.b d0
        beq.s @ordinary
        moveq #-1,d0
        rts
@ordinary:
        move.b #4,obRoutine(a0)
        bsr.w Sonic_ResetOnFloor
        clr.b obSpinDash(a0)
        bset #1,obStatus(a0)
        move.w #-$400,obVelY(a0)
        move.w #-$200,obVelX(a0)
        move.w obX(a0),d0
        cmp.w obX(a2),d0
        blo.s @left
        neg.w obVelX(a0)
@left:
        clr.w obInertia(a0)
        move.b #id_Hurt,obAnim(a0)
        move.w #120,flashtime(a0)
        move.w #sfx_Death,d0
        jsr (PlaySound_Special).l
        moveq #-1,d0
        rts

Tails_Despawn:
        move.b #2,obRoutine(a0)
        clr.b obSpinDash(a0)
        clr.w obSpinCharge(a0)
        jmp (TailsCPU_Despawn).l
; Preserve the primary player's collision result while testing the partner too.
Players_SolidPartner:
        btst #0,(v_playermode+1).w
        beq.w @done
        tst.b (f_partnercollision).w
        bne.w @done
        tst.w (v_debuguse).w
        bne.w @done
        cmpi.b #4,(v_tails+obRoutine).w
        bhs.w @done
        tst.b (v_tails+$33).w
        bne.w @done
        movem.l d0-d7/a0-a6,-(sp)
        move.w obStatus(a0),-(sp)
        move.w obSolid(a0),-(sp)
        clr.b obSolid(a0)
        andi.b #$D7,obStatus(a0)
        move.w a0,d0
        subi.w #v_objspace&$FFFF,d0
        ; Object slots are aligned multiples of 74, offset 0..9398.
        ; The reciprocal's low quotient is exact across all 128 slots.
        ext.l d0
        mulu.w #886,d0
        swap d0
        cmp.b (v_tails+$41).w,d0
        bne.s @test
        btst #3,(v_tails+obStatus).w
        beq.s @push
        move.b #2,obSolid(a0)
        bset #3,obStatus(a0)
@push:
        btst #5,(v_tails+obStatus).w
        beq.s @test
        bset #5,obStatus(a0)
@test:
        move.b #1,(f_partnercollision).w
        ; Reload the original geometry arguments after calculating the slot ID.
        movem.l 4(sp),d0-d7/a0-a6
        jsr (a3)
        move.w (sp)+,obSolid(a0)
        move.w (sp)+,obStatus(a0)
        clr.b (f_partnercollision).w
        movem.l (sp)+,d0-d7/a0-a6
@done:
        rts

Players_SolidPlayer:
        lea (v_player).w,a1
        tst.b (f_partnercollision).w
        beq.s @done
        lea (v_tails).w,a1
@done:
        rts

; Partner support for the existing one-way moving platforms.
Tails_Platform:
        btst #0,(v_playermode+1).w
        beq.w @done
        tst.w (v_debuguse).w
        bne.w @done
        cmpi.b #4,(v_tails+obRoutine).w
        bhs.w @done
        tst.b (v_tails+$33).w
        bne.w @done
        tst.b obActWid(a0)
        beq.w @done
        movem.l d0-d7/a0-a6,-(sp)
        lea (v_tails).w,a1
        tst.w obVelY(a1)
        bmi.w @restore
        moveq #0,d0
        move.b obActWid(a0),d0
        move.w obX(a1),d1
        sub.w obX(a0),d1
        add.w d0,d1
        bmi.w @leave
        add.w d0,d0
        cmp.w d0,d1
        bhs.w @leave
        move.w obY(a0),d0
        subi.w #9,d0
        moveq #0,d1
        move.b obHeight(a1),d1
        sub.w d1,d0
        move.w obY(a1),d2
        sub.w d0,d2
        cmpi.w #$10,d2
        bgt.w @restore
        cmpi.w #-$10,d2
        blt.w @restore
        move.w d0,obY(a1)
        clr.w obVelY(a1)
        move.w obVelX(a1),obInertia(a1)
        move.l a0,a2
        movea.l a1,a0
        bsr.w Sonic_ResetOnFloor
        movea.l a2,a0
        bset #3,obStatus(a1)
        move.w a0,d0
        subi.w #v_objspace&$FFFF,d0
        ; Object slots are aligned multiples of 74, offset 0..9398.
        ; The reciprocal's low quotient is exact across all 128 slots.
        ext.l d0
        mulu.w #886,d0
        swap d0
        move.b d0,$41(a1)
        move.w obX(a0),$44(a1)
        bra.s @restore
@leave:
        move.w a0,d0
        subi.w #v_objspace&$FFFF,d0
        ; Object slots are aligned multiples of 74, offset 0..9398.
        ; The reciprocal's low quotient is exact across all 128 slots.
        ext.l d0
        mulu.w #886,d0
        swap d0
        cmp.b $41(a1),d0
        bne.s @restore
        bclr #3,obStatus(a1)
        bset #1,obStatus(a1)
@restore:
        movem.l (sp)+,d0-d7/a0-a6
@done:
        rts

Dust_ReadDPLC:
        move.l d7,-(sp)
        lea (DustDynPLC).l,a2
        add.w d0,d0
        adda.w (a2,d0.w),a2
        move.w (a2)+,d7
        subq.w #1,d7
        bmi.s @done
@entry:
        moveq #0,d0
        move.w (a2)+,d0
        move.w d0,d1
        lsr.w #8,d1
        lsr.w #4,d1
        move.w d1,d6
        andi.l #$FFF,d0
        lsl.l #5,d0
        lea (Art_SpinDust).l,a1
        adda.l d0,a1
        if Hybrid32X
        jsr (Mars_MapA1).l
        endc
@tile:
        movem.l (a1)+,d0-d5/a4-a5
        movem.l d0-d5/a4-a5,(a3)
        lea $20(a3),a3
        dbf d6,@tile
        dbf d7,@entry
@done:
        move.l (sp)+,d7
        rts


SpinDust:
        lea (v_player).w,a2
        tst.b obSubtype(a0)
        beq.s @parent
        lea (v_tails).w,a2
@parent:
        tst.w (v_debuguse).w
        bne.w @done
        tst.b obSpinDash(a2)
        beq.w @done
        move.l #Map_SpinDust,obMap(a0)
        move.w #$5F0,obGfx(a0)
        move.w #$80,obPriority(a0)
        move.b #$20,obActWid(a0)
        move.b obStatus(a2),d0
        andi.b #1,d0
        if Hybrid32X
        ori.b #$44,d0
        else
        ori.b #4,d0
        endc
        move.b d0,obRender(a0)
        move.w obX(a2),obX(a0)
        move.w obY(a2),obY(a0)
        move.l a0,-(sp)
        movea.l a2,a0
        jsr (Combi_TestTails).l
        movea.l (sp)+,a0
        beq.s @frame
        subq.w #4,obY(a0)
@frame:
        moveq #0,d0
        move.b (v_framebyte).w,d0
        lsr.b #1,d0
        divu.w #7,d0
        swap d0
        move.b d0,obFrame(a0)
        if Hybrid32X
        jmp (DisplaySprite).l ; resident 32X dust, no native tile DMA
        endc
        cmp.b (v_dustframe).w,d0
        beq.s @draw
        move.b d0,(v_dustframe).w
        lea (v_dustgfx).w,a3
        bsr.w Dust_ReadDPLC
        move.b #1,(f_dustgfx).w
@draw:
        jmp (DisplaySprite).l
@done:
        rts

Tails_CarryPlatform:
        btst #3,obStatus(a0)
        beq.s @done
        movem.l d0-d2/a1,-(sp)
        moveq #0,d0
        move.b $41(a0),d0
        mulu.w #object_size,d0
        lea (v_objspace).w,a1
        adda.w d0,a1
        cmpi.l #BasicPlatform,(a1)
        beq.s @carry
        cmpi.l #SwingingPlatform,(a1)
        bne.s @restore
@carry:
        move.w obX(a1),d0
        sub.w $44(a0),d0
        add.w d0,obX(a0)
        move.w obX(a1),$44(a0)
        move.w obY(a1),d0
        subi.w #9,d0
        moveq #0,d1
        move.b obHeight(a0),d1
        sub.w d1,d0
        move.w d0,obY(a0)
@restore:
        movem.l (sp)+,d0-d2/a1
@done:
        rts
Tails_Spring:
        btst #0,(v_playermode+1).w
        beq.w @done
        tst.w (v_debuguse).w
        bne.w @done
        cmpi.b #2,(v_tails+obRoutine).w
        bne.w @done
        cmpi.b #2,obRoutine(a0)
        beq.s @test
        cmpi.b #8,obRoutine(a0)
        beq.s @test
        cmpi.b #$E,obRoutine(a0)
        bne.w @done
@test:
        movem.l d0-d7/a0-a6,-(sp)
        lea (v_tails).w,a1
        move.w obX(a1),d0
        sub.w obX(a0),d0
        move.w obY(a1),d1
        sub.w obY(a0),d1
        cmpi.b #8,obRoutine(a0)
        beq.s @horizontal
        cmpi.w #-24,d0
        blt.w @restore
        cmpi.w #24,d0
        bgt.w @restore
        cmpi.b #$E,obRoutine(a0)
        beq.s @down
        tst.w obVelY(a1)
        bmi.w @restore
        cmpi.w #-32,d1
        blt.w @restore
        cmpi.w #-8,d1
        bgt.w @restore
        move.w spring_pow(a0),obVelY(a1)
        bra.s @upLaunch
@down:
        cmpi.w #8,d1
        blt.w @restore
        cmpi.w #32,d1
        bgt.w @restore
        move.w spring_pow(a0),d0
        neg.w d0
        move.w d0,obVelY(a1)
@upLaunch:
        bset #1,obStatus(a1)
        bclr #3,obStatus(a1)
        move.b #id_Spring,obAnim(a1)
        bra.s @launch
@horizontal:
        cmpi.w #-24,d1
        blt.s @restore
        cmpi.w #24,d1
        bgt.s @restore
        btst #0,obStatus(a0)
        bne.s @left
        cmpi.w #8,d0
        blt.s @restore
        cmpi.w #24,d0
        bgt.s @restore
        move.w spring_pow(a0),d0
        neg.w d0
        bra.s @horizontalLaunch
@left:
        cmpi.w #-24,d0
        blt.s @restore
        cmpi.w #-8,d0
        bgt.s @restore
        move.w spring_pow(a0),d0
@horizontalLaunch:
        move.w d0,obVelX(a1)
        move.w d0,obInertia(a1)
        move.w #15,$42(a1)
@launch:
        clr.b obSpinDash(a1)
        clr.b $40(a1)
        addq.b #2,obRoutine(a0)
        move.w #sfx_Spring,d0
        jsr (PlaySound_Special).l
@restore:
        movem.l (sp)+,d0-d7/a0-a6
@done:
        rts
