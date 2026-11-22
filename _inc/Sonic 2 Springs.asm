; Shared Sonic2 spring contact/launch. Original Chaotix poses and vectors stay
; in their resident banks. The twelve-tick visual animation never gates contact.
; A0=spring; A1=actor; D2/D3=signed8.8 launch vector. All registers preserved;
; carry=launch. No caller may run generic solidity after this routine.
Spring2_Actor:
 movem.l d0-d7/a0-a6,-(sp)
 bsr.w Spring2_ActorGameplay
 movem.l (sp)+,d0-d7/a0-a6
 rts
Spring2_ActorFull:
 movem.l d0-d7/a0-a6,-(sp)
 bsr.w Spring2_ActorGameplayFull
 movem.l (sp)+,d0-d7/a0-a6
 rts

; Gameplay callers own their scratch registers. Preserve the launch vectors,
; spring pointer and executor D7; public native-test entries above preserve all.
Spring2_ActorGameplay:
 ; Conservative S2 broad phase, including its forty-pixel grounded aid.
 ; Existing riding/pushing state must always reach the original solver so it
 ; can carry/detach/clear flags, even when the actor has moved far away.
 moveq #$78,d0
 and.b obStatus(a0),d0
 bne.w Spring2A_fullContact
 move.w obX(a1),d0
 sub.w obX(a0),d0
 addi.w #40,d0
 cmpi.w #80,d0
 bhi.w Spring2A_outside
 moveq #0,d1
 move.b obHeight(a1),d1
 addi.w #48,d1
 move.w obY(a1),d0
 sub.w obY(a0),d0
 add.w d1,d0
 add.w d1,d1
 cmp.w d1,d0
 bhi.w Spring2A_outside
Spring2A_fullContact:
Spring2_ActorGameplayFull:
 cmpi.b #4,obRoutine(a1)
 bhs.w Spring2A_fastNone
 tst.b $33(a1)
 bne.w Spring2A_fastNone
 tst.w (v_debuguse).w
 bne.w Spring2A_fastNone
 movem.l d2-d3/d7/a0,-(sp)
 moveq #0,d0
 move.b obActWid(a0),d0
 move.w d0,-(sp)
 moveq #3,d6
 cmpa.w #v_tails&$FFFF,a1
 bne.w Spring2A_actorReady
 moveq #4,d6
Spring2A_actorReady:
 ; The resident art uses a wider display-culling radius than S2's physical
 ; spring head. Restore that radius before any display/queue operation.
 move.b #16,obActWid(a0)
 tst.w d3
 bne.w Spring2A_widthReady
 move.b #8,obActWid(a0)
Spring2A_widthReady:
 move.w d2,-(sp)
 move.w d3,-(sp)
 move.w obRender(a0),-(sp)
 tst.w d2
 beq.w Spring2A_vertical
 tst.w d3
 beq.w Spring2A_horizontal
 ; S2 diagonal spring uses its exact signed28-sample slope, not a rectangle.
 bclr #0,obRender(a0)
 tst.w d2
 bpl.w Spring2A_diagFacing
 bset #0,obRender(a0)
Spring2A_diagFacing:
 lea (Spring2_SlopeUp).l,a2
 tst.w d3
 bmi.w Spring2A_diagData
 lea (Spring2_SlopeDown).l,a2
Spring2A_diagData:
 move.w #$1B,d1
 move.w #$10,d2
 move.w #$10,d3
 move.w obX(a0),d4
 bsr.w Spring2_SlopedSolid_SingleCharacter
 move.w (sp)+,obRender(a0)
 move.w (sp)+,d3
 move.w (sp)+,d2
 tst.w d3
 bpl.w Spring2A_diagonalDown
 btst d6,obStatus(a0)
 beq.w Spring2A_none
 ; Source ascending diagonal only launches from its high-facing twelve pixels.
 move.w obX(a0),d0
 tst.w d2
 bmi.w Spring2A_upLeft
 subq.w #4,d0
 cmp.w obX(a1),d0
 bhs.w Spring2A_none
 bra.w Spring2A_diagonalLaunch
Spring2A_upLeft:
 addq.w #4,d0
 cmp.w obX(a1),d0
 blo.w Spring2A_none
 bra.w Spring2A_diagonalLaunch
Spring2A_diagonalDown:
 cmpi.w #-2,d4
 bne.w Spring2A_none
Spring2A_diagonalLaunch:
 tst.w d3
 bpl.w Spring2A_diagBelow
 addq.w #6,obY(a1)
 bra.w Spring2A_diagX
Spring2A_diagBelow:
 subq.w #6,obY(a1)
Spring2A_diagX:
 tst.w d2
 bmi.w Spring2A_diagLeft
 subq.w #6,obX(a1)
 bra.w Spring2A_bothVelocity
Spring2A_diagLeft:
 addq.w #6,obX(a1)
Spring2A_bothVelocity:
 move.w d2,obVelX(a1)
 move.w d3,obVelY(a1)
 bclr #0,obStatus(a1)
 tst.w d2
 bpl.w Spring2A_verticalLaunch
 bset #0,obStatus(a1)
 bra.w Spring2A_verticalLaunch
Spring2A_horizontal:
 move.w #$13,d1
 move.w #$E,d2
 move.w #$F,d3
 move.w obX(a0),d4
 bsr.w Spring2_SolidObject_Always_SingleCharacter
 move.w (sp)+,obRender(a0)
 move.w (sp)+,d3
 move.w (sp)+,d2
 cmpi.w #1,d4
 beq.w Spring2A_horizontalSide
 ; Obj41 loc18BC6 catches grounded runners on the forty-pixel launch face.
 ; Only this anticipatory aid waits for the visual animation; actual side
 ; contact above stays active for both players throughout the animation.
 tst.w $32(a0)
 bne.w Spring2A_none
 btst #1,obStatus(a1)
 bne.w Spring2A_none
 move.w obInertia(a1),d0
 tst.w d2
 bpl.w Spring2A_runningFace
 neg.w d0
Spring2A_runningFace:
 tst.w d0
 bmi.w Spring2A_none
 move.w obY(a1),d0
 sub.w obY(a0),d0
 addi.w #24,d0
 cmpi.w #48,d0
 bhs.w Spring2A_none
 move.w obX(a1),d0
 sub.w obX(a0),d0
 tst.w d2
 bpl.w Spring2A_nearRight
 neg.w d0
 subq.w #1,d0
Spring2A_nearRight:
 cmpi.w #40,d0
 bhs.w Spring2A_none
Spring2A_horizontalSide:
 move.w obX(a1),d0
 sub.w obX(a0),d0
 tst.w d2
 bmi.w Spring2A_horizontalLeft
 tst.w d0
 bmi.w Spring2A_none
 subq.w #8,obX(a1)
 bclr #0,obStatus(a1)
 bra.w Spring2A_horizontalLaunch
Spring2A_horizontalLeft:
 tst.w d0
 bpl.w Spring2A_none
 addq.w #8,obX(a1)
 bset #0,obStatus(a1)
Spring2A_horizontalLaunch:
 move.w d2,obVelX(a1)
 move.w d2,obInertia(a1)
 move.w #15,$42(a1)
 btst #2,obStatus(a1)
 bne.w Spring2A_horizontalPose
 move.b #id_Walk,obAnim(a1)
Spring2A_horizontalPose:
 bclr #5,obStatus(a1)
 move.w d6,d0
 addq.w #2,d0
 bclr d0,obStatus(a0)
 bra.w Spring2A_launched
Spring2A_vertical:
 move.w #$1B,d1
 move.w #8,d2
 move.w #$10,d3
 move.w obX(a0),d4
 bsr.w Spring2_SolidObject_Always_SingleCharacter
 move.w (sp)+,obRender(a0)
 move.w (sp)+,d3
 move.w (sp)+,d2
 tst.w d3
 bpl.w Spring2A_down
 btst d6,obStatus(a0)
 beq.w Spring2A_none
 addq.w #8,obY(a1)
 bra.w Spring2A_verticalVelocity
Spring2A_down:
 cmpi.w #-2,d4
 bne.w Spring2A_none
 subq.w #8,obY(a1)
Spring2A_verticalVelocity:
 move.w d3,obVelY(a1)
Spring2A_verticalLaunch:
 bset #1,obStatus(a1)
 bclr #3,obStatus(a1)
 bclr d6,obStatus(a0)
 clr.b $41(a1)
 move.b #2,obRoutine(a1)
 tst.w d3
 bpl.w Spring2A_launched
 move.b #id_Spring,obAnim(a1)
Spring2A_launched:
 jsr (Player_EndSpindash).l
 clr.b $40(a1)
 move.w #12,$32(a0)
 sfx sfx_Spring,0,0,0
 move.w (sp)+,d0
 move.b d0,obActWid(a0)
 movem.l (sp)+,d2-d3/d7/a0
 ori #1,ccr
 rts
Spring2A_none:
 move.w (sp)+,d0
 move.b d0,obActWid(a0)
 movem.l (sp)+,d2-d3/d7/a0
 andi #$FE,ccr
 rts
Spring2A_outside:
Spring2A_fastNone:
 andi #$FE,ccr
 rts

; All twenty-four original Chaotix variants, shared by the five art wrappers.
Spring2_Update:
 movem.l d0-d3/a1-a2,-(sp)
 tst.w $32(a0)
 beq.w @contact
 subq.w #1,$32(a0)
@contact:
 moveq #0,d0
 move.w $36(a0),d0
 cmpi.w #23,d0
 bls.w @type
 moveq #0,d0
@type:
 add.w d0,d0
 lea (SSZ_SpringX).l,a2
 move.w (a2,d0.w),d2
 lea (SSZ_SpringY).l,a2
 move.w (a2,d0.w),d3
 lea (v_player).w,a1
 bsr.w Spring2_ActorGameplay
 btst #0,(v_playermode+1).w
 beq.w @frame
 lea (v_tails).w,a1
 bsr.w Spring2_ActorGameplay
@frame:
 clr.b obFrame(a0)
 tst.w $32(a0)
 beq.w @done
 move.b #1,obFrame(a0)
 cmpi.w #4,$32(a0)
 bhi.w @done
 move.b #2,obFrame(a0)
@done:
 movem.l (sp)+,d0-d3/a1-a2
 rts

; Native springs/bumpers retain spring_pow at34; these public entries process
; both players exactly once, without the old approximate Tails-only rectangle.
Spring2_Up:
 moveq #0,d2
 move.w spring_pow(a0),d3
 bra.w Spring2_Cardinal
Spring2_Down:
 moveq #0,d2
 move.w spring_pow(a0),d3
 neg.w d3
 bra.w Spring2_Cardinal
Spring2_Horizontal:
 move.w spring_pow(a0),d2
 moveq #0,d3
 btst #0,obStatus(a0)
 bne.w Spring2_Cardinal
 neg.w d2
Spring2_Cardinal:
 clr.w -(sp)
 lea (v_player).w,a1
 bsr.w Spring2_ActorGameplay
 bcc.w @partner
 move.w #1,(sp)
@partner:
 btst #0,(v_playermode+1).w
 beq.w @result
 lea (v_tails).w,a1
 bsr.w Spring2_ActorGameplay
 bcc.w @result
 move.w #1,(sp)
@result:
 tst.w (sp)+
 beq.w @done
 addq.b #2,obRoutine(a0)
@done:rts

; Source RideObject_SetRide adapted only for S3K74-byte slot indexing and
; engine floor-reset; A1 stays explicit for both leader orders and solo Tails.
Spring2_SetRide:
 btst #3,obStatus(a1)
 beq.w @new
 moveq #0,d0
 move.b $41(a1),d0
 mulu.w #object_size,d0
 addi.l #v_objspace&$FFFFFF,d0
 movea.l d0,a3
 bclr d6,obStatus(a3)
 cmpa.w #v_player&$FFFF,a1
 bne.w @new
 clr.b obSolid(a3)
@new:
 moveq #0,d0
 move.w a0,d0
 subi.w #v_objspace&$FFFF,d0
 divu.w #object_size,d0
 andi.w #$7F,d0
 move.b d0,$41(a1)
 clr.b obAngle(a1)
 clr.w obVelY(a1)
 move.w obVelX(a1),obInertia(a1)
 btst #1,obStatus(a1)
 beq.w @ground
 move.l a0,-(sp)
 movea.l a1,a0
 jsr (Sonic_ResetOnFloor).l
 movea.l (sp)+,a0
@ground:
 bset #3,obStatus(a1)
 bclr #1,obStatus(a1)
 bset d6,obStatus(a0)
 rts

Spring2_SlopeUp:
 dc.b $10,$10,$10,$10,$10,$10,$10,$10,$10,$10,$10,$10,$E,$C,$A,8
 dc.b 6,4,2,0,$FE,$FC,$FC,$FC,$FC,$FC,$FC,$FC
Spring2_SlopeDown:
 dc.b $F4,$F0,$F0,$F0,$F0,$F0,$F0,$F0,$F0,$F0,$F0,$F0,$F2,$F4,$F6,$F8
 dc.b $FA,$FC,$FE,0,2,4,4,4,4,4,4,4
 even
 include "_inc/Sonic 2 Spring Collision.asm"
