        include "32x/generated/bbz-zone-ids.asm"
; Original 32X shapes have a separate mapping identity from the BBZ1 set.
Map_BBZZoneObjects: dc.w 0
Map_BBZTallDoor: dc.w 0

BBZZ_TallDoor:
        tst.b obRoutine(a0)
        bne.s @update
        bsr.w BBZZ_Init
        move.l #Map_BBZTallDoor,obMap(a0)
        move.b #128,obActWid(a0)
        tst.b (v_bbz_effects+12).w
        beq.s @update
        move.w #192,$34(a0)
@update:
        tst.l $40(a0)
        bne.s @buttonReady
        jsr (FindFreeObj).l
        bne.s @buttonReady
        move.l #BBZZ_TallButton,(a1)
        move.l a0,$40(a1)
        move.l a1,$40(a0)
        moveq #0,d0
        move.b obSubtype(a0),d0
        lsl.w #2,d0
        lea BBZZ_TallButtonPositions(pc),a2
        move.w (a2,d0.w),obX(a1)
        move.w 2(a2,d0.w),obY(a1)
@buttonReady:
        tst.b (v_bbz_effects+12).w
        beq.s @closed
        cmpi.w #192,$34(a0)
        bhs.s @open
        addq.w #1,$34(a0)
@open:
        addi.w #64,obX(a0)
        subi.w #16,obY(a0)
        moveq #75,d1
        moveq #16,d2
        moveq #17,d3
        move.w obX(a0),d4
        jsr (SolidObject).l
        subi.w #64,obX(a0)
        addi.w #16,obY(a0)
        bra.s @frame
@closed:
        addi.w #16,obX(a0)
        subi.w #64,obY(a0)
        moveq #27,d1
        moveq #64,d2
        moveq #65,d3
        move.w obX(a0),d4
        jsr (SolidObject).l
        subi.w #16,obX(a0)
        addi.w #64,obY(a0)
@frame:
        move.b $35(a0),obFrame(a0)
        bra.w BBZZ_Display
BBZZ_TallButtonPositions: dc.w $830,$310,$830,$590,$900,$770

BBZZ_TallButton:
        movea.l $40(a0),a1
        cmpi.l #BBZZ_TallDoor,(a1)
        bne.w DeleteObject
        tst.b obRoutine(a0)
        bne.s @update
        move.b obSubtype(a1),obSubtype(a0)
        bsr.w BBZZ_Init
        cmpi.b #2,obSubtype(a0)
        bne.s @update
        bset #0,obRender(a0)
@update:
        move.b #BBZZ_FloorButton0,obFrame(a0)
        cmpi.b #2,obSubtype(a0)
        bne.s @contact
        move.b #BBZZ_PressureSwitch,obFrame(a0)
@contact:
        lea (v_player).w,a1
        bsr.s @press
        bne.s @pressed
        btst #0,(v_playermode+1).w
        beq.s @solid
        lea (v_tails).w,a1
        bsr.s @press
        beq.s @solid
@pressed:
        addq.b #1,obFrame(a0)
        tst.b (v_bbz_effects+12).w
        bne.s @solid
        move.b #1,(v_bbz_effects+12).w
        sfx sfx_Switch,0,0,0
@solid:
        moveq #27,d1
        moveq #6,d2
        moveq #7,d3
        cmpi.b #2,obSubtype(a0)
        bne.s @collide
        moveq #17,d1
        moveq #16,d2
        moveq #17,d3
@collide:
        move.w obX(a0),d4
        jsr (SolidObject).l
        bra.w BBZZ_Display
@press:
        cmpi.b #2,obSubtype(a0)
        beq.w BBZZ_SwitchContact
        move.w obX(a1),d0
        sub.w obX(a0),d0
        bpl.s @absoluteX
        neg.w d0
@absoluteX:
        moveq #0,d1
        move.b obWidth(a1),d1
        addi.w #16,d1
        cmp.w d1,d0
        bhi.s @outside
        move.w obY(a1),d1
        sub.w obY(a0),d1
        bmi.s @outside
        cmp.w d0,d1
        bls.s @outside
        moveq #0,d0
        move.b obHeight(a1),d0
        addi.w #10,d0
        cmp.w d0,d1
        bhi.s @outside
        moveq #1,d0
        rts
@outside:
        moveq #0,d0
        rts

BBZZ_RemoteDoor:
        tst.b obRoutine(a0)
        bne.s @update
        bsr.w BBZZ_Init
        move.b #15,obSubtype(a0)
@update:
        tst.l $40(a0)
        bne.s @buttonReady
        jsr (FindFreeObj).l
        bne.s @buttonReady
        move.l #BBZZ_RemoteButton,(a1)
        move.l a0,$40(a1)
        move.l a1,$40(a0)
        move.w #$F80,obX(a1)
        move.w #$800,obY(a1)
@buttonReady:
        bra.w BBZZ_LinkDoor
BBZZ_RemoteButton:
        movea.l $40(a0),a1
        cmpi.l #BBZZ_RemoteDoor,(a1)
        bne.w DeleteObject
        tst.b obRoutine(a0)
        bne.w BBZZ_SwitchUpdate
        bsr.w BBZZ_Init
        move.b #15,$34(a0)
        bra.w BBZZ_SwitchUpdate

; Level 5 ends at Chaotix's invisible exit region, rather than a signpost.
BBZZ_ZoneExit:
        cmpi.b #id_ISL,(v_zone).w
        bne.s @notIsland
        jmp (Island_Exit).l
@notIsland:
        cmpi.b #id_CTZ,(v_zone).w
        bne.s @notCTTZExit
        jmp (CTTZ_Exit).l
@notCTTZExit:
        cmpi.b #id_MM,(v_zone).w
        bne.s @notMarina
        jmp (MM_Exit).l
@notMarina:
        cmpi.b #id_AA,(v_zone).w
        bne.s @notArena
        jmp (AA_Exit).l
@notArena:
        cmpi.b #id_SSZ,(v_zone).w
        bne.s @botanicExit
        jmp (SSZ_Obj274).l
@botanicExit:
        tst.w (v_debuguse).w
        bne.s @done
        move.w (v_player+obX).w,d0
        sub.w obX(a0),d0
        addi.w #89,d0
        cmpi.w #178,d0
        bhs.s @done
        move.w (v_player+obY).w,d0
        sub.w obY(a0),d0
        addi.w #146,d0
        cmpi.w #292,d0
        bhs.s @done
        jsr (GotThroughAct).l
        move.w (v_screenposx).w,d0
        move.w d0,(v_limitleft2).w
        move.w d0,(v_limitright2).w
        move.b #1,(f_lockmulti).w
        move.b #1,(f_lockctrl).w
        jmp (DeleteObject).l
@done:
        bra.w BBZ_Unload

BBZZ_Init:
        bsr.w BBZ_InitObject
        move.l #Map_BBZZoneObjects,obMap(a0)
        move.b #64,obActWid(a0)
        moveq #3,d0
        and.b obStatus(a0),d0
        or.b d0,obRender(a0)
        rts
BBZZ_Display:
        jsr (DisplaySprite).l
        bra.w BBZ_Unload

; Both pressure-switch orientations keep the source's latched link IDs.
BBZZ_WallSwitch:
        tst.b obRoutine(a0)
        bne.s BBZZ_SwitchUpdate
        bsr.s BBZZ_Init
        moveq #0,d0
        move.b obSubtype(a0),d0
        lea BBZZ_WallLinks(pc),a1
        move.b (a1,d0.w),$34(a0)
        bra.s BBZZ_SwitchUpdate
BBZZ_FloorSwitch:
        tst.b obRoutine(a0)
        bne.s BBZZ_SwitchUpdate
        bsr.s BBZZ_Init
        moveq #0,d0
        move.b obSubtype(a0),d0
        lea BBZZ_FloorLinks(pc),a1
        move.b (a1,d0.w),$34(a0)
        bset #0,obRender(a0)
BBZZ_SwitchUpdate:
        move.b #BBZZ_PressureSwitch,obFrame(a0)
        lea (v_player).w,a1
        bsr.s BBZZ_SwitchContact
        bne.s @pressed
        btst #0,(v_playermode+1).w
        beq.s @draw
        lea (v_tails).w,a1
        bsr.s BBZZ_SwitchContact
        beq.s @draw
@pressed:
        move.b #BBZZ_PressureSwitchPressed,obFrame(a0)
        moveq #0,d0
        move.b $34(a0),d0
        lea (v_bbz_effects+16).w,a1
        tst.b (a1,d0.w)
        bne.s @draw
        move.b #1,(a1,d0.w)
        sfx sfx_Switch,0,0,0
@draw:
        moveq #17,d1
        moveq #16,d2
        moveq #17,d3
        move.w obX(a0),d4
        jsr (SolidObject).l
        bra.w BBZZ_Display
BBZZ_SwitchContact:
        move.w obX(a1),d0
        sub.w obX(a0),d0
        btst #0,obRender(a0)
        bne.s @fromLeft
        tst.w d0
        bmi.s @outside
        bra.s @x
@fromLeft:
        tst.w d0
        bpl.s @outside
        neg.w d0
@x:
        move.w d0,d2
        moveq #0,d1
        move.b obWidth(a1),d1
        addq.w #8,d1
        cmp.w d1,d0
        bhi.s @outside
        move.w obY(a1),d0
        sub.w obY(a0),d0
        bpl.s @y
        neg.w d0
@y:
        cmp.w d2,d0
        bhi.s @outside
        moveq #0,d1
        move.b obHeight(a1),d1
        addi.w #16,d1
        cmp.w d1,d0
        bhi.s @outside
        moveq #1,d0
        rts
@outside:
        moveq #0,d0
        rts
BBZZ_WallLinks: dc.b 3,4,7,8,10
BBZZ_FloorLinks: dc.b 0,1,2,5,6,11,12,13,14
        even

BBZZ_LinkDoor:
        tst.b obRoutine(a0)
        bne.s @update
        bsr.w BBZZ_Init
@update:
        moveq #0,d0
        move.b obSubtype(a0),d0
        andi.w #15,d0
        lea (v_bbz_effects+16).w,a1
        tst.b (a1,d0.w)
        beq.s @solid
        cmpi.b #7,$34(a0)
        bhs.s @frame
        addq.b #1,$34(a0)
        bra.s @frame
@solid:
        bsr.s BBZZ_DoorSolid
@frame:
        move.b $34(a0),d0
        addi.b #BBZZ_Door0,d0
        move.b d0,obFrame(a0)
        bra.w BBZZ_Display
BBZZ_DoorSolid:
        addi.w #32,obY(a0)
        moveq #27,d1
        moveq #32,d2
        moveq #33,d3
        move.w obX(a0),d4
        jsr (SolidObject).l
        subi.w #32,obY(a0)
        rts

BBZZ_RingDoor:
        tst.b obRoutine(a0)
        bne.s @update
        bsr.w BBZZ_Init
@update:
        cmpi.w #50,(v_rings).w
        blo.s @solid
        lea (v_player).w,a1
        bsr.w BBZ_GateRange
        bne.s @open
        btst #0,(v_playermode+1).w
        beq.s @frame
        lea (v_tails).w,a1
        bsr.w BBZ_GateRange
        beq.s @frame
@open:
        cmpi.b #7,$34(a0)
        bhs.s @frame
        addq.b #1,$34(a0)
        bra.s @frame
@solid:
        bsr.s BBZZ_DoorSolid
@frame:
        move.b $34(a0),d0
        addi.b #BBZZ_RingGate0,d0
        move.b d0,obFrame(a0)
        bra.w BBZZ_Display

BBZZ_Marker:
        tst.b obRoutine(a0)
        bne.s @draw
        bsr.w BBZZ_Init
        move.b #BBZZ_Marker0,obFrame(a0)
        tst.b obSubtype(a0)
        beq.s @draw
        move.b #BBZZ_Marker1,obFrame(a0)
@draw:
        bra.w BBZZ_Display

; The small six-pose patrol uses the shared enemy collision/reward handling.
BBZZ_Bee:
        tst.b obRoutine(a0)
        bne.s @update
        bsr.w BBZZ_Init
        move.w obX(a0),$30(a0)
        move.w #$300,obVelX(a0)
        move.b #6,obColType(a0)
@update:
        jsr (SpeedToPos).l
        move.w obX(a0),d0
        sub.w $30(a0),d0
        addi.w #128,d0
        cmpi.w #256,d0
        blo.s @animate
        neg.w obVelX(a0)
@animate:
        addq.b #1,$34(a0)
        cmpi.b #6,$34(a0)
        blo.s @pose
        clr.b $34(a0)
@pose:
        move.b $34(a0),d0
        addi.b #BBZZ_Bee0,d0
        move.b d0,obFrame(a0)
        bra.w BBZZ_Display

; Reuse the shared spring collision/partner launch, with Chaotix's strengths
; and its three six-update artwork poses for each placed bumper variant.
BBZZ_Bumper:
        tst.b obRoutine(a0)
        bne.s @update
        bsr.w BBZZ_Init
        move.w #-$C00,spring_pow(a0)
        tst.b obSubtype(a0)
        beq.s @initialized
        move.w #-$A00,spring_pow(a0)
@initialized:
        bra.s @animate
@update:
        tst.w $32(a0)
        beq.s @contact
        subq.w #1,$32(a0)
@contact:
        move.b #2,obRoutine(a0)
        subq.w #8,obY(a0)
        jsr (Spring_Up).l
        cmpi.b #4,obRoutine(a0)
        blo.s @restoreY
@bounce:
        move.w #18,$36(a0)
@restoreY:
        addq.w #8,obY(a0)
@animate:
        moveq #0,d0
        move.b obSubtype(a0),d0
        mulu.w #3,d0
        addi.w #BBZZ_Bumper0,d0
        tst.w $36(a0)
        beq.s @frame
        cmpi.w #12,$36(a0)
        bhi.s @tick
        addq.w #1,d0
        cmpi.w #6,$36(a0)
        bhi.s @tick
        addq.w #1,d0
@tick:
        subq.w #1,$36(a0)
@frame:
        move.b d0,obFrame(a0)
        bra.w BBZZ_Display

; The ceiling-anchor enemy patrols, sends its head up, reels its body in with
; the source damped angular motion, then falls back onto the shared terrain.
BBZZ_Spider:
        tst.b obRoutine(a0)
        bne.s @update
        bsr.w BBZZ_Init
        move.w obX(a0),$30(a0)
        move.w #$100,obVelX(a0)
        move.b #23,obHeight(a0)
        move.b #8,obWidth(a0)
        move.b #$86,obColType(a0)
        bset #0,obRender(a0)
@update:
        tst.l $40(a0)
        bne.s @headReady
        jsr (FindFreeObj).l
        bne.s @headReady
        move.l #BBZZ_SpiderHead,(a1)
        move.l a0,$40(a1)
        move.l a1,$40(a0)
        move.b obRender(a0),obStatus(a1)
        move.w obX(a0),obX(a1)
        move.w obY(a0),obY(a1)
@headReady:
        moveq #0,d0
        move.b $34(a0),d0
        add.w d0,d0
        move.w @states(pc,d0.w),d0
        jsr @states(pc,d0.w)
        tst.b $34(a0)
        beq.s @walkFrame
        move.b #BBZZ_Spider3,obFrame(a0)
        cmpi.b #3,$34(a0)
        beq.s @walkFrame
        if Hybrid32X
        tst.l $40(a0)
        beq.s @draw
        jsr (Mars_QueueRope).l
        endc
        bra.s @draw
@walkFrame:
        addq.b #1,$35(a0)
        move.b $35(a0),d0
        lsr.b #2,d0
        andi.w #3,d0
        cmpi.w #3,d0
        bne.s @walkPose
        moveq #1,d0
@walkPose:
        addi.b #BBZZ_Spider0,d0
        move.b d0,obFrame(a0)
@draw:
        bra.w BBZZ_Display
@states: dc.w @patrol-@states,@waitAnchor-@states,@reel-@states,@fall-@states
@patrol:
        jsr (SpeedToPos).l
        move.w obX(a0),d0
        sub.w $30(a0),d0
        addi.w #128,d0
        cmpi.w #256,d0
        blo.s @approach
        neg.w obVelX(a0)
        bchg #0,obRender(a0)
@approach:
        tst.l $40(a0)
        beq.s @return
        lea (v_player).w,a1
        bsr.s @near
        bne.s @detach
        btst #0,(v_playermode+1).w
        beq.s @return
        lea (v_tails).w,a1
        bsr.s @near
        beq.s @return
@detach:
        move.w obVelX(a0),$44(a0)
        clr.w obVelX(a0)
        move.b #1,$34(a0)
        movea.l $40(a0),a1
        move.b #1,$34(a1)
@return:
        rts
@near:
        move.w obX(a1),d0
        sub.w obX(a0),d0
        addi.w #64,d0
        cmpi.w #128,d0
        scs d0
        tst.b d0
        rts
@waitAnchor:
        rts
@reel:
        subq.w #1,$36(a0)
        bne.s @orbit
        move.b #3,$34(a0)
        clr.w obVelY(a0)
        rts
@orbit:
        moveq #-8,d1
        cmpi.w #$4000,$38(a0)
        bhs.s @acceleration
        neg.w d1
@acceleration:
        add.w d1,$3A(a0)
        cmpi.w #$100,$3A(a0)
        ble.s @negativeLimit
        move.w #$100,$3A(a0)
@negativeLimit:
        cmpi.w #-$100,$3A(a0)
        bge.s @phase
        move.w #-$100,$3A(a0)
@phase:
        move.w $3A(a0),d0
        add.w d0,$38(a0)
        moveq #0,d0
        move.b $38(a0),d0
        jsr (CalcSine).l
        move.w d0,d2
        move.w d1,d0 ; cosine is horizontal, sine is vertical at the hanging phase
        move.w d2,d1
        muls.w $36(a0),d0
        muls.w $36(a0),d1
        asr.l #8,d0
        asr.l #8,d1
        movea.l $40(a0),a1
        add.w obX(a1),d0
        add.w obY(a1),d1
        move.w d0,obX(a0)
        move.w d1,obY(a0)
        rts
@fall:
        addi.w #$38,obVelY(a0)
        cmpi.w #$F00,obVelY(a0)
        ble.s @fallSpeed
        move.w #$F00,obVelY(a0)
@fallSpeed:
        jsr (SpeedToPos).l
        jsr (ObjFloorDist).l
        tst.w d1
        bpl.w @return
        add.w d1,obY(a0)
        clr.w obVelY(a0)
        move.w $44(a0),obVelX(a0)
        clr.b $34(a0)
        movea.l $40(a0),a1
        clr.b $34(a1)
        rts

BBZZ_SpiderHead:
        movea.l $40(a0),a1
        cmpi.l #BBZZ_Spider,(a1)
        bne.w DeleteObject
        tst.b obRoutine(a0)
        bne.s @update
        bsr.w BBZZ_Init
        move.b #BBZZ_Spider4,obFrame(a0)
        move.b #20,obHeight(a0)
@update:
        tst.b $34(a0)
        bne.s @active
        movea.l $40(a0),a1
        move.w obX(a1),obX(a0)
        move.w obY(a1),obY(a0)
        rts
@active:
        cmpi.b #1,$34(a0)
        bne.s @draw
        subq.w #2,obY(a0)
        jsr (ObjHitCeiling).l
        tst.w d1
        bmi.s @attach
        tst.w obY(a0)
        bpl.s @draw
        clr.w obY(a0)
        moveq #0,d1
@attach:
        sub.w d1,obY(a0)
        addi.w #12,obY(a0)
        move.b #2,$34(a0)
        movea.l $40(a0),a1
        move.w obY(a1),d0
        sub.w obY(a0),d0
        move.w d0,$36(a1)
        move.w #$4000,$38(a1)
        move.w #$100,$3A(a1)
        move.b #2,$34(a1)
@draw:
        bra.w BBZZ_Display

; Per-player capture owners avoid locking the other character's controls.
; a1=player, a3=its owner word. Cleared with all other stage effects on entry.
BBZZ_CaptureSlot:
        lea (v_bbz_effects+8).w,a3
        cmpa.w #v_player,a1
        beq.s @done
        addq.w #2,a3
@done:
        rts

        include "_inc/BBZ Lift Paths.asm"
BBZZ_TransportLift:
        tst.b obRoutine(a0)
        bne.s @update
        bsr.w BBZZ_Init
        move.b #BBZZ_Lift,obFrame(a0)
@update:
        moveq #0,d0
        move.b $34(a0),d0
        add.w d0,d0
        move.w @states(pc,d0.w),d0
        jmp @states(pc,d0.w)
@states: dc.w @waiting-@states,@align-@states,@charge-@states,@travel-@states,@arrived-@states,@platform-@states
@waiting:
        ; The lower shell is a floor before departure as well as after arrival.
        bsr.w @solid
        lea (v_player).w,a1
        bsr.w @board
        tst.w $38(a0)
        beq.w @draw
        btst #0,(v_playermode+1).w
        beq.s @checkRiders
        lea (v_tails).w,a1
        bsr.w @board
@checkRiders:
        ; The controlled Sonic or Tails starts it; the CPU partner is optional.
        ; Only actual riders are carried, so a distant partner stays independent.
        clr.b obSolid(a0)
        bclr #3,obStatus(a0)
        move.b #1,$34(a0)
        move.w #15,$36(a0)
@align:
        bsr.w @carry
        subq.w #1,$36(a0)
        bne.w @draw
        move.b #2,$34(a0)
        move.w #130,$36(a0)
        bra.w @draw
@charge:
        bsr.w BBZZ_LiftColors
        bsr.w @carry
        subq.w #1,$36(a0)
        bne.w @draw
        moveq #0,d0
        move.b obSubtype(a0),d0
        mulu.w #6,d0
        lea BBZZ_LiftPaths(pc),a1
        adda.w d0,a1
        move.w (a1)+,$36(a0)
        move.w (a1)+,obVelX(a0)
        move.w (a1)+,obVelY(a0)
        move.b #3,$34(a0)
        bra.w @draw
@travel:
        jsr (SpeedToPos).l
        bsr.w @carry
        subq.w #1,$36(a0)
        bne.w @draw
        clr.w obVelX(a0)
        clr.w obVelY(a0)
        move.b #4,$34(a0)
        clr.w $3C(a0)
        move.w #128,$36(a0)
        bra.s @draw
@arrived:
        bsr.w BBZZ_LiftColors
        bsr.w @carry
        subq.w #1,$36(a0)
        bne.s @draw
        movea.w $38(a0),a1
        bsr.w @release
        tst.w $3A(a0)
        beq.s @released
        movea.w $3A(a0),a1
        bsr.w @release
@released:
        move.b #5,$34(a0)
@platform:
        bsr.w @solid
@draw:
        moveq #0,d0
        cmpi.b #2,$34(a0)
        beq.s @chargingPose
        cmpi.b #3,$34(a0)
        beq.s @openPose
        cmpi.b #4,$34(a0)
        bne.s @liftPose
        move.w $36(a0),d0
        subi.w #89,d0
        bmi.s @closedPose
        cmpi.w #31,d0
        bls.s @liftPose
@openPose:
        moveq #31,d0
        bra.s @liftPose
@chargingPose:
        move.w #120,d0
        sub.w $36(a0),d0
        bmi.s @closedPose
        cmpi.w #31,d0
        bls.s @liftPose
        bra.s @openPose
@closedPose:
        moveq #0,d0
@liftPose:
        addi.w #BBZZ_LiftPose0,d0
        move.b d0,obFrame(a0)
        bra.w BBZZ_Display
@solid:
        moveq #75,d1
        moveq #9,d2
        moveq #10,d3
        move.w obX(a0),d4
        jmp (SolidObject).l
@release:
        bsr.w BBZZ_CaptureSlot
        clr.w (a3)
        bclr #1,obStatus(a1)
        rts
@carry:
        movea.w $38(a0),a1
        moveq #0,d2
        tst.w $3A(a0)
        beq.s @positionPlayer
        moveq #16,d2
        bsr.s @positionPlayer
        movea.w $3A(a0),a1
        moveq #-16,d2
@positionPlayer:
        move.w obX(a0),d0
        add.w d2,d0
        move.w d0,obX(a1)
        move.w obY(a0),d0
        subi.w #10,d0
        moveq #0,d1
        move.b obHeight(a1),d1
        sub.w d1,d0
        move.w d0,obY(a1)
        clr.w obX+2(a1)
        clr.w obY+2(a1)
        clr.w obVelX(a1)
        clr.w obVelY(a1)
        clr.w obInertia(a1)
        clr.b obSpinDash(a1)
        clr.b obAnim(a1)
        clr.b obAngle(a1)
@return:
        rts
@board:
        ; Board from the floor, never by brushing the shell from underneath.
        tst.w (v_debuguse).w
        bne.s @return
        cmpi.b #2,obRoutine(a1)
        bne.s @return
        cmpa.w #v_tails,a1
        bne.s @checkFloor
        tst.b $33(a1) ; a returning/offscreen CPU partner is not a passenger
        bne.s @return
@checkFloor:
        btst #3,obStatus(a1)
        beq.s @return
        bsr.w BBZZ_CaptureSlot
        tst.w (a3)
        bne.s @return
        moveq #0,d0
        move.b $41(a1),d0
        mulu.w #object_size,d0
        lea (v_objspace).w,a2
        adda.w d0,a2
        cmpa.l a0,a2
        bne.s @return
        move.w a0,(a3)
        tst.w $38(a0)
        bne.s @secondRider
        move.w a1,$38(a0)
        bra.s @unroll
@secondRider:
        move.w a1,$3A(a0)
@unroll:
        movem.l a0/a1,-(sp)
        movea.l a1,a0
        jsr (Sonic_ResetOnFloor).l
        movem.l (sp)+,a0/a1
        bclr #3,obStatus(a1)
        rts

BBZZ_PincerEnemy:
        tst.b obRoutine(a0)
        bne.s @update
        bsr.w BBZZ_Init
        move.b #BBZZ_Pincer,obFrame(a0)
        move.w obX(a0),$30(a0)
        move.w obY(a0),$32(a0)
@update:
        tst.w $38(a0)
        bne.w @captured
        moveq #0,d0
        move.b $34(a0),d0
        jsr (CalcSine).l
        asl.w #6,d0
        asr.w #8,d0
        asl.w #5,d1
        asr.w #8,d1
        add.w $30(a0),d0
        tst.b $35(a0)
        bne.s @rightCircle
        subi.w #64,d0
        subq.b #1,$34(a0)
        bne.s @position
        move.b #1,$35(a0)
        move.b #$80,$34(a0)
        bra.s @position
@rightCircle:
        addi.w #64,d0
        addq.b #1,$34(a0)
        cmpi.b #$80,$34(a0)
        bne.s @position
        clr.b $35(a0)
        clr.b $34(a0)
@position:
        move.w d0,obX(a0)
        add.w $32(a0),d1
        move.w d1,obY(a0)
        lea (v_player).w,a1
        bsr.w @contact
        tst.w $38(a0)
        bne.s @draw
        btst #0,(v_playermode+1).w
        beq.s @draw
        lea (v_tails).w,a1
        bsr.w @contact
@draw:
        bra.w BBZZ_Display
@contact:
        tst.w flashtime(a1)
        bne.s @return
        cmpi.b #4,obRoutine(a1)
        bhs.s @return
        bsr.w BBZZ_CaptureSlot
        tst.w (a3)
        bne.s @return
        move.w obX(a1),d0
        sub.w obX(a0),d0
        addi.w #24,d0
        cmpi.w #48,d0
        bhs.s @return
        move.w obY(a1),d0
        sub.w obY(a0),d0
        addi.w #32,d0
        cmpi.w #64,d0
        bhs.s @return
        move.w a1,$38(a0)
        move.w a0,(a3)
        move.w #48,$36(a0)
        clr.w obVelX(a1)
        clr.w obVelY(a1)
        clr.w obInertia(a1)
        clr.b obSpinDash(a1)
        bset #1,obStatus(a1)
@return:
        rts
@captured:
        movea.w $38(a0),a1
        subq.w #1,obY(a0)
        move.w obX(a0),obX(a1)
        move.w obY(a0),d0
        addi.w #48,d0
        move.w d0,obY(a1)
        subq.w #1,$36(a0)
        bne.w @draw
        bsr.w BBZZ_CaptureSlot
        clr.w (a3)
        movem.l a0/a1,-(sp)
        movea.l a0,a2
        movea.l a1,a0
        jsr (HurtSonic).l
        movem.l (sp)+,a0/a1
        moveq #10,d0
        jsr (AddPoints).l
        clr.b obRoutine(a0)
        move.l #ExplosionItem,(a0)
        jmp (ExplosionItem).l


; The original four lift colors advance seven times, once every eight ticks.
BBZZ_LiftColors:
        cmpi.b #7,$3D(a0)
        bhs.s @done
        addq.b #1,$3C(a0)
        cmpi.b #8,$3C(a0)
        bne.s @done
        clr.b $3C(a0)
        addq.b #1,$3D(a0)
        move.b $3D(a0),(v_bbz_effects+3).w
@done:
        rts
