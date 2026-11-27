; Far-call adapters keep the existing compact hub code below the sound banks.
Combi_Display: jmp (World_Display).l
Combi_Draw: jmp (World_Draw).l
Combi_Delete: jmp (World_Delete).l
Combi_Capture: jmp (World_Capture).l
Combi_Release: jmp (World_Release).l
Combi_SpawnProgram: jmp (World_SpawnProgram).l
Combi_SetFrame: jmp (World_SetFrame).l
Combi_Init: jmp (World_Init).l
Combi_ChildParent: jmp (World_ChildParent).l
; Functional first-pass Combi Catcher. Existing original32X machine art,
; supplied Sonic prize artwork and the existing menu font only.
World_CombiUpdate:
 tst.w $30(a0)
 bne.w @active
 tst.w (World_CurrentMachine).w
 bne.w Combi_Display
 btst #bitDn,(v_jpadpress1).w
 beq.w Combi_Display
 move.w (v_player+obX).w,d0
 subi.w #1600,d0
 cmpi.w #160,d0
 bhi.w Combi_Display
 move.w (v_player+obY).w,d0
 cmpi.w #140,d0
 blo.w Combi_Display
 cmpi.w #184,d0
 bhi.w Combi_Display
 btst #1,(v_player+obStatus).w
 bne.w Combi_Display
 jsr (Super_Revert).l
 jsr (Combi_ResolveLeader).l
 move.b d0,(World_CombiLeader).w
 lea (v_player).w,a1
 moveq #0,d0
 move.b obHeight(a1),d0
 add.w d0,obY(a1)
 moveq #19,d1
 move.l a0,-(sp)
 movea.l a1,a0
 jsr (Combi_TestTails).l
 movea.l (sp)+,a0
 beq.s @radius
 moveq #15,d1
@radius:sub.w d1,obY(a1)
 move.b d1,obHeight(a1)
 move.b #9,obWidth(a1)
 bclr #2,obStatus(a1)
 clr.b obSpinDash(a1)
 clr.b obAnim(a1)
 move.w a0,(World_CurrentMachine).w
 move.w #$640,$44(a0) ; original left Combi capsule
 move.w #188,d0
 sub.w d1,d0
 move.w d0,$36(a0)
 bsr.w Combi_Capture
 move.w #$680,(World_CombiFollowerX).w
 move.w #188,d0
 moveq #0,d1
 move.b (v_tails+obHeight).w,d1
 sub.w d1,d0
 move.w d0,(World_CombiFollowerY).w
 jsr (World_CameraBegin).l
 move.w (World_CameraTargetX).w,(World_CombiCameraX).w
 move.b (World_CameraTargetY).w,(World_CombiCameraY).w
 move.w #1552,(World_CameraTargetX).w
 clr.w $2E(a0)
 clr.w $3A(a0)
 move.w #9,$30(a0)
 bsr.w World_CombiShuffle
 move.w #4,(World_CombiVelocity).w
 clr.w (World_CombiStop).w
 move.w #bgm_Combi,d0
 jsr (PlaySound).l
@active:
 ; Capture is stationary; do not reuse the roulette's2872px staging point.
 lea (v_player).w,a1
 move.w $44(a0),d0
 move.w $36(a0),d1
 jsr (CTTZ_SnapActor).l
 jsr (Combi_HoldFollower).l
 cmpi.w #6,$2E(a0)
 bhs.s @dispatch
 move.w #$84,d0
 cmpi.w #6,$2E(a0)
 blo.s @spawn
 move.w #$88,d0
@spawn:
 bsr.w Combi_SpawnProgram
 bne.w Combi_Display
 move.w a0,$40(a1)
 move.w $2E(a0),$38(a1)
 addq.w #1,$2E(a0)
 bra.w Combi_Display
@dispatch:
 move.w $30(a0),d0
 subq.w #1,d0
 add.w d0,d0
 add.w d0,d0
 lea World_CombiStates(pc),a1
 movea.l (a1,d0.w),a1
 jsr (a1)
 bra.w Combi_Draw
World_CombiStates:
 dc.l World_CombiChoose,World_CombiAlign,World_CombiLower
 dc.l World_CombiClose,World_CombiLift,World_CombiDeliver
 dc.l World_CombiSetDown,World_CombiReleasePrize
 dc.l World_CombiEnterBay,World_CombiReturnBay,World_CombiCancelPan
; Camera locks at1552: prize centers40..280 leave equal screen margins.
Combi_PrizeStart: equ 1592
Combi_PrizeStep: equ 48
Combi_PrizeEnd: equ Combi_PrizeStart+Combi_PrizeStep*5
World_CombiChoose:
 btst #bitA,(v_jpadpress1).w
 bne.w World_CombiCancel
 btst #bitL,(v_jpadhold1).w
 beq.s @right
 move.w #-4,(World_CombiVelocity).w
@right:
 btst #bitR,(v_jpadhold1).w
 beq.s @button
 move.w #4,(World_CombiVelocity).w
@button:
 move.b (v_jpadpress1).w,d0
 andi.b #btnB+btnC,d0
 beq.s @sweep
 move.w #1,(World_CombiStop).w
@sweep:
 move.w (World_CombiVelocity).w,d0
 add.w d0,obX(a0)
 cmpi.w #Combi_PrizeStart,obX(a0)
 bgt.s @upper
 move.w #Combi_PrizeStart,obX(a0)
 move.w #4,(World_CombiVelocity).w
@upper:
 cmpi.w #Combi_PrizeEnd,obX(a0)
 blt.s @slot
 move.w #Combi_PrizeEnd,obX(a0)
 move.w #-4,(World_CombiVelocity).w
@slot:
 ; DIVU consumes the full longword. Camera/scroll helpers may leave upper
 ; words populated; a word-only coordinate load must not inherit them.
 moveq #0,d0
 move.w obX(a0),d0
 subi.w #Combi_PrizeStart,d0
 moveq #0,d1
 move.w d0,d1
 addi.w #Combi_PrizeStep/2,d0
 divu.w #Combi_PrizeStep,d0
 andi.w #$FFFF,d0
 move.w d0,$3A(a0)
 tst.w (World_CombiStop).w
 beq.s @done
 divu.w #Combi_PrizeStep,d1
 swap d1
 tst.w d1
 bne.s @done
 move.w #2,$30(a0)
 ; Choice is committed: the old follower leaves before delivery.
 clr.l (v_tails).w
 clr.l (v_tails_tail).w
@done:rts
World_CombiAlign:
 move.w $3A(a0),d0
 mulu.w #Combi_PrizeStep,d0
 addi.w #Combi_PrizeStart,d0
 bsr.w World_CombiMoveX
 bne.s @done
 addq.w #1,$30(a0)
@done:rts
World_CombiLower:
 addq.w #2,obY(a0)
 cmpi.w #306,obY(a0)
 blo.s @done
 move.w #306,obY(a0)
 move.w #4,$32(a0)
 clr.w $34(a0)
 addq.w #1,$30(a0)
@done:rts
World_CombiClose:
 subq.w #1,$32(a0)
 bne.s @done
 move.w #4,$32(a0)
 addq.w #1,$34(a0)
 move.w $34(a0),d0
 addi.w #WORLD_Frame_Claw0,d0
 bsr.w Combi_SetFrame
 cmpi.w #3,$34(a0)
 blo.s @done
 addq.w #1,$30(a0)
@done:rts
World_CombiLift:
 subq.w #2,obY(a0)
 cmpi.w #192,obY(a0)
 bhi.s @done
 move.w #192,obY(a0)
 move.w #10,$30(a0)
@done:rts
World_CombiEnterBay:
 cmpi.w #1552,(v_screenposx).w
 bne.s @done
 move.b #144,(World_CameraTargetY).w
 cmpi.w #192,obY(a0)
 bhs.s @camera
 addq.w #2,obY(a0)
@camera:
 cmpi.w #144,(v_screenposy).w
 bne.s @done
 cmpi.w #192,obY(a0)
 bne.s @done
 move.w #1,$30(a0)
@done:rts
World_CombiReturnBay:
 clr.b (World_CameraTargetY).w
 cmpi.w #64,obY(a0)
 bls.s @camera
 subq.w #2,obY(a0)
@camera:
 tst.w (v_screenposy).w
 bne.s @done
 cmpi.w #64,obY(a0)
 bne.s @done
 move.w #6,$30(a0)
@done:rts
World_CombiDeliver:
 move.w $44(a0),d0
 addi.w #64,d0
 bsr.w World_CombiMoveX
 bne.s @done
 addq.w #1,$30(a0)
@done:rts
World_CombiSetDown:
 addq.w #2,obY(a0)
 cmpi.w #134,obY(a0)
 blo.s @done
 move.w #134,obY(a0)
 move.w #24,$32(a0)
 addq.w #1,$30(a0)
@done:rts
World_CombiReleasePrize:
 subq.w #1,$32(a0)
 beq.s @deliver
 moveq #0,d0
 move.w $32(a0),d0
 divu.w #6,d0
 andi.w #$FFFF,d0
 addi.w #WORLD_Frame_Claw0,d0
 bsr.w Combi_SetFrame
 rts
@deliver:
 moveq #0,d0
 move.w $3A(a0),d1
 lea (World_CombiOrder).w,a1
 move.b (a1,d1.w),d0
 move.b d0,(v_combi_choice).w
 move.b (World_CombiLeader).w,d1
 addq.b #1,d1
 move.b d1,(v_combi_leader).w
 move.w #1,(v_playermode).w
 cmpi.b #2,d1
 bne.s @knuckles
 move.w #3,(v_playermode).w
@knuckles:
 cmpi.b #3,d1
 beq.s @knucklesMode
 cmpi.b #2,d0
 bne.s @modeReady
@knucklesMode:move.w #5,(v_playermode).w
@modeReady:
 clr.b (v_placeholdercharacter).w
 ; Bank-switch once at delivery; retain the displayed picture and hub state.
 movem.l d0-d7/a0-a6,-(sp)
 jsr (Knuckles_LoadBankLive).l
 jsr (Combi_InstallParty).l
 movem.l (sp)+,d0-d7/a0-a6
 bra.w World_CombiFinish
@done:rts
World_CombiCancel:
 move.w (World_CombiCameraX).w,(World_CameraTargetX).w
 move.b (World_CombiCameraY).w,(World_CameraTargetY).w
 move.w #11,$30(a0)
 rts
World_CombiCancelPan:
 cmpi.w #64,obY(a0)
 bls.s @camera
 subq.w #2,obY(a0)
@camera:
 move.w (World_CameraTargetX).w,d0
 cmp.w (v_screenposx).w,d0
 bne.s @done
 moveq #0,d0
 move.b (World_CameraTargetY).w,d0
 cmp.w (v_screenposy).w,d0
 bne.s @done
 cmpi.w #64,obY(a0)
 bhi.s @done
 bra.w World_CombiFinish
@done:rts
World_CombiFinish:
 jsr (World_CameraEnd).l
 bsr.w Combi_Release
 clr.w (World_CurrentMachine).w
 clr.w $30(a0)
 clr.w $2E(a0)
 clr.w (World_CombiStop).w
 jsr (World_GetMusic).l
 jsr (PlaySound).l
 move.w #1712,obX(a0)
 move.w #64,obY(a0)
 moveq #WORLD_Frame_Claw0,d0
 bra.w Combi_SetFrame
World_CombiMoveX:
 move.w obX(a0),d1
 cmp.w d0,d1
 beq.s @done
 blo.s @right
 subq.w #4,d1
 cmp.w d0,d1
 bhi.s @store
 move.w d0,d1
 bra.s @store
@right:
 addq.w #4,d1
 cmp.w d0,d1
 blo.s @store
 move.w d0,d1
@store:move.w d1,obX(a0)
 cmp.w d0,d1
@done:rts
World_CombiPrize:
 bsr.w Combi_ChildParent
 bne.w Combi_Delete
 tst.w $30(a2)
 beq.w Combi_Delete
 cmpi.w #9,$30(a2) ; camera entering: claw is still empty
 beq.w @hide
 cmpi.w #11,$30(a2) ; cancellation never carries a prize
 beq.w @hide
 tst.b obRoutine(a0)
 bne.s @position
 bsr.w Combi_Init
 moveq #WORLD_Frame_Prize0,d0
 bsr.w Combi_SetFrame
 move.b #20,obActWid(a0)
@position:
 move.w $38(a0),d0
 mulu.w #Combi_PrizeStep,d0
 addi.w #Combi_PrizeStart,d0
 move.w d0,obX(a0)
 move.w #341,obY(a0)
 cmpi.w #2,$30(a2)
 blo.w Combi_Draw
 move.w $38(a0),d0
 cmp.w $3A(a2),d0
 bne.w @hide
 cmpi.w #4,$30(a2)
 blo.w Combi_Draw
 move.w obX(a2),obX(a0)
 move.w obY(a2),d0
 addi.w #35,d0
 move.w d0,obY(a0)
 bra.w Combi_Draw
@hide:bclr #7,obRender(a0)
 rts
World_CombiLabel:
 bra.w Combi_Delete ; original catcher has no character names
; Secondary renderer identity is independent of the shared movement species.
; CCR.Z identifies real Tails; renderer channel tags remain intact throughout a frame.
Combi_TestTails:
 move.l d0,-(sp)
 bsr.w Combi_GetLayout
 tst.b d0
 movem.l (sp)+,d0
 bne.s @sonic
 tst.b obSubtype(a0)
 rts
@sonic:ori #4,ccr
 rts
; 0=real Tails bank,1=two Sonic banks,2=Knuckles plus Sonic bank.
Combi_GetLayout:
 moveq #0,d0
 tst.b (v_combi_leader).w
 beq.s @legacy
 cmpi.b #2,(v_combi_leader).w
 beq.s @done
 cmpi.b #1,(v_combi_choice).w
 beq.s @done
 moveq #2,d0
 cmpi.b #3,(v_combi_leader).w
 beq.s @done
 cmpi.b #2,(v_combi_choice).w
 beq.s @done
 moveq #1,d0
@done:rts
@legacy:
 cmpi.b #2,(v_combi_choice).w
 blo.s @done
 beq.s @legacyKnuckles
 moveq #1,d0
 rts
@legacyKnuckles:moveq #2,d0
 rts
; D0=initial leader renderer channel. Callers preserve the physical role.
Combi_LeaderTag:
 bsr.w Combi_GetLayout
 tst.b (v_combi_leader).w
 beq.s @legacy
 cmpi.b #2,d0
 beq.s @knuckles
 tst.b d0
 bne.s @primary
 cmpi.b #2,(v_combi_leader).w
 beq.s @secondary
 bra.s @primary
@knuckles:
 cmpi.b #3,(v_combi_leader).w
 bne.s @secondary
 bra.s @primary
@legacy:
 cmpi.b #2,(v_combi_choice).w
 beq.s @secondary
 tst.b (v_combi_choice).w
 bne.s @primary
 btst #1,(v_playermode+1).w
 bne.s @secondary
@primary:moveq #0,d0
 rts
@secondary:moveq #1,d0
 rts
Combi_InitFollowerSpecies:
 bsr.w Combi_LeaderTag
 eori.b #1,d0
 move.b d0,obSubtype(a0)
 bra.s Combi_SetRadius
Combi_InitLeaderSpecies:
 bsr.w Combi_LeaderTag
 move.b d0,obSubtype(a0)
Combi_SetRadius:
 move.b #19,obHeight(a0)
 bsr.w Combi_TestTails
 beq.s @done
 move.b #15,obHeight(a0)
@done:rts
Combi_InitParty:
 movem.l d0/a0,-(sp)
 lea (v_player).w,a0
 bsr.w Combi_InitLeaderSpecies
 cmpi.b #2,(v_combi_resume).w
 bne.s @follower
 move.w #188,d0
 sub.b obHeight(a0),d0
 move.w d0,obY(a0)
@follower:lea (v_tails).w,a0
 bsr.w Combi_InitFollowerSpecies
 bsr.w Combi_GetLayout
 tst.b d0
 beq.s @resume
 clr.l (v_tails_tail).w
@resume:
 cmpi.b #2,(v_combi_resume).w
 bne.s @done
 clr.b (v_combi_resume).w
 move.w (v_player+obX).w,d0
 addi.w #32,d0
 move.w d0,(v_tails+obX).w
 move.w #188,d0
 sub.b (v_tails+obHeight).w,d0
 move.w d0,(v_tails+obY).w
@done:movem.l (sp)+,d0/a0
 rts
Combi_LoadSecondaryBank:
 bsr.w Combi_LoadSecondaryArt
 bra.w Combi_LoadPalette
Combi_LoadSecondaryArt:
 jsr (BPN_BankBarrier).l
 move.w #1,($A15128).l
 moveq #63,d3
@release:dbf d3,@release
 bsr.w Combi_GetLayout
 lea CombiNormalBankList(pc),a0
 tst.b d0
 bne.s @clone
 cmpi.w #4,(v_playermode).w
 blo.s @send
 lea CombiNormalKnucklesBankList(pc),a0
 bra.s @send
@clone:lea CombiSonicBankList(pc),a0
 cmpi.b #2,d0
 bne.s @send
 lea CombiKnucklesBankList(pc),a0
@send:
 move.l a0,d0
 jsr (Mars_PhysicalD0).l
 addi.l #$02000000,d0
 move.l d0,($A15120).l
 clr.w ($A1512A).l
 move.w #$6011,($A15128).l
 move.w #$7FFF,d3
@wait:
 cmpi.w #$6011,($A1512A).l
 beq.s @done
 dbf d3,@wait
@done:rts
Combi_PackClonePose:
 jsr (Super_IsActor).l
 tst.b d0
 beq.s @ordinary
 jmp (Super_PackClonePose).l
@ordinary:
 moveq #0,d0
 btst #2,d3
 beq.s @priorityReady
 move.w #$4000,d0
@priorityReady:
 movea.w d0,a4
 tst.b obSpinDash(a0)
 beq.s @gait
 addi.w #88,d2
 bra.s @plain
@gait:
 tst.b obAngle(a0)
 beq.s @plain
 btst #1,obStatus(a0)
 bne.s @plain
 tst.b obAnim(a0)
 beq.s @phase
 cmpi.b #id_Run,obAnim(a0)
 beq.s @phase
 cmpi.b #$1F,obAnim(a0)
 bne.s @plain
@phase:
 lea Combi_CloneGaitPhase(pc),a1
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
 lea Combi_CloneFrameIDs(pc),a1
 move.b (a1,d2.w),d2
 andi.w #3,d3
 lsl.w #8,d3
 or.w d3,d2
 rts

; The shared core ends at the sound-bank boundary; keep this hub leaf in
; the existing native extension gap rather than moving any sound banks.
Combi_SetMD: jmp (World_SetMD).l
World_HighlightThumbnail:
 cmpi.w #3,$3A(a0)
 beq.w Combi_Display
 btst #6,(World_StageFlagsD).w
 beq.w @unlit
 move.w $38(a0),d0
 lea (v_world_progress).w,a1
 cmpi.b #6,(a1,d0.w)
 beq.w @completed
 ; Expansion belongs to the actual highlight, not an independent cycle.
 cmp.w (World_RouletteIndex).w,d0
 bne.w @unlit
 btst d0,(World_RoulettePaletteMask).w
 bne.w @unlit
 tst.w $3A(a0)
 bne.w @bounce
 move.w #1,$3A(a0)
 move.w #-2,$34(a0)
 move.w #4,$32(a0)
@bounce:cmpi.w #1,$3A(a0)
 bne.w Combi_Display
 move.w $34(a0),d0
 add.w d0,$3E(a0)
 cmpi.w #$100,$3E(a0)
 bhs.w @reverse
 cmpi.w #$C0,$3E(a0)
 bhs.w Combi_Display
@reverse:neg.w $34(a0)
 subq.w #1,$32(a0)
 bne.w Combi_Display
 ; Finish once per highlight. Leaving the highlight rearms the next pop.
 move.w #2,$3A(a0)
 move.w #$100,$3E(a0)
 bra.w Combi_Display
@unlit:
 clr.w $3A(a0)
 move.w #$100,$3E(a0)
 bra.w Combi_Display
@completed:
 add.w d0,d0
 lea (World_CompletedMaps).l,a1
 move.w (a1,d0.w),d0
 moveq #0,d1
 bsr.w Combi_SetMD
 move.w #3,$3A(a0)
 bra.w Combi_Display

; Menu launch permission survives level loading, retries and hub transitions.
; A later ordinary menu launch explicitly revokes the previous permission.
Players_LatchDebugLaunch:
 clr.b (f_debugcheat).w
 clr.w (f_debugmode).w
 btst #bitA,(v_jpadhold1).w
 beq.s @done
 move.b #1,(f_debugcheat).w
@done:rts

; A life belongs to the team: the ordinary death/restart path runs only when
; no active survivor remains. The fallen identity stays absent until level init.
Players_CheckDeathTakeover:
 cmpi.b #id_Level,(v_gamemode).w
 bne.w @done
 btst #0,(v_playermode+1).w
 beq.w @done
 tst.w (v_debuguse).w
 bne.w @done
 cmpi.b #6,(v_player+obRoutine).w
 bne.w @done
 cmpi.l #SonicPlayer,(v_player).w
 bne.w @done
 cmpi.l #TailsFollower,(v_tails).w
 bne.w @done
 cmpi.b #2,(v_tails+obRoutine).w
 beq.s @alive
 cmpi.b #4,(v_tails+obRoutine).w
 bne.w @done
@alive:
 cmpi.w #4,(v_tailscpu).w
 beq.s @recovering
 tst.b (v_tails+$33).w ; object capture is not a controllable survivor
 bne.w @done
 cmpi.w #6,(v_tailscpu).w
 beq.s @promote
 cmpi.w #8,(v_tailscpu).w
 bne.w @done
 bra.s @promote
@recovering:
 tst.w (v_bbz_effects+10).w
 bne.w @done
@promote:
 movem.l d0-d7/a0-a6,-(sp)
 lea (v_player).w,a0
 lea (v_tails).w,a1
 move.w (v_tailscpu).w,-(sp)
 jsr (Players_SwapActors).l
 move.w (sp)+,d0
 cmpi.w #4,d0
 bne.s @controlReady
 clr.b $33(a0) ; recovery flight becomes ordinary player-controlled airborne motion
 bset #1,obStatus(a0)
 bclr #7,obGfx(a0)
@controlReady:
 moveq #0,d0
 move.w (v_bbz_effects+8).w,d0
 cmpi.w #v_objspace&$FFFF,d0
 blo.s @releasedOwner
 cmpi.w #(v_objspace+object_count*object_size)&$FFFF,d0
 bhs.s @releasedOwner
 movea.w d0,a2
 bclr #0,$3F(a2)
@releasedOwner:
 ; Clear the old leader's capture ownership and input locks, without changing
 ; the survivor's position, velocities, animation or solid-object attachment.
 clr.w (v_bbz_effects+8).w
 clr.w (v_bbz_effects+10).w
 clr.b (f_lockctrl).w
 clr.b (f_lockmulti).w
 ; Leader-only size effects must not resize the normal-sized survivor.
 clr.l (v_bbz_effects).w
 cmpi.b #id_AA,(v_zone).w
 blo.s @sizeReady
 clr.w (v_aa_effects+14).w
 clr.b (v_aa_effects+16).w
@sizeReady:
 jsr (Players_RemoveDeadFollower).l
 movem.l (sp)+,d0-d7/a0-a6
@done:rts
Players_RemoveDeadFollower:
 movem.l d0-d1/a1,-(sp)
 lea (v_tails).w,a1
 moveq #0,d0
 moveq #object_size/2-1,d1
@clear:
 move.w d0,(a1)+
 dbf d1,@clear
 clr.w (v_bbz_effects+10).w
 movem.l (sp)+,d0-d1/a1
 moveq #-1,d0
 rts

; World-local state, cleared by World_InitObjects. No new renderer memory.
World_CombiOrder: equ $FFFF9FB4 ; six unique delivered character IDs1..6
World_CombiCameraX: equ $FFFF9FC6
World_CombiCameraY: equ $FFFF9FC8
World_CombiFollowerX: equ $FFFF9FC0
World_CombiFollowerY: equ $FFFF9FC2
World_CombiLeader: equ $FFFF9FC4
World_CombiVelocity: equ $FFFF9FBA
World_CombiStop: equ $FFFF9FBC
World_CombiShuffle:
 movem.l d0-d3/a1,-(sp)
 move.w (v_framecount).w,d0
 rol.w #5,d0
 eor.w d0,(v_random+2).w ; entry timing contributes to the existing PRNG seed
 lea (World_CombiOrder).w,a1
 moveq #0,d0
 moveq #1,d1
 moveq #0,d2
 move.b (World_CombiLeader).w,d2
 bne.s @fill
 moveq #7,d2
@fill:
 cmp.b d2,d1
 beq.s @skip
 move.b d1,(a1,d0.w)
 addq.w #1,d0
@skip:addq.w #1,d1
 cmpi.w #7,d1
 bls.s @fill
 moveq #5,d3
@shuffle:
 jsr (RandomNumber).l
 andi.l #$FFFF,d0
 move.w d3,d2
 addq.w #1,d2
 divu.w d2,d0
 swap d0
 move.b (a1,d3.w),d1
 move.b (a1,d0.w),(a1,d3.w)
 move.b d1,(a1,d0.w)
 dbf d3,@shuffle
 movem.l (sp)+,d0-d3/a1
 rts
World_MusicChoice:
 move.w (v_world_time).w,d0
 andi.w #6,d0
 lsr.w #1,d0
 addi.w #$94,d0
 move.l a1,-(sp)
 cmpi.w #v_objspace&$FFFF,(World_CurrentMachine).w
 blo.s @done
 cmpi.w #(v_objspace+object_count*object_size)&$FFFF,(World_CurrentMachine).w
 bhs.s @done
 btst #0,(World_CurrentMachine+1).w
 bne.s @done
 movea.w (World_CurrentMachine).w,a1
 cmpi.l #World_Obj274,(a1)
 bne.s @done
 cmpi.b #$48,obSubtype(a1)
 bne.s @done
 tst.w $30(a1)
 beq.s @done
 move.w #bgm_Combi,d0
@done:
 movea.l (sp)+,a1
 rts

; Original cord inverse-scale phases, selected by the source Y thresholds.
World_CombiCord:
 move.w obX(a2),obX(a0)
 move.w obY(a2),d1
 moveq #0,d0
 lea World_CombiCordThresholds(pc),a1
@scan:
 cmp.w (a1)+,d1
 blt.s @phase
 addq.w #1,d0
 cmpi.w #6,d0
 blo.s @scan
@phase:
 addi.w #WORLD_Frame_Cord0,d0
 bsr.w Combi_SetFrame
 bra.w Combi_Draw
World_CombiCordThresholds:dc.w $4C,$5C,$7C,$90,$A0,$BC

; Resolve the active physical leader, including manual swaps and death takeover.
Combi_ResolveLeader:
 bsr.w Combi_LeaderTag
 cmp.b (v_player+obSubtype).w,d0
 bne.s @follower
 moveq #0,d0
 move.b (v_combi_leader).w,d0
 bne.s @configured
 tst.b (v_combi_choice).w
 bne.s @done
 cmpi.w #4,(v_playermode).w
 bhs.s @knuckles
 tst.b (v_player+obSubtype).w
 bne.s @tails
 move.b (v_placeholdercharacter).w,d0
 beq.s @done
 subi.b #3,d0
 rts
@configured:subq.b #1,d0
@done:rts
@follower:
 moveq #0,d0
 move.b (v_combi_choice).w,d0
 beq.s @default
 cmpi.b #7,d0
 bne.s @done
 moveq #0,d0
 rts
@default:
 tst.b (v_player+obSubtype).w
 bne.s @tails
 cmpi.w #4,(v_playermode).w
 bhs.s @knuckles
 rts
@tails:moveq #1,d0
 rts
@knuckles:moveq #2,d0
 rts
Combi_HoldFollower:
 tst.l (v_tails).w
 beq.s @done
 lea (v_tails).w,a1
 move.w (World_CombiFollowerX).w,d0
 move.w (World_CombiFollowerY).w,d1
 jsr (CTTZ_SnapActor).l
@done:rts


; Install only the new party records. Do not clear level objects, counters,
; scenery clocks, collectibles or the hub progression/roulette state.
Combi_InstallParty:
 lea (v_tails).w,a1
 moveq #0,d0
 moveq #object_size/2-1,d1
@clearFollower:move.w d0,(a1)+
 dbf d1,@clearFollower
 lea (v_tails_tail).w,a1
 moveq #object_size/2-1,d1
@clearTail:move.w d0,(a1)+
 dbf d1,@clearTail
 lea (v_tailscpu).w,a1
 moveq #15,d1
@clearAI:move.l d0,(a1)+
 dbf d1,@clearAI
 move.w #6,(v_tailscpu).w
 lea (v_player).w,a0
 bsr.w Combi_InitLeaderSpecies
 jsr (Player_RestoreMap).l
 lea (v_tails).w,a0
 move.l #TailsFollower,(a0)
 move.b #2,obRoutine(a0)
 move.b #9,obWidth(a0)
 move.b #$18,obActWid(a0)
 move.b #4,obRender(a0)
 move.w #2*$80,obPriority(a0)
 bsr.w Combi_InitFollowerSpecies
 jsr (Player_RestoreMap).l
 move.w (v_player+obX).w,d0
 addi.w #64,d0
 move.w d0,obX(a0)
 move.w #188,d0
 moveq #0,d1
 move.b obHeight(a0),d1
 sub.w d1,d0
 move.w d0,obY(a0)
 move.b (v_player+obStatus).w,d0
 andi.b #1,d0
 move.b d0,obStatus(a0)
 bsr.w Combi_GetLayout
 tst.b d0
 bne.s @dust
 move.l #TailsTail,(v_tails_tail).w
@dust:
 move.l #SpinDust,(v_objspace+19*object_size).w
 clr.b (v_objspace+19*object_size+obRoutine).w
 move.b #1,(v_objspace+19*object_size+obSubtype).w
 move.b #30,(v_wtr_routine).w
 clr.b (v_water_tick2).w
 clr.b (v_combi_resume).w
 move.b #$FF,(v_tailsframe).w
 move.b #$FF,(v_tailframe).w
 move.b #$FF,(v_dustframe).w
 lea (v_tracksonic).w,a1
 lea (v_playerhistory).w,a2
 move.w (v_player+obX).w,d0
 swap d0
 move.w (v_player+obY).w,d0
 moveq #63,d1
@history:
 move.l d0,(a1)+
 clr.l (a2)+
 dbf d1,@history
 clr.w (v_trackpos).w
 rts

; Initial party identity selects colors; swapping physical roles leaves its
; two renderer channels and their palette mappings unchanged.
Combi_LoadPalette:
 jsr (BPN_BankBarrier).l
 moveq #0,d1
 move.b (v_combi_leader).w,d1
 beq.s @legacy
 subq.w #1,d1
 bra.s @index
@legacy:
 move.b (v_placeholdercharacter).w,d1
 beq.s @mode
 subi.w #3,d1
 bra.s @index
@mode:
 moveq #2,d1
 cmpi.w #4,(v_playermode).w
 bhs.s @index
 moveq #0,d1
 btst #1,(v_playermode+1).w
 beq.s @index
 moveq #1,d1
@index:
 lsl.w #3,d1
 moveq #0,d0
 move.b (v_combi_choice).w,d0
 add.w d0,d1
 lsl.w #2,d1
 lea ClonePaletteProfileTable(pc),a0
 move.l (a0,d1.w),d0
 beq.s @done
 jsr (Mars_PhysicalD0).l
 addi.l #$02000000,d0
 move.w #1,($A15128).l
 move.l d0,($A15120).l
 clr.w ($A1512A).l
 ; Palette follows the secondary-art transfer. A different opcode prevents
 ; a short busy marker being missed and the preceding art ACK being reused.
 move.w #$6013,($A15128).l
 move.w #$7FFF,d3
@wait:
 cmpi.w #$6013,($A1512A).l
 beq.s @done
 dbf d3,@wait
@done:rts

; The roulette pans its camera but never scripts player movement. Keep actors
; behind the advancing screen edge inside it, without pulling actors ahead.
World_RoulettePushEdge:
 movem.l d0-d2/a0-a1,-(sp)
 tst.w (v_debuguse).w
 bne.s @done
 move.w (World_RouletteObject).w,d0
 beq.s @done
 cmp.w (World_CurrentMachine).w,d0
 bne.s @done
 movea.w d0,a0
 cmpi.l #World_Obj274,(a0)
 bne.s @done
 cmpi.b #$14,obSubtype(a0)
 bne.s @done
 tst.w $30(a0)
 beq.s @done
 move.w (v_screenposx).w,d2
 move.w d2,(v_limitleft2).w
 addi.w #16,d2
 lea (v_player).w,a1
 bsr.s @push
 btst #0,(v_playermode+1).w
 beq.s @done
 lea (v_tails).w,a1
 bsr.s @push
@done:movem.l (sp)+,d0-d2/a0-a1
 rts
@push:
 tst.l (a1)
 beq.s @return
 cmpi.b #4,obRoutine(a1)
 bhs.s @return
 cmp.w obX(a1),d2
 bls.s @return
 move.w d2,obX(a1)
 clr.w obX+2(a1)
 tst.w obVelX(a1)
 bpl.s @return
 clr.w obVelX(a1)
 clr.w obInertia(a1)
@return:rts

; Sonic1 Spring Yard Object47's radial rebound, applied to the actor returned
; by CTTZ_AnyTouch. Preserve attack/rolling pose, release standing and pushing.
World_RouletteBump:
 move.w obX(a0),d1
 sub.w obX(a1),d1
 move.w obY(a0),d2
 sub.w obY(a1),d2
 jsr (CalcAngle).l
 jsr (CalcSine).l
 muls.w #-$700,d1
 asr.l #8,d1
 move.w d1,obVelX(a1)
 muls.w #-$700,d0
 asr.l #8,d0
 move.w d0,obVelY(a1)
 bset #1,obStatus(a1)
 bclr #3,obStatus(a1)
 bclr #4,obStatus(a1)
 bclr #5,obStatus(a1)
 clr.b obSpinDash(a1)
 clr.b $40(a1) ; shared jump-release flag must not shorten the rebound
 clr.w obInertia(a1)
 rts

; Retail World subtype50: wait for the party, charge60, accelerate1..15,
; ride to1158, then eject at +15,-12 and transition after60 frames.
World_LaunchWait:
 jmp (World_LaunchWaitImpl).l
World_LaunchNear:
 cmpi.b #4,obRoutine(a1)
 bhs.s @no
 move.w obX(a1),d0
 sub.w obX(a2),d0
 subq.w #8,d0
 bpl.s @x
 neg.w d0
@x:cmp.w d3,d0
 bhi.s @no
 moveq #0,d0
 move.b obHeight(a1),d0
 add.w obY(a1),d0
 sub.w obY(a2),d0
 bpl.s @y
 neg.w d0
@y:cmp.w d4,d0
 bhi.s @no
 ori #4,ccr
 rts
@no:andi #$FB,ccr
 rts
World_LaunchTravel:
 cmpi.w #$C40,(v_screenposx).w
 blo.s @flagsReady
 bset #7,(World_StageFlagsD).w ; original launch-region palette/scroll release
@flagsReady:
 tst.w $34(a0)
 bne.w @flight
 movea.w $3A(a0),a2
 move.w $32(a0),d0
 addq.w #1,d0
 cmpi.w #15,d0
 bls.s @speed
 moveq #15,d0
@speed:move.w d0,$32(a0)
 add.w d0,obX(a2)
 move.w obX(a2),d0
 subi.w #160,d0
 move.w d0,(World_CameraTargetX).w
 lea (v_player).w,a1
 bsr.w World_LaunchHold
 btst #1,$3F(a0)
 beq.s @edge
 lea (v_tails).w,a1
 bsr.w World_LaunchHold
@edge:
 cmpi.w #$1158,obX(a2)
 blo.s @done
 jsr (World_Release).l
 lea (v_player).w,a1
 bsr.s @eject
 btst #0,(v_playermode+1).w
 beq.s @launched
 lea (v_tails).w,a1
 tst.l (a1)
 beq.s @launched
 cmpi.b #4,obRoutine(a1)
 bhs.s @launched
 bsr.s @eject
@launched:
 move.w #1,$34(a0)
 move.w #60,$32(a0)
 move.w #sfx_Teleport,d0
 jsr (PlaySound_Special).l
@done:rts
@eject:
 move.w #$F00,obVelX(a1)
 move.w #-$C00,obVelY(a1)
 bset #1,obStatus(a1)
 bclr #3,obStatus(a1)
 bclr #4,obStatus(a1)
 bclr #5,obStatus(a1)
 clr.b $40(a1)
 clr.w obInertia(a1)
 rts
@flight:
 move.w (v_player+obX).w,d0
 subi.w #160,d0
 move.w d0,(World_CameraTargetX).w
 subq.w #1,$32(a0)
 bne.s @done
 jsr (World_CameraEnd).l
 move.w (World_RouletteIndex).w,d0
 jmp (World_RequestAttraction).l
World_LaunchHold:
 jmp (World_LaunchHoldImpl).l

World_LaunchCameraStep:
 moveq #4,d3
 movem.l d0/a0,-(sp)
 move.w (World_RouletteObject).w,d0
 beq.s @done
 cmp.w (World_CurrentMachine).w,d0
 bne.s @done
 movea.w d0,a0
 cmpi.l #World_Obj274,(a0)
 bne.s @done
 cmpi.b #$14,obSubtype(a0)
 bne.s @done
 cmpi.w #15,$30(a0)
 bne.s @done
 moveq #16,d3
@done:movem.l (sp)+,d0/a0
 rts
