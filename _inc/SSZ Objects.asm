; Speed Slider objects. Source fixed-point motion uses native 8.8 velocities.
; $30 phase, $32 timer, $34/$36 origin, $38/$3A parameters,
; $3C state, $3D cooldown, $3E/$3F scale/capture, $40 parent/child, $44 origin X.
; All displayed source shapes use the resident original-color 32X bank.
        include "32x/generated/ssz-object-ids.asm"

SSZ_Init:
        move.b #2,obRoutine(a0)
        move.b #$44,obRender(a0)
        moveq #3,d0
        and.b obStatus(a0),d0
        or.b d0,obRender(a0)
        move.l #Map_SSZObjects,obMap(a0)
        move.w #3*$80,obPriority(a0)
        move.b #64,obActWid(a0)
        move.w obX(a0),$34(a0)
        move.w obY(a0),$36(a0)
        move.w #$100,$3E(a0)
        rts

SSZ_Display:
        jsr (DisplaySprite).l
SSZ_Unload:
        cmpa.w (v_bbz_effects+8).w,a0
        beq.w @active
        cmpa.w (v_bbz_effects+10).w,a0
        beq.w @active
        move.w $34(a0),d0
        sub.w (v_screenposx).w,d0
        addi.w #256,d0
        cmpi.w #1024,d0
        bhs.w SSZ_Delete
        move.w $36(a0),d0
        sub.w (v_screenposy).w,d0
        addi.w #384,d0
        cmpi.w #992,d0
        bhs.w SSZ_Delete
@active:
        rts
SSZ_Delete:
        bsr.w SSZ_Release
        jmp (DeleteObject).l

; Shared Sonic 1 solidity includes both playable characters.
SSZ_Solid:
        moveq #0,d1
        move.b obWidth(a0),d1
        addi.w #11,d1
        moveq #0,d2
        move.b obHeight(a0),d2
        move.w d2,d3
        addq.w #1,d3
        move.w obX(a0),d4
        jmp (SolidObject).l

; a1=actor. Carry set for contact with the source object's rectangular bounds.
SSZ_Touch:
        cmpi.b #4,obRoutine(a1)
        bhs.w @no
        moveq #0,d0
        move.b obWidth(a0),d0
        addi.w #9,d0
        move.w obX(a1),d1
        sub.w obX(a0),d1
        add.w d0,d1
        add.w d0,d0
        cmp.w d0,d1
        bhs.w @no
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
        bhs.w @no
        ori #1,ccr
        rts
@no:
        andi #$FE,ccr
        rts
SSZ_AnyTouch:
        lea (v_player).w,a1
        bsr.w SSZ_CaptureContact
        bcs.w @yes
        btst #0,(v_playermode+1).w
        beq.w @no
        lea (v_tails).w,a1
        bsr.w SSZ_CaptureContact
@yes:
        rts
@no:
        andi #$FE,ccr
        rts

SSZ_Standing:
        tst.w obVelY(a1)
        bmi.w @no
        move.w obX(a1),d0
        sub.w obX(a0),d0
        moveq #0,d1
        move.b obWidth(a0),d1
        addq.w #8,d1
        add.w d1,d0
        add.w d1,d1
        cmp.w d1,d0
        bhs.w @no
        move.w obY(a1),d0
        moveq #0,d1
        move.b obHeight(a1),d1
        add.w d1,d0
        sub.w obY(a0),d0
        move.b obHeight(a0),d1
        andi.w #$FF,d1
        add.w d1,d0
        addq.w #8,d0
        cmpi.w #17,d0
        bhs.w @no
        ori #1,ccr
        rts
@no:
        andi #$FE,ccr
        rts
SSZ_AnyStanding:
        lea (v_player).w,a1
        bsr.w SSZ_Standing
        bcs.w @yes
        btst #0,(v_playermode+1).w
        beq.w @no
        lea (v_tails).w,a1
        bsr.w SSZ_Standing
@yes:
        rts
@no:
        andi #$FE,ccr
        rts

; Launch a1 with signed 8.8 d2=X/d3=Y, preserving the original radius/pose.
SSZ_Launch:
        move.w d2,obVelX(a1)
        move.w d2,obInertia(a1)
        move.w d3,obVelY(a1)
        bset #1,obStatus(a1)
        bclr #3,obStatus(a1)
        clr.b obSpinDash(a1)
        move.b #1,$40(a1)
        rts
SSZ_BounceActors:
        tst.b $3D(a0)
        beq.w @test
        subq.b #1,$3D(a0)
        rts
@test:
        movem.l d2-d3,-(sp)
        lea (v_player).w,a1
        bsr.w SSZ_Touch
        bcc.w @partner
        movem.l (sp),d2-d3
        bsr.w SSZ_Launch
        move.b #8,$3D(a0)
@partner:
        btst #0,(v_playermode+1).w
        beq.w @done
        lea (v_tails).w,a1
        bsr.w SSZ_Touch
        bcc.w @done
        movem.l (sp),d2-d3
        bsr.w SSZ_Launch
        move.b #8,$3D(a0)
@done:
        movem.l (sp)+,d2-d3
        tst.b $3D(a0)
        beq.w @exit
        sfx sfx_Bumper,0,0,0
@exit:
        rts

; Shared existing capture fields stop physics without stopping gameplay ticks.
SSZ_Capture:
        clr.b $3F(a0)
        lea (v_player).w,a1
        bsr.w SSZ_CaptureContact
        bcc.w @partner
        bset #0,$3F(a0)
        move.w a0,(v_bbz_effects+8).w
@partner:
        btst #0,(v_playermode+1).w
        beq.w @done
        lea (v_tails).w,a1
        bsr.w SSZ_CaptureContact
        bcc.w @done
        bset #1,$3F(a0)
        move.w a0,(v_bbz_effects+10).w
@done:
        rts
SSZ_CaptureContact:
        bsr.w SSZ_Touch
        bcs.w @done
        bra.w SSZ_Standing
@done:
        rts
SSZ_Carry:
        lea (v_player).w,a1
        btst #0,$3F(a0)
        beq.w @partner
        bsr.w @actor
@partner:
        lea (v_tails).w,a1
        btst #1,$3F(a0)
        beq.w @done
        bsr.w @actor
@done:
        rts
@actor:
        move.w obX(a0),obX(a1)
        moveq #0,d1
        move.b obHeight(a0),d1
        moveq #0,d0
        move.b obHeight(a1),d0
        add.w d0,d1
        addq.w #1,d1
        move.w obY(a0),d0
        sub.w d1,d0
        move.w d0,obY(a1)
        clr.w obVelX(a1)
        clr.w obVelY(a1)
        clr.w obInertia(a1)
        clr.b obSpinDash(a1)
        bclr #1,obStatus(a1)
        rts
SSZ_Release:
        cmpa.w (v_bbz_effects+8).w,a0
        bne.w @partner
        clr.w (v_bbz_effects+8).w
@partner:
        cmpa.w (v_bbz_effects+10).w,a0
        bne.w @done
        clr.w (v_bbz_effects+10).w
@done:
        clr.b $3F(a0)
        rts

; Source solid scenery slab (bank2/frame96), 128 by128.
SSZ_Obj008:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        move.b #SSZ_Frame_008_0,obFrame(a0)
        move.b #64,obWidth(a0)
        move.b #64,obHeight(a0)
@update:
        ; Original arch changes sprite priority on overlap; it is not solid.
        bclr #3,obGfx+1(a0)
        bclr #7,obGfx(a0)
        bsr.w SSZ_AnyTouch
        bcc.w SSZ_Display
        bset #3,obGfx+1(a0)
        bset #7,obGfx(a0)
        bra.w SSZ_Display

SSZ_Obj140:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        move.b #SSZ_Frame_140_0,obFrame(a0)
        move.b #64,obWidth(a0)
        move.b #16,obHeight(a0)
        move.w #60,$32(a0)
@update:
        cmpi.b #2,$3C(a0)
        beq.w SSZ_Unload
        bsr.w SSZ_Solid
        tst.b $3C(a0)
        bne.w @count
        bsr.w SSZ_AnyStanding
        bcc.w SSZ_Display
        move.b #1,$3C(a0)
@count:
        subq.w #1,$32(a0)
        bne.w SSZ_Display
        move.b #2,$3C(a0)
        bsr.w SSZ_DetachBoth
        bsr.w SSZ_BridgePieces
        sfx sfx_Collapse,0,0,0
        bra.w SSZ_Unload

SSZ_BridgePieces:
        movem.l d7/a2,-(sp)
        moveq #3,d7
@piece:
        jsr (FindFreeObj).l
        bne.w @next
        move.l #SSZ_BridgePiece,(a1)
        move.w obX(a0),obX(a1)
        move.w obY(a0),obY(a1)
        move.w d7,d0
        lsl.w #5,d0
        subi.w #48,d0
        add.w d0,obX(a1)
        move.b d7,obSubtype(a1)
        move.w #-$180,obVelY(a1)
@next:
        dbf d7,@piece
        movem.l (sp)+,d7/a2
        rts
SSZ_BridgePiece:
        tst.b obRoutine(a0)
        bne.w @move
        bsr.w SSZ_Init
        ; Renderer crops the intact original shape into its four source pieces.
        moveq #0,d0
        move.b obSubtype(a0),d0
        addi.w #SSZ_Frame_140_1,d0
        move.b d0,obFrame(a0)
        move.b #1,$46(a0)
        move.b #16,obActWid(a0)
@move:
        jsr (ObjectFall).l
        move.w obY(a0),d0
        sub.w (v_screenposy).w,d0
        cmpi.w #320,d0
        bgt.w SSZ_Delete
        bra.w SSZ_Display

; Source controlled bridge and the matching directional pressure switch.
SSZ_Obj144:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        move.b #SSZ_Frame_144_0,obFrame(a0)
        move.b #64,obWidth(a0)
        move.b #16,obHeight(a0)
        moveq #0,d0
        move.b obSubtype(a0),d0
        subi.w #5,d0
        cmpi.w #2,d0
        bhi.w @update
        lsl.w #3,d0
        lea SSZ_BridgeSwitches(pc),a2
        adda.w d0,a2
        jsr (FindFreeObj).l
        bne.w @update
        move.l #SSZ_BridgeSwitch,(a1)
        move.w (a2),obX(a1)
        move.w 2(a2),obY(a1)
        move.b 4(a2),obSubtype(a1)
        move.l a0,$40(a1)
        move.l a1,$40(a0)
@update:
        tst.b $3C(a0)
        bne.w SSZ_Unload
        bsr.w SSZ_Solid
        bra.w SSZ_Display
SSZ_BridgeSwitches:
        dc.w $8F0,$660,0,0
        dc.w $160,$880,1,0
        dc.w $780,$590,2,0
SSZ_BridgeSwitch:
        movea.l $40(a0),a2
        cmpi.l #SSZ_Obj144,(a2)
        bne.w SSZ_Delete
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        move.b #SSZ_Frame_144_1,obFrame(a0)
        move.b #16,obWidth(a0)
        move.b #6,obHeight(a0)
        cmpi.b #2,obSubtype(a0)
        bne.w @update
        move.b #6,obWidth(a0)
        move.b #16,obHeight(a0)
@update:
        tst.b $3C(a2)
        bne.w @draw
        bsr.w SSZ_AnyTouch
        bcc.w @draw
        move.b #1,$3C(a2)
        move.l a0,-(sp)
        movea.l a2,a0
        bsr.w SSZ_DetachBoth
        movea.l (sp)+,a0
        move.b #SSZ_Frame_144_2,obFrame(a0)
        sfx sfx_Switch,0,0,0
@draw:
        bsr.w SSZ_Solid
        bra.w SSZ_Display

; Source short hopper. Halfwave Xmotion and original cosine bobbing.
SSZ_Obj158:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        move.b #6,obColType(a0)
        move.b #8,obWidth(a0)
        move.b #8,obHeight(a0)
        move.w #-$100,obVelX(a0)
        move.b #$40,$30(a0)
        move.b #SSZ_Frame_158_0,obFrame(a0)
        move.w (v_player+obX).w,d0
        cmp.w obX(a0),d0
        bcs.w @update
        neg.w obVelX(a0)
        bset #0,obRender(a0)
@update:
        addq.b #1,$30(a0)
        move.b $30(a0),d0
        jsr (CalcSine).l
        move.w d0,d1
        neg.w d1
        tst.b $3C(a0)
        beq.w @velocity
@small:
        asr.w #2,d1
@velocity:
        move.w d1,obVelY(a0)
        jsr (SpeedToPos).l
        moveq #0,d0
        move.b $30(a0),d0
        cmpi.b #$40,d0
        bne.w @frame
        eori.b #1,$3C(a0)
        neg.w obVelX(a0)
        bchg #0,obRender(a0)
@frame:
        andi.w #$E0,d0
        lsr.w #5,d0
        lea SSZ_HopperPoses(pc),a1
        move.b (a1,d0.w),obFrame(a0)
        tst.b $3C(a0)
        beq.w SSZ_Display
        move.b #SSZ_Frame_158_0,obFrame(a0)
        bra.w SSZ_Display
SSZ_HopperPoses: dc.b SSZ_Frame_158_2,SSZ_Frame_158_1,SSZ_Frame_158_1,SSZ_Frame_158_2,SSZ_Frame_158_2,SSZ_Frame_158_3,SSZ_Frame_158_3,SSZ_Frame_158_2
        even

; Source tiny free-moving bumper: a new random velocity every60 ticks, +/-32px.
SSZ_Obj264:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        move.b #SSZ_Frame_264_0,obFrame(a0)
        move.b #24,obWidth(a0)
        move.b #12,obHeight(a0)
        move.w #60,$32(a0)
@update:
        subq.w #1,$32(a0)
        bne.w @move
        move.w #60,$32(a0)
        jsr (RandomNumber).l
        asr.w #8,d0
        move.w d0,obVelX(a0)
        swap d0
        asr.w #8,d0
        move.w d0,obVelY(a0)
@move:
        jsr (SpeedToPos).l
        move.w obX(a0),d0
        sub.w $34(a0),d0
        cmpi.w #-32,d0
        bge.w @right
        moveq #-32,d0
@right:
        cmpi.w #32,d0
        ble.w @x
        moveq #32,d0
@x:
        add.w $34(a0),d0
        move.w d0,obX(a0)
        move.w obY(a0),d0
        sub.w $36(a0),d0
        cmpi.w #-32,d0
        bge.w @down
        moveq #-32,d0
@down:
        cmpi.w #32,d0
        ble.w @y
        moveq #32,d0
@y:
        add.w $36(a0),d0
        move.w d0,obY(a0)
        bsr.w SSZ_DirectionalBounce
        bra.w SSZ_Display
SSZ_DirectionalBounce:
        tst.b $3D(a0)
        beq.w @touch
        subq.b #1,$3D(a0)
        rts
@touch:
        moveq #0,d6
        lea (v_player).w,a1
        bsr.w @actor
        btst #0,(v_playermode+1).w
        beq.w @sound
        lea (v_tails).w,a1
        bsr.w @actor
@sound:
        tst.w d6
        beq.w @done
        move.b #8,$3D(a0)
        sfx sfx_Bumper,0,0,0
@done:
        rts
@actor:
        bsr.w SSZ_Touch
        bcc.w @done
        move.w obX(a1),d2
        sub.w obX(a0),d2
        move.w obY(a1),d3
        sub.w obY(a0),d3
        move.w d2,d0
        bpl.w @absx
        neg.w d0
@absx:
        move.w d3,d1
        bpl.w @absy
        neg.w d1
@absy:
        cmp.w d1,d0
        blt.w @vertical
        moveq #0,d3
        tst.w d2
        bmi.w @left
        move.w #$600,d2
        bra.w @launch
@left:
        move.w #-$A00,d2
        bra.w @launch
@vertical:
        moveq #0,d2
        tst.w d3
        bmi.w @up
        move.w #$600,d3
        bra.w @launch
@up:
        move.w #-$A00,d3
@launch:
        tst.b $46(a0)
        beq.w @force
        tst.w d2
        beq.w @verticalForce
        bpl.w @positiveX
        move.w #-$400,d2
        bra.w @force
@positiveX:
        move.w #$400,d2
        bra.w @force
@verticalForce:
        tst.w d3
        bpl.w @positiveY
        move.w #-$400,d3
        bra.w @force
@positiveY:
        move.w #$400,d3
@force:
        bsr.w SSZ_Launch
        moveq #1,d6
        rts

; Original SSZ decorative supports. Two forms are genuinely solid.
SSZ_Obj178:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        moveq #0,d0
        move.b obSubtype(a0),d0
        lea SSZ_DecorationPoses(pc),a1
        move.b (a1,d0.w),obFrame(a0)
        cmpi.b #5,d0
        bne.w @box
        move.b #16,obWidth(a0)
        move.b #8,obHeight(a0)
@box:
        cmpi.b #7,d0
        bne.w @update
        move.b #16,obWidth(a0)
        move.b #16,obHeight(a0)
@update:
        cmpi.b #5,obSubtype(a0)
        beq.w @solid
        cmpi.b #7,obSubtype(a0)
        bne.w SSZ_Display
@solid:
        bsr.w SSZ_Solid
        bra.w SSZ_Display
SSZ_DecorationPoses: dc.b SSZ_Frame_178_0,SSZ_Frame_178_0,SSZ_Frame_178_1,SSZ_Frame_178_1,SSZ_Frame_178_2,SSZ_Frame_178_3,SSZ_Frame_178_0,SSZ_Frame_178_4,SSZ_Frame_178_5
        even

; Patrolling dropper: +/-128px patrol, opens within64px, falls and bursts.
SSZ_Obj0C8:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        move.b #SSZ_Frame_0C8_0,obFrame(a0)
        move.b #6,obColType(a0)
        move.b #16,obWidth(a0)
        move.b #16,obHeight(a0)
        move.w #-$100,obVelX(a0)
        move.w (v_player+obX).w,d0
        cmp.w obX(a0),d0
        bcs.w @update
        neg.w obVelX(a0)
        bset #0,obRender(a0)
@update:
        cmpi.b #1,$3C(a0)
        beq.w @opening
        cmpi.b #2,$3C(a0)
        beq.w @falling
        cmpi.b #3,$3C(a0)
        beq.w SSZ_Unload
        jsr (SpeedToPos).l
        move.w obX(a0),d0
        sub.w $34(a0),d0
        addi.w #128,d0
        cmpi.w #256,d0
        blo.w @animate
        neg.w obVelX(a0)
        bchg #0,obRender(a0)
@animate:
        addq.w #1,$30(a0)
        moveq #0,d0
        move.w $30(a0),d0
        divu.w #5,d0
        swap d0
        lea SSZ_DropperWalkPoses(pc),a1
        move.b (a1,d0.w),obFrame(a0)
        move.w (v_player+obX).w,d0
        sub.w obX(a0),d0
        addi.w #64,d0
        cmpi.w #128,d0
        bhs.w SSZ_Display
        move.b #1,$3C(a0)
        move.w #15,$32(a0)
        clr.w obVelX(a0)
        bra.w SSZ_Display
@opening:
        subq.w #1,$32(a0)
        moveq #15,d0
        sub.w $32(a0),d0
        divu.w #5,d0
        addi.w #SSZ_Frame_0C8_2,d0
        cmpi.w #SSZ_Frame_0C8_4,d0
        bls.w @pose
        move.w #SSZ_Frame_0C8_4,d0
@pose:
        move.b d0,obFrame(a0)
        tst.w $32(a0)
        bne.w SSZ_Display
        move.b #2,$3C(a0)
        clr.w obVelY(a0)
@falling:
        jsr (SpeedToPos).l
        addi.w #$38,obVelY(a0)
        jsr (ObjFloorDist).l
        tst.w d1
        bpl.w SSZ_Display
        add.w d1,obY(a0)
        move.b #3,$3C(a0)
        clr.b obColType(a0)
        bsr.w SSZ_SpawnBombPair
        bra.w SSZ_Unload
SSZ_DropperWalkPoses: dc.b SSZ_Frame_0C8_0,SSZ_Frame_0C8_1,SSZ_Frame_0C8_0,SSZ_Frame_0C8_2,SSZ_Frame_0C8_0
        even
SSZ_SpawnBombPair:
        moveq #1,d6
@one:
        jsr (FindFreeObj).l
        bne.w @next
        move.l #SSZ_BombShot,(a1)
        move.w obX(a0),obX(a1)
        move.w obY(a0),obY(a1)
        move.w #-$600,obVelY(a1)
        move.w #$100,obVelX(a1)
        tst.w d6
        bne.w @next
        neg.w obVelX(a1)
@next:
        dbf d6,@one
        sfx sfx_Bomb,0,0,0
        rts
SSZ_BombShot:
        tst.b obRoutine(a0)
        bne.w @move
        bsr.w SSZ_Init
        move.b #SSZ_Frame_0CC_0,obFrame(a0)
        move.b #$84,obColType(a0)
        move.b #4,obWidth(a0)
        move.b #4,obHeight(a0)
@move:
        addi.w #$38,obVelY(a0)
        jsr (SpeedToPos).l
        addq.w #1,$30(a0)
        move.w $30(a0),d0
        lsr.w #1,d0
        andi.w #1,d0
        addi.w #SSZ_Frame_0CC_0,d0
        move.b d0,obFrame(a0)
        cmpi.w #240,$30(a0)
        bhs.w SSZ_Delete
        bra.w SSZ_Display

; Source lift routes: first120ticks close/hold, then1px/tick straight up.
; The original required both partners. Any standing player may operate it here.
SSZ_Obj258:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        move.b #SSZ_Frame_258_0,obFrame(a0)
        move.b #24,obWidth(a0)
        move.b #12,obHeight(a0)
        moveq #0,d0
        move.b obSubtype(a0),d0
        andi.w #3,d0
        add.w d0,d0
        lea SSZ_LiftDurations(pc),a1
        move.w (a1,d0.w),$38(a0)
        jsr (FindFreeObj).l
        bne.w @update
        move.l #SSZ_LiftGate,(a1)
        move.l a0,$40(a1)
        move.w obX(a0),obX(a1)
        move.w obY(a0),obY(a1)
        subi.w #76,obY(a1)
@update:
        bsr.w SSZ_Solid
        moveq #0,d0
        move.b $3C(a0),d0
        cmpi.b #1,d0
        beq.w @close
        cmpi.b #2,d0
        beq.w @travel
        cmpi.b #3,d0
        beq.w @open
        tst.b d0
        bne.w SSZ_Display
        bsr.w SSZ_AnyStanding
        bcc.w SSZ_Display
        bsr.w SSZ_Capture
        move.b #1,$3C(a0)
        move.w #120,$32(a0)
        bra.w SSZ_Display
@close:
        bsr.w SSZ_Carry
        subq.w #1,$32(a0)
        bne.w SSZ_Display
        move.b #2,$3C(a0)
        move.w $38(a0),$32(a0)
        bra.w SSZ_Display
@travel:
        subq.w #1,obY(a0)
        move.w obY(a0),$36(a0)
        bsr.w SSZ_Carry
        subq.w #1,$32(a0)
        bne.w SSZ_Display
        move.b #3,$3C(a0)
        move.w #60,$32(a0)
        bra.w SSZ_Display
@open:
        bsr.w SSZ_Carry
        subq.w #1,$32(a0)
        bne.w SSZ_Display
        bsr.w SSZ_Release
        move.b #4,$3C(a0)
        bra.w SSZ_Display
SSZ_LiftDurations: dc.w 360,360,872,744
SSZ_LiftGate:
        movea.l $40(a0),a2
        cmpi.l #SSZ_Obj258,(a2)
        bne.w SSZ_Delete
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        move.b #SSZ_Frame_258_1,obFrame(a0)
@update:
        move.w obX(a2),obX(a0)
        move.w obY(a2),obY(a0)
        subi.w #76,obY(a0)
        move.w obX(a0),$34(a0)
        move.w obY(a0),$36(a0)
        moveq #0,d0
        move.b (v_framebyte).w,d0
        andi.w #1,d0
        addi.w #SSZ_Frame_258_1,d0
        move.b d0,obFrame(a0)
        move.w #$100,$3E(a0)
        moveq #0,d0
        cmpi.b #1,$3C(a2)
        beq.w @closing
        cmpi.b #2,$3C(a2)
        bne.w @opening
        moveq #6,d0
        bra.w @scale
@closing:
        move.w #60,d0
        sub.w $32(a2),d0
        bmi.w @zero
        cmpi.w #6,d0
        bls.w @scale
        moveq #6,d0
        bra.w @scale
@opening:
        cmpi.b #3,$3C(a2)
        bne.w @zero
        move.w $32(a2),d0
        cmpi.w #6,d0
        bls.w @scale
        moveq #6,d0
        bra.w @scale
@zero:
        moveq #0,d0
@scale:
        add.w d0,d0
        lea SSZ_LiftGateScales(pc),a1
        move.w (a1,d0.w),$3E(a0)
        bra.w SSZ_Display
SSZ_LiftGateScales: dc.w $100,$80,$40,$20,$10,8,4

; Bell cage: waits for a player, rings through its source sequence, then drops.
SSZ_Obj268:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        move.b #SSZ_Frame_268_0,obFrame(a0)
        move.b #32,obWidth(a0)
        move.b #32,obHeight(a0)
@update:
        cmpi.b #1,$3C(a0)
        beq.w @ring
        cmpi.b #2,$3C(a0)
        beq.w @fall
        cmpi.b #3,$3C(a0)
        beq.w @capturedFall
        cmpi.b #4,$3C(a0)
        beq.w SSZ_Unload
        bsr.w SSZ_Solid
        bsr.w SSZ_AnyTouch
        bcc.w SSZ_Display
        move.b #1,$3C(a0)
        move.w #172,$32(a0)
        bra.w SSZ_Display
@ring:
        subq.w #1,$32(a0)
        move.w #172,d0
        sub.w $32(a0),d0
        lea SSZ_BellDurations(pc),a1
        lea SSZ_BellPoses(pc),a2
        moveq #20,d1
@step:
        moveq #0,d2
        move.b (a1)+,d2
        sub.w d2,d0
        bcs.w @bellPose
        addq.w #1,a2
        dbf d1,@step
        subq.w #1,a2
@bellPose:
        move.b (a2),obFrame(a0)
        moveq #0,d0
        move.w $32(a0),d0
        divu.w #30,d0
        swap d0
        tst.w d0
        bne.w @ringEnd
        sfx sfx_Switch,0,0,0
@ringEnd:
        tst.w $32(a0)
        bne.w SSZ_Display
        move.b #2,$3C(a0)
        clr.w obVelY(a0)
@fall:
        jsr (SpeedToPos).l
        addi.w #$38,obVelY(a0)
        cmpi.w #$F00,obVelY(a0)
        bls.w @contact
        move.w #$F00,obVelY(a0)
@contact:
        bsr.w SSZ_AnyTouch
        bcc.w @floor
        bsr.w SSZ_Capture
        move.b #3,$3C(a0)
        bsr.w SSZ_Carry
        bra.w @floor
@capturedFall:
        jsr (SpeedToPos).l
        addi.w #$38,obVelY(a0)
        cmpi.w #$F00,obVelY(a0)
        bls.w @carry
        move.w #$F00,obVelY(a0)
@carry:
        bsr.w SSZ_Carry
@floor:
        jsr (ObjFloorDist).l
        tst.w d1
        bpl.w SSZ_Display
        add.w d1,obY(a0)
        move.w obY(a0),$36(a0)
        bsr.w SSZ_Release
        move.b #4,$3C(a0)
        move.b #SSZ_Frame_268_5,obFrame(a0)
        sfx sfx_Bomb,0,0,0
        bra.w SSZ_Display
SSZ_BellDurations: dc.b 8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,10,8,10
SSZ_BellPoses: dc.b SSZ_Frame_268_0,SSZ_Frame_268_1,SSZ_Frame_268_2,SSZ_Frame_268_1,SSZ_Frame_268_0,SSZ_Frame_268_3,SSZ_Frame_268_4,SSZ_Frame_268_3,SSZ_Frame_268_0,SSZ_Frame_268_1,SSZ_Frame_268_2,SSZ_Frame_268_1,SSZ_Frame_268_0,SSZ_Frame_268_3,SSZ_Frame_268_4,SSZ_Frame_268_3,SSZ_Frame_268_0,SSZ_Frame_268_1,SSZ_Frame_268_0,SSZ_Frame_268_3,SSZ_Frame_268_0
        even

; Source32px launch lever: 10/20/4/1tick poses before its -15px/tick release.
SSZ_Obj26C:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        move.b #SSZ_Frame_26C_0,obFrame(a0)
        move.b #32,obWidth(a0)
        move.b #32,obHeight(a0)
@update:
        tst.b $3C(a0)
        bne.w @operate
        subi.w #64,obY(a0)
        bsr.w SSZ_AnyTouch
        bcc.w @noContact
        addi.w #64,obY(a0)
        move.b #1,$3C(a0)
        move.w #35,$32(a0)
        bra.w @operate
@noContact:
        addi.w #64,obY(a0)
        bra.w SSZ_Display
@operate:
        subq.w #1,$32(a0)
        move.b #SSZ_Frame_26C_0,obFrame(a0)
        cmpi.w #25,$32(a0)
        bhi.w SSZ_Display
        move.b #SSZ_Frame_26C_1,obFrame(a0)
        cmpi.w #5,$32(a0)
        bhi.w SSZ_Display
        move.b #SSZ_Frame_26C_2,obFrame(a0)
        cmpi.w #1,$32(a0)
        bhi.w SSZ_Display
        move.b #SSZ_Frame_26C_3,obFrame(a0)
        tst.w $32(a0)
        bne.w SSZ_Display
        subi.w #64,obY(a0)
        moveq #0,d2
        move.w #-$F00,d3
        bsr.w SSZ_LeverLaunchActors
        addi.w #64,obY(a0)
        clr.b $3C(a0)
        bra.w SSZ_Display

 ; The lever's animation already owns its re-arm delay. Generic bumper
; cooldown must not consume later release events. Mechanical impulses are not
; button-controlled jumps, so jump release must not shorten their ascent.
SSZ_LeverLaunchActors:
        moveq #0,d4
        lea (v_player).w,a1
        bsr.s @actor
        btst #0,(v_playermode+1).w
        beq.s @sound
        lea (v_tails).w,a1
        bsr.s @actor
@sound:
        tst.w d4
        beq.s @done
        sfx sfx_Bumper,0,0,0
@done:
        rts
@actor:
        bsr.w SSZ_Touch
        bcc.s @return
        bsr.w SSZ_Launch
        clr.b $40(a1)
        moveq #1,d4
@return:
        rts

; Original swinging/foreshortened rod. The pivot itself is invisible.
SSZ_Obj1E4:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        move.b #SSZ_Frame_1E4_0,obFrame(a0)
        moveq #7,d6
@child:
        jsr (FindFreeObj).l
        bne.w @next
        move.l #SSZ_RodPiece,(a1)
        move.l a0,$40(a1)
        move.w obX(a0),obX(a1)
        move.w obY(a0),obY(a1)
        move.w d6,d0
        cmpi.w #7,d6
        bne.w @number
        moveq #9,d0
@number:
        move.b d0,obSubtype(a1)
@next:
        dbf d6,@child
@update:
        addq.b #1,$30(a0)
        move.b $30(a0),d0
        jsr (CalcSine).l
        asr.w #4,d0
        asr.w #4,d1
        move.w d1,$38(a0)
        move.w d0,$3A(a0)
        bra.w SSZ_Unload
SSZ_RodPiece:
        movea.l $40(a0),a2
        cmpi.l #SSZ_Obj1E4,(a2)
        bne.w SSZ_Delete
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        move.b #SSZ_Frame_1E4_1,obFrame(a0)
        cmpi.b #9,obSubtype(a0)
        bne.w @update
        move.b #SSZ_Frame_1E4_2,obFrame(a0)
        move.b #16,obWidth(a0)
        move.b #16,obHeight(a0)
@update:
        moveq #0,d0
        move.b obSubtype(a0),d0
        move.w $38(a2),d1
        muls.w d0,d1
        add.w $34(a2),d1
        move.w d1,obX(a0)
        move.w $36(a2),obY(a0)
        subq.w #8,obY(a0)
        cmpi.b #9,obSubtype(a0)
        bne.w @scale
        moveq #4,d0
@scale:
        move.w $3A(a2),d1
        muls.w d0,d1
        addi.w #$100,d1
        move.w d1,$3E(a0)
        move.w obX(a0),$34(a0)
        move.w obY(a0),$36(a0)
        cmpi.b #9,obSubtype(a0)
        bne.w SSZ_Display
        clr.b obColType(a0)
        move.b $30(a2),d0
        cmpi.b #8,d0
        blo.w @harmful
        cmpi.b #$78,d0
        blo.w SSZ_Display
        cmpi.b #$88,d0
        blo.w @harmful
        cmpi.b #$E8,d0
        blo.w SSZ_Display
@harmful:
        move.b #$84,obColType(a0)
        bra.w SSZ_Display

; Source parasite: accelerates towardprimary, attaches for180+180ticks,
; drainsone ring each90ticks for1500ticks, then retreats for180ticks.
SSZ_Obj2C0:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        move.b #SSZ_Frame_2C0_0,obFrame(a0)
        move.b #8,obWidth(a0)
        move.b #8,obHeight(a0)
        move.b #6,obColType(a0)
@update:
        tst.b $3C(a0)
        beq.w @seek
        cmpi.b #4,$3C(a0)
        beq.w @retreat
        move.w (v_player+obX).w,obX(a0)
        move.w (v_player+obY).w,obY(a0)
        move.w obX(a0),$34(a0)
        move.w obY(a0),$36(a0)
        cmpi.b #3,$3C(a0)
        beq.w @drain
        bsr.w SSZ_ParasiteFlyPose
        subq.w #1,$32(a0)
        bne.w SSZ_Display
        addq.b #1,$3C(a0)
        move.w #180,$32(a0)
        cmpi.b #3,$3C(a0)
        bne.w SSZ_Display
        move.w #1500,$32(a0)
        move.w #90,$38(a0)
        bra.w SSZ_Display
@drain:
        moveq #0,d0
        move.b (v_player+obAngle).w,d0
        lsr.w #5,d0
        addi.w #SSZ_Frame_2C0_3,d0
        move.b d0,obFrame(a0)
        subq.w #1,$38(a0)
        bne.w @duration
        move.w #90,$38(a0)
        tst.w (v_rings).w
        beq.w @duration
        subq.w #1,(v_rings).w
        move.b #1,(f_ringcount).w
        sfx sfx_Ring,0,0,0
@duration:
        subq.w #1,$32(a0)
        bne.w SSZ_Display
        move.b #4,$3C(a0)
        move.w #180,$32(a0)
        move.w #$400,obVelX(a0)
        clr.w obVelY(a0)
        bra.w SSZ_Display
@seek:
        move.w (v_player+obX).w,d0
        sub.w obX(a0),d0
        move.w d0,d2
        move.w (v_player+obY).w,d1
        subi.w #32,d1
        sub.w obY(a0),d1
        move.w d1,d3
        tst.w d0
        beq.w @vertical
        bmi.w @left
        addi.w #$10,obVelX(a0)
        cmpi.w #$300,obVelX(a0)
        ble.w @vertical
        move.w #$300,obVelX(a0)
        bra.w @vertical
@left:
        subi.w #$10,obVelX(a0)
        cmpi.w #-$300,obVelX(a0)
        bge.w @vertical
        move.w #-$300,obVelX(a0)
@vertical:
        tst.w d1
        beq.w @move
        bmi.w @up
        addi.w #$10,obVelY(a0)
        cmpi.w #$300,obVelY(a0)
        ble.w @move
        move.w #$300,obVelY(a0)
        bra.w @move
@up:
        subi.w #$10,obVelY(a0)
        cmpi.w #-$300,obVelY(a0)
        bge.w @move
        move.w #-$300,obVelY(a0)
@move:
        movem.l d2-d3,-(sp)
        jsr (SpeedToPos).l
        bsr.w SSZ_ParasiteFlyPose
        movem.l (sp)+,d2-d3
        tst.w d2
        bpl.w @absX
        neg.w d2
@absX:
        tst.w d3
        bpl.w @absY
        neg.w d3
@absY:
        add.w d2,d3
        cmpi.w #16,d3
        bhs.w SSZ_Display
        move.b #1,$3C(a0)
        move.w #180,$32(a0)
        clr.b obColType(a0)
        jsr (FindFreeObj).l
        bne.w SSZ_Display
        move.l #SSZ_ParasiteShell,(a1)
        move.l a0,$40(a1)
        move.w #$4000,$3E(a1)
        bra.w SSZ_Display
@retreat:
        subi.w #$20,obVelY(a0)
        jsr (SpeedToPos).l
        bsr.w SSZ_ParasiteFlyPose
        subq.w #1,$32(a0)
        beq.w SSZ_Delete
        bra.w SSZ_Display
SSZ_ParasiteFlyPose:
        addq.w #1,$30(a0)
        moveq #0,d0
        move.w $30(a0),d0
        divu.w #15,d0
        swap d0
        andi.l #$FFFF,d0
        divu.w #5,d0
@pose:
        addi.w #SSZ_Frame_2C0_0,d0
        move.b d0,obFrame(a0)
        rts
SSZ_ParasiteShell:
        movea.l $40(a0),a2
        cmpi.l #SSZ_Obj2C0,(a2)
        bne.w SSZ_Delete
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        move.w #$4000,$3E(a0)
@update:
        move.w (v_player+obX).w,obX(a0)
        move.w (v_player+obY).w,obY(a0)
        move.w obX(a0),$34(a0)
        move.w obY(a0),$36(a0)
        move.b (v_framebyte).w,d0
        andi.w #1,d0
        addi.w #SSZ_Frame_2C4_0,d0
        move.b d0,obFrame(a0)
        cmpi.b #4,$3C(a2)
        beq.w @expand
        cmpi.w #$100,$3E(a0)
        bls.w SSZ_Display
        subi.w #$80,$3E(a0)
        bra.w SSZ_Display
@expand:
        cmpi.w #$4000,$3E(a0)
        bhs.w SSZ_Delete
        addi.w #$80,$3E(a0)
        bra.w SSZ_Display

; Original walker:64moving ticks at2px/tick then60ticks stationary/reversed.
; Its two satellite bumper drops retain independent fall/bounce behavior.
SSZ_Obj2C8:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        move.b #SSZ_Frame_2C8_0,obFrame(a0)
        move.b #6,obColType(a0)
        move.b #16,obWidth(a0)
        move.b #16,obHeight(a0)
        move.w #-$200,obVelX(a0)
        move.w #64,$32(a0)
        moveq #1,d6
@child:
        jsr (FindFreeObj).l
        bne.w @next
        move.l #SSZ_WalkerDrop,(a1)
        move.l a0,$40(a1)
        move.w obX(a0),obX(a1)
        move.w obY(a0),obY(a1)
        move.b d6,obSubtype(a1)
@next:
        dbf d6,@child
@update:
        tst.b $3C(a0)
        bne.w @pause
        jsr (SpeedToPos).l
        subq.w #1,$32(a0)
        bne.w @animate
        move.b #1,$3C(a0)
        move.w #60,$32(a0)
        neg.w obVelX(a0)
        bchg #0,obRender(a0)
        bra.w @animate
@pause:
        subq.w #1,$32(a0)
        bne.w @animate
        clr.b $3C(a0)
        move.w #64,$32(a0)
@animate:
        addq.w #1,$30(a0)
        moveq #0,d0
        move.w $30(a0),d0
        divu.w #18,d0
        swap d0
        move.b #SSZ_Frame_2C8_0,obFrame(a0)
        cmpi.w #6,d0
        blo.w SSZ_Display
        move.b #SSZ_Frame_2C8_1,obFrame(a0)
        cmpi.w #9,d0
        blo.w SSZ_Display
        move.b #SSZ_Frame_2C8_2,obFrame(a0)
        cmpi.w #15,d0
        blo.w SSZ_Display
        move.b #SSZ_Frame_2C8_1,obFrame(a0)
        bra.w SSZ_Display
SSZ_WalkerDrop:
        movea.l $40(a0),a2
        cmpi.l #SSZ_Obj2C8,(a2)
        bne.w SSZ_Delete
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        move.b #SSZ_Frame_2CC_0,obFrame(a0)
        move.b #16,obWidth(a0)
        move.b #16,obHeight(a0)
        move.w #$400,obVelY(a0)
        move.b #1,$46(a0)
@update:
        move.w obX(a2),obX(a0)
        addi.w #16,obX(a0)
        tst.b obSubtype(a0)
        bne.w @xReady
        subi.w #32,obX(a0)
@xReady:
        move.w obX(a0),$34(a0)
        tst.b $3C(a0)
        bne.w @impact
        addi.w #$38,obVelY(a0)
        jsr (SpeedToPos).l
        move.w $36(a0),d0
        addi.w #64,d0
        cmp.w obY(a0),d0
        bge.w @bounce
        move.b #1,$3C(a0)
        move.w #6,$32(a0)
        move.b #SSZ_Frame_2CC_0,obFrame(a0)
        bra.w @bounce
@impact:
        subq.w #1,$32(a0)
        moveq #5,d0
        sub.w $32(a0),d0
        lsr.w #1,d0
        addi.w #SSZ_Frame_2CC_0,d0
        move.b d0,obFrame(a0)
        tst.w $32(a0)
        bne.w @bounce
        move.b #SSZ_Frame_2CC_2,obFrame(a0)
        clr.b $3C(a0)
        move.w #-$400,obVelY(a0)
@bounce:
        tst.w obVelY(a0)
        bpl.w @contact
        move.w obY(a0),d0
        cmp.w $36(a0),d0
        bge.w @contact
        move.w $36(a0),obY(a0)
        move.w #$400,obVelY(a0)
        move.b #SSZ_Frame_2CC_0,obFrame(a0)
@contact:
        move.w obX(a0),d0
        sub.w (v_screenposx).w,d0
        addi.w #64,d0
        cmpi.w #448,d0
        bhs.w SSZ_Delete
        bsr.w SSZ_DirectionalBounce
        bra.w SSZ_Display

; Retraction columns: source alternate-facing compounds and eight inverse scales.
SSZ_Obj2D8:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        move.b #20,obWidth(a0)
        move.b #40,obHeight(a0)
        btst #0,obSubtype(a0)
        beq.w @update
        move.b #56,obHeight(a0)
@update:
        clr.b $3C(a0)
        lea (v_player).w,a1
        bsr.w @range
        btst #0,(v_playermode+1).w
        beq.w @phase
        lea (v_tails).w,a1
        bsr.w @range
@phase:
        tst.b $3C(a0)
        beq.w @extend
        bsr.w SSZ_DetachBoth
        cmpi.w #7,$30(a0)
        bhs.w @pose
        addq.w #1,$30(a0)
        bra.w @pose
@extend:
        tst.w $30(a0)
        beq.w @solid
        subq.w #1,$30(a0)
@solid:
        moveq #0,d0
        move.b obHeight(a0),d0
        add.w d0,obY(a0)
        move.w d0,-(sp)
        bsr.w SSZ_Solid
        move.w (sp)+,d0
        sub.w d0,obY(a0)
@pose:
        moveq #0,d0
        move.b obSubtype(a0),d0
        andi.w #2,d0
        moveq #0,d1
        move.b (v_framebyte).w,d1
        andi.w #1,d1
        add.w d1,d0
        lsl.w #3,d0
        add.w $30(a0),d0
        addi.w #SSZ_Frame_2D8_0,d0
        move.b d0,obFrame(a0)
        bra.w SSZ_Display
@range:
        move.w obX(a1),d0
        sub.w obX(a0),d0
        cmpi.b #2,obSubtype(a0)
        bhs.w @right
        addi.w #64,d0
        bra.w @check
@right:
        addi.w #16,d0
@check:
        cmpi.w #80,d0
        bhs.w @done
        move.b #1,$3C(a0)
@done:
        rts

; Sine travelling platform:60tick capture,128tick crossing, thenwaitforleave.
SSZ_Obj2DC:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        move.b #SSZ_Frame_2DC_0,obFrame(a0)
        move.b #32,obWidth(a0)
        move.b #16,obHeight(a0)
        move.b #$80,$30(a0)
        move.w $34(a0),d0
        subi.w #128,d0
        move.w d0,obX(a0)
@update:
        cmpi.b #1,$3C(a0)
        beq.w @prepare
        cmpi.b #2,$3C(a0)
        beq.w @cross
        cmpi.b #3,$3C(a0)
        beq.w @leave
        bsr.w SSZ_Solid
        bsr.w SSZ_AnyStanding
        bcc.w SSZ_Display
        bsr.w SSZ_Capture
        move.b #1,$3C(a0)
        move.w #60,$32(a0)
        bra.w SSZ_Display
@prepare:
        bsr.w SSZ_Carry
        subq.w #1,$32(a0)
        bne.w SSZ_Display
        move.b #2,$3C(a0)
        move.b #1,$38(a0)
        cmpi.b #$80,$30(a0)
        beq.w @cross
        move.b #-1,$38(a0)
@cross:
        move.b $38(a0),d0
        add.b d0,$30(a0)
        move.b $30(a0),d0
        jsr (CalcSine).l
        asr.w #1,d1
        add.w $34(a0),d1
        move.w d1,obX(a0)
        bsr.w SSZ_Carry
        move.b $30(a0),d0
        andi.b #$7F,d0
        bne.w SSZ_Display
        bsr.w SSZ_Release
        move.b #3,$3C(a0)
        bra.w SSZ_Display
@leave:
        bsr.w SSZ_Solid
        bsr.w SSZ_AnyTouch
        bcs.w SSZ_Display
        clr.b $3C(a0)
        bra.w SSZ_Display

; SSZ5's original invisible80x64 half-size exit, adapted to normalactresults.
SSZ_Obj274:
        tst.w (v_debuguse).w
        bne.w @done
        move.b #80,obWidth(a0)
        move.b #64,obHeight(a0)
        lea (v_player).w,a1
        bsr.w SSZ_Touch
        bcc.w @done
        jsr (GotThroughAct).l
        move.w (v_screenposx).w,d0
        move.w d0,(v_limitleft2).w
        move.w d0,(v_limitright2).w
        move.b #1,(f_lockmulti).w
        move.b #1,(f_lockctrl).w
        jmp (DeleteObject).l
@done:
        rts

; Original24 spring directions/strengths, using shared native collision/launch.
; The source subtype is retained at$36 for the 32X source-shape selector.
SSZSpring:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w SSZ_Init
        move.l #Map_SSZSpring,obMap(a0)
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
        out_of_range SSZ_Delete
        rts
SSZ_SpringX: dc.w 0,0,-3072,3072,-2704,2703,-2704,2703,0,0,-2560,2560,-810,809,-810,809,0,0,-3840,3840,-2704,2703,-2704,2703
SSZ_SpringY: dc.w -3072,3072,0,0,-2704,-2704,2703,2703,-2560,2560,0,0,-810,-810,809,809,-3840,3840,0,0,-2704,-2704,2703,2703

SSZ_DetachBoth:
        lea (v_player).w,a1
        jsr (BBZ_Detach).l
        btst #0,(v_playermode+1).w
        beq.w @done
        lea (v_tails).w,a1
        jsr (BBZ_Detach).l
@done:
        clr.b obSolid(a0)
        bclr #3,obStatus(a0)
        rts

; Native build intentionally has empty views for objects owned by the 32X.
; The hybrid queue uses these mapping identities, never a native palette swap.
Map_SSZObjects:
        rept SSZ_Frame_Count
        dc.w @empty-Map_SSZObjects
        endr
@empty: dc.b 0
        even
Map_SSZSpring:
        rept 6
        dc.w @empty-Map_SSZSpring
        endr
@empty: dc.b 0
        even
