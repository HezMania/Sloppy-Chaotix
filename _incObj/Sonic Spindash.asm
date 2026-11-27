; Sonic 2 spindash mechanics adapted to the native player slot.
Sonic_CheckSpindash:
        tst.b obSpinDash(a0)
        bne.s Sonic_UpdateSpindash
        cmpi.b #id_Duck,obAnim(a0)
        bne.w SpinDash_NotActive
        move.b (v_jpadpress2).w,d0
        andi.b #btnABC,d0
        beq.w SpinDash_NotActive
        move.b #1,obSpinDash(a0)
        clr.w obSpinCharge(a0)
        clr.b obAniFrame(a0)
        move.b #$FF,(v_sonframenum).w
        move.w #sfx_SpinRev,d0
        jsr (PlaySound_Special).l
        bra.w SpinDash_Stay
SpinDash_NotActive:
        moveq #0,d0
        rts

Sonic_UpdateSpindash:
        btst #bitDn,(v_jpadhold2).w
        bne.w SpinDash_Charging
        clr.b obSpinDash(a0)
        move.b #$E,obHeight(a0)
        move.b #7,obWidth(a0)
        addq.w #5,obY(a0)
        jsr (Combi_TestTails).l
        beq.s @height
        subq.w #4,obY(a0) ; Tails' standing radius is $F, not $13
@height:
        jsr (BBZ_ScaleNewRadius).l
        move.b #id_Roll,obAnim(a0)
        move.b #$FF,obNextAni(a0)
        bset #2,obStatus(a0)
        moveq #0,d0
        move.b obSpinCharge(a0),d0
        add.w d0,d0
        move.w SpinDash_Speeds(pc,d0.w),obInertia(a0)
        jsr (Super_IsActor).l
        tst.b d0
        beq.s @ordinaryRelease
        addi.w #$300,obInertia(a0) ; original S2 Super table: B00..F00
@ordinaryRelease:
        move.w obInertia(a0),d0
        subi.w #$800,d0
        add.w d0,d0
        andi.w #$1F00,d0
        neg.w d0
        addi.w #$2000,d0
        cmpa.w #v_player,a0
        bne.s @face
        move.w d0,(v_spindelay).w
@face:
        btst #0,obStatus(a0)
        beq.s @release
        neg.w obInertia(a0)
@release:
        bsr.w Player_RestoreMap
        move.b #$FF,(v_sonframenum).w
        move.w #sfx_SpinRelease,d0
        jsr (PlaySound_Special).l
        bra.s SpinDash_Stay
SpinDash_Speeds:
        dc.w $800,$880,$900,$980,$A00,$A80,$B00,$B80,$C00

SpinDash_Charging:
        move.w obSpinCharge(a0),d0
        lsr.w #5,d0
        sub.w d0,obSpinCharge(a0)
        move.b (v_jpadpress2).w,d0
        andi.b #btnABC,d0
        beq.s SpinDash_Stay
        clr.b obAniFrame(a0)
        addi.w #$200,obSpinCharge(a0)
        cmpi.w #$800,obSpinCharge(a0)
        blo.s @rev
        move.w #$800,obSpinCharge(a0)
@rev:
        move.w #sfx_SpinRev,d0
        jsr (PlaySound_Special).l
SpinDash_Stay:
        clr.w obLookDelay(a0)
        cmpi.w #$60,(v_lookshift).w
        beq.s @floor
        bhs.s @lower
        addq.w #4,(v_lookshift).w
@lower:
        subq.w #2,(v_lookshift).w
@floor:
        bsr.w Sonic_LevelBound
        bsr.w Sonic_AnglePos
        moveq #1,d0
        rts

SpinDash_Animate:
        move.l #Map_SonicSpin,obMap(a0)
        move.b obStatus(a0),d0
        andi.b #1,d0
        andi.b #$FC,obRender(a0)
        or.b d0,obRender(a0)
        moveq #0,d0
        move.b obAniFrame(a0),d0
        move.b @frames(pc,d0.w),obFrame(a0)
        addq.b #1,obAniFrame(a0)
        cmpi.b #10,obAniFrame(a0)
        blo.s @done
        clr.b obAniFrame(a0)
@done:
        rts
@frames: dc.b 0,1,0,2,0,3,0,4,0,5
        even

Player_RestoreMap:
        move.l #Map_Sonic,obMap(a0)
        move.w #$780,obGfx(a0)
        jsr (Combi_TestTails).l
        beq.s @done
        move.l #Map_Tails,obMap(a0)
        move.w #$5C0,obGfx(a0)
@done:
        rts

PlayerCameraX:
        move.w (v_player+obX).w,d0
        tst.w (v_spindelay).w
        beq.s @done
        subi.w #$100,(v_spindelay).w
        moveq #0,d1
        move.b (v_spindelay).w,d1
        lsl.b #2,d1
        addq.b #4,d1
        move.w (v_trackpos).w,d0
        sub.b d1,d0
        lea (v_tracksonic).w,a1
        move.w (a1,d0.w),d0
@done:
        rts

; Springs may interrupt charging before the normal release path runs.
Player_EndSpindash:
        tst.b obSpinDash(a1)
        beq.s @done
        clr.b obSpinDash(a1)
        move.l a0,-(sp)
        movea.l a1,a0
        bsr.w Player_RestoreMap
        movea.l (sp)+,a0
        move.b #$FF,(v_sonframenum).w
        move.b #$FF,(v_tailsframe).w
@done:
        rts
