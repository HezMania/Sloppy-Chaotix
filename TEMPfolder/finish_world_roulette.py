from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text();pos=s.index('Map_WorldObjects:\n');new=r'''World_CameraSavedLeft: equ $FFFF9FD4
World_CameraSavedRight: equ $FFFF9FD6
World_CameraSavedTop: equ $FFFF9FD8
World_CameraSavedBottom: equ $FFFF9FDA
World_CameraActive: equ $FFFF9FDC
World_CameraTargetY: equ $FFFF9FDD
World_CameraTargetX: equ $FFFF9FDE
; Source controls both players while walking them to the machine. Each lock
; belongs to this object; release never clears another object's ownership.
World_Capture:
 jsr (CTTZ_CapturePair).l
 lea (v_player).w,a1
 btst #0,$3F(a0)
 beq.w @partner
 move.b #1,$33(a1)
@partner:
 lea (v_tails).w,a1
 btst #1,$3F(a0)
 beq.w @done
 move.b #1,$33(a1)
@done:rts
World_Release:
 lea (v_player).w,a1
 cmpa.w (v_bbz_effects+8).w,a0
 bne.w @partner
 clr.b $33(a1)
 bset #1,obStatus(a1)
@partner:
 lea (v_tails).w,a1
 cmpa.w (v_bbz_effects+10).w,a0
 bne.w @done
 clr.b $33(a1)
 bset #1,obStatus(a1)
@done:
 jsr (MM_ReleaseTripStanding).l
 jmp (SSZ_Release).l
World_HoldPair:
 lea (v_player).w,a1
 btst #0,$3F(a0)
 beq.w @partner
 bsr.w World_HoldActor
@partner:
 lea (v_tails).w,a1
 btst #1,$3F(a0)
 beq.w @done
 bsr.w World_HoldActor
@done:rts
World_HoldActor:
 move.w #2872,d0
 move.w #188,d1
 jmp (CTTZ_SnapActor).l
World_WalkPair:
 lea (v_player).w,a1
 btst #0,$3F(a0)
 beq.w @partner
 bsr.w World_WalkActor
@partner:
 lea (v_tails).w,a1
 btst #1,$3F(a0)
 beq.w @done
 bsr.w World_WalkActor
@done:rts
World_WalkActor:
 move.w #2872,d0
 move.w obX(a1),d1
 sub.w d0,d1
 beq.w World_HoldActor
 bmi.w @right
 subq.w #2,obX(a1)
 cmp.w obX(a1),d0
 bhs.w World_HoldActor
 bra.w @motion
@right:addq.w #2,obX(a1)
 cmp.w obX(a1),d0
 bls.w World_HoldActor
@motion:clr.l obVelX(a1)
 clr.w obInertia(a1)
 move.b #id_Walk,obAnim(a1)
 rts
World_CameraBegin:
 move.w (v_limitleft2).w,(World_CameraSavedLeft).w
 move.w (v_limitright2).w,(World_CameraSavedRight).w
 move.w (v_limittop2).w,(World_CameraSavedTop).w
 move.w (v_limitbtm2).w,(World_CameraSavedBottom).w
 move.w (v_screenposx).w,(World_CameraTargetX).w
 move.b (v_screenposy+1).w,(World_CameraTargetY).w
 move.b #1,(World_CameraActive).w
 rts
World_CameraEnd:
 clr.b (World_CameraActive).w
 move.w (World_CameraSavedLeft).w,(v_limitleft2).w
 move.w (World_CameraSavedRight).w,(v_limitright2).w
 move.w (World_CameraSavedTop).w,(v_limittop2).w
 move.w (World_CameraSavedBottom).w,(v_limitbtm2).w
 rts
World_Roulette:
 tst.b obRoutine(a0)
 bne.w @dispatch
 bsr.w World_Init
 moveq #World_MD_9BE8E8,d0
 moveq #0,d1
 bsr.w World_SetMD
 move.b #24,obWidth(a0)
 move.b #40,obHeight(a0)
 move.w a0,(World_RouletteObject).w
@dispatch:
 move.w $30(a0),d0
 cmpi.w #15,d0
 bhi.w World_Display
 add.w d0,d0
 add.w d0,d0
 lea (World_RouletteStates).l,a1
 movea.l (a1,d0.w),a1
 jsr (a1)
 bra.w World_Draw
World_RouletteStates:
 dc.l World_RWait,World_RWalk,World_RCurtains,World_RBGReady
 dc.l World_RPan,World_ROpenA,World_ROpenB,World_RSpin
 dc.l World_RCloseA,World_RCloseB,World_RSlow,World_RPause
 dc.l World_RPanBack,World_RBanner,World_RDepart,World_RDone
World_RWait:
 cmpi.w #2496,(v_screenposx).w
 bcs.w @done
 tst.w (World_CurrentMachine).w
 bne.w @done
 move.w a0,(World_CurrentMachine).w
 bsr.w World_CameraBegin
 bsr.w World_Capture
 addq.w #1,$30(a0)
@done:rts
World_RWalk:
 bsr.w World_WalkPair
 addq.w #4,(World_CameraTargetX).w
 cmpi.w #2816,(World_CameraTargetX).w
 bcs.w @done
 move.w #2816,(World_CameraTargetX).w
 cmpi.w #2872,(v_player+obX).w
 bne.w @done
 btst #0,(v_playermode+1).w
 beq.w @curtains
 cmpi.w #2872,(v_tails+obX).w
 bne.w @done
@curtains:
 bset #4,(World_StageFlagsD).w
 ori.w #$8000,obGfx(a0)
 clr.w $38(a0)
 clr.w $3A(a0)
 addq.w #1,$30(a0)
@done:rts
World_RCurtains:
 bsr.w World_HoldPair
 cmpi.w #2,$38(a0)
 bhs.w @wait
 moveq #$10,d0
 bsr.w World_SpawnProgram
 bne.w @done
 move.w a0,$40(a1)
 move.w #2976,obX(a1)
 move.w #-224,obY(a1)
 move.w $38(a0),$38(a1)
 addq.w #1,$38(a0)
@wait:cmpi.w #2,$3A(a0)
 bne.w @done
 addq.w #1,$30(a0)
@done:rts
World_RBGReady:
 addq.w #1,$30(a0)
 rts
World_RPan:
 bsr.w World_HoldPair
 addq.b #2,(World_CameraTargetY).w
 cmpi.b #112,(World_CameraTargetY).w
 bcs.w @done
 move.b #112,(World_CameraTargetY).w
 bsr.w World_AllFinished
 bne.w @open
 ; The original proceeds to an unported final stage. Replay the five
 ; attractions instead, preserving the playable hub without a dead end.
 lea (v_world_progress).w,a1
 moveq #4,d0
@reset:move.b #1,(a1)+
 dbf d0,@reset
@open:subq.w #4,obY(a0)
 move.w #5,$2E(a0)
 move.w #3,$32(a0)
 addq.w #1,$30(a0)
@done:rts
World_ROpenA:
 bsr.w World_HoldPair
 subq.w #1,$2E(a0)
 bne.w @done
 subq.w #1,$32(a0)
 beq.w @next
 subq.w #4,obY(a0)
 move.w #5,$2E(a0)
 rts
@next:moveq #World_MD_9BE918,d0
 move.w #$8000,d1
 bsr.w World_SetMD
 subi.w #12,obY(a0)
 move.w #5,$2E(a0)
 move.w #2,$32(a0)
 addq.w #1,$30(a0)
@done:rts
World_ROpenB:
 bsr.w World_HoldPair
 subq.w #1,$2E(a0)
 bne.w @done
 subq.w #1,$32(a0)
 beq.w @spin
 subq.w #4,obY(a0)
 move.w #5,$2E(a0)
 rts
@spin:
 clr.w (World_RouletteIndex).w
 moveq #6,d0
 and.w (v_world_time).w,d0
 lea (World_InitialIntervals).l,a1
 move.w (a1,d0.w),d0
 move.b d0,(World_RouletteInterval).w
 move.b #1,(World_RouletteCounter).w
 move.w #180,(World_RouletteStop).w
 bset #6,(World_StageFlagsD).w
 bsr.w World_Release
 addq.w #1,$30(a0)
@done:rts
World_InitialIntervals:dc.w 20,8,16,4
World_RSpin:
 bsr.w World_AdvanceClock
 jsr (CTTZ_AnyTouch).l
 bcc.w @done
 sfx sfx_Bumper,0,0,0
 bsr.w World_Capture
 move.w #10,$2E(a0)
 move.w #4,$32(a0)
 addq.w #1,$30(a0)
@done:rts
World_RCloseA:
 bsr.w World_WalkPair
 bsr.w World_SlowClock
 subq.w #1,$2E(a0)
 bne.w @done
 subq.w #1,$32(a0)
 beq.w @next
 addq.w #4,obY(a0)
 move.w #5,$2E(a0)
 rts
@next:moveq #World_MD_9BE8E8,d0
 move.w #$8000,d1
 bsr.w World_SetMD
 addi.w #12,obY(a0)
 move.w #5,$2E(a0)
 move.w #2,$32(a0)
 addq.w #1,$30(a0)
@done:rts
World_RCloseB:
 bsr.w World_WalkPair
 bsr.w World_SlowClock
 subq.w #1,$2E(a0)
 bne.w @done
 subq.w #1,$32(a0)
 beq.w @next
 addq.w #4,obY(a0)
 move.w #5,$2E(a0)
 rts
@next:addq.w #1,$30(a0)
@done:rts
World_RSlow:
 bsr.w World_WalkPair
 bsr.w World_SlowClock
 tst.w (World_RouletteStop).w
 bne.w @done
 move.w #96,$2E(a0)
 addq.w #1,$30(a0)
@done:rts
World_RPause:
 bsr.w World_HoldPair
 subq.w #1,$2E(a0)
 bne.w @done
 addq.w #1,$30(a0)
@done:rts
World_RPanBack:
 bsr.w World_HoldPair
 tst.b (World_CameraTargetY).w
 beq.w @next
 subq.b #2,(World_CameraTargetY).w
 rts
@next:addq.w #1,$30(a0)
World_RBanner:
 bsr.w World_HoldPair
 moveq #$50,d0
 bsr.w World_SpawnProgram
 bne.w @done
 move.w a0,$40(a1)
 move.w #3200,obX(a1)
 move.w #184,obY(a1)
 move.w #24,$34(a1)
 clr.w $3A(a0)
 addq.w #1,$30(a0)
@done:rts
World_RDepart:
 tst.w $3A(a0)
 beq.w @done
 move.w #60,$2E(a0)
 addq.w #1,$30(a0)
@done:rts
World_RDone:
 subq.w #1,$2E(a0)
 bne.w @done
 bsr.w World_Release
 bsr.w World_CameraEnd
 move.w (World_RouletteIndex).w,d0
 jmp (World_RequestAttraction).l
@done:rts
World_AdvanceClock:
 subq.b #1,(World_RouletteCounter).w
 bne.w @done
 move.b (World_RouletteInterval).w,(World_RouletteCounter).w
 bsr.w World_AdvanceIndex
@done:rts
World_AdvanceIndex:
 moveq #4,d3
@try:
 moveq #1,d2
 moveq #6,d0
 and.w (v_world_time).w,d0
 bne.w @evening
 moveq #-1,d2
 bra.w @step
@evening:cmpi.w #4,d0
 bne.w @step
 jsr (RandomNumber).l
 andi.w #3,d0
 move.w d0,d2
 addq.w #1,d2
@step:add.w d2,(World_RouletteIndex).w
 move.w (World_RouletteIndex).w,d0
 bpl.w @upper
 addq.w #5,d0
@upper:cmpi.w #5,d0
 bcs.w @check
 subq.w #5,d0
@check:move.w d0,(World_RouletteIndex).w
 lea (v_world_progress).w,a1
 cmpi.b #6,(a1,d0.w)
 bne.w @done
 dbf d3,@try
@done:rts
World_SlowClock:
 tst.w (World_RouletteStop).w
 beq.w @done
 subq.w #1,(World_RouletteStop).w
 beq.w @done
 subq.b #1,(World_RouletteCounter).w
 bne.w @done
 move.b (World_RouletteInterval).w,(World_RouletteCounter).w
 addq.b #5,(World_RouletteInterval).w
 bsr.w World_AdvanceIndex
@done:rts
World_Curtain:
 tst.b obRoutine(a0)
 bne.w @move
 bsr.w World_Init
 moveq #World_MD_9BEA7A,d0
 tst.w $38(a0)
 beq.w @map
 moveq #World_MD_9BEACE,d0
@map:move.w #$6000,d1
 bsr.w World_SetMD
@move:
 tst.w $30(a0)
 bne.w @slide
 addq.w #4,obY(a0)
 tst.w obY(a0)
 bmi.w World_Draw
 move.w #1,$30(a0)
@slide:
 addq.w #4,$32(a0)
 tst.w $38(a0)
 beq.w @right
 subq.w #4,obX(a0)
 bra.w @distance
@right:addq.w #4,obX(a0)
@distance:cmpi.w #152,$32(a0)
 bcs.w World_Draw
 move.w $40(a0),d0
 beq.w World_Delete
 movea.w d0,a2
 cmpi.l #World_Obj274,(a2)
 bne.w World_Delete
 addq.w #1,$3A(a2)
 bra.w World_Delete
World_ExitBanner:
 tst.b obRoutine(a0)
 bne.w @dispatch
 bsr.w World_Init
 moveq #World_MD_9BE972,d0
 move.w #$C000,d1
 bsr.w World_SetMD
@dispatch:
 move.w $40(a0),d0
 beq.w World_Delete
 movea.w d0,a2
 cmpi.l #World_Obj274,(a2)
 bne.w World_Delete
 tst.w $30(a0)
 bne.w @hold
 subq.w #1,$34(a0)
 bgt.w @left
 move.w #1,$34(a0)
@left:move.w $34(a0),d0
 sub.w d0,obX(a0)
 cmpi.w #2976,obX(a0)
 bhi.w World_Draw
 move.w #2976,obX(a0)
 move.w #60,$2E(a0)
 move.w #1,$30(a0)
@hold:
 movem.l a0/a2,-(sp)
 movea.l a2,a0
 bsr.w World_HoldPair
 movem.l (sp)+,a0/a2
 subq.w #1,$2E(a0)
 bne.w World_Draw
 addq.w #1,$3A(a2)
 bra.w World_Delete

''';s=s[:pos]+new+s[pos:];p.write_text(s)
