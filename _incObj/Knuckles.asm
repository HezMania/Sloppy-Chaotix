; S3K Knuckles movement adapted to the engine's shared collision/player system.
; Player modes 4 and 5 owns Sonic's resident renderer bank. No per-frame art transfers.
knuxState: equ v_tailscpu+56 ; 0 jump/ground, 1 glide, 2 falling, 3 slide, 4 climb, 5 ledge
knuxTurn: equ v_tailscpu+57
knuxTimer: equ v_tailscpu+58
knuxWallX: equ v_tailscpu+60

Knuckles_LoadBank:
        movem.l d0-d3/a0,-(sp)
        moveq #-1,d0
        bra.s Knuckles_BankBegin
Knuckles_LoadBankLive:
        movem.l d0-d3/a0,-(sp)
        moveq #-2,d0
        bra.s Knuckles_BankBegin
Knuckles_LoadBankSuper:
        movem.l d0-d3/a0,-(sp)
        moveq #-3,d0
Knuckles_BankBegin:
        move.w sr,-(sp)
        move.w #$2700,sr
        move.w #$FFFF,($A15128).l
        move.w d0,($A15122).l
        ; Pre-level VBlank parks the master before any actor memory changes.
        move.w #$7FFF,d3
@idle:
        cmpi.w #$3210,($A1512C).l
        bne.s @again
        cmpi.w #$51A7,($A1512E).l
        bne.s @again
        cmpi.w #1,($A15128).l
        beq.s @load
@again:
        dbf d3,@idle
        bra.s @done
@load:
        move.l #SonicBankList+$02000000,d0
        cmpi.w #4,(v_playermode).w
        blo.s @send
        move.l #KnucklesBankList+$02000000,d0
@send:
        moveq #0,d1
        move.b (v_placeholdercharacter).w,d1
        subi.w #6,d1
        cmpi.w #3,d1
        bhi.s @portraitReady
        lsl.w #2,d1
        lea Signpost_CloneBanks(pc),a0
        move.l (a0,d1.w),d0
@portraitReady:
        ; Release SlaveWait on the first level; the title has not sent a stage yet.
        clr.l ($A15124).l
        move.l d0,($A15120).l
        clr.w ($A1512A).l
        move.w #$6011,($A15128).l
        move.w #$7FFF,d3
@wait:
        cmpi.w #$6011,($A1512A).l
        beq.s @finish
        dbf d3,@wait
@finish:
        jsr (Combi_LoadSecondaryBank).l
        move.w #1,($A15128).l
@done:
        move.w (sp)+,sr
        movem.l (sp)+,d0-d3/a0
        rts

Signpost_CloneBanks:
        dc.l SignpostMightyBankList+$02000000,SignpostVectorBankList+$02000000
        dc.l SignpostCharmyBankList+$02000000,SignpostEspioBankList+$02000000

Knuckles_Physics:
        moveq #0,d0
        cmpi.w #4,(v_playermode).w
        blo.w Knuckles_NotHandled
        tst.b obSubtype(a0)
        bne.w Knuckles_NotHandled
        btst #1,obStatus(a0)
        bne.s @air
        clr.b (knuxState).w
        rts
@air:
        tst.b $40(a0)
        bne.s @jumpState
        tst.b (knuxState).w
        beq.w Knuckles_NotHandled
        ; Debug exit and external launches clear the shared jumping flag.
        ; They must also release glide/climb control and restore normal radii.
        clr.b (knuxState).w
        move.b #$13,obHeight(a0)
        move.b #9,obWidth(a0)
        rts
@jumpState:
        tst.b (knuxState).w
        bne.w @active
        move.w #-$400,d1
        btst #6,obStatus(a0)
        beq.s @height
        move.w #-$200,d1
@height:
        cmp.w obVelY(a0),d1
        bgt.w Knuckles_NotHandled
        move.b (v_jpadpress2).w,d1
        andi.b #btnABC,d1
        beq.w Knuckles_NotHandled
        move.b #1,(knuxState).w
        clr.b (knuxTurn).w
        move.w #$400,obInertia(a0)
        move.w #$400,obVelX(a0)
        btst #0,obStatus(a0)
        beq.s @start
        move.b #$80,(knuxTurn).w
        neg.w obVelX(a0)
@start:
        addi.w #$200,obVelY(a0)
        bpl.s @radius
        clr.w obVelY(a0)
@radius:
        move.b #10,obHeight(a0)
        move.b #10,obWidth(a0)
        bclr #2,obStatus(a0)
        bclr #4,obStatus(a0)
        clr.b obAngle(a0)
        move.b #id_Roll,obAnim(a0) ; shared enemy/monitor attack classification
@active:
        cmpi.b #4,(knuxState).w
        beq.w Knuckles_Climb
        cmpi.b #5,(knuxState).w
        beq.w Knuckles_Ledge
        cmpi.b #2,(knuxState).w
        beq.w Knuckles_Fall
        cmpi.b #3,(knuxState).w
        beq.w Knuckles_Slide
        move.b (v_jpadhold2).w,d0
        andi.b #btnABC,d0
        beq.w Knuckles_Drop
        cmpi.w #$400,obInertia(a0)
        bhs.s @accelerate
        addq.w #8,obInertia(a0)
        bra.s @turn
@accelerate:
        move.b (knuxTurn).w,d0
        andi.b #$7F,d0
        bne.s @turn
        cmpi.w #$1800,obInertia(a0)
        bhs.s @turn
        addq.w #4,obInertia(a0)
@turn:
        move.b (knuxTurn).w,d0
        btst #bitL,(v_jpadhold2).w
        beq.s @right
        cmpi.b #$80,d0
        beq.s @autoTurn
        tst.b d0
        bpl.s @advanceTurn
        neg.b d0
        bra.s @advanceTurn
@right:
        btst #bitR,(v_jpadhold2).w
        beq.s @autoTurn
        tst.b d0
        beq.s @autoTurn
        bmi.s @advanceTurn
        neg.b d0
        bra.s @advanceTurn
@autoTurn:
        move.b d0,d1
        andi.b #$7F,d1
        beq.s @saveTurn
@advanceTurn:
        addq.b #2,d0
@saveTurn:
        move.b d0,(knuxTurn).w
@sine:
        moveq #0,d0
        move.b (knuxTurn).w,d0
        jsr (CalcSine).l
        muls.w obInertia(a0),d1
        asr.l #8,d1
        move.w d1,obVelX(a0)
        bclr #0,obStatus(a0)
        tst.w d1
        bpl.s @vertical
        bset #0,obStatus(a0)
@vertical:
        cmpi.w #$80,obVelY(a0)
        bge.s @sink
        addi.w #$20,obVelY(a0)
        bra.s @move
@sink:
        subi.w #$20,obVelY(a0)
@move:
        jsr (SpeedToPos).l
        jsr (Sonic_LevelBound).l
        bsr.w Knuckles_WallProbe
        tst.w d1
        bpl.s @floor
        btst #0,obStatus(a0)
        bne.s @leftHit
        add.w d1,obX(a0)
        bra.s @grab
@leftHit:
        sub.w d1,obX(a0)
@grab:
        ; Reject slopes and small protrusions: the upper hand must touch too.
        move.w obY(a0),d2
        subi.w #11,d2
        bsr.w Knuckles_WallAtY
        cmpi.w #3,d1
        bgt.w Knuckles_Drop
        move.b #id_Wait,obAnim(a0)
        move.b #4,(knuxState).w
        move.b #KnuxFrame_B7,obFrame(a0)
        move.w obX(a0),(knuxWallX).w
        clr.w obVelX(a0)
        clr.w obVelY(a0)
        clr.w obInertia(a0)
        bra.w Knuckles_Handled
@floor:
        jsr (Sonic_HitFloor).l
        tst.w d1
        bpl.w Knuckles_Handled
        add.w d1,obY(a0)
        move.b d3,obAngle(a0)
        move.b d3,d0
        addi.b #$20,d0
        andi.b #$C0,d0
        bne.w Knuckles_Land
        move.b #3,(knuxState).w
        move.b #15,(knuxTimer).w
        clr.w obVelY(a0)
        bra.w Knuckles_Handled

Knuckles_Drop:
        move.b #21,obAnim(a0) ; falling from a glide is not an attack
        move.b #2,(knuxState).w
        move.w obVelX(a0),d0
        asr.w #2,d0
        move.w d0,obVelX(a0)
        move.b #$13,obHeight(a0)
        move.b #9,obWidth(a0)
Knuckles_Fall:
        jsr (Sonic_JumpDirection).l
        jsr (ObjectFall).l
        btst #6,obStatus(a0)
        beq.s @dryFall
        subi.w #$28,obVelY(a0)
@dryFall:
        jsr (Sonic_LevelBound).l
        jsr (Sonic_Floor).l
        btst #1,obStatus(a0)
        bne.s Knuckles_Handled
        clr.b (knuxState).w
        bra.s Knuckles_Handled

Knuckles_Slide:
        subq.b #1,(knuxTimer).w
        bmi.s Knuckles_Land
        move.w obVelX(a0),d0
        asr.w #4,d0
        sub.w d0,obVelX(a0)
        jsr (SpeedToPos).l
        jsr (Sonic_HitFloor).l
        cmpi.w #14,d1
        bgt.s Knuckles_Drop
        add.w d1,obY(a0)
        bra.s Knuckles_Handled
Knuckles_Land:
        subi.w #9,obY(a0)
Knuckles_LedgeLand:
        move.b #$13,obHeight(a0)
        move.b #9,obWidth(a0)
        clr.b (knuxState).w
        jsr (Sonic_ResetOnFloor).l
        move.b #id_Walk,obAnim(a0)
        move.w obVelX(a0),obInertia(a0)
Knuckles_Handled:
        moveq #1,d0
Knuckles_NotHandled:
        rts

Knuckles_WallProbe:
        move.w obY(a0),d2
Knuckles_WallAtY:
        move.w obX(a0),d3
        move.w #$10,a3
        clr.w d6
        addi.w #10,d3
        btst #0,obStatus(a0)
        beq.s @find
        subi.w #20,d3
        eori.w #$F,d3
        move.w #-$10,a3
        move.w #$800,d6
@find:
        lea (v_anglebuffer).w,a4
        moveq #14,d5
        jmp (FindWall).l

Knuckles_Climb:
        move.w obX(a0),d0
        cmp.w (knuxWallX).w,d0
        bne.w Knuckles_Drop
        btst #3,obStatus(a0)
        bne.w Knuckles_Drop
        move.b (v_jpadpress2).w,d0
        andi.b #btnABC,d0
        beq.s @vertical
        clr.b (knuxState).w
        move.b #1,$40(a0)
        bset #2,obStatus(a0)
        move.b #id_Roll,obAnim(a0)
        move.b #$E,obHeight(a0)
        move.b #7,obWidth(a0)
        move.w #-$380,obVelY(a0)
        move.w #-$400,obVelX(a0)
        btst #0,obStatus(a0)
        beq.s @flip
        neg.w obVelX(a0)
@flip:
        bchg #0,obStatus(a0)
        bra.w Knuckles_Handled
@vertical:
        btst #bitUp,(v_jpadhold2).w
        beq.s @down
        move.w obY(a0),d2
        subi.w #11,d2
        bsr.w Knuckles_WallAtY
        cmpi.w #4,d1
        bge.s @ledge
        jsr (Sonic_DontRunOnWalls).l
        tst.w d1
        bmi.w Knuckles_Handled
        subq.w #1,obY(a0)
        bra.s @limit
@down:
        btst #bitDn,(v_jpadhold2).w
        beq.s @checkFloor
        addq.w #1,obY(a0)
        bsr.w Knuckles_WallProbe
        cmpi.w #3,d1
        bgt.w Knuckles_Drop
@checkFloor:
        jsr (Sonic_HitFloor).l
        tst.w d1
        bpl.s @limit
        add.w d1,obY(a0)
        bra.w Knuckles_Land
@limit:
        move.w (v_limittop2).w,d0
        addi.w #16,d0
        cmp.w obY(a0),d0
        ble.w Knuckles_Handled
        move.w d0,obY(a0)
        bra.w Knuckles_Handled
@ledge:
        move.b #5,(knuxState).w
        clr.b (knuxTimer).w
        bra.w Knuckles_Handled

Knuckles_Ledge:
        moveq #0,d0
        move.b (knuxTimer).w,d0
        addq.b #1,(knuxTimer).w
        cmpi.w #24,d0
        bhs.w Knuckles_LedgeLand
        divu.w #6,d0
        swap d0
        tst.w d0
        bne.w Knuckles_Handled
        swap d0
        add.w d0,d0
        lea Knuckles_LedgeSteps(pc),a1
        move.b 1(a1,d0.w),d1
        ext.w d1
        add.w d1,obY(a0)
        move.b (a1,d0.w),d0
        ext.w d0
        btst #0,obStatus(a0)
        beq.s @right
        neg.w d0
@right:
        add.w d0,obX(a0)
        bra.w Knuckles_Handled
Knuckles_LedgeSteps:
        dc.b 3,-3,8,-10,-8,-12,8,-5

Knuckles_Animate:
        move.b obAnim(a0),d0
        cmp.b obNextAni(a0),d0
        beq.s @sameAnimation
        move.b d0,obNextAni(a0)
        clr.b obAniFrame(a0)
        clr.b obTimeFrame(a0)
@sameAnimation:
        move.b obStatus(a0),d0
        andi.b #1,d0
        andi.b #$FC,obRender(a0)
        or.b d0,obRender(a0)
        cmpi.b #2,obRoutine(a0)
        beq.s @alive
        clr.b (knuxState).w
        move.b #$13,obHeight(a0)
        move.b #9,obWidth(a0)
@alive:
        lea Knuckles_AnimIdle(pc),a1
        moveq #7,d2
        moveq #0,d0
        move.b obAnim(a0),d0
        cmpi.w #$1F,d0
        bhi.s @state
        add.w d0,d0
        lea Knuckles_Animations(pc),a1
        adda.w (a1,d0.w),a1
@state:
        tst.b obSpinDash(a0)
        beq.s @ability
        lea Knuckles_AnimSpin(pc),a1
        moveq #1,d2
@ability:
        cmpi.b #4,(knuxState).w
        bne.s @abilityScript
        move.b (v_jpadhold2).w,d0
        andi.b #btnUp+btnDn,d0
        beq.w @done
@abilityScript:
        moveq #0,d0
        move.b (knuxState).w,d0
        beq.s @normal
        lea Knuckles_AbilityAnimations(pc),a1
        add.w d0,d0
        adda.w (a1,d0.w),a1
        bra.s @animate
@normal:
        cmpi.b #id_Roll,obAnim(a0)
        beq.s @rollingSpeed
        cmpi.b #id_Roll2,obAnim(a0)
        beq.s @rollingSpeed
        cmpi.b #id_Walk,obAnim(a0)
        bne.s @animate
        move.w obInertia(a0),d0
        bpl.s @speed
        neg.w d0
@speed:
        cmpi.w #$600,d0
        blo.s @walking
        lea Knuckles_AnimRun(pc),a1
@walking:
        lsr.w #8,d0
        moveq #8,d2
        sub.w d0,d2
        bpl.s @animate
        moveq #0,d2
        bra.s @animate
@rollingSpeed:
        move.w obInertia(a0),d0
        bpl.s @rollAbs
        neg.w d0
@rollAbs:
        lsr.w #8,d0
        moveq #4,d2
        sub.w d0,d2
        bpl.s @animate
        moveq #0,d2
@animate:
        move.l a1,d0
        ; Script lengths are explicit; no S1 mapping/DPLC lookup is involved.
        subq.b #1,obTimeFrame(a0)
        bpl.s @pose
        move.b d2,obTimeFrame(a0)
        addq.b #1,obAniFrame(a0)
@pose:
        moveq #0,d0
        move.b obAniFrame(a0),d0
        cmp.b (a1),d0
        blo.s @frame
        tst.b (knuxState).w
        bne.s @loop
        cmpi.b #id_LookUp,obAnim(a0)
        beq.s @holdLast
        cmpi.b #id_Duck,obAnim(a0)
        beq.s @holdLast
        cmpi.b #id_Stop,obAnim(a0)
        beq.s @resumeWalk
        cmpi.b #id_Spring,obAnim(a0)
        beq.s @resumeWalk
        cmpi.b #id_GetAir,obAnim(a0)
        bne.s @loop
@resumeWalk:
        move.b #id_Walk,obAnim(a0)
        lea Knuckles_AnimWalk(pc),a1
@loop:
        clr.b obAniFrame(a0)
        moveq #0,d0
        bra.s @frame
@holdLast:
        move.b (a1),d0
        subq.b #1,d0
        move.b d0,obAniFrame(a0)
@frame:
        move.b 1(a1,d0.w),obFrame(a0)
        cmpi.b #1,(knuxState).w
        bne.s @ledgeFrame
        move.b #KnuxFrame_C0,obFrame(a0)
        move.b (knuxTurn).w,d0
        andi.b #$7F,d0
        beq.s @done
        move.b #KnuxFrame_C1,obFrame(a0)
        cmpi.b #$30,d0
        blo.s @done
        cmpi.b #$50,d0
        bhi.s @done
        move.b #KnuxFrame_C2,obFrame(a0)
        bra.s @done
@ledgeFrame:
        cmpi.b #5,(knuxState).w
        bne.s @done
        moveq #0,d0
        move.b (knuxTimer).w,d0
        divu.w #6,d0
        andi.w #3,d0
        lea Knuckles_LedgeFrames(pc),a1
        move.b (a1,d0.w),obFrame(a0)
@done:
        rts
Knuckles_LedgeFrames:
        dc.b KnuxFrame_BD,KnuxFrame_BE,KnuxFrame_BF,KnuxFrame_D2
        include "32x/generated/knuckles-animations.asm"
