; Chaotix Techno Tower: S3K object slots, original resident 32X models.
; Object-private: 20.w/26.w source culling origin; 23.b animation cursor;
; 24.b animation countdown; 2E.w timer; 30/32 motion timer/cursor;
; 34.l Y velocity; 38/3A auxiliary; 3C state; 3E scale/capture mask;
; 40.l owner/path; 44.w auxiliary. Shared 28..2D and46..49 retain
; their S3K meanings. D7 is the executor's live slot count.
 include "32x/generated/cttz-object-ids.asm"
 include "_inc/CTTZ Object Pointers.asm"
CTTZ_Init:
 move.b #2,obRoutine(a0)
 move.b #$44,obRender(a0)
 moveq #3,d0
 and.b obStatus(a0),d0
 or.b d0,obRender(a0)
 move.l #Map_CTTZObjects,obMap(a0)
 move.w #3*$80,obPriority(a0)
 move.b #64,obActWid(a0)
 move.w obX(a0),$20(a0)
 move.w obY(a0),$26(a0)
 move.w #$100,$3E(a0)
 rts
CTTZ_Display:
 if Hybrid32X
 jsr (Mars_QueueCTTZObject).l
 else
 jsr (DisplaySprite).l
 endc
 bra.w CTTZ_Unload
CTTZ_ChildDisplay:
 if Hybrid32X
 jmp (Mars_QueueCTTZObject).l
 else
 jmp (DisplaySprite).l
 endc
CTTZ_Delete:
 jmp (SSZ_Delete).l
CTTZ_Solid:
 jmp (SSZ_Solid).l
CTTZ_SourceBounds:
 move.w (v_screenposx).w,d1
 addi.w #160,d1
 move.w d1,d2
 addi.w #320,d2
 subi.w #320,d1
 bcc.w @left
 moveq #0,d1
@left:
 sub.w d1,d2
 move.w (v_screenposy).w,d3
 addi.w #112,d3
 move.w d3,d4
 addi.w #224,d4
 subi.w #224,d3
 bcc.w @top
 moveq #0,d3
@top:
 sub.w d3,d4
 rts
CTTZ_Unload:
 bsr.w CTTZ_SourceBounds
 move.w $20(a0),d0
 sub.w d1,d0
 cmp.w d2,d0
 bhi.w @current
 move.w $26(a0),d0
 sub.w d3,d0
 cmp.w d4,d0
 bls.w @keep
@current:
 move.w obX(a0),d0
 sub.w d1,d0
 cmp.w d2,d0
 bhi.w CTTZ_Delete
 move.w obY(a0),d0
 sub.w d3,d0
 cmp.w d4,d0
 bhi.w CTTZ_Delete
@keep:rts
CTTZ_Move:
 move.l $18(a0),d0
 add.l d0,obX(a0)
 move.l $34(a0),d0
 add.l d0,obY(a0)
 rts
CTTZ_CalcSine:
 move.w d2,d0
 add.w d0,d0
 andi.w #$1FE,d0
 lea (CTTZ_Sine).l,a2
 move.w (a2,d0.w),d1
 addi.w #$80,d0
 move.w (a2,d0.w),d0
 rts
CTTZ_Release:
 jsr (MM_ReleaseTripStanding).l
 jmp (SSZ_Release).l

CTTZ_Obj008:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 move.b #72,obWidth(a0)
 move.b #56,obHeight(a0)
 move.b #96,obActWid(a0)
 move.b #CTTZ_Frame_008_0,obFrame(a0)
@update:
 bclr #3,obGfx+1(a0)
 bsr.w CTTZ_AnyTouch
 bcc.w @draw
 bset #3,obGfx+1(a0)
@draw:bra.w CTTZ_Display

CTTZ_Obj020:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 move.b #CTTZ_Frame_020_0,obFrame(a0)
@update:
 tst.l $40(a0)
 bne.w CTTZ_Display
 jsr (FindFreeObj).l
 bne.w CTTZ_Display
 move.l a1,$40(a0)
 move.l #CTTZ_DirectionIndicator,(a1)
 move.l a0,$40(a1)
 move.w obX(a0),obX(a1)
 move.w obY(a0),obY(a1)
 bra.w CTTZ_Display
CTTZ_DirectionIndicator:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 move.b #20,obWidth(a0)
 move.b #20,obHeight(a0)
@update:
 movea.l $40(a0),a1
 cmpi.l #CTTZ_Obj020,(a1)
 bne.w CTTZ_Delete
 tst.w $2E(a0)
 beq.w @touch
 subq.w #1,$2E(a0)
 bra.w @frame
@touch:
 bsr.w CTTZ_AnyTouch
 bcc.w @frame
 move.b (CTTZ_Direction).w,d0
 tst.b d0
 bmi.w @forward
 beq.w @reverse
 moveq #0,d0
 bra.w @cycle
@forward:moveq #1,d0
 bra.w @cycle
@reverse:moveq #-1,d0
@cycle:
 move.b d0,(CTTZ_Direction).w
 move.w #64,$2E(a0)
 sfx sfx_Lamppost,0,0,0
@frame:
 move.b #CTTZ_Frame_020_1,obFrame(a0)
 tst.b (CTTZ_Direction).w
 bmi.w CTTZ_ChildDisplay
 beq.w @stopped
 addq.b #1,obFrame(a0)
 bra.w CTTZ_ChildDisplay
@stopped:
 addq.b #2,obFrame(a0)
 bra.w CTTZ_ChildDisplay

CTTZ_Obj0D8:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 jsr (AA_StandingSlot).l
 move.b #CTTZ_Frame_0D8_0,obFrame(a0)
 move.b #32,obWidth(a0)
 move.b #16,obHeight(a0)
 move.w #300,$2E(a0)
@update:
 tst.b $3C(a0)
 bne.w @scale
 bsr.w CTTZ_VerticalContacts
 subq.w #1,$2E(a0)
 bne.w CTTZ_Display
 move.b #1,$3C(a0)
 jsr (MM_ReleaseTripStanding).l
 move.w #120,$2E(a0)
 bra.w CTTZ_Display
@scale:
 cmpi.b #1,$3C(a0)
 bne.w @grow
 addq.w #2,$3E(a0)
 bra.w @timer
@grow:subq.w #2,$3E(a0)
@timer:
 subq.w #1,$2E(a0)
 bne.w CTTZ_Display
 addq.b #1,$3C(a0)
 move.w #120,$2E(a0)
 cmpi.b #3,$3C(a0)
 blo.w CTTZ_Display
 clr.b $3C(a0)
 move.w #300,$2E(a0)
 move.w #$100,$3E(a0)
 bra.w CTTZ_Display

CTTZ_Obj140:
 tst.b obRoutine(a0)
 bne.w @update
 jsr (AA_Obj140).l
 move.l #Map_CTTZObjects,obMap(a0)
 rts
@update:
 jmp (AA_Obj140).l
CTTZ_Exit:
 jmp (SSZ_Obj274).l
Map_CTTZObjects:
 rept CTTZ_Frame_Count
 dc.w @empty-Map_CTTZObjects
 endr
@empty:dc.b 0
 even
Map_CTTZSpring:
 rept 6
 dc.w @empty-Map_CTTZSpring
 endr
@empty:dc.b 0
 even
CTTZ_Sine:
 incbin "misc/CTTZ Sine.bin"
 even

; Original sub_89BB62. A2=source bytecode. D6 receives source event tag;
; the native executor's D7 is never used as an event register.
CTTZ_MotionScript:
 moveq #0,d6
 subq.w #1,$30(a0)
 bpl.w @timer
 clr.w $32(a0)
@timer:bne.w @done
@load:
 movea.l a2,a1
 adda.w $32(a0),a1
 move.w (a1)+,d0
 bmi.w @command
 move.w d0,$30(a0)
 move.l (a1)+,$18(a0)
 move.l (a1),$34(a0)
 addi.w #10,$32(a0)
@done:rts
@command:
 andi.w #3,d0
 beq.w @restart
 cmpi.w #1,d0
 beq.w @stop
 cmpi.w #2,d0
 beq.w @repeat
 move.l 4(a1),d6
 addi.w #10,$32(a0)
 bra.w @load
@restart:
 clr.w $30(a0)
 bra.w CTTZ_MotionScript
@stop:
 clr.l $18(a0)
 clr.l $34(a0)
 addi.w #10,$32(a0)
 rts
@repeat:
 subi.w #10,$32(a0)
 bra.w @load

; Original duration/frame bytecode. A2=animation, D5=public model base.
; 80 tags accumulate in D6, all flip commands preserve the S3K flags.
CTTZ_Animate:
 moveq #0,d6
 subq.b #1,$24(a0)
 beq.w @next
 bpl.w @done
 move.b #$FE,$23(a0)
@next:
 addq.b #2,$23(a0)
 moveq #0,d0
 move.b $23(a0),d0
 moveq #0,d1
 move.b (a2,d0.w),d1
 bmi.w @command
 move.b d1,$24(a0)
 moveq #0,d1
 move.b 1(a2,d0.w),d1
 add.w d5,d1
 move.b d1,obFrame(a0)
@done:rts
@command:
 andi.w #$7F,d1
 beq.w @event
 cmpi.w #1,d1
 beq.w @restart
 cmpi.w #2,d1
 beq.w @repeat
 cmpi.w #3,d1
 beq.w @flipX
 cmpi.w #4,d1
 beq.w @flipY
 cmpi.w #5,d1
 beq.w @clearX
 cmpi.w #6,d1
 beq.w @clearY
 bra.w @next
@event:
 lsl.l #8,d6
 move.b 1(a2,d0.w),d6
 bra.w @next
@restart:
 clr.b $24(a0)
 bra.w CTTZ_Animate
@repeat:
 subq.b #4,$23(a0)
 bra.w @next
@flipX:bset #0,obRender(a0)
 bra.w @next
@flipY:bset #1,obRender(a0)
 bra.w @next
@clearX:bclr #0,obRender(a0)
 bra.w @next
@clearY:bclr #1,obRender(a0)
 bra.w @next

 include "_inc/CTTZ Object Data.asm"

; Call once after grounded player collision (A0=player). Source material4
; is primary solidity selector2; secondary selector2 uses the other bits.
; This metadata is independent of the shared height/angle profile indices.
CTTZ_ConveyorActor:
 cmpi.b #id_CTZ,(v_zone).w
 bne.w @done
 btst #1,obStatus(a0)
 bne.w @done
 btst #3,obStatus(a0)
 bne.w @done
 tst.b (CTTZ_Direction).w
 beq.w @done
 movem.l d0-d4/a1,-(sp)
 move.w obX(a0),d3
 moveq #0,d2
 move.b obHeight(a0),d2
 add.w obY(a0),d2
 jsr (FindNearestTile).l
 move.w (a1),d4
 move.w d4,d0
 btst #6,obRender(a0)
 beq.w @primary
 andi.w #$C000,d0
 cmpi.w #$8000,d0
 bra.w @material
@primary:
 andi.w #$3000,d0
 cmpi.w #$2000,d0
@material:
 bne.w @restore
 move.l #$4000,d0
 tst.b (CTTZ_Direction).w
 bpl.w @flip
 neg.l d0
@flip:
 btst #10,d4
 beq.w @push
 neg.l d0
@push:add.l d0,obX(a0)
@restore:movem.l (sp)+,d0-d4/a1
@done:rts

 CTTZ_Obj0E8:
  tst.b obRoutine(a0)
  bne.w @update
  bsr.w CTTZ_Init
  move.b #8,obWidth(a0)
  move.b #8,obHeight(a0)
  move.b #$0B,obColType(a0)
  move.l #-$20000,$18(a0)
 @update:
  addq.b #1,$38(a0)
  moveq #31,d0
  tst.b $3C(a0)
  beq.w @rate
  moveq #15,d0
 @rate:
  and.b $38(a0),d0
  bne.w @move
  jsr (FindFreeObj).l
  bne.w @move
  move.l #CTTZ_Projectile010,(a1)
  move.w obX(a0),obX(a1)
  move.w obY(a0),obY(a1)
  tst.b $3C(a0)
  beq.w @move
  move.l #-$8000,$34(a1)
  move.l #$10000,$18(a1)
  tst.l $18(a0)
  bmi.w @move
  neg.l $18(a1)
 @move:
  tst.b $3C(a0)
  bne.w @attack
  move.l $18(a0),d0
  add.l d0,obX(a0)
  move.w obX(a0),d0
  sub.w $20(a0),d0
  addi.w #64,d0
  cmpi.w #128,d0
  bls.w @animateWalk
  neg.l $18(a0)
  bchg #0,obRender(a0)
 @animateWalk:
  lea (CTTZ_AnimE8Walk).l,a2
  move.w #CTTZ_Frame_0E8_0,d5
  bsr.w CTTZ_Animate
  move.w (v_player+obX).w,d0
  sub.w obX(a0),d0
  bpl.w @distance
  neg.w d0
 @distance:
  cmpi.w #32,d0
  bhs.w CTTZ_Display
  move.b #1,$3C(a0)
  clr.b $24(a0)
  bra.w CTTZ_Display
 @attack:
  lea (CTTZ_AnimE8Attack).l,a2
  move.w #CTTZ_Frame_0E8_0,d5
  bsr.w CTTZ_Animate
  bra.w CTTZ_Display
 CTTZ_AnimE8Walk:dc.b 2,0,2,1,$81,0,2,0
 CTTZ_AnimE8Attack:dc.b 1,2,1,3,1,4,1,5,$81,0,1,2
  even
 CTTZ_Projectile010:
  tst.b obRoutine(a0)
  bne.w @move
  bsr.w CTTZ_Init
  move.b #16,obActWid(a0)
 @move:
  bsr.w CTTZ_Move
  lea (CTTZ_AnimProjectile010).l,a2
  move.w #CTTZ_Frame_010_0,d5
  bsr.w CTTZ_Animate
  cmpi.b #$FF,d6
  beq.w CTTZ_Delete
  bra.w CTTZ_Display
 CTTZ_AnimProjectile010:dc.b 2,0,2,1,4,2,4,3,4,4,4,5,4,6,4,7,$80,$FF,1,0,1,0
  even
 CTTZ_Obj0EC:
  tst.b obRoutine(a0)
  bne.w @update
  bsr.w CTTZ_Init
  move.b #8,obWidth(a0)
  move.b #8,obHeight(a0)
  move.b #$0B,obColType(a0)
  move.l #-$8000,$18(a0)
  move.w obX(a0),d0
  cmp.w (v_player+obX).w,d0
  bhs.w @update
  neg.l $18(a0)
  bchg #0,obRender(a0)
 @update:
  moveq #0,d2
  addq.b #1,$38(a0)
  move.b $38(a0),d2
  bsr.w CTTZ_CalcSine
  ext.l d1
  lsl.l #2,d1
  asr.l #8,d1
  moveq #-2,d3
  muls.w d1,d3
  asl.l #8,d3
  move.l d3,$34(a0)
  bsr.w CTTZ_Move
  lea (CTTZ_AnimEC).l,a2
  move.w #CTTZ_Frame_0EC_0,d5
  bsr.w CTTZ_Animate
  bra.w CTTZ_Display
 CTTZ_AnimEC:dc.b 1,0,1,2,1,1,1,2,$81,0,1,0
  even
 

 CTTZ_Obj08C:
  moveq #0,d5
  bra.w CTTZ_Shutter
 CTTZ_Obj090:
  moveq #1,d5
 CTTZ_Shutter:
  tst.b obRoutine(a0)
  bne.w @update
  move.w d5,-(sp)
  bsr.w CTTZ_Init
  jsr (AA_StandingSlot).l
  move.w (sp)+,d5
  move.b d5,$44(a0)
  move.b #16,obWidth(a0)
  moveq #0,d0
  move.b obSubtype(a0),d0
  andi.w #3,d0
  cmpi.w #3,d0
  blo.w @subtype
  moveq #2,d0
 @subtype:
  move.w d0,d1
  lsl.w #4,d1
  addi.w #32,d1
  move.b d1,obHeight(a0)
  addi.w #CTTZ_Frame_08C_0,d0
  tst.b d5
  beq.w @frame
  addi.w #CTTZ_Frame_090_0-CTTZ_Frame_08C_0,d0
 @frame:move.b d0,obFrame(a0)
 @update:
  ; Original logical detection rectangle is independent of the shrinking art.
  moveq #0,d5
  lea (v_player).w,a1
  bsr.w @near
  btst #0,(v_playermode+1).w
  beq.w @side
  lea (v_tails).w,a1
  bsr.w @near
 @side:
  moveq #0,d4
  lea (v_player).w,a1
  bsr.w @checkSide
  btst #0,(v_playermode+1).w
  beq.w @request
  lea (v_tails).w,a1
  bsr.w @checkSide
 @request:
  tst.w d4
  bne.w @open
  ; Source uses vertical face at the unscaled object's bottom, not its sides.
  moveq #0,d0
  move.b obHeight(a0),d0
  add.w d0,obY(a0)
  move.w d0,-(sp)
  bsr.w CTTZ_FullContacts
  move.w (sp)+,d0
  sub.w d0,obY(a0)
  moveq #0,d5
 @open:
  tst.w d5
  beq.w @close
  cmpi.w #14,$2E(a0)
  bhs.w @scale
  addq.w #2,$2E(a0)
  bra.w @scale
 @close:
  tst.w $2E(a0)
  beq.w @scale
  subq.w #2,$2E(a0)
 @scale:
  move.w $2E(a0),d0
  lea (CTTZ_ShutterScales).l,a1
  move.w (a1,d0.w),$3E(a0)
  bra.w CTTZ_Display
 @near:
  move.w obX(a1),d0
  sub.w obX(a0),d0
  addi.w #48,d0
  cmpi.w #96,d0
  bhi.w @no
  move.w obY(a1),d0
  sub.w obY(a0),d0
  addi.w #32,d0
  cmpi.w #160,d0
  bhi.w @no
  moveq #1,d5
 @no:rts
 @checkSide:
  move.w obX(a1),d0
  cmp.w obX(a0),d0
  tst.b $44(a0)
  bne.w @right
  ; 08C: side flag=0 only while all players are to its left.
  move.w obX(a1),d0
  cmp.w obX(a0),d0
  bls.w @sideDone
  moveq #1,d4
  rts
 @right:
  move.w obX(a1),d0
  cmp.w obX(a0),d0
  bhs.w @sideDone
  moveq #1,d4
 @sideDone:rts
 CTTZ_ShutterScales:dc.w $100,$124,$155,$199,$200,$2AA,$400,$800
 

 ; Solo adaptation: one standing/touching actor starts a device; an available
 ; partner travels with it. Each capture owns only its own global lock.
 CTTZ_CapturePair:
  clr.b $3F(a0)
  tst.w (v_cttz_effects+8).w
  bne.w @partner
  move.w a0,(v_cttz_effects+8).w
  bset #0,$3F(a0)
 @partner:
  btst #0,(v_playermode+1).w
  beq.w @done
  tst.w (v_cttz_effects+10).w
  bne.w @done
  move.w a0,(v_cttz_effects+10).w
  bset #1,$3F(a0)
 @done:rts
CTTZ_SnapPair:
 lea (v_player).w,a1
 btst #0,$3F(a0)
 beq.w @partner
 bsr.w CTTZ_SnapActor
@partner:
 lea (v_tails).w,a1
 btst #1,$3F(a0)
 beq.w @done
 bsr.w CTTZ_SnapActor
@done:rts
CTTZ_SnapActor:
 move.w d0,obX(a1)
 move.w d1,obY(a1)
 clr.l obVelX(a1)
 clr.w obInertia(a1)
 clr.b obSpinDash(a1)
 rts
CTTZ_SnapAbove:
 move.w obX(a0),d0
 move.w obY(a0),d1
 subi.w #24,d1
 bra.w CTTZ_SnapPair
CTTZ_TouchFree:
 tst.w (v_cttz_effects+8).w
 bne.w @no
 bra.w CTTZ_AnyTouch
@no:andi #$FE,ccr
 rts
CTTZ_Obj120:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 move.b #8,obWidth(a0)
 move.b #8,obHeight(a0)
 move.b #CTTZ_Frame_120_0,obFrame(a0)
@update:
 tst.l $40(a0)
 bne.w @logic
 jsr (FindFreeObj).l
 bne.w @logic
 move.l a1,$40(a0)
 move.l #CTTZ_AssistFront,(a1)
 move.l a0,$40(a1)
 move.w obX(a0),obX(a1)
 move.w obY(a0),obY(a1)
@logic:
 tst.b $3C(a0)
 bne.w @active
 bsr.w CTTZ_TouchFree
 bcc.w CTTZ_ChildDisplay
 bsr.w CTTZ_CapturePair
 move.b #1,$3C(a0)
 move.w #120,$2E(a0)
@active:
 cmpi.b #2,$3C(a0)
 beq.w @cooldown
 move.w obX(a0),d0
 move.w obY(a0),d1
 bsr.w CTTZ_SnapPair
 subq.w #1,$2E(a0)
 bne.w CTTZ_ChildDisplay
 bsr.w CTTZ_Release
 move.b #2,$3C(a0)
 move.w #60,$2E(a0)
 bra.w CTTZ_ChildDisplay
@cooldown:
 subq.w #1,$2E(a0)
 bne.w CTTZ_ChildDisplay
 clr.b $3C(a0)
 bra.w CTTZ_ChildDisplay
CTTZ_AssistFront:
 tst.b obRoutine(a0)
 bne.w @draw
 bsr.w CTTZ_Init
 move.b #CTTZ_Frame_124_0,obFrame(a0)
 move.w #$80,obPriority(a0)
@draw:
 movea.l $40(a0),a1
 cmpi.l #CTTZ_Obj120,(a1)
 bne.w CTTZ_Delete
 bra.w CTTZ_ChildDisplay

CTTZ_Obj1CC:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 jsr (AA_StandingSlot).l
 move.b #40,obWidth(a0)
 move.b #12,obHeight(a0)
 move.b #CTTZ_Frame_1CC_0,obFrame(a0)
@update:
 tst.b $44(a0)
 beq.w @state
 lea (CTTZ_Anim1CC).l,a2
 move.w #CTTZ_Frame_1CC_0,d5
 bsr.w CTTZ_Animate
 cmpi.b #$FF,d6
 bne.w @state
 clr.b $44(a0)
 clr.b $24(a0)
@state:
 tst.b $3C(a0)
 bne.w @launch
 bsr.w CTTZ_FullContacts
 tst.b $3F(a0)
 beq.w CTTZ_Display
 tst.w (v_cttz_effects+8).w
 bne.w CTTZ_Display
 bsr.w CTTZ_CapturePair
 move.b #1,$3C(a0)
 move.b #1,$44(a0)
 move.l #-$F0000,$34(a0)
 move.w obX(a0),d0
 move.w obY(a0),d1
 subi.w #16,d1
 bsr.w CTTZ_SnapPair
 move.l (v_player+obY).w,$30(a0)
 move.l (v_tails+obY).w,$40(a0)
@launch:
 addi.l #$3800,$34(a0)
 move.l $34(a0),d0
 add.l d0,$30(a0)
 add.l d0,$40(a0)
 move.w obX(a0),d0
 move.w $30(a0),d1
 lea (v_player).w,a1
 btst #0,$3F(a0)
 beq.w @snapPartner
 bsr.w CTTZ_SnapActor
@snapPartner:
 move.w $40(a0),d1
 lea (v_tails).w,a1
 btst #1,$3F(a0)
 beq.w @height
 bsr.w CTTZ_SnapActor
@height:
 move.w obY(a0),d0
 sub.w $30(a0),d0
 cmpi.w #192,d0
 blo.w CTTZ_Display
 move.l $34(a0),d3
 asr.l #8,d3
 moveq #0,d2
 lea (v_player).w,a1
 btst #0,$3F(a0)
 beq.w @partner
 jsr (SSZ_Launch).l
@partner:
 lea (v_tails).w,a1
 btst #1,$3F(a0)
 beq.w @release
 jsr (SSZ_Launch).l
@release:
 bsr.w CTTZ_Release
 clr.b $3C(a0)
 bra.w CTTZ_Display
CTTZ_Anim1CC:dc.b 2,0,2,1,60,2,60,2,60,2,5,1,5,0,$80,$FF,1,0
 even

CTTZ_Obj084:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 jsr (AA_StandingSlot).l
 move.b #24,obWidth(a0)
 move.b #7,obHeight(a0)
 move.b #CTTZ_Frame_084_0,obFrame(a0)
@update:
 bsr.w CTTZ_FerryChildren
 moveq #0,d0
 move.b $3C(a0),d0
 add.w d0,d0
 lea @states(pc),a1
 adda.w (a1,d0.w),a1
 jmp (a1)
@states:
 dc.w @wait-@states,@hold-@states,@close-@states,@travel-@states,@open-@states,@leave-@states
@wait:
 bsr.w CTTZ_FullContacts
 tst.b $3F(a0)
 beq.w CTTZ_ChildDisplay
 tst.w (v_cttz_effects+8).w
 bne.w CTTZ_ChildDisplay
 bsr.w CTTZ_CapturePair
 move.b #1,$3C(a0)
 move.w #60,$2E(a0)
@hold:
 bsr.w CTTZ_FerrySnap
 subq.w #1,$2E(a0)
 bne.w CTTZ_ChildDisplay
 move.b #2,$3C(a0)
 clr.b $24(a0)
 bra.w CTTZ_ChildDisplay
@close:
 bsr.w CTTZ_FerrySnap
 lea (CTTZ_Data899234).l,a2
 move.w #CTTZ_Frame_084_0,d5
 bsr.w CTTZ_Animate
 cmpi.b #$FF,d6
 bne.w CTTZ_ChildDisplay
 move.b #3,$3C(a0)
 clr.l $30(a0)
 clr.b $24(a0)
 bra.w CTTZ_ChildDisplay
@travel:
 bsr.w CTTZ_Move
 bsr.w CTTZ_FerrySnap
 bsr.w CTTZ_FerryRoute
 bsr.w CTTZ_MotionScript
 cmpi.b #$FF,d6
 bne.w CTTZ_ChildDisplay
 move.b #4,$3C(a0)
 clr.b $24(a0)
 bsr.w CTTZ_Release
 sfx sfx_Switch,0,0,0
 bra.w CTTZ_ChildDisplay
@open:
 bsr.w CTTZ_VerticalContacts
 lea (CTTZ_Data89923E).l,a2
 move.w #CTTZ_Frame_084_0,d5
 bsr.w CTTZ_Animate
 cmpi.b #$FF,d6
 bne.w CTTZ_ChildDisplay
 move.b #5,$3C(a0)
 clr.b $24(a0)
 clr.l $30(a0)
 bra.w CTTZ_ChildDisplay
@leave:
 bsr.w CTTZ_VerticalContacts
 move.b #64,obWidth(a0)
 move.b #64,obHeight(a0)
 bsr.w CTTZ_AnyTouch
 move.b #24,obWidth(a0)
 move.b #7,obHeight(a0)
 bcs.w CTTZ_ChildDisplay
 eori.b #1,$44(a0)
 clr.b $3C(a0)
 bra.w CTTZ_ChildDisplay
CTTZ_FerrySnap:
 move.w obX(a0),d0
 addq.w #8,d0
 move.w obY(a0),d1
 subi.w #24,d1
 lea (v_player).w,a1
 btst #0,$3F(a0)
 beq.w @partner
 bsr.w CTTZ_SnapActor
@partner:
 subi.w #16,d0
 lea (v_tails).w,a1
 btst #1,$3F(a0)
 beq.w @done
 bsr.w CTTZ_SnapActor
@done:rts
CTTZ_FerryChildren:
 tst.l $40(a0)
 bne.w @button
 jsr (FindFreeObj).l
 bne.w @button
 move.l a1,$40(a0)
 move.l #CTTZ_FerryFront,(a1)
 move.l a0,$40(a1)
@button:
 cmpi.b #2,(v_act).w
 blo.w @done
 tst.w $38(a0)
 bne.w @done
 jsr (FindFreeObj).l
 bne.w @done
 move.w a1,$38(a0)
 move.l #CTTZ_Button188,(a1)
 move.b #1,obSubtype(a1)
 move.l a0,$40(a1)
 move.w #$560,obX(a1)
 move.w #$BD0,obY(a1)
@done:rts
CTTZ_FerryFront:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 move.b #CTTZ_Frame_088_0,obFrame(a0)
@update:
 movea.l $40(a0),a1
 cmpi.l #CTTZ_Obj084,(a1)
 bne.w CTTZ_Delete
 move.w obX(a1),obX(a0)
 move.w obY(a1),obY(a0)
 bra.w CTTZ_ChildDisplay
CTTZ_Button188:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_InitButton188
@update:
 movea.l $40(a0),a2
 cmpi.l #CTTZ_Obj084,(a2)
 bne.w CTTZ_Delete
 bsr.w CTTZ_ToggleButton188
 bra.w CTTZ_ChildDisplay
CTTZ_InitButton188:
 bsr.w CTTZ_Init
 move.b #8,obWidth(a0)
 move.b #8,obHeight(a0)
 move.b #CTTZ_Frame_188_0,obFrame(a0)
 tst.b obSubtype(a0)
 beq.w @done
 bset #1,obRender(a0)
@done:rts
CTTZ_ToggleButton188:
 moveq #0,d6
 bsr.w CTTZ_AnyTouch
 bcc.w @left
 btst #0,$3C(a0)
 bne.w @frame
 eori.b #1,$3A(a0)
 addq.b #1,$3C(a0)
 moveq #1,d6
 sfx sfx_Switch,0,0,0
 bra.w @frame
@left:
 btst #0,$3C(a0)
 beq.w @frame
 addq.b #1,$3C(a0)
 andi.b #3,$3C(a0)
@frame:
 move.b #CTTZ_Frame_188_0,obFrame(a0)
 tst.b $3A(a0)
 beq.w @done
 move.b #CTTZ_Frame_188_1,obFrame(a0)
@done:rts
CTTZ_FerryRoute:
 lea (CTTZ_Data899260).l,a2
 tst.b $44(a0)
 beq.w @level
 lea (CTTZ_Data89927E).l,a2
@level:
 cmpi.b #4,(v_act).w
 bne.w @button
 lea (CTTZ_Data89929C).l,a2
 tst.b $44(a0)
 beq.w @button
 lea (CTTZ_Data8992BA).l,a2
@button:
 move.w $38(a0),d0
 beq.w @done
 movea.w d0,a1
 tst.b $3A(a1)
 beq.w @done
 lea (CTTZ_Data8992D8).l,a2
 cmpi.b #2,(v_act).w
 beq.w @return
 lea (CTTZ_Data899314).l,a2
@return:
 tst.b $44(a0)
 beq.w @done
 adda.w #30,a2
@done:rts

CTTZ_Obj130:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 jsr (AA_StandingSlot).l
 moveq #0,d0
 move.b obSubtype(a0),d0
 andi.w #3,d0
 cmpi.w #3,d0
 blo.w @type
 moveq #2,d0
@type:
 move.w d0,d1
 lsl.w #5,d1
 addi.w #52,d1
 move.b d1,obWidth(a0)
 move.b #16,obHeight(a0)
 addi.w #CTTZ_Frame_130_0,d0
 move.b d0,obFrame(a0)
@update:
 bsr.w CTTZ_LiftFront
 tst.b obSubtype(a0)
 bne.w @route
 moveq #0,d2
 addq.b #1,$38(a0)
 move.b $38(a0),d2
 bsr.w CTTZ_CalcSine
 ext.l d0
 add.l d0,d0
 move.l d0,$34(a0)
 add.l d0,obY(a0)
 bra.w @contacts
@route:
 bsr.w CTTZ_Move
 lea (CTTZ_Data89A0E2).l,a2
 cmpi.b #2,obSubtype(a0)
 bne.w @step
 lea (CTTZ_Data89A10A).l,a2
@step:bsr.w CTTZ_MotionScript
@contacts:
 addi.w #40,obY(a0)
 lea (v_player).w,a1
 bsr.w @actor
 btst #0,(v_playermode+1).w
 beq.w @restore
 lea (v_tails).w,a1
 bsr.w @actor
@restore:
 subi.w #40,obY(a0)
 bra.w CTTZ_Display
@actor:
 bsr.w CTTZ_VerticalActor
 move.b obDelayAni(a0),d0
 cmp.b $41(a1),d0
 bne.w @done
 btst #3,obStatus(a1)
 beq.w @done
 move.l $18(a0),d0
 add.l d0,obX(a1)
 addq.w #2,obY(a1)
@done:rts
CTTZ_LiftFront:
 tst.l $40(a0)
 bne.w @done
 jsr (FindFreeObj).l
 bne.w @done
 move.l a1,$40(a0)
 move.l #CTTZ_PropulsionFront,(a1)
 move.l a0,$40(a1)
@done:rts
CTTZ_PropulsionFront:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 move.b #CTTZ_Frame_13C_0,obFrame(a0)
@update:
 movea.l $40(a0),a1
 cmpi.l #CTTZ_Obj130,(a1)
 beq.w @valid
 cmpi.l #CTTZ_Obj138,(a1)
 bne.w CTTZ_Delete
@valid:
 move.w obX(a1),obX(a0)
 move.w obY(a1),obY(a0)
 lea (CTTZ_AnimPropulsionStill).l,a2
 tst.l $34(a1)
 beq.w @animate
 bmi.w @up
 lea (CTTZ_AnimPropulsionDown).l,a2
 bra.w @animate
@up:lea (CTTZ_AnimPropulsionUp).l,a2
@animate:
 move.w #CTTZ_Frame_13C_0,d5
 bsr.w CTTZ_Animate
 bra.w CTTZ_ChildDisplay
CTTZ_AnimPropulsionUp:dc.b 1,0,1,1,1,2,1,3,1,4,$81,0,1,0
CTTZ_AnimPropulsionStill:dc.b 2,0,2,1,2,2,2,3,2,4,$81,0,2,0
CTTZ_AnimPropulsionDown:dc.b 3,0,3,1,3,2,3,3,3,4,$81,0,3,0
 even

CTTZ_Obj138:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 move.b #8,obWidth(a0)
 move.b #8,obHeight(a0)
 move.b #CTTZ_Frame_138_0,obFrame(a0)
@update:
 bsr.w CTTZ_LiftFront
 tst.b $3C(a0)
 beq.w @wait
 cmpi.b #1,$3C(a0)
 beq.w @approach
 cmpi.b #2,$3C(a0)
 beq.w @prepare
 cmpi.b #3,$3C(a0)
 beq.w @travel
 bra.w @bob
@wait:
 bsr.w @bobMove
 tst.w (v_cttz_effects+8).w
 bne.w CTTZ_Display
 lea (v_player).w,a1
 bsr.w @range
 bcs.w @start
 btst #0,(v_playermode+1).w
 beq.w CTTZ_Display
 lea (v_tails).w,a1
 bsr.w @range
 bcc.w CTTZ_Display
@start:
 move.l a1,$44(a0)
 move.w obX(a1),$3A(a0)
 move.w obY(a1),$38(a0)
 bsr.w CTTZ_CapturePair
 move.b #1,$3C(a0)
 clr.l $34(a0)
@approach:
 move.w $3A(a0),d0
 move.w $38(a0),d1
 bsr.w CTTZ_SnapPair
 move.b #CTTZ_Frame_138_2,obFrame(a0)
 addi.l #$3800,$34(a0)
 move.l $34(a0),d0
 add.l d0,obY(a0)
 movea.l $44(a0),a1
 bsr.w CTTZ_TouchGeometry
 bcc.w CTTZ_Display
 move.b #2,$3C(a0)
 clr.b $24(a0)
@prepare:
 move.w obX(a0),d0
 move.w obY(a0),d1
 bsr.w CTTZ_SnapPair
 lea (CTTZ_Anim138Prepare).l,a2
 move.w #CTTZ_Frame_138_0,d5
 bsr.w CTTZ_Animate
 cmpi.b #$FF,d6
 bne.w CTTZ_Display
 move.b #3,$3C(a0)
 clr.l $30(a0)
 bra.w CTTZ_Display
@travel:
 moveq #0,d0
 move.b obSubtype(a0),d0
 cmpi.w #5,d0
 bls.w @route
 moveq #0,d0
@route:
 lsl.w #2,d0
 lea (CTTZ_GuidedRoutes).l,a1
 movea.l (a1,d0.w),a2
 bsr.w CTTZ_MotionScript
 move.l d6,-(sp)
 bsr.w CTTZ_Move
 move.w obX(a0),d0
 move.w obY(a0),d1
 bsr.w CTTZ_SnapPair
 move.l (sp)+,d6
 cmpi.b #$FF,d6
 bne.w CTTZ_Display
 bsr.w CTTZ_Release
 move.b #4,$3C(a0)
 bra.w CTTZ_Display
@bob:
 bsr.w @bobMove
 bra.w CTTZ_Display
@bobMove:
 moveq #0,d2
 addq.b #1,$3D(a0)
 move.b $3D(a0),d2
 bsr.w CTTZ_CalcSine
 ext.l d0
 add.l d0,d0
 move.l d0,$34(a0)
 add.l d0,obY(a0)
 rts
@range:
 move.w obX(a1),d0
 sub.w obX(a0),d0
 addq.w #8,d0
 cmpi.w #16,d0
 bhi.w @no
 move.w obY(a1),d0
 sub.w obY(a0),d0
 cmpi.w #128,d0
 bhi.w @no
 ori #1,ccr
 rts
@no:andi #$FE,ccr
 rts
CTTZ_GuidedRoutes:
 dc.l CTTZ_Data899BF2,CTTZ_Data899C1A,CTTZ_Data899C4C
 dc.l CTTZ_Data899C74,CTTZ_Data899C9C,CTTZ_Data899CCE
CTTZ_Anim138Prepare:dc.b 2,2,2,0,2,1,$80,$FF,2,1
 even

CTTZ_Obj144:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 jsr (AA_StandingSlot).l
 move.b #64,obWidth(a0)
 move.b #16,obHeight(a0)
 move.b #CTTZ_Frame_144_0,obFrame(a0)
@update:
 tst.l $40(a0)
 bne.w @state
 jsr (FindFreeObj).l
 bne.w @state
 move.l a1,$40(a0)
 move.l #CTTZ_BridgeButton,(a1)
 move.l a0,$40(a1)
 moveq #0,d0
 move.b obSubtype(a0),d0
 cmpi.w #4,d0
 bls.w @type
 moveq #0,d0
@type:
 lsl.w #2,d0
 lea (CTTZ_BridgeButtons).l,a2
 move.w (a2,d0.w),obX(a1)
 move.w 2(a2,d0.w),obY(a1)
@state:
 tst.b $3C(a0)
 bne.w CTTZ_Unload
 bsr.w CTTZ_VerticalContacts
 tst.b $3A(a0)
 beq.w CTTZ_Display
 move.b #1,$3C(a0)
 jsr (SSZ_DetachBoth).l
 move.l d7,-(sp)
 moveq #3,d7
@fragment:
 jsr (FindFreeObj).l
 bne.w @next
 move.l #CTTZ_SwitchFragment,(a1)
 move.w obX(a0),obX(a1)
 move.w obY(a0),obY(a1)
 move.w d7,d0
 lsl.w #5,d0
 subi.w #48,d0
 add.w d0,obX(a1)
 move.b d7,obSubtype(a1)
 move.w #-$180,obVelY(a1)
@next:dbf d7,@fragment
 move.l (sp)+,d7
 sfx sfx_Collapse,0,0,0
 bra.w CTTZ_Unload
CTTZ_BridgeButtons:dc.w $8BB,$A10,$8BB,$A10,$870,$A10,$8C5,$9B0,$8C0,$790
CTTZ_BridgeButton:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_InitButton188
@update:
 movea.l $40(a0),a2
 cmpi.l #CTTZ_Obj144,(a2)
 bne.w CTTZ_Delete
 bsr.w CTTZ_ToggleButton188
 tst.b $3A(a0)
 beq.w CTTZ_ChildDisplay
 movea.l $40(a0),a2
 move.b #1,$3A(a2)
 bra.w CTTZ_ChildDisplay
CTTZ_SwitchFragment:
 tst.b obRoutine(a0)
 bne.w @fall
 bsr.w CTTZ_Init
 moveq #0,d0
 move.b obSubtype(a0),d0
 addi.w #CTTZ_Frame_144_1,d0
 move.b d0,obFrame(a0)
 move.b #16,obActWid(a0)
@fall:
 jsr (ObjectFall).l
 move.w obY(a0),d0
 sub.w (v_screenposy).w,d0
 cmpi.w #320,d0
 bgt.w CTTZ_Delete
 bra.w CTTZ_ChildDisplay

CTTZ_Obj128:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 move.b #16,obWidth(a0)
 move.b #16,obHeight(a0)
 move.b #CTTZ_Frame_128_0,obFrame(a0)
@update:
 bsr.w CTTZ_FinalBarriers
 moveq #0,d0
 move.b $3C(a0),d0
 add.w d0,d0
 lea @states(pc),a1
 adda.w (a1,d0.w),a1
 jmp (a1)
@states:dc.w @wait-@states,@gather-@states,@ride-@states,@fall-@states,@break-@states,@settle-@states,@done-@states
@wait:
 bsr.w CTTZ_TouchFree
 bcc.w CTTZ_ChildDisplay
 move.w obY(a1),d0
 cmp.w obY(a0),d0
 bhi.w CTTZ_ChildDisplay
 bsr.w CTTZ_CapturePair
 move.b #1,$3C(a0)
 clr.b $24(a0)
@gather:
 move.w obX(a0),d0
 move.w obY(a0),d1
 bsr.w CTTZ_SnapPair
 lea (CTTZ_Data9D97DC).l,a2
 move.w #CTTZ_Frame_128_0,d5
 bsr.w CTTZ_Animate
 move.b #2,$3C(a0)
 clr.b $24(a0)
 bra.w CTTZ_ChildDisplay
@ride:
 lea (CTTZ_Data9D97E6).l,a2
 move.w #CTTZ_Frame_128_0,d5
 bsr.w CTTZ_Animate
 lea (CTTZ_Data9D9754).l,a2
 bsr.w CTTZ_MotionScript
 cmpi.b #$FF,d6
 bne.w @rideMove
 move.b #3,$3C(a0)
 move.l #$40000,$18(a0)
 clr.l $34(a0)
 clr.l $30(a0)
@rideMove:
 bsr.w CTTZ_Move
 bsr.w @snap
 bra.w CTTZ_ChildDisplay
@fall:
 bsr.w @spin
 addi.l #$3800,$34(a0)
 bsr.w CTTZ_Move
 moveq #32,d0
 bsr.w CTTZ_FloorClamp
 bsr.w @snap
 move.w #$610,d0
 sub.w obX(a0),d0
 cmpi.w #64,d0
 bhs.w CTTZ_ChildDisplay
 move.b #4,$3C(a0)
 clr.l $18(a0)
 clr.l $34(a0)
 move.w obY(a0),$2E(a0)
 sfx sfx_Switch,0,0,0
 bra.w CTTZ_ChildDisplay
@break:
 bsr.w @spin
 move.w $30(a0),d0
 andi.w #1,d0
 add.w $2E(a0),d0
 move.w d0,obY(a0)
 bsr.w @snap
 lea (CTTZ_Data9D9772).l,a2
 bsr.w CTTZ_MotionScript
 cmpi.b #$FC,d6
 blo.w @advance
 cmpi.b #$FF,d6
 bhi.w @advance
 move.w d6,d0
 subi.b #$FC,d0
 andi.w #3,d0
 bset d0,$3A(a0)
 cmpi.b #$FF,d6
 bne.w @advance
 move.b #5,$3C(a0)
 clr.l $30(a0)
 bsr.w CTTZ_Release
@advance:
 move.l $18(a0),d0
 add.l d0,obX(a0)
 bra.w CTTZ_ChildDisplay
@settle:
 addq.b #1,$30(a0)
 cmpi.b #60,$30(a0)
 bne.w @leftBurst
 clr.b $30(a0)
 moveq #16,d5
 bsr.w CTTZ_SpawnRideBurst
@leftBurst:
 addq.b #1,$31(a0)
 cmpi.b #30,$31(a0)
 bne.w @settleFloor
 clr.b $31(a0)
 moveq #-16,d5
 bsr.w CTTZ_SpawnRideBurst
@settleFloor:
 addq.w #1,obY(a0)
 moveq #28,d0
 bsr.w CTTZ_FloorClamp
 addq.w #1,$32(a0)
 cmpi.w #180,$32(a0)
 blo.w CTTZ_ChildDisplay
 move.b #6,$3C(a0)
 bsr.w CTTZ_Release
@done:
 move.b #CTTZ_Frame_128_3,obFrame(a0)
 bra.w CTTZ_ChildDisplay
@snap:
 move.w obX(a0),d0
 move.w obY(a0),d1
 bra.w CTTZ_SnapPair
@spin:
 lea (CTTZ_Data9D97F0).l,a2
 move.w #CTTZ_Frame_128_0,d5
 bra.w CTTZ_Animate
CTTZ_FloorClamp:
 move.w obY(a0),d2
 add.w d0,d2
 move.w obX(a0),d3
 lea (v_anglebuffer).w,a4
 clr.b (a4)
 movea.w #16,a3
 moveq #0,d6
 moveq #13,d5
 jsr (FindFloor).l
 tst.w d1
 bgt.w @done
 add.w d1,obY(a0)
 clr.l $34(a0)
@done:rts
CTTZ_FinalBarriers:
 moveq #3,d6
@loop:
 btst d6,$39(a0)
 bne.w @next
 jsr (FindFreeObj).l
 bne.w @next
 bset d6,$39(a0)
 move.l #CTTZ_FinalBarrier,(a1)
 move.l a0,$40(a1)
 move.b d6,obSubtype(a1)
 move.w d6,d0
 lsl.w #5,d0
 addi.w #$610,d0
 move.w d0,obX(a1)
 move.w #$F40,obY(a1)
@next:dbf d6,@loop
 rts
CTTZ_FinalBarrier:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 jsr (AA_StandingSlot).l
 move.b #16,obWidth(a0)
 move.b #64,obHeight(a0)
 move.b #CTTZ_Frame_1D0_0,obFrame(a0)
@update:
 movea.l $40(a0),a2
 cmpi.l #CTTZ_Obj128,(a2)
 bne.w CTTZ_Delete
 moveq #0,d0
 move.b obSubtype(a0),d0
 btst d0,$3A(a2)
 bne.w @broken
 bsr.w CTTZ_FullContacts
 bra.w CTTZ_ChildDisplay
@broken:
 jsr (SSZ_DetachBoth).l
 bra.w CTTZ_Delete


CTTZSpring:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w CTTZ_Init
        move.l #Map_CTTZSpring,obMap(a0)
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
        out_of_range CTTZ_Delete
        rts


CTTZ_VerticalContacts:
 clr.b $3F(a0)
 lea (v_player).w,a1
 bsr.w CTTZ_VerticalActor
 btst #0,(v_playermode+1).w
 beq.w @done
 tst.b (v_tails+$33).w
 bne.w @done
 lea (v_tails).w,a1
 bsr.w CTTZ_VerticalActor
@done:tst.b $3F(a0)
 beq.w @no
 ori #1,ccr
 rts
@no:andi #$FE,ccr
 rts
CTTZ_VerticalActor:
 cmpa.w #v_player&$FFFF,a1
 bne.w @partner
 tst.w (v_cttz_effects+8).w
 bne.w CTTZ_DetachActor
 bra.w @rectangle
@partner:
 tst.w (v_cttz_effects+10).w
 bne.w CTTZ_DetachActor
@rectangle:
 bsr.w CTTZ_TouchGeometry
 bcc.w CTTZ_DetachActor
 moveq #0,d0
 btst #3,obStatus(a1)
 beq.w @resolve
 move.b obDelayAni(a0),d1
 cmp.b $41(a1),d1
 bne.w @resolve
 moveq #1,d0
@resolve:
 move.w d0,-(sp)
 jsr (AA_VerticalActor).l
 tst.w (sp)+
 beq.w @done
 btst #3,obStatus(a1)
 bne.w @done
 ; S1's previous-platform flag otherwise suppresses terrain reacquisition.
 bset #1,obStatus(a1)
 clr.b $41(a1)
@done:rts

CTTZ_Obj2A8:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 move.b #16,obWidth(a0)
 move.b #24,obHeight(a0)
 move.b #$11,obColType(a0)
 move.l #-$10000,$18(a0)
@update:
 addq.b #4,$38(a0)
 moveq #0,d2
 move.b $38(a0),d2
 bsr.w CTTZ_CalcSine
 neg.w d1
 ext.l d1
 add.l d1,d1
 move.l d1,$34(a0)
 add.l d1,obY(a0)
 tst.b $3C(a0)
 bne.w @attack
 move.l $18(a0),d0
 add.l d0,obX(a0)
 move.w obX(a0),d0
 sub.w $20(a0),d0
 addi.w #128,d0
 cmpi.w #256,d0
 bls.w @walk
 neg.l $18(a0)
 bchg #0,obRender(a0)
@walk:
 lea (CTTZ_Data8A207C).l,a2
 move.w #CTTZ_Frame_2A8_6,d5
 bsr.w CTTZ_Animate
 addq.b #1,$39(a0)
 bne.w CTTZ_Display
 jsr (FindFreeObj).l
 bne.w CTTZ_Display
 move.l a1,$40(a0)
 move.l #CTTZ_EnemyBoomerang,(a1)
 move.l a0,$40(a1)
 move.w obX(a0),obX(a1)
 move.w obY(a0),obY(a1)
 move.b obRender(a0),obRender(a1)
 move.b #1,$3C(a0)
 clr.b $24(a0)
 clr.b $44(a0)
 bra.w CTTZ_Display
@attack:
 tst.b $44(a0)
 bne.w @wait
 lea (CTTZ_Data8A2048).l,a2
 move.w #CTTZ_Frame_2A8_0,d5
 bsr.w CTTZ_Animate
 cmpi.b #$FF,d6
 bne.w CTTZ_Display
 move.b #1,$44(a0)
 clr.b $24(a0)
 bra.w CTTZ_Display
@wait:
 cmpi.b #1,$44(a0)
 bne.w @close
 movea.l $40(a0),a1
 tst.l (a1)
 beq.w @returned
 cmpi.b #$40,$38(a1)
 bne.w CTTZ_Display
 move.b #1,$3A(a1)
@returned:
 move.b #2,$44(a0)
 clr.b $24(a0)
@close:
 lea (CTTZ_Data8A2060).l,a2
 move.w #CTTZ_Frame_2A8_3,d5
 bsr.w CTTZ_Animate
 cmpi.b #$FF,d6
 bne.w CTTZ_Display
 clr.b $3C(a0)
 clr.b $44(a0)
 clr.b $24(a0)
 clr.l $40(a0)
 bra.w CTTZ_Display
CTTZ_EnemyBoomerang:
 tst.b obRoutine(a0)
 bne.w @update
 move.b obRender(a0),d5
 bsr.w CTTZ_Init
 andi.b #1,d5
 or.b d5,obRender(a0)
 move.b #24,obWidth(a0)
 move.b #8,obHeight(a0)
 move.b #$A6,obColType(a0)
 move.b #$40,$38(a0)
 move.b #2,$39(a0)
 btst #0,obRender(a0)
 beq.w @center
 neg.b $39(a0)
@center:
 subi.w #24,$26(a0)
@update:
 movea.l $40(a0),a1
 cmpi.l #CTTZ_Obj2A8,(a1)
 bne.w CTTZ_Delete
 tst.b $3A(a0)
 bne.w CTTZ_Delete
 move.b $39(a0),d0
 add.b d0,$38(a0)
 moveq #0,d2
 move.b $38(a0),d2
 bsr.w CTTZ_CalcSine
 muls.w #160,d0
 muls.w #48,d1
 asl.l #2,d0
 asl.l #2,d1
 swap d0
 swap d1
 add.w $20(a0),d0
 add.w $26(a0),d1
 move.w d0,obX(a0)
 move.w d1,obY(a0)
 lea (CTTZ_Data8A21A4).l,a2
 move.w #CTTZ_Frame_2AC_0,d5
 bsr.w CTTZ_Animate
 bra.w CTTZ_ChildDisplay

CTTZ_Obj298:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 move.b #8,obWidth(a0)
 move.b #8,obHeight(a0)
 move.b #$0B,obColType(a0)
 move.l #-$8000,$18(a0)
 move.w obX(a0),d0
 cmp.w (v_player+obX).w,d0
 bhs.w @update
 neg.l $18(a0)
 bset #0,obRender(a0)
@update:
 tst.b $3C(a0)
 bne.w @awake
 move.b #CTTZ_Frame_298_0,obFrame(a0)
 move.w obX(a0),d0
 sub.w (v_player+obX).w,d0
 bpl.w @abs
 neg.w d0
@abs:
 cmpi.w #128,d0
 bhs.w CTTZ_Display
 move.b #1,$3C(a0)
 bra.w CTTZ_Display
@awake:
 cmpi.b #1,$3C(a0)
 bne.w @active
 lea (CTTZ_Data8A1778).l,a2
 move.w #CTTZ_Frame_298_0,d5
 bsr.w CTTZ_Animate
 cmpi.b #$FF,d6
 bne.w CTTZ_Display
 move.b #2,$3C(a0)
 clr.b $24(a0)
 bra.w CTTZ_Display
@active:
 tst.b $44(a0)
 bne.w @attack
 addq.b #1,$38(a0)
 cmpi.b #30,$38(a0)
 bne.w @move
 clr.b $38(a0)
 bsr.w CTTZ_SpawnDebris034
@move:
 move.l $18(a0),d0
 add.l d0,obX(a0)
 move.w obX(a0),d0
 sub.w $20(a0),d0
 addi.w #128,d0
 cmpi.w #256,d0
 bls.w @walk
 neg.l $18(a0)
 bchg #0,obRender(a0)
@walk:
 lea (CTTZ_Data8A1796).l,a2
 move.w #CTTZ_Frame_298_5,d5
 bsr.w CTTZ_Animate
 cmpi.b #$FF,d6
 bne.w CTTZ_Display
 move.b #1,$44(a0)
 clr.b $24(a0)
 bra.w CTTZ_Display
@attack:
 lea (CTTZ_Data8A17D0).l,a2
 move.w #CTTZ_Frame_298_9,d5
 bsr.w CTTZ_Animate
 cmpi.b #$FE,d6
 bne.w @end
 jsr (FindFreeObj).l
 bne.w CTTZ_Display
 move.l #CTTZ_Projectile29C,(a1)
 move.w obX(a0),obX(a1)
 move.w obY(a0),obY(a1)
 subq.w #8,obY(a1)
 bra.w CTTZ_Display
@end:
 cmpi.b #$FF,d6
 bne.w CTTZ_Display
 clr.b $44(a0)
 clr.b $24(a0)
 bra.w CTTZ_Display

CTTZ_Projectile29C:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 move.b #8,obWidth(a0)
 move.b #8,obHeight(a0)
 move.l #-$58000,$34(a0)
@update:
 addq.b #1,$38(a0)
 cmpi.b #10,$38(a0)
 bne.w @move
 clr.b $38(a0)
 bsr.w CTTZ_SpawnStationaryDebris034
@move:
 addi.l #$3800,$34(a0)
 move.l $34(a0),d0
 add.l d0,obY(a0)
 moveq #0,d0
 move.b $39(a0),d0
 addq.b #1,$39(a0)
 lsr.w #1,d0
 andi.w #1,d0
 addi.w #CTTZ_Frame_29C_0,d0
 move.b d0,obFrame(a0)
 bsr.w CTTZ_ProjectileContact
 tst.w d6
 bne.w CTTZ_ImpactExplosion
 move.w obY(a0),d0
 cmp.w $26(a0),d0
 bhs.w CTTZ_Delete
 bra.w CTTZ_ChildDisplay
CTTZ_SpawnDebris034:
 jsr (FindFreeObj).l
 bne.w @done
 move.l #CTTZ_Debris034,(a1)
 move.w obX(a0),obX(a1)
 move.w obY(a0),obY(a1)
 move.l #$8000,$18(a1)
 tst.l $18(a0)
 bmi.w @done
 neg.l $18(a1)
@done:rts
CTTZ_SpawnStationaryDebris034:
 jsr (FindFreeObj).l
 bne.w @done
 move.l #CTTZ_Debris034,(a1)
 move.w obX(a0),obX(a1)
 move.w obY(a0),obY(a1)
@done:rts
CTTZ_Debris034:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 move.b #8,obActWid(a0)
@update:
 bsr.w CTTZ_Move
 lea (CTTZ_Anim034).l,a2
 move.w #CTTZ_Frame_034_0,d5
 bsr.w CTTZ_Animate
 cmpi.b #$FF,d6
 beq.w CTTZ_Delete
 bra.w CTTZ_ChildDisplay
CTTZ_Anim034:dc.b 10,0,10,1,$80,$FF,1,1
 even
CTTZ_ProjectileContact:
 moveq #0,d6
 lea (v_player).w,a1
 tst.w (v_cttz_effects+8).w
 bne.w @partner
 bsr.w @actor
@partner:
 btst #0,(v_playermode+1).w
 beq.w @done
 tst.w (v_cttz_effects+10).w
 bne.w @done
 lea (v_tails).w,a1
 bsr.w @actor
@done:rts
@actor:
 cmpi.b #4,obRoutine(a1)
 bhs.w @doneActor
 bsr.w CTTZ_Touch
 bcc.w @doneActor
 move.l a0,-(sp)
 movea.l a1,a0
 movea.l (sp),a1
 move.l d6,-(sp)
 jsr (React_ChkHurt).l
 move.l (sp)+,d6
 movea.l (sp)+,a0
 moveq #1,d6
@doneActor:rts
CTTZ_ImpactExplosion:
 move.l #ExplosionItem,(a0)
 clr.b obRoutine(a0)
 clr.b obColType(a0)
 jmp (ExplosionItem).l

CTTZ_Obj2B0:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 move.b #$27,obColType(a0)
 move.b #CTTZ_Frame_2B0_0,obFrame(a0)
@update:
 tst.l $40(a0)
 bne.w @facing
 jsr (FindFreeObj).l
 bne.w @facing
 move.l a1,$40(a0)
 move.l #CTTZ_TurretTracker,(a1)
 move.l a0,$40(a1)
 move.w obX(a0),obX(a1)
 move.w obY(a0),obY(a1)
@facing:
 bclr #0,obRender(a0)
 move.w obX(a0),d0
 cmp.w (v_player+obX).w,d0
 bhs.w @state
 bset #0,obRender(a0)
@state:
 tst.b $3C(a0)
 bne.w @active
 movea.l $40(a0),a1
 cmpa.l #0,a1
 beq.w CTTZ_Display
 tst.b $3C(a1)
 beq.w CTTZ_Display
 move.b #1,$3C(a0)
 bra.w CTTZ_Display
@active:
 cmpi.b #2,$3C(a0)
 beq.w @cooldown
 lea (CTTZ_Data8A0DA0).l,a2
 move.w #CTTZ_Frame_2B0_0,d5
 bsr.w CTTZ_Animate
 moveq #0,d0
 move.b obFrame(a0),d0
 subi.w #CTTZ_Frame_2B0_0,d0
 lea (CTTZ_TurretPoses).l,a1
 move.b (a1,d0.w),obFrame(a0)
 cmpi.b #$FF,d6
 bne.w @fire
 moveq #1,d5
 bsr.w CTTZ_TurretVolley
 bra.w CTTZ_Display
@fire:
 cmpi.b #$FE,d6
 bne.w CTTZ_Display
 moveq #0,d5
 bsr.w CTTZ_TurretVolley
 move.b #2,$3C(a0)
 move.w #120,$2E(a0)
 bra.w CTTZ_Display
@cooldown:
 subq.w #1,$2E(a0)
 bne.w CTTZ_Display
 clr.b $3C(a0)
 bra.w CTTZ_Display
CTTZ_TurretPoses:dc.b CTTZ_Frame_2B0_0,CTTZ_Frame_2B0_2,CTTZ_Frame_2B0_3,CTTZ_Frame_2B0_1
 even
CTTZ_TurretTracker:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 move.b #8,obWidth(a0)
 move.b #8,obHeight(a0)
 move.b #CTTZ_Frame_2B4_0,obFrame(a0)
@update:
 movea.l $40(a0),a2
 cmpi.l #CTTZ_Obj2B0,(a2)
 bne.w CTTZ_Delete
 tst.b $3C(a0)
 bne.w @locked
 move.w (v_player+obX).w,d0
 cmp.w obX(a0),d0
 blo.w @left
 addq.w #4,obX(a0)
 bra.w @y
@left:subq.w #4,obX(a0)
@y:
 move.w (v_player+obY).w,d0
 cmp.w obY(a0),d0
 blo.w @up
 addq.w #4,obY(a0)
 bra.w @contact
@up:subq.w #4,obY(a0)
@contact:
 lea (v_player).w,a1
 bsr.w CTTZ_Touch
 bcc.w CTTZ_ChildDisplay
 move.b #1,$3C(a0)
 move.b #CTTZ_Frame_2B4_1,obFrame(a0)
@locked:
 move.w (v_player+obX).w,obX(a0)
 move.w (v_player+obY).w,obY(a0)
 bra.w CTTZ_ChildDisplay
CTTZ_TurretVolley:
 movem.l d5-d6,-(sp)
 moveq #2,d6
@loop:
 jsr (FindFreeObj).l
 bne.w @next
 move.l #CTTZ_TurretMissile,(a1)
 move.b d5,obSubtype(a1)
 move.w obX(a0),obX(a1)
 move.w obY(a0),obY(a1)
 tst.w d5
 beq.w @second
 subq.w #8,obY(a1)
 tst.w d6
 bne.w @one
 addi.w #16,obY(a1)
 addq.w #8,obX(a1)
 bra.w @next
@one:
 subq.w #8,obX(a1)
 cmpi.w #1,d6
 bne.w @next
 addi.w #16,obX(a1)
 bra.w @next
@second:
 tst.w d6
 beq.w @next
 addq.w #8,obY(a1)
 subq.w #8,obX(a1)
 cmpi.w #1,d6
 bne.w @next
 subi.w #16,obY(a1)
 addi.w #16,obX(a1)
@next:dbf d6,@loop
 movem.l (sp)+,d5-d6
 rts

CTTZ_TurretMissile:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 move.b #4,obWidth(a0)
 move.b #4,obHeight(a0)
 move.b #16,obActWid(a0)
 move.b #CTTZ_Frame_2B8_0,obFrame(a0)
@update:
 tst.b $3C(a0)
 bne.w @coast
 bsr.w CTTZ_PlayerOctant
 tst.b obSubtype(a0)
 bne.w @dominant
 move.l #$4000,d0
 move.w (v_player+obX).w,d1
 cmp.w obX(a0),d1
 bhs.w @x
 neg.l d0
@x:add.l d0,$18(a0)
 move.l #$4000,d0
 move.w (v_player+obY).w,d1
 cmp.w obY(a0),d1
 bhs.w @y
 neg.l d0
@y:add.l d0,$34(a0)
 bra.w @clamp
@dominant:
 move.l #$4000,d0
 btst #2,d4
 bne.w @vertical
 btst #0,d4
 beq.w @positiveX
 neg.l d0
@positiveX:add.l d0,$18(a0)
 bra.w @clamp
@vertical:
 btst #1,d4
 beq.w @positiveY
 neg.l d0
@positiveY:add.l d0,$34(a0)
@clamp:
 move.l $18(a0),d0
 bsr.w CTTZ_ClampFour
 move.l d0,$18(a0)
 move.l $34(a0),d0
 bsr.w CTTZ_ClampFour
 move.l d0,$34(a0)
 bsr.w CTTZ_Move
 move.w (v_player+obX).w,d0
 sub.w obX(a0),d0
 move.w (v_player+obY).w,d2
 sub.w obY(a0),d2
 move.w $18(a0),d1
 move.w $34(a0),d3
 muls.w d0,d1
 muls.w d2,d3
 add.l d1,d3
 bpl.w @animate
 move.b #1,$3C(a0)
 bra.w @animate
@coast:
 bsr.w CTTZ_Move
 ; Source031C stops its pose clock after overshoot. Source0318 keeps the
 ; directional clock, using velocity; correct its stale-ROM-A0 read here.
 tst.b obSubtype(a0)
 bne.w @contact
 move.w $18(a0),d2
 move.w $34(a0),d3
 bsr.w CTTZ_DeltaOctant
 bra.w @animateOctant
@animate:
 bsr.w CTTZ_PlayerOctant
@animateOctant:
 add.w d4,d4
 add.w d4,d4
 lea (CTTZ_MissileAnimations).l,a1
 movea.l (a1,d4.w),a2
 move.w #CTTZ_Frame_2BC_0,d5
 bsr.w CTTZ_Animate
@contact:
 bsr.w CTTZ_ProjectileContact
 tst.w d6
 bne.w CTTZ_ImpactExplosion
 if Hybrid32X
 jsr (Mars_QueueCTTZObject).l
 else
 jsr (DisplaySprite).l
 endc
 bra.w CTTZ_UnloadCurrent
CTTZ_ClampFour:
 cmpi.l #$40000,d0
 ble.w @negative
 move.l #$40000,d0
@negative:
 cmpi.l #-$40000,d0
 bge.w @done
 move.l #-$40000,d0
@done:rts
CTTZ_PlayerOctant:
 moveq #0,d4
 move.w (v_player+obX).w,d2
 sub.w obX(a0),d2
 bcc.w @y
 bset #0,d4
 neg.w d2
@y:
 move.w (v_player+obY).w,d3
 sub.w obY(a0),d3
 bcc.w @dominant
 bset #1,d4
 neg.w d3
@dominant:
 cmp.w d2,d3
 bls.w @done
 bset #2,d4
@done:rts
CTTZ_MissileAnimations:
 dc.l CTTZ_Data8A140C,CTTZ_Data8A1424,CTTZ_Data8A1444,CTTZ_Data8A142C
 dc.l CTTZ_Data8A1414,CTTZ_Data8A141C,CTTZ_Data8A143C,CTTZ_Data8A1434
CTTZ_UnloadCurrent:
 bsr.w CTTZ_SourceBounds
 move.w obX(a0),d0
 sub.w d1,d0
 cmp.w d2,d0
 bhi.w CTTZ_Delete
 move.w obY(a0),d0
 sub.w d3,d0
 cmp.w d4,d0
 bhi.w CTTZ_Delete
 rts

CTTZ_AnyTouch:
 lea (v_player).w,a1
 bsr.w CTTZ_Touch
 bcs.w @done
 btst #0,(v_playermode+1).w
 beq.w @no
 lea (v_tails).w,a1
 bra.w CTTZ_Touch
@no:andi #$FE,ccr
@done:rts
CTTZ_Touch:
 cmpa.w #v_player&$FFFF,a1
 bne.w @partner
 tst.w (v_cttz_effects+8).w
 bne.w @no
 bra.w CTTZ_TouchGeometry
@partner:
 tst.w (v_cttz_effects+10).w
 bne.w @no
 bra.w CTTZ_TouchGeometry
@no:andi #$FE,ccr
 rts
CTTZ_TouchGeometry:
 cmpi.b #4,obRoutine(a1)
 bhs.w @no
 moveq #0,d1
 move.b obWidth(a1),d1
 moveq #0,d2
 move.b obWidth(a0),d2
 add.w d2,d1
 move.w obX(a1),d0
 sub.w obX(a0),d0
 bpl.w @x
 neg.w d0
@x:
 cmp.w d1,d0
 bhs.w @no
 moveq #0,d1
 move.b obHeight(a1),d1
 moveq #0,d2
 move.b obHeight(a0),d2
 add.w d2,d1
 move.w obY(a1),d0
 sub.w obY(a0),d0
 bpl.w @y
 neg.w d0
@y:
 cmp.w d1,d0
 rts
@no:andi #$FE,ccr
 rts

; The shared collision caller sees no register or condition-code changes.
; An EC death leaves its original falling core and hazardous four fragments.
CTTZ_OnEnemyBroken:
 move.w sr,-(sp)
 movem.l d0-d7/a0-a6,-(sp)
 cmpi.l #CTTZ_Obj0EC,(a1)
 bne.w @done
 movea.l a1,a2
 jsr (FindFreeObj).l
 bne.w @done
 move.l #CTTZ_DeathCore17C,(a1)
 move.w obX(a2),obX(a1)
 move.w obY(a2),obY(a1)
@done:
 movem.l (sp)+,d0-d7/a0-a6
 move.w (sp)+,ccr
 rts
CTTZ_DeathCore17C:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 move.b #CTTZ_Frame_17C_0,obFrame(a0)
 move.b #16,obActWid(a0)
@update:
 addi.l #$3800,$34(a0)
 move.l $34(a0),d0
 add.l d0,obY(a0)
 moveq #16,d0
 bsr.w CTTZ_FloorClamp
 tst.w d1
 bgt.w CTTZ_ChildDisplay
 move.l d7,-(sp)
 moveq #3,d7
@piece:
 jsr (FindFreeObj).l
 bne.w @next
 move.l #CTTZ_DeathFragment180,(a1)
 move.w obX(a0),obX(a1)
 move.w obY(a0),obY(a1)
 move.w d7,d0
 lsl.w #3,d0
 lea (CTTZ_DeathVelocities).l,a2
 move.l (a2,d0.w),$18(a1)
 move.l 4(a2,d0.w),$34(a1)
@next:dbf d7,@piece
 move.l (sp)+,d7
 jsr (FindFreeObj).l
 bne.w CTTZ_Delete
 move.l #CTTZ_Projectile010,(a1)
 move.w obX(a0),obX(a1)
 move.w obY(a0),obY(a1)
 move.l #$8000,$18(a1)
 bra.w CTTZ_Delete
CTTZ_DeathVelocities:
 dc.l $10000,-$70000,$20000,-$60000,-$10000,-$60000,-$20000,-$70000
CTTZ_DeathFragment180:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w CTTZ_Init
 move.b #8,obWidth(a0)
 move.b #8,obHeight(a0)
 move.b #16,obActWid(a0)
@update:
 addi.l #$3800,$34(a0)
 bsr.w CTTZ_Move
 moveq #0,d0
 move.b $38(a0),d0
 addq.b #1,$38(a0)
 andi.w #1,d0
 addi.w #CTTZ_Frame_180_0,d0
 move.b d0,obFrame(a0)
 bsr.w CTTZ_ProjectileContact
 moveq #8,d0
 bsr.w CTTZ_FloorClamp
 tst.w d1
 bgt.w CTTZ_ChildDisplay
 move.l #CTTZ_Projectile010,(a0)
 clr.b obRoutine(a0)
 clr.l $18(a0)
 clr.l $34(a0)
 clr.b $24(a0)
 jmp (CTTZ_Projectile010).l

CTTZ_SpawnRideBurst:
 jsr (FindFreeObj).l
 bne.w @done
 move.l #ExplosionItem,(a1)
 move.w obX(a0),obX(a1)
 add.w d5,obX(a1)
 move.w obY(a0),obY(a1)
@done:rts

CTTZ_DeltaOctant:
 moveq #0,d4
 tst.w d2
 bpl.w @y
 bset #0,d4
 neg.w d2
@y:
 tst.w d3
 bpl.w @dominant
 bset #1,d4
 neg.w d3
@dominant:
 cmp.w d2,d3
 bls.w @done
 bset #2,d4
@done:rts

; Source sub_89B6A6 + sub_88F980(mode3): choose the smaller overlap,
; with horizontal resolution on ties. S3K standing ownership is only set
; by a vertical contact and only our own previous ownership is detached.
CTTZ_FullContacts:
 clr.b $3F(a0)
 lea (v_player).w,a1
 bsr.w CTTZ_FullActor
 btst #0,(v_playermode+1).w
 beq.w @result
 tst.b (v_tails+$33).w
 bne.w @result
 lea (v_tails).w,a1
 bsr.w CTTZ_FullActor
@result:
 tst.b $3F(a0)
 beq.w @no
 ori #1,ccr
 rts
@no:andi #$FE,ccr
 rts
CTTZ_FullActor:
 cmpi.b #4,obRoutine(a1)
 bhs.w CTTZ_DetachActor
 tst.w (v_debuguse).w
 bne.w CTTZ_DetachActor
 cmpa.w #v_player&$FFFF,a1
 bne.w @partner
 tst.w (v_cttz_effects+8).w
 bne.w CTTZ_DetachActor
 bra.w @rectangle
@partner:
 tst.w (v_cttz_effects+10).w
 bne.w CTTZ_DetachActor
@rectangle:
 move.w obX(a1),d0
 sub.w obX(a0),d0
 move.w d0,d2
 bpl.w @absX
 neg.w d2
@absX:
 moveq #0,d1
 move.b obWidth(a0),d1
 moveq #0,d3
 move.b obWidth(a1),d3
 add.w d3,d1
 cmp.w d1,d2
 bhs.w CTTZ_DetachActor
 move.w d1,d3
 sub.w d2,d3
 move.w obY(a1),d4
 sub.w obY(a0),d4
 move.w d4,d6
 bpl.w @absY
 neg.w d6
@absY:
 moveq #0,d5
 move.b obHeight(a0),d5
 moveq #0,d2
 move.b obHeight(a1),d2
 add.w d2,d5
 cmp.w d5,d6
 bhs.w CTTZ_DetachActor
 sub.w d6,d5
 cmp.w d3,d5
 blo.w @vertical
 ; Source horizontal response stops X motion without changing Y motion.
 move.w obX(a0),d2
 tst.w d0
 ble.w @left
 add.w d1,d2
 bra.w @x
@left:sub.w d1,d2
@x:
 move.w d2,obX(a1)
 clr.w obVelX(a1)
 clr.w obInertia(a1)
 bsr.w CTTZ_DetachActor
 move.b #1,$3F(a0)
 rts
@vertical:
 btst #1,obStatus(a1)
 beq.w @verticalFace
 tst.w obVelY(a1)
 bmi.w CTTZ_DetachActor
@verticalFace:
 ; Transfer the primary's S1 solid-object state when landing on another
 ; object. The actor's new owner must not remain in the old carry path.
 cmpa.w #v_player&$FFFF,a1
 bne.w @face
 btst #3,obStatus(a1)
 beq.w @face
 move.b obDelayAni(a0),d0
 cmp.b $41(a1),d0
 beq.w @face
 moveq #0,d0
 move.b $41(a1),d0
 cmpi.w #object_count,d0
 bhs.w @face
 mulu.w #object_size,d0
 addi.l #v_objspace&$FFFFFF,d0
 movea.l d0,a2
 bclr #3,obStatus(a2)
 clr.b obSolid(a2)
@face:
 moveq #0,d1
 move.b obHeight(a0),d1
 moveq #0,d2
 move.b obHeight(a1),d2
 add.w d2,d1
 move.w obY(a0),d2
 tst.w d4
 bgt.w @below
 sub.w d1,d2
 bra.w @y
@below:add.w d1,d2
@y:
 addq.w #1,d2
 move.w d2,obY(a1)
 clr.w obVelY(a1)
 move.w obVelX(a1),obInertia(a1)
 btst #1,obStatus(a1)
 beq.w @standing
 move.l a0,-(sp)
 movea.l a1,a0
 jsr (Sonic_ResetOnFloor).l
 movea.l (sp)+,a0
@standing:
 clr.b obAngle(a1)
 bclr #1,obStatus(a1)
 bset #3,obStatus(a1)
 move.b obDelayAni(a0),$41(a1)
 move.b #1,$3F(a0)
 rts
CTTZ_DetachActor:
 btst #3,obStatus(a1)
 beq.w @done
 move.b obDelayAni(a0),d0
 cmp.b $41(a1),d0
 bne.w @done
 bclr #3,obStatus(a1)
 bset #1,obStatus(a1)
 clr.b $41(a1)
@done:rts
