; Roles live in fixed slots; identities live in each slot's obSubtype.
; The configured pairing and resident graphics bank never change in gameplay.
; Called once before ExecuteObjects, never halfway through either actor.
Players_CheckLeaderSwap:
        jsr (Super_Frame).l
        jsr (Players_CheckDeathTakeover).l
        cmpi.b #id_Level,(v_gamemode).w
        bne.w @done
        btst #0,(v_playermode+1).w
        beq.w @done
        tst.w (v_debuguse).w
        bne.w @done
        btst #bitA,(v_jpadpress1).w
        beq.w @done
        tst.b (f_lockctrl).w
        bne.w @done
        tst.b (f_lockmulti).w
        bne.w @done
        tst.w (v_bbz_effects+8).w
        bne.w @done
        tst.w (v_bbz_effects+10).w
        bne.w @done
        ; Size monitors currently belong to the leader, not to either identity.
        tst.b (v_bbz_effects+2).w
        bne.w @done
        cmpi.b #id_AA,(v_zone).w
        blo.s @actors
        tst.b (v_aa_effects+16).w
        bne.w @done
@actors:
        lea (v_player).w,a0
        lea (v_tails).w,a1
        cmpi.l #SonicPlayer,(a0)
        bne.w @done
        cmpi.l #TailsFollower,(a1)
        bne.w @done
        cmpi.b #2,obRoutine(a0)
        bne.w @done
        cmpi.b #2,obRoutine(a1)
        bne.w @done
        tst.b $33(a0)
        bne.w @done
        tst.b $33(a1)
        bne.w @done
        cmpi.w #6,(v_tailscpu).w ; ordinary following; no respawn-flight teleport
        bne.w @done

        ; Use current camera coordinates: render visibility belongs to the
        ; previous frame and may include an offscreen sprite's culling margin.
        move.w obX(a1),d0
        sub.w (v_screenposx).w,d0
        cmpi.w #320,d0
        bhs.w @done
        move.w obY(a1),d0
        sub.w (v_screenposy).w,d0
        cmpi.w #224,d0
        bhs.w @done

        bra.w Players_SwapActors
@done: rts

; Shared role exchange, also used by surviving-partner promotion.
Players_SwapActors:
        bsr.w Players_ReleaseLeaderSolid
        ; Swap the complete physical/animation record, retaining role callbacks.
        lea 4(a0),a2
        lea 4(a1),a3
        moveq #(object_size-4)/2-1,d2
@exchange:
        move.w (a2),d0
        move.w (a3),(a2)+
        move.w d0,(a3)+
        dbf d2,@exchange
        ; Global powerups follow control. Their expiry timers must stay in P.
        move.l invtime(a0),d0
        move.l invtime(a1),invtime(a0)
        move.l d0,invtime(a1)
        bsr.w Players_AttachLeaderSolid
        ; The previous primary has never needed a partner platform carry anchor.
        ; Seed it before the first follower callback, without moving the actor.
        btst #3,obStatus(a1)
        beq.s @air
        moveq #0,d0
        move.b $41(a1),d0
        andi.w #$7F,d0
        mulu.w #object_size,d0
        lea (v_objspace).w,a2
        adda.w d0,a2
        move.w obX(a2),$44(a1)
@air:

        ; Air and fractional countdowns belong to the physical characters.
        move.b (v_airbyte).w,d0
        move.b (v_wtr_routine).w,(v_airbyte).w
        move.b d0,(v_wtr_routine).w
        ; Drowning music belongs to the current leader's remaining air.
        tst.b (f_water).w
        beq.s @airMusicReady
        movem.l d0-d7/a0-a6,-(sp)
        bsr.w Players_SwapAirMusic
        movem.l (sp)+,d0-d7/a0-a6
@airMusicReady:
        move.b (v_water_tick).w,d0
        move.b (v_water_tick2).w,(v_water_tick).w
        move.b d0,(v_water_tick2).w

        ; Reset only follower bookkeeping: preserve the Knuckles ability state
        ; in the last eight bytes, which follows the non-Tails character.
        lea (v_tailscpu).w,a2
        moveq #0,d0
        moveq #13,d2
@clearAI:
        move.l d0,(a2)+
        dbf d2,@clearAI
        move.w #6,(v_tailscpu).w
        clr.w (v_spindelay).w
        move.w #$60,(v_lookshift).w
        ; A new leader has no old trail. Seed the delayed AI target here so the
        ; old leader follows normally instead of chasing its own stale history.
        lea (v_tracksonic).w,a2
        lea (v_playerhistory).w,a3
        move.w obX(a0),d0
        swap d0
        move.w obY(a0),d0
        moveq #63,d2
@history:
        move.l d0,(a2)+
        clr.l (a3)
        move.b obStatus(a0),2(a3)
        addq.w #4,a3
        dbf d2,@history
        clr.w (v_trackpos).w
        ; Recompute primary water/shoes speed before its first movement step.
        move.w #$600,(v_sonspeedmax).w
        move.w #$C,(v_sonspeedacc).w
        move.w #$80,(v_sonspeeddec).w
        tst.b (v_shoes).w
        beq.s @waterSpeed
        move.w #$C00,(v_sonspeedmax).w
        move.w #$18,(v_sonspeedacc).w
@waterSpeed:
        btst #6,obStatus(a0)
        beq.s @candidates
        lsr.w (v_sonspeedmax).w
        lsr.w (v_sonspeedacc).w
        lsr.w (v_sonspeeddec).w
@candidates:
        if Hybrid32X
        jsr (BuildCollisionCandidates).l ; old candidates belonged to old roles
        endc
@done:
        rts

; Native solid objects cache the primary standing/pushing state. The partner's
; state is instead reconstructed from its own status and platform slot.
Players_ReleaseLeaderSolid:
        move.b obStatus(a0),d0
        andi.b #$28,d0
        beq.s @done
        bsr.s Players_LeaderSolidAddress
        bclr #5,obStatus(a2)
        btst #3,obStatus(a0)
        beq.s @done
        bclr #3,obStatus(a2)
        clr.b obSolid(a2)
        cmpi.l #BasicPlatform,(a2)
        beq.s @platform
        cmpi.l #SwingingPlatform,(a2)
        bne.s @done
@platform:
        move.b #2,obRoutine(a2)
@done: rts

Players_AttachLeaderSolid:
        move.b obStatus(a0),d0
        andi.b #$28,d0
        beq.s @done
        bsr.s Players_LeaderSolidAddress
        btst #5,obStatus(a0)
        beq.s @standing
        bset #5,obStatus(a2)
@standing:
        btst #3,obStatus(a0)
        beq.s @done
        bset #3,obStatus(a2)
        move.b #2,obSolid(a2)
        cmpi.l #BasicPlatform,(a2)
        beq.s @platform
        cmpi.l #SwingingPlatform,(a2)
        bne.s @done
@platform:
        move.b #4,obRoutine(a2)
@done: rts

Players_LeaderSolidAddress:
        moveq #0,d0
        move.b $41(a0),d0
        andi.w #$7F,d0
        mulu.w #object_size,d0
        lea (v_objspace).w,a2
        adda.w d0,a2
        rts

; Mask only the actor input copy. Keep the hardware previous-held byte intact
; so a held A cannot generate a fresh swap every update. Debug keeps A cycling.
Players_FilterLeaderA:
        cmpi.l #TailsFollower,(v_tails).w
        bne.s @done
        btst #0,(v_playermode+1).w
        beq.s @done
        tst.w (v_debuguse).w
        bne.s @done
        andi.w #$BFBF,(v_jpadhold2).w
@done: rts

; d0.b = previous leader air; current leader air is already exchanged.
Players_SwapAirMusic:
        cmpi.b #12,d0
        bls.s @oldWarning
        cmpi.b #12,(v_airbyte).w
        bhi.s @done
        move.w #bgm_Drowning,d0
        jmp (PlaySound).l
@oldWarning:
        cmpi.b #12,(v_airbyte).w
        bls.s @done
        jmp (Water_RestoreMusic).l
@done: rts
