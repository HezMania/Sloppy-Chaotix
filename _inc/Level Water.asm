; Fixed world-space water plane, Marina Madness Act 2, all times of day.
MM_WaterHeight equ $072E
v_water_tick equ $FFFFF7CE
v_water_tick2 equ $FFFFF7CF

Water_Disable:
        clr.b (f_water).w
        clr.b (f_wtr_state).w
        clr.b ($FFFFF64F).w
        move.w #$8AFF,(v_hbla_hreg).w
        move.w #$8004,(vdp_control_port).l
        rts

Water_LevelInit:
        bsr.w Water_Disable
        move.w #30,(v_air).w
        move.b #30,(v_wtr_routine).w ; follower air
        move.w #$3C3C,(v_water_tick).w
        cmpi.w #$0501,(v_zone).w
        bne.s @done
        move.b #1,(f_water).w
        move.w #MM_WaterHeight,(v_waterpos1).w
        move.w #MM_WaterHeight,(v_waterpos2).w
        move.w #MM_WaterHeight,(v_waterpos3).w
        if Hybrid32X
        bsr.w Water_StartEffects
        endc
@done: rts

; Called after movement for either actor. Does not consume object slots.
Sonic_Water:
        tst.b (f_water).w
        beq.w @done
        move.w (v_waterpos1).w,d0
        cmp.w obY(a0),d0
        bge.s @dry
        bset #6,obStatus(a0)
        bne.s @speed
        asr obVelX(a0)
        asr obVelY(a0)
        asr obVelY(a0)
        bra.s @splash
@dry:
        bclr #6,obStatus(a0)
        beq.s @speed
        asl obVelY(a0)
        cmpi.w #-$1000,obVelY(a0)
        bgt.s @splash
        move.w #-$1000,obVelY(a0)
@splash:
        if Hybrid32X
        bsr.w Water_MakeSplash
        endc
        move.w #sfx_Splash,d0
        jsr (PlaySound_Special).l
@speed:
        cmpa.w #v_player,a0
        bne.s @done
        move.w #$600,(v_sonspeedmax).w
        move.w #$C,(v_sonspeedacc).w
        move.w #$80,(v_sonspeeddec).w
        tst.b (v_shoes).w
        beq.s @wet
        move.w #$C00,(v_sonspeedmax).w
        move.w #$18,(v_sonspeedacc).w
@wet:
        btst #6,obStatus(a0)
        beq.s @done
        lsr (v_sonspeedmax).w
        lsr (v_sonspeedacc).w
        lsr (v_sonspeeddec).w
@done: rts

; Once per gameplay update. Pause stops this clock naturally.
Water_Breath:
        tst.b (f_water).w
        beq.w @done
        lea (v_player).w,a0
        lea (v_airbyte).w,a1
        lea (v_water_tick).w,a2
        bsr.s Water_ActorBreath
        btst #0,(v_playermode+1).w
        beq.s @done
        lea (v_tails).w,a0
        lea (v_wtr_routine).w,a1
        lea (v_water_tick2).w,a2
        bra.s Water_ActorBreath
@done: rts

Water_ActorBreath:
        cmpi.b #6,obRoutine(a0)
        bhs.w @done
        tst.w (v_debuguse).w
        bne.s @air
        move.w obY(a0),d0
        moveq #0,d1
        move.b obHeight(a0),d1
        sub.w d1,d0 ; head for breathing, body center for movement
        cmp.w (v_waterpos1).w,d0
        bgt.s @submerged
@air:
        cmpa.w #v_player,a0
        bne.s @reset
        cmpi.b #12,(a1)
        bhi.s @reset
        bsr.w Water_RestoreMusic
@reset:
        move.b #30,(a1)
        move.b #60,(a2)
@done: rts
@submerged:
        subq.b #1,(a2)
        bne.s @done
        move.b #60,(a2)
        subq.b #1,(a1)
        beq.s @drown
        cmpa.w #v_player,a0
        bne.s @done
        cmpi.b #12,(a1)
        bne.s @warning
        move.w #bgm_Drowning,d0
        jmp (PlaySound).l
@warning:
        cmpi.b #25,(a1)
        beq.s @warn
        cmpi.b #20,(a1)
        beq.s @warn
        cmpi.b #15,(a1)
        bne.s @done
@warn:
        move.w #sfx_Warning,d0
        jmp (PlaySound_Special).l
@drown:
        cmpa.w #v_player,a0
        beq.s @leaderDrown
        move.b #30,(a1) ; a recalled partner starts with a fresh breath
        move.b #60,(a2)
        jmp (Players_RemoveDeadFollower).l
@leaderDrown:
        clr.b (v_invinc).w
        clr.b obSpinDash(a0)
        clr.w obSpinCharge(a0)
        move.b #6,obRoutine(a0)
        bsr.w Sonic_ResetOnFloor
        bset #1,obStatus(a0)
        clr.w obVelX(a0)
        clr.w obVelY(a0)
        clr.w obInertia(a0)
        move.w obY(a0),$3C(a0)
        move.b #id_Drown,obAnim(a0)
        bset #7,obGfx(a0)
        move.w #sfx_Drown,d0
        jmp (PlaySound_Special).l

Water_RestoreMusic:
        moveq #0,d0
        move.b (v_zone).w,d0
        lea (MusicList).l,a3
        move.b (a3,d0.w),d0
        tst.b (v_invinc).w
        beq.s @play
        move.w #bgm_Invincible,d0
@play: jmp (PlaySound).l

; After normal palette cycling. SAT RAM remains untouched.
; Saturating one-step reduction of every native three-bit RGB component.
Water_UpdateDisplay:
        tst.b (f_water).w
        beq.w @done
        lea (v_pal_dry).w,a0
        lea (v_pal_water).w,a1
        moveq #31,d2
@colors:
        move.l (a0)+,d0
        move.l d0,d1
        ori.l #$11101110,d1
        subi.l #$02220222,d1
        andi.l #$11101110,d1
        lsr.l #3,d1
        sub.l d1,d0
        move.l d0,(a1)+
        dbf d2,@colors
        moveq #0,d5
        move.w #$8AFF,d4
        move.w #$8004,d3
        move.w (v_waterpos1).w,d0
        sub.w (v_screenposy).w,d0
        ble.s @allWet
        cmpi.w #224,d0
        bhs.s @video
        subq.w #1,d0
        move.b d0,d4
        ori.w #$10,d3
        bra.s @video
@allWet:
        moveq #1,d5
@video:
        move.b d5,(f_wtr_state).w ; publish the final viewport state once
        move.w d4,(v_hbla_hreg).w ; commit the waterline atomically
        move.w d3,(vdp_control_port).l
@done: rts

        if Hybrid32X
        include "_inc/Water Effects.asm"
        endc
