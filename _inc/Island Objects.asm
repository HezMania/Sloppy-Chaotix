; Playable Isolated Island opening. Source object art stays on the 32X.
; Private:20/26 cull origins,30 timer,34 velocity,38 link group,3A latch,
; 3B live pressure,3C state,3E inverse scale,40/42 receiver links,44 child.
; Shared S3K subtype2C,solid46,respawn47/48 are never used as private RAM.
 include "32x/generated/isl-object-ids.asm"
 include "_inc/Island Object Pointers.asm"
Island_Init:
 jsr (CTTZ_Init).l
 move.l #Map_IslandObjects,obMap(a0)
 jsr (AA_StandingSlot).l
 rts
Island_Display:
 if Hybrid32X
 jsr (Mars_QueueIslandObject).l
 else
 jsr (DisplaySprite).l
 endc
 jmp (CTTZ_Unload).l
Island_ChildDisplay:
 if Hybrid32X
 jmp (Mars_QueueIslandObject).l
 else
 jmp (DisplaySprite).l
 endc
Island_Delete:
 jmp (SSZ_Delete).l

; Group registry is the source's receiver table, compressed to16 native words.
; A stale word cannot bind a different/reused object: validate code AND group.
Island_FindReceiver:
 move.w $38(a0),d0
 subq.w #1,d0
 cmpi.w #15,d0
 bhi.w @missing
 add.w d0,d0
 lea (v_island_registry).w,a2
 move.w (a2,d0.w),d1
 beq.w @missing
 movea.w d1,a1
 cmpi.l #Island_Obj1D8,(a1)
 beq.w @group
 cmpi.l #Island_Obj100,(a1)
 bne.w @missing
@group:
 move.w $38(a1),d1
 cmp.w $38(a0),d1
 bne.w @missing
 ori #1,ccr
 rts
@missing:
 andi #$FE,ccr
 rts
Island_RegisterReceiver:
 move.w $38(a0),d0
 subq.w #1,d0
 cmpi.w #15,d0
 bhi.w @done
 add.w d0,d0
 lea (v_island_registry).w,a1
 move.w a0,(a1,d0.w)
@done:rts

Island_Obj0F4:
 moveq #0,d5
 bra.w Island_Switch
Island_Obj0FC:
 moveq #1,d5
 bra.w Island_Switch
Island_Obj1E0:
 moveq #2,d5
Island_Switch:
 tst.b obRoutine(a0)
 bne.w @update
 move.w d5,-(sp)
 bsr.w Island_Init
 move.w (sp)+,d5
 move.b d5,$3D(a0)
 move.b #4,obWidth(a0)
 move.b #6,obHeight(a0)
 move.b #24,obActWid(a0)
 moveq #0,d0
 move.b obSubtype(a0),d0
 addq.w #1,d0
 cmpi.b #2,d5
 bne.w @group
 moveq #10,d0
@group:move.w d0,$38(a0)
@update:
 bsr.w Island_FindReceiver
 bcc.w @pressure
 move.w a1,$40(a0)
 tst.b $3D(a0)
 beq.w @left
 move.w a0,$42(a1)
 cmpi.b #2,$3D(a0)
 bne.w @pressure
@left:move.w a0,$40(a1)
@pressure:
 clr.b $3B(a0)
 move.b #4,obWidth(a0)
 lea (v_player).w,a1
 jsr (CTTZ_Touch).l
 bcs.w @pressed
 btst #0,(v_playermode+1).w
 beq.w @pose
 lea (v_tails).w,a1
 tst.b $33(a1)
 bne.w @pose
 jsr (CTTZ_Touch).l
 bcc.w @pose
@pressed:
 move.b #1,$3A(a0)
 move.b #1,$3B(a0)
 move.b #20,obWidth(a0)
 jsr (CTTZ_FullContacts).l
@pose:
 tst.b $3B(a0)
 bne.w @latch
 ; A remembered door press does not keep the player standing on the old
 ; button after walking away. Retain any newer platform's ownership.
 jsr (MM_ReleaseTripStanding).l
@latch:
 ; Door buttons latch sequentially so all solo/CPU-partner routes remain
 ; playable. The elevator's attached pressure plate remains momentary.
 cmpi.b #2,$3D(a0)
 bne.w @frame
 move.b $3B(a0),$3A(a0)
@frame:
 move.b #ISL_Frame_F4_0,obFrame(a0)
 tst.b $3D(a0)
 beq.w @pressedFrame
 move.b #ISL_Frame_FC_0,obFrame(a0)
@pressedFrame:
 tst.b $3A(a0)
 beq.w @indicator
 addq.b #1,obFrame(a0)
@indicator:
 tst.w $44(a0)
 bne.w @draw
 jsr (FindFreeObj).l
 bne.w @draw
 move.l #Island_Indicator,(a1)
 move.w a0,$40(a1)
 move.w a1,$44(a0)
@draw:bra.w Island_Display

Island_Indicator:
 movea.w $40(a0),a1
 cmpi.l #Island_Obj0F4,(a1)
 beq.w @valid
 cmpi.l #Island_Obj0FC,(a1)
 beq.w @valid
 cmpi.l #Island_Obj1E0,(a1)
 bne.w Island_Delete
@valid:
 cmpa.w $44(a1),a0
 bne.w Island_Delete
 tst.b obRoutine(a0)
 bne.w @follow
 movea.l a1,a3
 bsr.w Island_Init
 movea.l a3,a1
 move.b #16,obActWid(a0)
@follow:
 move.w obX(a1),obX(a0)
 move.w obY(a1),obY(a0)
 subi.w #28,obY(a0)
 ; Current playable character replaces the original Chaotix character
 ; portrait. Leader/follower roles remain correct in Tails&Sonic mode.
 move.b #ISL_Frame_Indicator_Sonic,obFrame(a0)
 move.b (v_player+obSubtype).w,d0
 tst.b d0
 beq.w @role
 move.b #ISL_Frame_Indicator_Tails,obFrame(a0)
@role:
 tst.b $3D(a1)
 beq.w @blink
 btst #0,(v_playermode+1).w
 beq.w @blink
 move.b #ISL_Frame_Indicator_Tails,obFrame(a0)
 tst.b d0
 beq.w @blink
 move.b #ISL_Frame_Indicator_Sonic,obFrame(a0)
@blink:
 tst.b $3A(a1)
 bne.w Island_ChildDisplay
 addq.b #1,$30(a0)
 btst #0,$30(a0)
 bne.w Island_ChildDisplay
 bclr #7,obRender(a0)
 rts

; Source linked shutter12x32, eight exact inverse-Y poses. Both switches
; must have been touched; either player can supply each pressure event.
Island_Obj1D8:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w Island_Init
 move.b #12,obWidth(a0)
 move.b #32,obHeight(a0)
 moveq #0,d0
 move.b obSubtype(a0),d0
 addq.w #1,d0
 move.w d0,$38(a0)
 bsr.w Island_RegisterReceiver
 move.w respawn_addr(a0),d0
 beq.w @update
 movea.w d0,a1
 btst #0,(a1)
 beq.w @update
 move.b #1,$3C(a0)
 move.w #7,$30(a0)
@update:
 tst.b $3C(a0)
 bne.w @open
 move.w obY(a0),-(sp)
 addi.w #32,obY(a0)
 jsr (CTTZ_FullContacts).l
 move.w (sp)+,obY(a0)
 bsr.w Island_ReadSwitches
 cmpi.w #$101,d0
 bne.w @pose
 move.b #1,$3C(a0)
 move.w respawn_addr(a0),d0
 beq.w @open
 movea.w d0,a1
 bset #0,(a1)
@open:
 cmpi.w #7,$30(a0)
 bhs.w @pose
 addq.w #1,$30(a0)
@pose:
 moveq #ISL_Frame_1D8_0,d0
 add.w $30(a0),d0
 move.b d0,obFrame(a0)
 bra.w Island_Display

Island_ReadSwitches:
 moveq #0,d0
 move.w $40(a0),d1
 beq.w @right
 movea.w d1,a1
 cmpi.l #Island_Obj0F4,(a1)
 beq.w @leftValid
 cmpi.l #Island_Obj1E0,(a1)
 bne.w @right
@leftValid:
 move.w $38(a1),d2
 cmp.w $38(a0),d2
 bne.w @right
 move.b $3A(a1),d0
@right:
 swap d0
 moveq #0,d2
 move.w $42(a0),d1
 beq.w @combine
 movea.w d1,a1
 cmpi.l #Island_Obj0FC,(a1)
 beq.w @rightValid
 cmpi.l #Island_Obj1E0,(a1)
 bne.w @combine
@rightValid:
 move.w $38(a1),d2
 cmp.w $38(a0),d2
 bne.w @invalidRight
 move.b $3A(a1),d2
 bra.w @combine
@invalidRight:moveq #0,d2
@combine:
 swap d0
 lsl.w #8,d0
 or.w d2,d0
 rts

; The original anchor bends the rubber band for120 ticks. With Sonic/Tails
; it recalls the follower, retaining the source active/release/cooldown times.
Island_Obj098:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w Island_Init
 move.b #16,obWidth(a0)
 move.b #16,obHeight(a0)
 move.b #ISL_Frame_98_0,obFrame(a0)
@update:
 tst.w $30(a0)
 beq.w @touch
 subq.w #1,$30(a0)
 bne.w @timed
 addq.b #1,$3C(a0)
 cmpi.b #2,$3C(a0)
 bne.w @cooldown
 move.w #30,$30(a0)
 move.b #ISL_Frame_98_0,obFrame(a0)
 bra.w @draw
@cooldown:
 cmpi.b #3,$3C(a0)
 bne.w @ready
 move.w #120,$30(a0)
 bra.w @draw
@ready:
 clr.b $3C(a0)
 bra.w @draw
@timed:bra.w @draw
@touch:
 tst.b $3C(a0)
 bne.w @draw
 jsr (CTTZ_AnyTouch).l
 bcc.w @draw
 move.b #1,$3C(a0)
 move.w #120,$30(a0)
 move.b #ISL_Frame_98_1,obFrame(a0)
 movem.l d0-d7/a0-a6,-(sp)
 jsr (BBZ_RecallTails).l
 movem.l (sp)+,d0-d7/a0-a6
@draw:bra.w Island_Display

Island_Obj09C:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w Island_Init
 move.b #32,obWidth(a0)
 move.b #16,obHeight(a0)
 move.b #ISL_Frame_9C_0,obFrame(a0)
 tst.b obSubtype(a0)
 beq.w @update
 move.b #64,obWidth(a0)
 move.b #ISL_Frame_9C_1,obFrame(a0)
@update:
 lea (v_player).w,a1
 bsr.w @attack
 bcs.w @break
 btst #0,(v_playermode+1).w
 beq.w @solid
 lea (v_tails).w,a1
 bsr.w @attack
 bcs.w @break
@solid:
 jsr (CTTZ_FullContacts).l
 bra.w Island_Display
@attack:
 btst #2,obStatus(a1)
 beq.w @not
 jsr (CTTZ_Touch).l
 rts
@not:andi #$FE,ccr
 rts
@break:
 ; Debris retains every pixel of the original compound, as four strips.
 clr.w $30(a0)
@piece:
 jsr (FindFreeObj).l
 bne.w @release
 move.l #Island_Debris,(a1)
 move.w obX(a0),obX(a1)
 move.w obY(a0),obY(a1)
 move.w $30(a0),d0
 move.b d0,obSubtype(a1)
 subq.w #2,d0
 lsl.w #5,d0
 addi.w #16,d0
 add.w d0,obX(a1)
 addq.w #1,$30(a0)
 cmpi.w #4,$30(a0)
 blo.w @piece
@release:
 jsr (MM_ReleaseTripStanding).l
 sfx sfx_WallSmash,0,0,0
 bra.w Island_Delete

Island_Debris:
 tst.b obRoutine(a0)
 bne.w @move
 bsr.w Island_Init
 moveq #0,d0
 move.b obSubtype(a0),d0
 move.w d0,d1
 addi.w #ISL_Frame_9C_Break_0,d0
 move.b d0,obFrame(a0)
 subi.w #2,d1
 bmi.w @speed
 addq.w #1,d1
@speed:
 move.w d1,$18(a0)
 move.l #-$30000,$34(a0)
 move.w #90,$30(a0)
@move:
 move.l $18(a0),d0
 add.l d0,obX(a0)
 move.l $34(a0),d0
 add.l d0,obY(a0)
 addi.l #$3800,$34(a0)
 subq.w #1,$30(a0)
 beq.w Island_Delete
 bra.w Island_ChildDisplay

Island_Obj100:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w Island_Init
 move.b #32,obWidth(a0)
 move.b #12,obHeight(a0)
 move.b #64,obActWid(a0)
 move.b #ISL_Frame_100_0,obFrame(a0)
 moveq #10,d0
 move.b obSubtype(a0),d1
 andi.w #$FF,d1
 add.w d1,d0
 move.w d0,$38(a0)
 move.l #-$20000,$34(a0)
 bsr.w Island_RegisterReceiver
@update:
 bsr.w Island_ReadSwitches
 move.w d0,$36(a0)
 tst.b $3C(a0)
 bne.w @motion
 cmpi.w #$101,d0
 bne.w @contact
 move.b #1,$3C(a0)
@motion:
 cmpi.w #$101,d0
 bne.w @contact
 move.w obY(a0),$32(a0)
 move.l $34(a0),d1
 add.l d1,obY(a0)
 move.w $26(a0),d2
 subi.w #256,d2
 cmp.w obY(a0),d2
 ble.w @bottom
 move.w d2,obY(a0)
 move.l #$20000,$34(a0)
@bottom:
 move.w $26(a0),d2
 cmp.w obY(a0),d2
 bge.w @carry
 move.w d2,obY(a0)
 move.l #-$20000,$34(a0)
@carry:
 move.w obY(a0),d2
 sub.w $32(a0),d2
 lea (v_player).w,a1
 bsr.w @actor
 btst #0,(v_playermode+1).w
 beq.w @plate
 lea (v_tails).w,a1
 bsr.w @actor
@plate:
 move.w $42(a0),d0
 beq.w @contact
 movea.w d0,a1
 cmpi.l #Island_Obj1E0,(a1)
 bne.w @contact
 move.w obX(a0),obX(a1)
 move.w obY(a0),obY(a1)
 subi.w #16,obY(a1)
@contact:
 jsr (CTTZ_FullContacts).l
 bra.w Island_Display
@actor:
 btst #3,obStatus(a1)
 beq.w @done
 move.b $41(a1),d1
 cmp.b obDelayAni(a0),d1
 beq.w @carried
 move.w $42(a0),d0
 beq.w @done
 movea.w d0,a2
 cmp.b obDelayAni(a2),d1
 bne.w @done
@carried:add.w d2,obY(a1)
@done:rts

Island_Exit:
 jmp (SSZ_Obj274).l

Map_IslandObjects:
 rept ISL_Frame_Count
 dc.w @empty-Map_IslandObjects
 endr
@empty:dc.b 0
 even
Map_IslandSpring:
 rept 3
 dc.w @empty-Map_IslandSpring
 endr
@empty:dc.b 0
 even

IslandSpring:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w Island_Init
        move.l #Map_IslandSpring,obMap(a0)
        moveq #0,d0
        move.b obSubtype(a0),d0
        cmpi.w #23,d0
        bls.w @type
        moveq #0,d0
@type:
        move.w d0,$36(a0)
        move.b #16,obWidth(a0)
        move.b #16,obHeight(a0)
        move.b #24,obActWid(a0)
@update:
        jsr (Spring2_Update).l
        jsr (DisplaySprite).l
        jmp (CTTZ_Unload).l

