; Marina Madness original mechanics, S3K74-byte objects and resident32X art.
 include "32x/generated/mm-object-ids.asm"
MM_ShipX: equ v_mm_motion
MM_ShipY: equ v_mm_motion+2
MM_ShipX2: equ v_mm_motion+4
MM_ShipY2: equ v_mm_motion+6
MM_MovedRooms: equ v_mm_motion+8
MM_StageFlags: equ v_mm_motion+9
MM_RenderX: equ v_mm_motion+12
MM_RenderY: equ v_mm_motion+14
MM_SourceBoundsValid: equ v_mm_motion+$21
MM_SourceBounds: equ v_mm_motion+$22
MM_SourceCamera: equ v_mm_motion+$2A
MM_Init:
 jsr (AA_Init).l
 move.l #Map_MMObjects,obMap(a0)
 rts
MM_QueueStageSprite: macro
 if Hybrid32X
 jsr (Mars_QueueMMObject).l
 else
 jsr (DisplaySprite).l
 endc
 endm
MM_Display:
 MM_QueueStageSprite
 bra.w MM_Unload
MM_DisplayCurrent:
 MM_QueueStageSprite
 bra.w MM_UnloadCurrent
MM_DisplayOuter:
 MM_QueueStageSprite
 bra.w MM_UnloadOuter

; Original sub_8B1786/sub_89B844/CheckObjOnScreen use inclusive point
; rectangles, not the bitmap visible flag. Preserve their word arithmetic
; and clamping even at unsigned coordinate wrap.
MM_SetSpawnBounds:
 tst.b (MM_SourceBoundsValid).w
 beq.s @rebuild
 move.w (v_screenposx).w,d0
 swap d0
 move.w (v_screenposy).w,d0
 cmp.l (MM_SourceCamera).w,d0
 bne.s @rebuild
 movem.w (MM_SourceBounds).w,d1-d4
 rts
@rebuild:
 move.w (v_screenposx).w,(MM_SourceCamera).w
 move.w (v_screenposy).w,(MM_SourceCamera+2).w
 move.b #1,(MM_SourceBoundsValid).w
 move.w (v_screenposx).w,d1
 addi.w #160,d1
 move.w d1,d2
 addi.w #320,d2
 subi.w #320,d1
 bcc.s @left
 moveq #0,d1
@left:
 sub.w d1,d2
 move.w (v_screenposy).w,d3
 addi.w #112,d3
 move.w d3,d4
 addi.w #224,d4
 subi.w #224,d3
 bcc.s @top
 moveq #0,d3
@top:
 sub.w d3,d4
 movem.w d1-d4,(MM_SourceBounds).w
 rts
MM_Unload:
 bsr.w MM_SetSpawnBounds
 move.w $34(a0),d0
 sub.w d1,d0
 cmp.w d2,d0
 bhi.s MM_CheckCurrentPoint
 move.w $36(a0),d0
 sub.w d3,d0
 cmp.w d4,d0
 bls.s MM_KeepSourceObject
 bra.s MM_CheckCurrentPoint
MM_UnloadCurrent:
 bsr.w MM_SetSpawnBounds
 bra.s MM_CheckCurrentPoint
MM_UnloadOuter:
 bsr.w MM_SetSpawnBounds
 add.w d1,d2
 addi.w #160,d2
 subi.w #320,d1
 bcc.s @left
 moveq #0,d1
@left:
 sub.w d1,d2
 add.w d3,d4
 addi.w #112,d4
 subi.w #224,d3
 bcc.s @top
 moveq #0,d3
@top:
 sub.w d3,d4
MM_CheckCurrentPoint:
 move.w obX(a0),d0
 sub.w d1,d0
 cmp.w d2,d0
 bhi.w MM_Delete
 move.w obY(a0),d0
 sub.w d3,d0
 cmp.w d4,d0
 bhi.w MM_Delete
MM_KeepSourceObject:
 rts
MM_ShouldSpawnPlacement:
 ; a0 points at the six-byte editor placement. Preserve loader scan state.
 movem.l d1-d5,-(sp)
 bsr.w MM_SetSpawnBounds
 move.w (a0),d0
 sub.w d1,d0
 cmp.w d2,d0
 bhi.s @outside
 move.w 2(a0),d0
 andi.w #$1FFF,d0
 sub.w d3,d0
 cmp.w d4,d0
 bhi.s @outside
 moveq #0,d0
 bra.s @done
@outside:
 moveq #1,d0
@done:
 movem.l (sp)+,d1-d5
 rts
MM_ChildDisplay:
 if Hybrid32X
 jmp (Mars_QueueMMObject).l
 else
 jmp (DisplaySprite).l
 endc
MM_Delete:
 jmp (SSZ_Delete).l
MM_Solid:
 jmp (SSZ_Solid).l
MM_FaceRight:
 bclr #0,obRender(a0)
 tst.w obVelX(a0)
 bmi.s @done
 bset #0,obRender(a0)
@done:rts
; Original bridge layout1..5 aliases are deliberately retained in MM bank.
MM_Obj140: equ AA_Obj140

; Straight flyers, not patrol replacements: source origin/current unload rule.
MM_Obj0E0:
 tst.b obRoutine(a0)
 bne.s @move
 bsr.w MM_Init
 move.b #8,obWidth(a0)
 move.b #8,obHeight(a0)
 move.b #$0B,obColType(a0)
 move.w #$200,obVelX(a0)
 move.w (v_player+obX).w,d0
 cmp.w obX(a0),d0
 bhs.s @facing
 neg.w obVelX(a0)
@facing:bsr.w MM_FaceRight
@move:
 jsr (SpeedToPos).l
 move.w $30(a0),d0
 addq.w #1,$30(a0)
 ; floor(counter/5) mod4 equals the original20tick animation for every
 ; unsigned16bit counter, including wrap. The reciprocal is exact.
 mulu.w #$CCCD,d0
 swap d0
 lsr.w #2,d0
 andi.w #3,d0
 addi.w #MM_Frame_0E0_0,d0
 move.b d0,obFrame(a0)
 bra.w MM_Display
MM_Obj1DC:
 tst.b obRoutine(a0)
 bne.s @move
 bsr.w MM_Init
 move.b #8,obWidth(a0)
 move.b #8,obHeight(a0)
 move.b #$0B,obColType(a0)
 move.w #$300,obVelX(a0)
 move.w (v_player+obX).w,d0
 cmp.w obX(a0),d0
 bhs.s @facing
 neg.w obVelX(a0)
@facing:bsr.w MM_FaceRight
@move:
 jsr (SpeedToPos).l
 move.w $30(a0),d0
 addq.w #1,$30(a0)
 lsr.w #1,d0
 andi.w #3,d0
 lea MM_FlyPoses(pc),a1
 move.b (a1,d0.w),obFrame(a0)
 bra.w MM_Display
MM_FlyPoses: dc.b MM_Frame_1DC_0,MM_Frame_1DC_1,MM_Frame_1DC_2,MM_Frame_1DC_1
 even

; The source1B0 patroller stops for255ticks when firing, initial cooldown511,
; subsequent cooldown1023. Projectile speed is half the patrol velocity.
MM_Obj1B0:
 tst.b obRoutine(a0)
 bne.s @update
 bsr.w MM_Init
 move.b #16,obWidth(a0)
 move.b #16,obHeight(a0)
 move.b #6,obColType(a0)
 move.w #$200,obVelX(a0)
 move.w #$1FF,$38(a0)
@update:
 tst.w $38(a0)
 beq.s @state
 subq.w #1,$38(a0)
@state:
 tst.b $3C(a0)
 bne.w @shooting
 jsr (SpeedToPos).l
 move.w obX(a0),d0
 sub.w $34(a0),d0
 addi.w #128,d0
 cmpi.w #256,d0
 bls.s @patrol
 neg.w obVelX(a0)
@patrol:
 bsr.w MM_FaceRight
 move.w $30(a0),d0
 addq.w #1,$30(a0)
 lsr.w #1,d0
 andi.w #1,d0
 addi.w #MM_Frame_1B0_2,d0
 move.b d0,obFrame(a0)
 tst.w $38(a0)
 bne.w MM_DisplayCurrent
 move.w (v_player+obX).w,d0
 sub.w obX(a0),d0
 addi.w #31,d0
 cmpi.w #63,d0
 bhs.w MM_DisplayCurrent
 move.b #1,$3C(a0)
 move.w #255,$3A(a0)
 move.w #$3FF,$38(a0)
 bra.w MM_DisplayCurrent
@shooting:
 cmpi.w #255,$3A(a0)
 bne.s @animation
 jsr (FindFreeObj).l
 bne.s @animation
 move.l #MM_Projectile1C0,(a1)
 move.w obX(a0),obX(a1)
 move.w obY(a0),obY(a1)
 move.w obVelX(a0),d0
 asr.w #1,d0
 move.w d0,obVelX(a1)
@animation:
 move.w $30(a0),d0
 addq.w #1,$30(a0)
 lsr.w #1,d0
 andi.w #1,d0
 addi.w #MM_Frame_1B0_0,d0
 move.b d0,obFrame(a0)
 subq.w #1,$3A(a0)
 bne.w MM_DisplayCurrent
 clr.b $3C(a0)
 bra.w MM_DisplayCurrent

;1BC wakes within64px, rises20px over80ticks, patrols240, then descends.
MM_Obj1BC:
 tst.b obRoutine(a0)
 bne.s @update
 bsr.w MM_Init
 move.b #24,obWidth(a0)
 move.b #24,obHeight(a0)
 move.b #$0F,obColType(a0)
 move.w #80,$32(a0)
 move.w #240,$38(a0)
@update:
 move.b $3C(a0),d0
 beq.w @idle
 cmpi.b #1,d0
 beq.w @rise
 cmpi.b #2,d0
 beq.w @patrol
 addi.l #$4000,obY(a0)
 subq.w #1,$32(a0)
 bne.w MM_DisplayCurrent
 clr.b $3C(a0)
 move.w #80,$32(a0)
 bra.w MM_DisplayCurrent
@idle:
 moveq #0,d0
 move.w $30(a0),d0
 addq.w #1,$30(a0)
 divu.w #48,d0
 swap d0
 lsr.w #3,d0
 lea MM_WakePoses(pc),a1
 move.b (a1,d0.w),obFrame(a0)
 move.w (v_player+obX).w,d0
 sub.w obX(a0),d0
 addi.w #63,d0
 cmpi.w #127,d0
 bhs.w MM_DisplayCurrent
 move.w #$200,obVelX(a0)
 move.w (v_player+obX).w,d0
 cmp.w obX(a0),d0
 bhs.s @facing
 neg.w obVelX(a0)
@facing:bsr.w MM_FaceRight
 move.b #1,$3C(a0)
 bra.w MM_DisplayCurrent
@rise:
 subi.l #$4000,obY(a0)
 subq.w #1,$32(a0)
 bne.w MM_DisplayCurrent
 move.w #80,$32(a0)
 move.b #2,$3C(a0)
 bra.w MM_DisplayCurrent
@patrol:
 jsr (SpeedToPos).l
 move.w obX(a0),d0
 sub.w $34(a0),d0
 addi.w #128,d0
 cmpi.w #256,d0
 bls.s @animate
 neg.w obVelX(a0)
@animate:bsr.w MM_FaceRight
 move.w $30(a0),d0
 addq.w #1,$30(a0)
 lsr.w #1,d0
 andi.w #1,d0
 addi.w #MM_Frame_1BC_3,d0
 move.b d0,obFrame(a0)
 subq.w #1,$38(a0)
 bne.w MM_DisplayCurrent
 move.w #240,$38(a0)
 move.b #3,$3C(a0)
 bra.w MM_DisplayCurrent
MM_WakePoses: dc.b MM_Frame_1BC_0,MM_Frame_1BC_1,MM_Frame_1BC_2,MM_Frame_1BC_2,MM_Frame_1BC_1,MM_Frame_1BC_0
 even

MM_Obj278:
 tst.b obRoutine(a0)
 bne.s @move
 bsr.w MM_Init
 move.b #16,obWidth(a0)
 move.b #16,obHeight(a0)
 move.b #6,obColType(a0)
 move.w #-$100,obVelY(a0)
 tst.b obSubtype(a0)
 beq.s @move
 bset #0,obRender(a0)
@move:
 jsr (SpeedToPos).l
 move.w obY(a0),d0
 sub.w $36(a0),d0
 addi.w #64,d0
 cmpi.w #128,d0
 bls.s @animate
 neg.w obVelY(a0)
 bchg #1,obRender(a0)
@animate:
 move.w $30(a0),d0
 addq.w #1,$30(a0)
 lsr.w #2,d0
 andi.w #1,d0
 addi.w #MM_Frame_278_0,d0
 move.b d0,obFrame(a0)
 bra.w MM_DisplayCurrent
MM_Obj27C:
 tst.b obRoutine(a0)
 bne.s @move
 bsr.w MM_Init
 move.b #16,obWidth(a0)
 move.b #16,obHeight(a0)
 move.b #6,obColType(a0)
 move.w #-$100,obVelX(a0)
 tst.b obSubtype(a0)
 beq.s @move
 bset #1,obRender(a0)
@move:
 jsr (SpeedToPos).l
 move.w obX(a0),d0
 sub.w $34(a0),d0
 addi.w #64,d0
 cmpi.w #128,d0
 bls.s @animate
 neg.w obVelX(a0)
 bchg #0,obRender(a0)
@animate:
 move.w $30(a0),d0
 addq.w #1,$30(a0)
 lsr.w #2,d0
 andi.w #1,d0
 addi.w #MM_Frame_27C_0,d0
 move.b d0,obFrame(a0)
 bra.w MM_DisplayCurrent
; Bouncing1C0 ball retains full16.16 vertical rebound precision.
MM_Projectile1C0:
 tst.b obRoutine(a0)
 bne.s @move
 bsr.w MM_Init
 move.b #16,obWidth(a0)
 move.b #16,obHeight(a0)
 move.b #16,obActWid(a0)
 move.b #MM_Frame_1C0_0,obFrame(a0)
 clr.l $38(a0)
 move.w obVelX(a0),d0
 ext.l d0
 asl.l #8,d0
 move.l d0,$3C(a0)
@move:
 addi.l #$3800,$38(a0)
 move.l $38(a0),d0
 add.l d0,obY(a0)
 move.l $3C(a0),d0
 add.l d0,obX(a0)
 jsr (ObjFloorDist).l
 tst.w d1
 bgt.s @damage
 add.w d1,obY(a0)
 addq.b #1,$30(a0)
 move.l $38(a0),d0
 neg.l d0
 move.l d0,d1
 asr.l #2,d1
 sub.l d1,d0
 move.l d0,$38(a0)
 cmpi.b #3,$30(a0)
 bne.s @damage
 move.l #MM_Blast1B4,(a0)
 clr.b obRoutine(a0)
@damage:
 lea (v_player).w,a1
 bsr.w MM_HurtActor
 bsr.w MM_QueueVisible
 tst.b obRender(a0)
 bpl.w MM_Delete
 rts
MM_Blast1B4:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w MM_Init
 clr.w $30(a0)
 move.b #32,obWidth(a0)
 move.b #16,obHeight(a0)
 move.b #32,obActWid(a0)
 move.l d7,-(sp)
 moveq #5,d7
@child:
 jsr (FindFreeObj).l
 bne.s @next
 move.l #MM_BlastSpark,(a1)
 move.w obX(a0),obX(a1)
 move.w obY(a0),obY(a1)
 move.w d7,d0
 lsl.w #2,d0
 lea MM_SparkVelocities(pc),a2
 move.w (a2,d0.w),obVelX(a1)
 move.w 2(a2,d0.w),obVelY(a1)
@next:
 dbf d7,@child
 move.l (sp)+,d7
 sfx sfx_Bomb,0,0,0
@update:
 move.w $30(a0),d0
 cmpi.w #15,d0
 bhs.w MM_Delete
 addq.w #1,$30(a0)
 move.b #MM_Frame_1B4_0,obFrame(a0)
 cmpi.w #5,d0
 blo.s @hurt
 move.b #MM_Frame_1B4_1,obFrame(a0)
 cmpi.w #13,d0
 blo.s @hurt
 move.b #MM_Frame_1B4_2,obFrame(a0)
@hurt:
 bsr.w MM_HurtBoth
 bra.w MM_ChildDisplay
MM_BlastSpark:
 tst.b obRoutine(a0)
 bne.s @move
 bsr.w MM_Init
 move.b #16,obActWid(a0)
@move:
 move.w obVelX(a0),d0
 add.w d0,obX(a0)
 move.w obVelY(a0),d0
 add.w d0,obY(a0)
 move.w $30(a0),d0
 cmpi.w #15,d0
 bhs.w MM_Delete
 addq.w #1,$30(a0)
 move.b #MM_Frame_Spark_0,obFrame(a0)
 cmpi.w #5,d0
 blo.w MM_ChildDisplay
 move.b #MM_Frame_Spark_1,obFrame(a0)
 cmpi.w #13,d0
 blo.w MM_ChildDisplay
 move.b #MM_Frame_Spark_2,obFrame(a0)
 bra.w MM_ChildDisplay
MM_SparkVelocities: dc.w 8,1,12,-8,1,-8,-4,-4,-8,-2,-2,-8
MM_QueueVisible:
 if Hybrid32X
 jmp (Mars_QueueMMObject).l
 else
 jmp (DisplaySprite).l
 endc
MM_HurtBoth:
 lea (v_player).w,a1
 bsr.w MM_HurtActor
 btst #0,(v_playermode+1).w
 beq.s @done
 lea (v_tails).w,a1
 bra.w MM_HurtActor
@done:rts
MM_HurtActor:
 cmpi.b #4,obRoutine(a1)
 bhs.w @done
 moveq #0,d0
 move.b obWidth(a0),d0
 moveq #0,d1
 move.b obWidth(a1),d1
 add.w d1,d0
 move.w obX(a1),d1
 sub.w obX(a0),d1
 add.w d0,d1
 add.w d0,d0
 cmp.w d0,d1
 bhs.w @done
 moveq #0,d0
 move.b obHeight(a0),d0
 moveq #0,d1
 move.b obHeight(a1),d1
 add.w d1,d0
 move.w obY(a1),d1
 sub.w obY(a0),d1
 add.w d0,d1
 add.w d0,d0
 cmp.w d0,d1
 bhs.w @done
 move.l a0,-(sp)
 movea.l a1,a0
 movea.l (sp),a1
 jsr (React_ChkHurt).l
 movea.l (sp)+,a0
@done:rts

; Exact MM15C inverse-scale gate and its source directional child.
MM_Obj15C:
 tst.b obRoutine(a0)
 bne.s @update
 bsr.w MM_Init
 move.b #16,obWidth(a0)
 move.b #48,obHeight(a0)
@update:
 tst.l $40(a0)
 bne.s @buttonReady
 moveq #0,d0
 move.b obSubtype(a0),d0
 lsl.w #3,d0
 lea MM_GateButtons(pc),a2
 adda.w d0,a2
 bsr.w MM_SpawnButton
@buttonReady:
 tst.b $3A(a0)
 beq.s @solid
 tst.b $3C(a0)
 bne.s @opening
 move.b #1,$3C(a0)
 jsr (SSZ_DetachBoth).l
@opening:
 cmpi.w #7,$30(a0)
 bhs.s @draw
 addq.w #1,$30(a0)
 bra.s @draw
@solid:
 addi.w #48,obY(a0)
 bsr.w MM_Solid
 subi.w #48,obY(a0)
@draw:
 move.w $30(a0),d0
 addi.w #MM_Frame_15C_0,d0
 move.b d0,obFrame(a0)
 bra.w MM_DisplayOuter
MM_SpawnButton:
 jsr (FindFreeObj).l
 bne.s @done
 move.l #MM_Button,(a1)
 move.w (a2),obX(a1)
 move.w 2(a2),obY(a1)
 move.b 5(a2),obSubtype(a1)
 move.l a0,$40(a1)
 move.l a1,$40(a0)
@done:rts

MM_Button:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w MM_Init
        move.b #16,obWidth(a0)
        move.b #6,obHeight(a0)
        move.b obSubtype(a0),d0
        andi.b #3,d0
        cmpi.b #2,d0
        blo.w @update
        move.b #6,obWidth(a0)
        move.b #16,obHeight(a0)
@update:
        movea.l $40(a0),a2
        cmpi.l #MM_Obj15C,(a2)
        bne.w MM_Delete
@valid:
        tst.b $3C(a0)
        bne.w @draw
        lea (v_player).w,a1
        bsr.w @actor
        btst #0,(v_playermode+1).w
        beq.w @draw
        lea (v_tails).w,a1
        bsr.w @actor
@draw:
        moveq #0,d0
        move.b obSubtype(a0),d0
        add.w d0,d0
        addi.w #MM_Frame_148_0,d0
        add.b $3C(a0),d0
        move.b d0,obFrame(a0)
        bsr.w MM_Solid
        bra.w MM_ChildDisplay
@actor:
        jsr (SSZ_CaptureContact).l
        bcc.w @done
        move.w obX(a1),d2
        sub.w obX(a0),d2
        move.w obY(a1),d3
        sub.w obY(a0),d3
        move.w d2,d0
        bpl.w @xabs
        neg.w d0
@xabs:
        move.w d3,d1
        bpl.w @yabs
        neg.w d1
@yabs:
        move.b obSubtype(a0),d4
        andi.w #3,d4
        cmpi.w #2,d4
        bhs.w @horizontal
        cmp.w d0,d1
        bls.w @done
        tst.w d4
        bne.w @bottom
        tst.w d3
        bpl.w @done
        bra.w @press
@bottom:
        tst.w d3
        bmi.w @done
        bra.w @press
@horizontal:
        cmp.w d0,d1
        bhi.w @done
        cmpi.w #2,d4
        bne.w @left
        tst.w d2
        bmi.w @done
        bra.w @press
@left:
        tst.w d2
        bpl.w @done
@press:
        move.b #1,$3C(a0)
        movea.l $40(a0),a2
        move.b #1,$3A(a2)
        sfx sfx_Switch,0,0,0
@done:
        rts


MMSpring:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w MM_Init
        move.l #Map_MMSpring,obMap(a0)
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
        out_of_range MM_Delete
        rts


MM_Exit: equ SSZ_Obj274

; Invisible hull contacts retain the source vertical-only face test. Shapes
; with half-width >127 are intentionally unsigned radii, never signed bytes.
MM_Obj220:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w MM_Init
 jsr (AA_StandingSlot).l
 moveq #0,d0
 move.b obSubtype(a0),d0
 add.w d0,d0
 lea (MM_Sizes220).l,a1
 move.w (a1,d0.w),d0
 move.b d0,obHeight(a0)
 lsr.w #8,d0
 move.b d0,obWidth(a0)
@update:
 move.w (MM_ShipX).w,d0
 move.w d0,d1
 sub.w $2E(a0),d1
 move.w d0,$2E(a0)
 move.w d1,$30(a0)
 add.w $34(a0),d0
 move.w d0,obX(a0)
 move.w (MM_ShipY).w,d0
 add.w $36(a0),d0
 move.w d0,obY(a0)
 bsr.w MM_HullContacts
 moveq #0,d1
 move.b obWidth(a0),d1
 move.w obX(a0),d0
 sub.w (v_screenposx).w,d0
 add.w d1,d0
 bmi.w MM_Delete
 add.w d1,d1
 addi.w #320,d1
 cmp.w d1,d0
 bhi.w MM_Delete
 moveq #0,d1
 move.b obHeight(a0),d1
 move.w obY(a0),d0
 sub.w (v_screenposy).w,d0
 add.w d1,d0
 bmi.w MM_Delete
 add.w d1,d1
 addi.w #224,d1
 cmp.w d1,d0
 bhi.w MM_Delete
 rts

MM_Obj254:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w MM_Init
 jsr (AA_StandingSlot).l
 moveq #0,d0
 move.b obSubtype(a0),d0
 add.w d0,d0
 lea (MM_Sizes254).l,a1
 move.w (a1,d0.w),d0
 move.b d0,obHeight(a0)
 lsr.w #8,d0
 move.b d0,obWidth(a0)
 moveq #0,d0
 move.b obSubtype(a0),d0
 mulu.w #6,d0
 lea (MM_HullActions).l,a1
 adda.w d0,a1
 move.l a1,$40(a0)
 move.w (a1),d0
 moveq #1,d1
 lsl.b d0,d1
 move.b d1,$38(a0)
@update:
 tst.b $3C(a0)
 bne.s @position
 move.b (MM_MovedRooms).w,d0
 and.b $38(a0),d0
 beq.s @position
 movea.l $40(a0),a1
 move.b #1,$3C(a0)
 move.w 2(a1),d0
 add.w d0,$34(a0)
 move.w 4(a1),d0
 add.w d0,$36(a0)
@position:
 move.w $34(a0),d0
 add.w (MM_ShipX).w,d0
 move.w d0,obX(a0)
 move.w $36(a0),d0
 add.w (MM_ShipY).w,d0
 move.w d0,obY(a0)
 clr.w $30(a0)
 bra.w MM_HullContacts
MM_HullContacts:
 clr.b $3F(a0)
 tst.l (v_mm_effects+8).w
 bne.s @captured
 lea (v_player).w,a1
 bsr.w MM_HullActor
 btst #0,(v_playermode+1).w
 beq.s @done
 lea (v_tails).w,a1
 bra.w MM_HullActor
@captured:
 ; Source carried actors have sprite_flags bit5, so the original collision
 ; entry returns before changing their position or standing ownership.
 tst.w (v_mm_effects+8).w
 bne.s @partner
 lea (v_player).w,a1
 bsr.w MM_HullActor
@partner:
 btst #0,(v_playermode+1).w
 beq.s @done
 tst.w (v_mm_effects+10).w
 bne.s @done
 lea (v_tails).w,a1
 bra.w MM_HullActor
@done:rts
MM_HullActor:
 clr.b $3F(a0)
 cmpi.b #4,obRoutine(a1)
 bhs.w @leave
 tst.w obVelY(a1)
 bmi.w @leave
 tst.w (v_debuguse).w
 bne.w @leave
 ; Ships are long, shallow and spread vertically. Reject the vertical
 ; interval first while retaining both inclusive edges of the source box.
 moveq #0,d0
 move.b obHeight(a1),d0
 moveq #0,d2
 move.b obHeight(a0),d2
 add.w d2,d0
 move.w d0,d3
 move.w obY(a1),d1
 sub.w obY(a0),d1
 add.w d0,d1
 add.w d0,d0
 cmp.w d0,d1
 bhi.w @leave
 moveq #0,d0
 move.b obWidth(a1),d0
 moveq #0,d2
 move.b obWidth(a0),d2
 add.w d2,d0
 move.w obX(a1),d1
 sub.w obX(a0),d1
 add.w d0,d1
 add.w d0,d0
 cmp.w d0,d1
 bhi.w @leave
 cmpa.w #v_player&$FFFF,a1
 bne.s @face
 btst #3,obStatus(a1)
 beq.s @face
 move.b obDelayAni(a0),d1
 cmp.b $41(a1),d1
 beq.s @face
 moveq #0,d1
 move.b $41(a1),d1
 mulu.w #object_size,d1
 addi.l #v_objspace&$FFFFFF,d1
 movea.l d1,a2
 bclr #3,obStatus(a2)
 clr.b obSolid(a2)
@face:
 move.w d3,d0
 move.w obY(a0),d1
 cmp.w obY(a1),d1
 bge.s @above
 neg.w d0
@above:
 sub.w d0,d1
 addq.w #1,d1
 move.w d1,obY(a1)
 clr.w obVelY(a1)
 move.w obVelX(a1),obInertia(a1)
 btst #1,obStatus(a1)
 beq.s @grounded
 move.l a0,-(sp)
 movea.l a1,a0
 jsr (Sonic_ResetOnFloor).l
 movea.l (sp)+,a0
@grounded:
 clr.b obAngle(a1)
 bclr #1,obStatus(a1)
 bset #3,obStatus(a1)
 move.b obDelayAni(a0),$41(a1)
 move.b #1,$3F(a0)
 move.w $30(a0),d0
 add.w d0,obX(a1)
 addq.w #2,obY(a1)
 rts
@leave:
 move.b obDelayAni(a0),d0
 cmp.b $41(a1),d0
 bne.s @done
 bclr #3,obStatus(a1)
@done:rts

; Original pool0 hulls exist independently of the camera. Preserve native
; placement identities so ordinary regional loading cannot duplicate them.
MM_LoadPersistentHulls:
 cmpi.b #id_MM,(v_zone).w
 bne.w @done
 movem.l d0-d7/a0-a6,-(sp)
 jsr (MM_GetObjectList).l
 if Hybrid32X
 jsr (Mars_MapA0).l
 endc
 lea (v_objstate).w,a2
 moveq #1,d2
@scan:
 cmpi.w #$FFFF,(a0)
 beq.s @restore
 move.b 4(a0),d0
 andi.w #$7F,d0
 cmpi.b #$6D,d0
 bne.s @next
 jsr (OPL_MakeItem).l
 tst.w d0
 bne.s @next
 bset #7,2(a2,d2.w)
 move.b d2,obRespawnNo(a1)
 lea 2(a2,d2.w),a3
 move.w a3,respawn_addr(a1)
 addq.w #1,d2
 bra.s @scan
@next:
 addq.w #6,a0
 addq.w #1,d2
 bra.s @scan
@restore:
 movem.l (sp)+,d0-d7/a0-a6
@done:rts

Map_MMObjects:
 rept MM_Frame_Count
 dc.w @empty-Map_MMObjects
 endr
@empty:dc.b 0
 even
Map_MMSpring:
 rept 6
 dc.w @empty-Map_MMSpring
 endr
@empty:dc.b 0
 even
 include "_inc/MM Object Data.asm"

MM_TripCameraActive: equ v_mm_motion+$20
MM_TripCameraX: equ v_mm_scenery+8
MM_TripCameraY: equ v_mm_scenery+10
MM_Obj234:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w MM_Init
 move.b #16,obWidth(a0)
 move.b #6,obHeight(a0)
 jsr (AA_StandingSlot).l
 bsr.w MM_TripDefinition
 move.w 6(a2),$42(a0)
 move.w 8(a2),$44(a0)
 move.w 10(a2),$3A(a0)
 move.b #MM_Frame_234_0,obFrame(a0)
@update:
 moveq #0,d0
 move.b $3C(a0),d0
 add.w d0,d0
 lea @states(pc),a1
 move.w (a1,d0.w),d0
 jmp (a1,d0.w)
@states:
 dc.w @claim-@states,@settle-@states,@contact-@states
 dc.w @pull-@states,@waitCamera-@states,@prepare-@states
 dc.w @travel-@states,@commit-@states,@done-@states
@claim:
 bsr.w MM_TripPosition
 moveq #0,d0
 move.b obSubtype(a0),d0
 lsr.w #1,d0
 btst d0,(MM_MovedRooms).w
 bne.w @done
 btst #4,(MM_StageFlags).w
 bne.w MM_ChildDisplay
 bset #4,(MM_StageFlags).w
 move.b #1,$3C(a0)
 bra.w MM_ChildDisplay
@settle:
 bsr.w MM_TripPosition
 moveq #0,d2
 lea (MM_ScriptX).w,a1
 bsr.w MM_EaseScript
 lea (MM_ScriptY).w,a1
 bsr.w MM_EaseScript
 tst.w d2
 bne.w MM_ChildDisplay
 clr.l (MM_ScriptState).w
 clr.l (MM_ScriptX).w
 clr.l (MM_ScriptY).w
 move.b #2,$3C(a0)
 bra.w MM_ChildDisplay
@contact:
 bsr.w MM_TripPosition
 clr.b $3F(a0)
 lea (v_player).w,a1
 jsr (AA_VerticalActor).l
 tst.b $3F(a0)
 bne.s @capture
 btst #0,(v_playermode+1).w
 beq.w MM_ChildDisplay
 lea (v_tails).w,a1
 jsr (AA_VerticalActor).l
 tst.b $3F(a0)
 beq.w MM_ChildDisplay
@capture:
 move.w a1,$38(a0)
 move.w a0,(v_mm_effects+8).w
 move.b #1,$3F(a0)
 btst #0,(v_playermode+1).w
 beq.s @solo
 move.w a0,(v_mm_effects+10).w
 move.b #3,$3F(a0)
 ; Source partner pull is128updates of a fixed16.16 delta.
 lea (v_tails).w,a2
 cmpa.w a2,a1
 bne.s @other
 lea (v_player).w,a2
@other:
 move.w a2,$40(a0)
 move.l obX(a1),d0
 sub.l obX(a2),d0
 asr.l #7,d0
 ; OriginXY is no longer read after capture. Reuse it rather than the
 ; S3K collision/status fields at$28..$2B.
 move.l d0,$34(a0)
 move.l obY(a1),d0
 sub.l obY(a2),d0
 asr.l #7,d0
 ; Keep subtype$2C and respawn identity$47 intact. The free private
 ; words$32/$48 retain the full16.16 partner-Y delta without aliasing them.
 move.w d0,$48(a0)
 swap d0
 move.w d0,$32(a0)
 move.w #128,$30(a0)
 bra.s @captured
@solo:
 clr.w $30(a0)
@captured:
 move.b #MM_Frame_234_1,obFrame(a0)
 move.b #3,$3C(a0)
 sfx sfx_Switch,0,0,0
 bra.w MM_ChildDisplay
@pull:
 movea.w $38(a0),a1
 bsr.w MM_TripPlaceActor
 tst.w $30(a0)
 beq.s @pullDone
 movea.w $40(a0),a1
 move.l $34(a0),d0
 add.l d0,obX(a1)
 move.w $32(a0),d0
 swap d0
 move.w $48(a0),d0
 add.l d0,obY(a1)
 clr.w obVelX(a1)
 clr.w obVelY(a1)
 subq.w #1,$30(a0)
 bne.w MM_ChildDisplay
@pullDone:
 move.b #4,$3C(a0)
 bra.w MM_ChildDisplay
@prepare:
 ; Literal source clamp preparation: adjust the manual camera one pixel
 ; opposite any portion of the signed destination outside the level bounds.
 moveq #0,d2
 move.w $42(a0),d0
 beq.s @prepY
 bmi.s @left
 cmp.w (v_limitright2).w,d0
 blt.s @prepY
 subq.w #1,(MM_TripCameraX).w
 subq.w #1,$42(a0)
 moveq #1,d2
 bra.s @prepY
@left:
 cmp.w (v_limitleft2).w,d0
 bge.s @prepY
 addq.w #1,(MM_TripCameraX).w
 addq.w #1,$42(a0)
 moveq #1,d2
@prepY:
 move.w $44(a0),d0
 beq.s @prepDone
 bmi.s @top
 cmp.w (v_limitbtm2).w,d0
 blt.s @prepDone
 subq.w #1,(MM_TripCameraY).w
 subq.w #1,$44(a0)
 moveq #1,d2
 bra.s @prepDone
@top:
 cmp.w (v_limittop2).w,d0
 bge.s @prepDone
 addq.w #1,(MM_TripCameraY).w
 addq.w #1,$44(a0)
 moveq #1,d2
@prepDone:
 tst.w d2
 bne.s @hold
 bsr.w MM_TripStartTravel
@hold:
 bsr.w MM_TripCarryBoth
 bra.w MM_ChildDisplay
@waitCamera:
 bsr.w MM_TripCarryBoth
 tst.w (v_scrshiftx).w
 bne.w MM_ChildDisplay
 tst.w (v_scrshifty).w
 bne.w MM_ChildDisplay
 move.w (v_screenposx).w,d0
 move.w d0,(MM_TripCameraX).w
 add.w d0,$42(a0)
 move.w (v_screenposy).w,d0
 move.w d0,(MM_TripCameraY).w
 add.w d0,$44(a0)
 ; Keep actors in world coordinates. The still-uncommitted ship cells need
 ; a render-camera offset, not the forward-moving trip target camera.
 move.w (v_bgscreenposx).w,d1
 sub.w (v_screenposx).w,d1
 add.w obX(a0),d1
 move.w d1,(MM_RenderX).w
 move.w (v_bgscreenposy).w,d1
 sub.w (v_screenposy).w,d1
 add.w obY(a0),d1
 move.w d1,(MM_RenderY).w
 move.b #1,(MM_TripCameraActive).w
 bset #1,(MM_StageFlags).w
 bset #2,(MM_StageFlags).w
 move.b #5,$3C(a0)
 bra.w MM_ChildDisplay
@travel:
 move.w obX(a0),d1
 move.w obY(a0),d4
 jsr (SpeedToPos).l
 move.w obX(a0),d0
 sub.w d1,d0
 add.w d0,(MM_TripCameraX).w
 move.w obY(a0),d0
 sub.w d4,d0
 add.w d0,(MM_TripCameraY).w
 bsr.w MM_TripCarryBoth
 subq.w #1,$30(a0)
 bne.w MM_ChildDisplay
 move.b #7,$3C(a0)
 bra.w MM_ChildDisplay
@commit:
 bsr.w MM_TripCarryBoth
 bsr.w MM_CommitTripLayout
 move.w $42(a0),(v_bgscreenposx).w
 move.w $44(a0),(v_bgscreenposy).w
 moveq #0,d0
 move.b obSubtype(a0),d0
 lsr.w #1,d0
 bset d0,(MM_MovedRooms).w
 bsr.w MM_ReleaseTripStanding
 jsr (SSZ_Release).l
 clr.b (MM_TripCameraActive).w
 bclr #1,(MM_StageFlags).w
 bclr #2,(MM_StageFlags).w
 bclr #4,(MM_StageFlags).w
 jsr (MM_OnLayoutCommit).l
 move.b #8,$3C(a0)
@done:
 rts
MM_ReleaseTripStanding:
 ; The completed controller no longer provides a floor. Release only its
 ; standing owners; a passenger may already belong to another solid object.
 lea (v_player).w,a1
 bsr.s @actor
 lea (v_tails).w,a1
@actor:
 move.b obDelayAni(a0),d0
 cmp.b $41(a1),d0
 bne.s @done
 btst #3,obStatus(a1)
 beq.s @done
 bclr #3,obStatus(a1)
 clr.b $41(a1)
 bset #1,obStatus(a1)
@done:
 rts
MM_TripStartTravel:
 ; Source power-of-two interpolation hasduration+1updates.
 move.w $3A(a0),d0
 move.w d0,$30(a0)
 addq.w #1,$30(a0)
 moveq #0,d1
 cmpi.w #256,d0
 beq.s @shift8
 moveq #1,d1
@shift8:
 move.w $42(a0),d0
 sub.w (MM_TripCameraX).w,d0
 tst.w d1
 beq.s @velX
 add.w d0,d0
@velX:move.w d0,obVelX(a0)
 move.w $44(a0),d0
 sub.w (MM_TripCameraY).w,d0
 tst.w d1
 beq.s @velY
 add.w d0,d0
@velY:move.w d0,obVelY(a0)
 move.b #6,$3C(a0)
 rts
MM_TripDefinition:
 moveq #0,d0
 move.b obSubtype(a0),d0
 mulu.w #6,d0
 lea (MM_TripDefs).l,a2
 adda.w d0,a2
 rts
MM_TripPosition:
 move.w $34(a0),d0
 add.w (MM_ShipX2).w,d0
 move.w d0,obX(a0)
 move.w $36(a0),d0
 add.w (MM_ShipY2).w,d0
 move.w d0,obY(a0)
 rts
MM_EaseScript:
 tst.w (a1)
 beq.s @done
 moveq #1,d2
 tst.w (a1)
 bmi.s @negative
 subi.l #$10000,(a1)
 rts
@negative:
 addi.l #$10000,(a1)
@done:rts
MM_TripCarryBoth:
 lea (v_player).w,a1
 bsr.w MM_TripPlaceActor
 btst #1,$3F(a0)
 beq.s @done
 lea (v_tails).w,a1
 bsr.w MM_TripPlaceActor
@done:rts
MM_TripPlaceActor:
 move.w obX(a0),obX(a1)
 moveq #0,d0
 move.b obHeight(a1),d0
 cmpi.b #4,$3C(a0)
 blo.s @heightReady
 addq.w #8,d0
@heightReady:
 move.w obY(a0),d1
 sub.w d0,d1
 move.w d1,obY(a1)
 clr.w obVelX(a1)
 clr.w obVelY(a1)
 clr.w obInertia(a1)
 clr.b obSpinDash(a1)
 rts

; Source room travel edits the secondary BG cell plane in forward row order.
; Native layout row pointers are resolved separately so editor-loaded cells,
; including the17thBGrow, remain authoritative. Overlap keeps source semantics.
MM_CommitTripLayout:
 movem.l d0-d7/a0-a6,-(sp)
 bsr.w MM_TripDefinition
 moveq #0,d4
 move.b 1(a2),d4
 moveq #0,d5
 move.b (a2),d5
 moveq #0,d7
 move.b 3(a2),d7
@row:
 move.w d4,d0
 lsl.w #2,d0
 lea (v_lvllayout+10).w,a1
 movea.w (a1,d0.w),a3
 adda.w d5,a3
 moveq #0,d1
 move.b 5(a2),d1
 ext.w d1
 add.w d4,d1
 lsl.w #2,d1
 movea.w (a1,d1.w),a4
 moveq #0,d1
 move.b 4(a2),d1
 ext.w d1
 add.w d5,d1
 adda.w d1,a4
 moveq #0,d6
 move.b 2(a2),d6
@cell:
 move.b (a3),(a4)+
 clr.b (a3)+
 dbf d6,@cell
 addq.w #1,d4
 dbf d7,@row
 movem.l (sp)+,d0-d7/a0-a6
 rts

; S1 checkpoint adaptation: retain the source movable-room world, including
; its live ship phase. These bytes survive the normal transient RAM clear.
MM_SaveCheckpointState:
 cmpi.b #id_MM,(v_zone).w
 bne.s @done
 move.w (MM_ShipX).w,($FFFFFFC4).w
 move.w (MM_ShipY).w,($FFFFFFC6).w
 move.l (MM_ScriptX).w,($FFFFFE48).w
 move.l (MM_ScriptY).w,($FFFFFE4C).w
 move.w (MM_ScriptState).w,($FFFFFE50).w
 move.w (MM_ScriptIndex).w,($FFFFFE52).w
 move.b (MM_MovedRooms).w,($FFFFFE55).w
 move.w (v_mm_time).w,d0
 move.b d0,($FFFFFE56).w
@done:rts
MM_LoadCheckpointTime:
 cmpi.b #id_MM,(v_zone).w
 bne.s @done
 moveq #0,d0
 move.b ($FFFFFE56).w,d0
 move.w d0,(v_mm_time).w
@done:rts
MM_RestoreCheckpointState:
 movem.l d0-d7/a0-a6,-(sp)
 lea (v_mm_motion).w,a1
 moveq #11,d0
@clear:
 clr.l (a1)+
 dbf d0,@clear
 tst.b (v_lastlamp).w
 beq.w @done
 move.w ($FFFFFFC4).w,(MM_ShipX).w
 move.w ($FFFFFFC4).w,(MM_ShipX2).w
 move.w ($FFFFFFC6).w,(MM_ShipY).w
 move.w ($FFFFFFC6).w,(MM_ShipY2).w
 move.l ($FFFFFE48).w,(MM_ScriptX).w
 move.l ($FFFFFE4C).w,(MM_ScriptY).w
 move.w ($FFFFFE50).w,(MM_ScriptState).w
 move.w ($FFFFFE52).w,(MM_ScriptIndex).w
 move.b ($FFFFFE55).w,(MM_MovedRooms).w
 move.w ($FFFFFE44).w,(v_bgscreenposx).w
 move.w ($FFFFFE46).w,(v_bgscreenposy).w
 ; Current source acts use disjoint room operations; ascending source IDs
 ; are their original progression order and reproduce every saved subset.
 lea -object_size(sp),sp
 movea.l sp,a0
 moveq #0,d6
@rooms:
 btst d6,(MM_MovedRooms).w
 beq.s @next
 move.w d6,d0
 add.w d0,d0
 move.b d0,obSubtype(a0)
 bsr.w MM_CommitTripLayout
@next:
 addq.w #1,d6
 cmpi.w #8,d6
 blo.s @rooms
 lea object_size(sp),sp
@done:
 movem.l (sp)+,d0-d7/a0-a6
 rts
