; Sonic2 Super rules, using resident32X actor banks. No Emerald gate yet.
Super_IsActor:
 moveq #0,d0
 tst.b (v_super_active).w
 beq.s @done
 move.b obSubtype(a0),d0
 addq.b #1,d0
 cmp.b (v_super_active).w,d0
 seq d0
 andi.w #1,d0
@done:rts

Super_ResetLevel:
 movem.l d0-d7/a0-a6,-(sp)
 clr.l (v_super_active).w
 clr.l (v_super_transform).w
 clr.w (v_super_fault).w
 moveq #0,d0
 bsr.w Super_SetPalette
 movem.l (sp)+,d0-d7/a0-a6
 rts

Super_TryTransform:
 tst.b (v_super_active).w
 bne.w @done
 cmpa.w #v_player,a0
 bne.w @done
 tst.w (v_debuguse).w
 bne.w @done
 tst.b (f_lockctrl).w
 bne.w @done
 tst.b (f_lockmulti).w
 bne.w @done
 tst.w (v_bbz_effects+8).w
 bne.w @done
 tst.b $40(a0)
 beq.w @done
 btst #1,obStatus(a0)
 beq.w @done
 move.b (v_jpadpress2).w,d0
 andi.b #btnABC,d0 ; FilterLeaderA already reserves A when a partner exists.
 beq.w @done
 cmpi.w #50,(v_rings).w
 blo.w @done
 movem.l d0-d7/a0-a6,-(sp)
 jsr (Combi_ResolveLeader).l
 tst.b d0
 bne.w @restore
 moveq #0,d0
 move.b (v_player+obSubtype).w,d0
 addq.b #1,d0
 move.b d0,(v_super_active).w
 move.w #60,(v_super_drain).w
 move.w #48,(v_super_transform).w
 clr.w (v_super_age).w
 clr.w (v_super_fault).w
 clr.w (v_player+obVelX).w
 clr.w (v_player+obVelY).w
 clr.w (v_player+obInertia).w
 clr.b (v_player+obSpinDash).w
 clr.b (v_player+obAnim).w
 clr.b (v_player+obAniFrame).w
 clr.b (v_player+obTimeFrame).w
 clr.w (v_player+flashtime).w
 ; Match the transition palette profile, independent of current role swaps.
 moveq #0,d1
 move.b (v_combi_leader).w,d1
 beq.s @legacyProfile
 subq.w #1,d1
 bra.s @profileIndex
@legacyProfile:
 moveq #0,d1
 cmpi.w #4,(v_playermode).w
 blo.s @tailsProfile
 moveq #2,d1
 bra.s @profileIndex
@tailsProfile:
 btst #1,(v_playermode+1).w
 beq.s @profileIndex
 moveq #1,d1
@profileIndex:
 lsl.w #3,d1
 moveq #0,d0
 move.b (v_combi_choice).w,d0
 ; The legacy Tails/Sonic option has an implicit Sonic partner.
 tst.b (v_combi_leader).w
 bne.s @choiceReady
 tst.w d1
 beq.s @choiceReady
 moveq #7,d0
@choiceReady:
 add.w d0,d1
 mulu.w #20,d1
 lea (SuperProfileTable).l,a0
 adda.w d1,a0
 moveq #16,d0
 cmpi.w #$501,(v_zone).w
 bne.s @load
 move.w (v_mm_time).w,d0
 andi.w #6,d0
 add.w d0,d0
@load:
 movea.l (a0,d0.w),a0
 bsr.w Super_LoadLive
 tst.w (v_super_fault).w
 bne.s @failed
 move.w #sfx_GiantRing,d0
 jsr (PlaySound_Special).l
 move.w #$D7,d0
 jsr (PlaySound).l
 bra.s @restore
@failed:
 clr.w (v_super_active).w ; also release the lazy star-object ownership byte
@restore:
 movem.l (sp)+,d0-d7/a0-a6
@done:rts

; Once per native gameplay update. Pause naturally stops this clock.
Super_Frame:
 tst.b (v_super_active).w
 beq.w @done
 ; Only the actor selector changes D0/A0. Reversion preserves its own wider
 ; bank-loader register set, so ordinary updates need no full register spill.
 movem.l d0/a0,-(sp)
 lea (v_player).w,a0
 bsr.w Super_IsActor
 tst.b d0
 bne.s @actor
 lea (v_tails).w,a0
@actor:
 tst.l (a0)
 beq.s @revert
 cmpi.b #6,obRoutine(a0)
 bhs.s @revert
 tst.w (v_debuguse).w
 bne.s @revert
 addq.w #1,(v_super_age).w
 tst.w (v_super_transform).w
 beq.s @drain
 subq.w #1,(v_super_transform).w
 bra.s @restore
@drain:
 subq.w #1,(v_super_drain).w
 bne.s @restore
 move.w #60,(v_super_drain).w
 tst.w (v_rings).w
 beq.s @revert
 subq.w #1,(v_rings).w
 move.b #1,(f_ringcount).w
 tst.w (v_rings).w
 bne.s @restore
@revert:
 bsr.w Super_Revert
@restore:
 movem.l (sp)+,d0/a0
@done:rts

Super_Revert:
 tst.b (v_super_active).w
 beq.s @done
 movem.l d0-d7/a0-a6,-(sp)
 lea (v_player).w,a0
 bsr.w Super_IsActor
 tst.b d0
 bne.s @resetPose
 lea (v_tails).w,a0
@resetPose:
 move.b #$FF,obNextAni(a0)
 clr.b obFrame(a0)
 clr.w (v_super_active).w ; release the star-object ownership byte as well
 clr.w (v_super_transform).w
 moveq #0,d0
 bsr.w Super_SetPalette
 jsr (BPN_BankBarrier).l
 jsr (Knuckles_LoadBankSuper).l
 move.w #$600,(v_sonspeedmax).w
 move.w #$C,(v_sonspeedacc).w
 move.w #$80,(v_sonspeeddec).w
 tst.b (v_shoes).w
 beq.s @water
 move.w #$C00,(v_sonspeedmax).w
 move.w #$18,(v_sonspeedacc).w
@water:
 btst #6,(v_player+obStatus).w
 beq.s @restore
 lsr.w (v_sonspeedmax).w
 lsr.w (v_sonspeedacc).w
 lsr.w (v_sonspeeddec).w
@restore:
 jsr (Super_MusicRestore).l
 movem.l (sp)+,d0-d7/a0-a6
@done:rts

; Called after each role installs its ordinary movement parameters.
Super_Physics:
 bsr.w Super_IsActor
 tst.b d0
 beq.s @done
 move.w #$A00,(v_sonspeedmax).w
 move.w #$30,(v_sonspeedacc).w
 move.w #$100,(v_sonspeeddec).w
 btst #6,obStatus(a0)
 beq.s @transform
 lsr.w (v_sonspeedmax).w
 lsr.w (v_sonspeedacc).w
 lsr.w (v_sonspeeddec).w
@transform:
 tst.w (v_super_transform).w
 bne.s @done
 moveq #0,d0
@done:rts

Super_Animate:
 movem.l d1-d3/a1,-(sp)
 moveq #0,d0
 move.b obStatus(a0),d0
 andi.b #1,d0
 andi.b #$FC,obRender(a0)
 or.b d0,obRender(a0)
 move.w (v_super_age).w,d1
 tst.w (v_super_transform).w
 beq.s @normal
 move.w #48,d1
 sub.w (v_super_transform).w,d1
 divu.w #3,d1
 andi.w #$FFFF,d1
 lea Super_TransformFrames(pc),a1
 bra.w @sequence
@normal:
 tst.b obSpinDash(a0)
 beq.s @ball
 lsr.w #1,d1
 moveq #6,d2
 lea Super_SpinFrames(pc),a1
 bra.w @modulo
@ball:
 btst #2,obStatus(a0)
 beq.s @spring
 jsr (SuperStars_TrySpawn).l
 lsr.w #1,d1
 andi.w #7,d1
 lea Super_RollFrames(pc),a1
 bra.w @sequence
@spring:
 cmpi.b #id_Spring,obAnim(a0)
 bne.s @duck
 moveq #$5B,d0
 bra.w @frame
@duck:
 cmpi.b #id_Duck,obAnim(a0)
 bne.s @lookup
 move.w #$C1,d0
 bra.w @frame
@lookup:
 cmpi.b #id_LookUp,obAnim(a0)
 bne.s @balance
 lsr.w #3,d1
 andi.w #1,d1
 lea Super_LookFrames(pc),a1
 bra.w @sequence
@balance:
 cmpi.b #id_Balance,obAnim(a0)
 bne.s @push
 lsr.w #3,d1
 andi.w #7,d1
 lea Super_BalanceFrames(pc),a1
 bra.w @sequence
@push:
 btst #5,obStatus(a0)
 beq.s @walk
 lsr.w #3,d1
 andi.w #3,d1
 lea Super_PushFrames(pc),a1
 bra.w @sequence
@walk:
 move.w obInertia(a0),d2
 bpl.s @speed
 neg.w d2
@speed:
 cmpi.w #$20,d2
 blo.s @stand
 cmpi.w #$800,d2
 bhs.s @run
 lea Super_WalkFrames(pc),a1
 moveq #8,d3
 bra.s @gait
@run:
 jsr (SuperStars_TrySpawn).l
 lea Super_RunFrames(pc),a1
 moveq #2,d3
@gait:
 ; Original S2 walk/run cadence follows inertia instead of a global clock.
 moveq #0,d1
 move.b obAniFrame(a0),d1
 cmp.w d3,d1
 blo.s @gaitPhase
 moveq #0,d1
 clr.b obAniFrame(a0)
@gaitPhase:
 subq.b #1,obTimeFrame(a0)
 bpl.s @gaitFrame
 neg.w d2
 addi.w #$800,d2
 bpl.s @gaitDelay
 moveq #0,d2
@gaitDelay:
 lsr.w #8,d2
 move.b d2,obTimeFrame(a0)
 addq.b #1,obAniFrame(a0)
@gaitFrame:
 bra.s @sequence
@stand:
 lsr.w #3,d1
 andi.w #3,d1
 lea Super_StandFrames(pc),a1
 bra.s @sequence
@modulo:
 andi.l #$FFFF,d1
 divu.w d2,d1
 swap d1
@sequence:
 moveq #0,d0
 move.b (a1,d1.w),d0
@frame:
 lea (Super_FrameMap).l,a1
 move.b (a1,d0.w),obFrame(a0)
 movem.l (sp)+,d1-d3/a1
 rts
Super_TransformFrames:dc.b $6D,$6D,$6E,$6E,$6F,$70,$71,$70,$71,$70,$71,$70,$71,$70,$71,$71
Super_WalkFrames:dc.b $77,$78,$79,$7A,$7B,$7C,$75,$76
Super_RunFrames:dc.b $B5,$B9
Super_StandFrames:dc.b $72,$73,$74,$73
Super_PushFrames:dc.b $BD,$BE,$BF,$C0
Super_RollFrames:dc.b $3D,$41,$3E,$41,$3F,$41,$40,$41
Super_SpinFrames:dc.b $42,$43,$44,$45,$46,$47
Super_LookFrames:dc.b $B,$C
Super_BalanceFrames:dc.b $C2,$C3,$C4,$C3,$C5,$C6,$C7,$C6
 even

Super_PackClonePose:
 moveq #0,d0
 btst #2,d3
 beq.s @priority
 move.w #$4000,d0
@priority:movea.w d0,a4
 tst.b obSpinDash(a0)
 bne.s @plain
 tst.b obAngle(a0)
 beq.s @plain
 btst #1,obStatus(a0)
 bne.s @plain
 lea (Super_GaitPhase).l,a1
 moveq #0,d0
 move.b (a1,d2.w),d0
 cmpi.b #$FF,d0
 beq.s @plain
 move.w d0,d2
 lsl.w #8,d2
 add.w d2,d2
 addi.w #$400,d2
 moveq #0,d0
 move.b obAngle(a0),d0
 add.w d0,d0
 andi.w #1,d3
 or.w d3,d0
 or.w d0,d2
 btst #12,d2
 beq.s @done
 move.w a4,d0
 ori.w #$8000,d0
 movea.w d0,a4
@done:rts
@plain:
 andi.w #3,d3
 lsl.w #8,d3
 or.w d3,d2
 rts

; One-time live transfer. The old front bitmap remains displayed while parked.
Super_LoadLive:
 movem.l d0-d7/a0-a6,-(sp)
 jsr (BPN_BankBarrier).l
 move.w sr,-(sp)
 move.w #$2700,sr
 move.w #$FFFF,($A15128).l
 move.w #-3,($A15122).l
 move.w #$7FFF,d3
@idle:
 cmpi.w #$3210,($A1512C).l
 bne.s @again
 cmpi.w #$51A7,($A1512E).l
 bne.s @again
 cmpi.w #1,($A15128).l
 beq.s @load
@again:dbf d3,@idle
 bra.s @fault
@load:
 move.l a0,d0
 jsr (Mars_PhysicalD0).l
 addi.l #$02000000,d0
 move.l d0,($A15120).l
 clr.w ($A1512A).l
 move.w #$6011,($A15128).l
 move.w #$7FFF,d3
@wait:
 cmpi.w #$6011,($A1512A).l
 beq.s @installPalette
 dbf d3,@wait
 bra.s @fault
@installPalette:
 move.l #SuperMeta0,d0
 cmpi.b #1,(v_super_active).w
 beq.s @paletteReady
 move.l #SuperMeta1,d0
@paletteReady:
 bsr.w Super_SetPalette
 bra.s @release
@fault:move.w #1,(v_super_fault).w
@release:
 move.w #1,($A15128).l
 move.w (sp)+,sr
 movem.l (sp)+,d0-d7/a0-a6
 rts
Super_SetPalette:
 move.l d0,($A15120).l
 clr.w ($A1512A).l
 move.w #$6015,($A15128).l
 move.w #$7FFF,d3
@wait:
 cmpi.w #$6015,($A1512A).l
 beq.s @done
 dbf d3,@wait
 move.w #1,(v_super_fault).w
@done:rts



