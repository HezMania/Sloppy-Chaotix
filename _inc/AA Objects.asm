; Amazing Arena: original source mechanics in native S3K slots.
; Local fields30/32 route counter/index;34/36 culling origins;38 hold;
; 3A signal;3C state;3E scale /3F capturemask;40 parent/path;44 auxiliary.
        include "32x/generated/aa-object-ids.asm"
AA_Init:
        ; Same native slot setup as SSZ_Init, with the AA mapping identity.
        move.b #2,obRoutine(a0)
        move.b #$44,obRender(a0)
        moveq #3,d0
        and.b obStatus(a0),d0
        or.b d0,obRender(a0)
        move.l #Map_AAObjects,obMap(a0)
        move.w #3*$80,obPriority(a0)
        move.b #64,obActWid(a0)
        move.w obX(a0),$34(a0)
        move.w obY(a0),$36(a0)
        move.w #$100,$3E(a0)
        rts
AA_Display:
        ; AA_Init already marks every visible AA object for the resident32X.
        if Hybrid32X
        jsr (Mars_QueueAAObject).l
        else
        jsr (DisplaySprite).l
        endc
        jmp (SSZ_Unload).l
; Source-owned children are deleted by their parent, never independently
; culled. Each child validates its parent's live callback before drawing.
AA_ChildDisplay:
        if Hybrid32X
        jmp (Mars_QueueAAObject).l
        else
        jmp (DisplaySprite).l
        endc
AA_Delete:
        jmp (SSZ_Delete).l
AA_Solid:
        jmp (SSZ_Solid).l
AA_Touch:
        jmp (SSZ_AnyTouch).l
AA_Standing:
        jmp (SSZ_AnyStanding).l
AA_StandingSlot:
        move.w a0,d0
        subi.w #v_objspace&$FFFF,d0
        mulu.w #886,d0
        swap d0
        move.b d0,obDelayAni(a0)
        rts
AA_Release:
        jmp (SSZ_Release).l
AA_Carry:
        jmp (SSZ_Carry).l
AA_Capture:
        jmp (SSZ_Capture).l
AA_UpdateOrigin:
        move.w obX(a0),$34(a0)
        move.w obY(a0),$36(a0)
        rts

; Exact source direction buttons, with the original sticky activation latch.
; a2 points to x.w,y.w,buttonkind.w,unused.w. Parent receives3A.b=1.
AA_SpawnButton:
        jsr (FindFreeObj).l
        bne.w @done
        move.l #AA_Button,(a1)
        move.w (a2),obX(a1)
        move.w 2(a2),obY(a1)
        move.b 5(a2),obSubtype(a1)
        move.l a0,$40(a1)
        move.l a1,$40(a0)
@done:
        rts
AA_Button:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w AA_Init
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
        cmpi.l #AA_Obj004,(a2)
        beq.w @valid
        cmpi.l #AA_Obj00C,(a2)
        beq.w @valid
        cmpi.l #AA_Obj2F0,(a2)
        beq.w @valid
        cmpi.l #AA_Obj2F4,(a2)
        bne.w AA_Delete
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
        addi.w #AA_Frame_148_0,d0
        add.b $3C(a0),d0
        move.b d0,obFrame(a0)
        bsr.w AA_Solid
        bra.w AA_ChildDisplay
@actor:
        cmpi.b #4,obRoutine(a1)
        bhs.w @done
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
        ; Match the shared solid body's eleven-pixel side allowance, not
        ; the smaller touch rectangle which left a gap before activation.
        moveq #0,d5
        move.b obWidth(a1),d5
        cmpi.w #11,d5
        bhs.s @widthReady
        moveq #11,d5
@widthReady:
        moveq #0,d6
        move.b obWidth(a0),d6
        add.w d6,d5
        cmp.w d5,d0
        bhi.w @done
        moveq #0,d6
        move.b obHeight(a1),d6
        addq.w #1,d6 ; include the one-pixel standing separation
        moveq #0,d4
        move.b obHeight(a0),d4
        add.w d4,d6
        cmp.w d6,d1
        bhi.w @done
        ; Choose the contact face by penetration, accounting for both radii.
        ; Raw center distances rejected valid contact on narrow side buttons.
        sub.w d0,d5
        sub.w d1,d6
        move.b obSubtype(a0),d4
        andi.w #3,d4
        cmpi.w #2,d4
        bhs.w @horizontal
        cmp.w d5,d6
        bhi.w @done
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
        cmp.w d6,d5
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

; Mandatory generator controller. Source procedural mesh5, not a countdown.
AA_Obj00C:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w AA_Init
        move.l #Map_AAMesh,obMap(a0)
        clr.b obFrame(a0)
        move.b #$69,obAnim(a0)
        move.w #60,$38(a0)
        moveq #0,d0
        move.b obRespawnNo(a0),d0
        lea (v_objstate+2).w,a1
        btst #0,(a1,d0.w)
        beq.w @fresh
        move.b #1,$3A(a0)
@fresh:
        moveq #0,d0
        move.b obSubtype(a0),d0
        lsl.w #3,d0
        lea AA_PowerButtons(pc),a2
        adda.w d0,a2
        bsr.w AA_SpawnButton
@update:
        tst.l $40(a0)
        bne.w @buttonReady
        moveq #0,d0
        move.b obSubtype(a0),d0
        lsl.w #3,d0
        lea AA_PowerButtons(pc),a2
        adda.w d0,a2
        bsr.w AA_SpawnButton
@buttonReady:
        tst.b $3A(a0)
        beq.w @animate
        bset #0,(v_aa_effects+12).w
        moveq #0,d0
        move.b obRespawnNo(a0),d0
        lea (v_objstate+2).w,a1
        bset #0,(a1,d0.w)
@animate:
        btst #0,(v_aa_effects+12).w
        beq.w AA_Display
        subq.w #1,$38(a0)
        bne.w AA_Display
        move.w #2,$38(a0)
        addq.b #1,obAngle(a0)
        bra.w AA_Display

; Optional palette-wheel controller is enabled only after the power switch.
AA_Obj004:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w AA_Init
        moveq #0,d0
        move.b obSubtype(a0),d0
        lsl.w #3,d0
        lea AA_PaletteButtons(pc),a2
        adda.w d0,a2
        bsr.w AA_SpawnButton
        move.w (v_aa_time).w,d0
        andi.w #7,d0
        add.w d0,d0
        lea AA_WheelPhases(pc),a1
        move.w (a1,d0.w),$30(a0)
        addq.w #2,d0
        andi.w #14,d0
        move.w (a1,d0.w),$32(a0)
        moveq #0,d0
        move.b obRespawnNo(a0),d0
        beq.w @update
        lea (v_objstate+2).w,a1
        btst #0,(a1,d0.w)
        beq.w @update
        move.b #2,$3C(a0)
@update:
        moveq #1,d6
@mesh:
        btst d6,$44(a0)
        bne.w @next
        jsr (FindFreeObj).l
        bne.w @next
        bset d6,$44(a0)
        move.l #AA_WheelMesh,(a1)
        move.w obX(a0),obX(a1)
        move.w obY(a0),obY(a1)
        move.b d6,obSubtype(a1)
        move.l a0,$40(a1)
@next:
        dbf d6,@mesh
        tst.l $40(a0)
        bne.w @buttonReady
        moveq #0,d0
        move.b obSubtype(a0),d0
        lsl.w #3,d0
        lea AA_PaletteButtons(pc),a2
        adda.w d0,a2
        bsr.w AA_SpawnButton
@buttonReady:
        tst.b $3C(a0)
        bne.w @turn
        btst #0,(v_aa_effects+12).w
        beq.w @keep
        tst.b $3A(a0)
        beq.w @keep
        move.b #1,$3C(a0)
        moveq #0,d0
        move.b obRespawnNo(a0),d0
        beq.w @advanceTime
        lea (v_objstate+2).w,a1
        bset #0,(a1,d0.w)
@advanceTime:
        addq.w #1,(v_aa_time).w
        andi.w #7,(v_aa_time).w
        jsr (AA_OnPaletteSwitch).l
@turn:
        cmpi.b #2,$3C(a0)
        beq.w @keep
        addi.w #$10,$30(a0)
        move.w $30(a0),d0
        cmp.w $32(a0),d0
        bne.w @keep
        move.b #2,$3C(a0)
@keep:
        jmp (SSZ_Unload).l
AA_WheelMesh:
        movea.l $40(a0),a2
        cmpi.l #AA_Obj004,(a2)
        bne.w AA_Delete
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w AA_Init
        move.l #Map_AAMesh,obMap(a0)
        move.b #$60,obAnim(a0)
        move.b obSubtype(a0),d0
        addq.b #1,d0
        move.b d0,obFrame(a0)
@update:
        move.w $30(a2),d0
        tst.b obSubtype(a0)
        beq.w @angle
        lsr.w #8,d0
@angle:
        move.b d0,obAngle(a0)
        bra.w AA_ChildDisplay
AA_WheelPhases: dc.w $E000,0,$2000,$4000,$6000,$8000,$A000,$C000

; AA5 uses the sourceA8 rectangle; AC entries need the mandatory power flag.
AA_Exit:
        tst.w (v_debuguse).w
        bne.w @done
        btst #0,(v_aa_effects+12).w
        beq.w @done
        move.b #80,obWidth(a0)
        move.b #64,obHeight(a0)
        cmpi.b #$AC,obSubtype(a0)
        bne.w @touch
        btst #0,(v_aa_effects+12).w
        beq.w @done
        move.b #127,obHeight(a0)
@touch:
        lea (v_player).w,a1
        jsr (SSZ_Touch).l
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

; Exact original switch coordinates, source subtype ordering.
AA_PowerButtons:
        dc.w $700,$FAE,7,0
        dc.w $780,$AA7,7,0
        dc.w $71A,$780,5,0
        dc.w $9D8,$B40,5,0
        dc.w $520,$8C0,5,0
AA_PaletteButtons:
        dc.w $790,$A80,5,0
        dc.w $900,$876,7,0
        dc.w $5EA,$E80,4,0
        dc.w $900,$CE4,6,0
        dc.w $41A,$E00,5,0
AA_GateButtons:
        dc.w $180,$A30,2,0
        dc.w $700,$DD0,3,0
        dc.w $280,$990,2,0
        dc.w $6F0,$880,1,0
        dc.w $A70,$400,1,0
        dc.w $640,$940,1,0
        dc.w $5A0,$800,1,0
        dc.w $480,$E10,3,0
        dc.w $900,$D10,3,0
        dc.w $D80,$A90,2,0
        dc.w $A40,$340,1,0
AA_TallGateButtons:
        dc.w $870,$B00,1,0
        dc.w $7D0,$880,1,0
        dc.w $8D0,$D80,1,0
        dc.w $2D0,$E80,1,0

; AA's trigger/priority region is not a solid block.
AA_Obj008:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w AA_Init
        move.b #AA_Frame_008_0,obFrame(a0)
        move.b #64,obWidth(a0)
        move.b #32,obHeight(a0)
@update:
        bclr #3,obGfx+1(a0)
        bclr #7,obGfx(a0)
        bsr.w AA_Touch
        bcc.w AA_Display
        bset #3,obGfx+1(a0)
        bset #7,obGfx(a0)
        bra.w AA_Display
AA_Obj178:
        tst.b obRoutine(a0)
        bne.w AA_Display
        bsr.w AA_Init
        move.b #AA_Frame_178_0,obFrame(a0)
        bra.w AA_Display
AA_Obj044:
        tst.b obRoutine(a0)
        bne.w AA_Display
        bsr.w AA_Init
        move.b #AA_Frame_044_0,obFrame(a0)
        move.b #16,obWidth(a0)
        move.b #16,obHeight(a0)
        bra.w AA_Display

AA_Obj140:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w AA_Init
        move.b #AA_Frame_140_0,obFrame(a0)
        move.b #64,obWidth(a0)
        move.b #16,obHeight(a0)
        bsr.w AA_StandingSlot
        move.w #60,$38(a0)
@update:
        cmpi.b #2,$3C(a0)
        beq.w @hidden
        bsr.w AA_VerticalContacts
        tst.b $3C(a0)
        bne.w @count
        tst.b $3F(a0)
        beq.w AA_Display
        move.b #1,$3C(a0)
@count:
        subq.w #1,$38(a0)
        bne.w AA_Display
        move.b #2,$3C(a0)
        jsr (SSZ_DetachBoth).l
        move.l d7,-(sp)
        moveq #3,d7
@piece:
        jsr (FindFreeObj).l
        bne.w @next
        move.l #AA_BridgePiece,(a1)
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
        move.l (sp)+,d7
        sfx sfx_Collapse,0,0,0
@hidden:
        jmp (SSZ_Unload).l
AA_BridgePiece:
        tst.b obRoutine(a0)
        bne.w @fall
        bsr.w AA_Init
        moveq #0,d0
        move.b obSubtype(a0),d0
        addi.w #AA_Frame_140_1,d0
        move.b d0,obFrame(a0)
        move.b #16,obActWid(a0)
@fall:
        jsr (ObjectFall).l
        move.w obY(a0),d0
        sub.w (v_screenposy).w,d0
        cmpi.w #320,d0
        bgt.w AA_Delete
        bra.w AA_Display

; Source animated solid assembly: nine poses, three updates each.
AA_Obj050:
        tst.b obRoutine(a0)
        bne.w @retry
        bsr.w AA_Init
        move.b #16,obWidth(a0)
        move.b #24,obHeight(a0)
@retry:
        tst.b $44(a0)
        bne.w @update
        jsr (FindFreeObj).l
        bne.w @update
        move.b #1,$44(a0)
        move.l #AA_ObstacleFront,(a1)
        move.l a0,$40(a1)
        move.w obX(a0),obX(a1)
        move.w obY(a0),obY(a1)
@update:
        addq.w #1,$30(a0)
        moveq #0,d0
        move.w $30(a0),d0
        divu.w #27,d0
        swap d0
        andi.l #$FFFF,d0
        divu.w #3,d0
        addi.w #AA_Frame_050_0,d0
        move.b d0,obFrame(a0)
        bsr.w AA_Solid
        bra.w AA_Display
AA_ObstacleFront:
        movea.l $40(a0),a2
        cmpi.l #AA_Obj050,(a2)
        bne.w AA_Delete
        tst.b obRoutine(a0)
        bne.w AA_ChildDisplay
        bsr.w AA_Init
        move.b #AA_Frame_04C_0,obFrame(a0)
        move.w #2*$80,obPriority(a0)
        bra.w AA_ChildDisplay

; Six source catapult variants: their plunger moves0.5px per occupied update.
AA_Obj034:
        tst.b obRoutine(a0)
        bne.w @retry
        bsr.w AA_Init
        moveq #0,d0
        move.b obSubtype(a0),d0
        divu.w #3,d0
        addi.w #AA_Frame_034_0,d0
        move.b d0,obFrame(a0)
@retry:
        tst.b $44(a0)
        bne.w AA_Display
        jsr (FindFreeObj).l
        bne.w AA_Display
        move.b #1,$44(a0)
        move.l #AA_Catapult,(a1)
        move.l a0,$40(a1)
        move.w obX(a0),obX(a1)
        move.w obY(a0),obY(a1)
        subi.w #48,obY(a1)
        move.b obSubtype(a0),obSubtype(a1)
        bra.w AA_Display
AA_Catapult:
        movea.l $40(a0),a2
        cmpi.l #AA_Obj034,(a2)
        bne.w AA_Delete
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w AA_Init
        move.b #32,obWidth(a0)
        move.b #8,obHeight(a0)
        ; Fixed native slot identity for standing-owner bookkeeping.
        bsr.w AA_StandingSlot
        moveq #0,d0
        move.b obSubtype(a0),d0
        divu.w #3,d0
        swap d0
        addi.w #AA_Frame_038_0,d0
        move.b d0,obFrame(a0)
        jsr (FindFreeObj).l
        bne.w @update
        move.l #AA_CatapultShaft,(a1)
        move.l a0,$40(a1)
        move.w obX(a0),obX(a1)
        move.w obY(a0),obY(a1)
@update:
        cmpi.b #1,$3C(a0)
        beq.w @recoil
        bsr.w AA_CatapultContacts
        bcc.w @unweighted
        addi.w #$80,$38(a0)
        cmpi.w #$1000,$38(a0)
        blo.w @position
        move.b #1,$3C(a0)
        clr.w $3A(a0)
        moveq #0,d0
        move.b obSubtype(a0),d0
        divu.w #3,d0
        swap d0
        add.w d0,d0
        lea AA_CatapultLaunch(pc),a1
        move.w (a1,d0.w),d3
        moveq #0,d2
        bsr.w AA_CatapultLaunchContacts
        sfx sfx_Spring,0,0,0
        bra.w AA_ChildDisplay
@unweighted:
        tst.w $38(a0)
        beq.w @position
        subi.w #$80,$38(a0)
@position:
        move.w $38(a0),d0
        lsr.w #8,d0
        add.w $36(a0),d0
        move.w d0,obY(a0)
        bra.w AA_ChildDisplay
@recoil:
        move.w $3A(a0),d0
        addq.w #2,$3A(a0)
        lea AA_CatapultRecoil(pc),a1
        move.w (a1,d0.w),d0
        move.w d0,$38(a0)
        bne.w @position
        clr.b $3C(a0)
        bra.w @position
; Source0038 calls sub_88F980(mode1) once per actor: rectangular contact
; followed by vertical-only resolution. It never performs S1 side pushing or
; crushing. Reuse the contact result for weighting instead of testing twice.
; A mechanical launch must retain its full impulse when jump is released.
; SSZ_Launch marks a button-controlled jump; clear only that state here,
; matching native spring launches without changing other SSZ launch users.
AA_CatapultLaunchContacts:
        lea (v_player).w,a1
        bsr.s @actor
        btst #0,(v_playermode+1).w
        beq.s @done
        lea (v_tails).w,a1
@actor:
        jsr (SSZ_CaptureContact).l
        bcc.s @done
        jsr (SSZ_Launch).l
        clr.b $40(a1)
@done:
        rts

AA_CatapultContacts:
AA_VerticalContacts:
        clr.b $3F(a0)
        lea (v_player).w,a1
        bsr.w AA_CatapultActor
        btst #0,(v_playermode+1).w
        beq.w @result
        tst.b (v_tails+$33).w
        bne.w @result
        lea (v_tails).w,a1
        bsr.w AA_CatapultActor
@result:
        tst.b $3F(a0)
        beq.w @none
        ori #1,ccr
        rts
@none:
        andi #$FE,ccr
        rts
AA_CatapultActor:
AA_VerticalActor:
        cmpi.b #4,obRoutine(a1)
        bhs.w @leave
        tst.w obVelY(a1)
        bmi.w @leave
        tst.w (v_debuguse).w
        bne.w @leave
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
        moveq #0,d0
        move.b obHeight(a1),d0
        moveq #0,d2
        move.b obHeight(a0),d2
        add.w d2,d0
        move.w obY(a1),d1
        sub.w obY(a0),d1
        add.w d0,d1
        add.w d0,d0
        cmp.w d0,d1
        bhi.w @leave
        ; Preserve S1 standing ownership when landing from another platform.
        cmpa.w #v_player&$FFFF,a1
        bne.w @face
        btst #3,obStatus(a1)
        beq.w @face
        move.b obDelayAni(a0),d1
        cmp.b $41(a1),d1
        beq.w @face
        moveq #0,d1
        move.b $41(a1),d1
        mulu.w #object_size,d1
        addi.l #v_objspace&$FFFFFF,d1
        movea.l d1,a2
        bclr #3,obStatus(a2)
        clr.b obSolid(a2)
@face:
        ; The source snaps either face vertically, then adds one pixel.
        lsr.w #1,d0
        move.w obY(a0),d1
        cmp.w obY(a1),d1
        bge.w @above
        neg.w d0
@above:
        sub.w d0,d1
        addq.w #1,d1
        move.w d1,obY(a1)
        clr.w obVelY(a1)
        move.w obVelX(a1),obInertia(a1)
        btst #1,obStatus(a1)
        beq.w @grounded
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
        rts
@leave:
        move.b obDelayAni(a0),d0
        cmp.b $41(a1),d0
        bne.w @done
        bclr #3,obStatus(a1)
@done:
        rts
AA_CatapultLaunch: dc.w -$A00,-$C00,-$F00
AA_CatapultRecoil: dc.w $900,$780,$600,$480,$200,0
AA_CatapultShaft:
        movea.l $40(a0),a2
        cmpi.l #AA_Catapult,(a2)
        bne.w AA_Delete
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w AA_Init
        move.b #AA_Frame_03C_0,obFrame(a0)
        move.w #4*$80,obPriority(a0)
@update:
        move.w obX(a2),obX(a0)
        move.w obY(a2),obY(a0)
        bra.w AA_ChildDisplay

; Fixed source path bytecode. Durations and8.8velocities are exact; eventFFFF
; ends a route only after the source interpreter has loaded its next record.
AA_RouteStep:
        moveq #0,d6
        subq.w #1,$30(a0)
        bpl.w @counter
        clr.w $32(a0)
        bra.w @load
@counter:
        bne.w @done
@load:
        movea.l $40(a0),a1
        adda.w $32(a0),a1
        move.w (a1)+,d0
        bmi.w @command
        move.w d0,$30(a0)
        move.w (a1)+,obVelX(a0)
        move.w (a1),obVelY(a0)
        addq.w #6,$32(a0)
@done:
        rts
@command:
        andi.w #3,d0
        beq.w @restart
        cmpi.w #1,d0
        beq.w @stop
        cmpi.w #2,d0
        beq.w @previous
        addq.w #2,a1
        move.w (a1),d6
        addq.w #6,$32(a0)
        bra.w @load
@restart:
        clr.w $32(a0)
        bra.w @load
@stop:
        clr.w obVelX(a0)
        clr.w obVelY(a0)
        addq.w #6,$32(a0)
        rts
@previous:
        subq.w #6,$32(a0)
        bra.w @load

AA_Obj01C:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w AA_Init
        move.b #AA_Frame_01C_0,obFrame(a0)
        move.b #40,obWidth(a0)
        move.b #16,obHeight(a0)
        bsr.w AA_StandingSlot
@update:
        cmpi.b #1,$3C(a0)
        beq.w @hold
        cmpi.b #2,$3C(a0)
        beq.w @route
        cmpi.b #3,$3C(a0)
        beq.w @leave
        bsr.w AA_VerticalContacts
        bcc.w AA_Display
        bsr.w AA_Capture
        move.w #120,$38(a0)
        move.b #1,$3C(a0)
        bra.w AA_Display
@hold:
        bsr.w AA_Carry
        subq.w #1,$38(a0)
        bne.w AA_Display
        moveq #0,d0
        move.b obSubtype(a0),d0
        lsl.w #2,d0
        lea AA_Routes_01C_Out(pc),a1
        tst.b $44(a0)
        beq.w @path
        lea AA_Routes_01C_Back(pc),a1
@path:
        move.l (a1,d0.w),$40(a0)
        clr.w $30(a0)
        clr.w $32(a0)
        move.b #2,$3C(a0)
        bra.w AA_Display
@route:
        bsr.w AA_RouteStep
        cmpi.b #$FF,d6
        beq.w @arrive
        jsr (SpeedToPos).l
        bsr.w AA_Carry
        bsr.w AA_UpdateOrigin
        jsr (DisplaySprite).l
        rts
@arrive:
        clr.w obVelX(a0)
        clr.w obVelY(a0)
        bsr.w AA_Release
        eori.b #1,$44(a0)
        move.b #3,$3C(a0)
        bra.w AA_Display
@leave:
        bsr.w AA_VerticalContacts
        move.b #64,obWidth(a0)
        move.b #64,obHeight(a0)
        bsr.w AA_Touch
        scs d0 ; Restoring dimensions below clears CCR carry: retain contact.
        move.b #40,obWidth(a0)
        move.b #16,obHeight(a0)
        tst.b d0
        bne.w AA_Display
        clr.b $3C(a0)
        bra.w AA_Display

; Original capture pod pulls both actors2pixels/axis for120ticks, transports
; them along one of nine source routes, and releases at the end.
AA_Obj174:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w AA_Init
        move.b #AA_Frame_174_0,obFrame(a0)
        move.b #16,obWidth(a0)
        move.b #16,obHeight(a0)
@update:
        cmpi.b #1,$3C(a0)
        beq.w @pull
        cmpi.b #2,$3C(a0)
        beq.w @route
        bsr.w AA_Touch
        bcc.w AA_Display
        move.b #1,$3F(a0)
        move.w a0,(v_aa_effects+8).w
        btst #0,(v_playermode+1).w
        beq.w @captured
        move.b #3,$3F(a0)
        move.w a0,(v_aa_effects+10).w
@captured:
        move.w #120,$38(a0)
        move.b #1,$3C(a0)
        sfx sfx_Switch,0,0,0
        bra.w AA_Display
@pull:
        lea (v_player).w,a1
        bsr.w AA_PullActor
        btst #0,(v_playermode+1).w
        beq.w @count
        lea (v_tails).w,a1
        bsr.w AA_PullActor
@count:
        subq.w #1,$38(a0)
        bne.w AA_Display
        moveq #0,d0
        move.b obSubtype(a0),d0
        lsl.w #2,d0
        lea AA_Routes_174(pc),a1
        move.l (a1,d0.w),$40(a0)
        clr.w $30(a0)
        clr.w $32(a0)
        move.b #2,$3C(a0)
        bra.w AA_Display
@route:
        bsr.w AA_RouteStep
        cmpi.b #$FF,d6
        beq.w @done
        jsr (SpeedToPos).l
        bsr.w AA_CarryCenter
        bsr.w AA_UpdateOrigin
        bra.w AA_Display
@done:
        bsr.w AA_Release
        sfx sfx_Spring,0,0,0
        bra.w AA_Delete
AA_PullActor:
        move.w obX(a0),d0
        sub.w obX(a1),d0
        beq.w @y
        cmpi.w #2,d0
        ble.w @left
        moveq #2,d0
@left:
        cmpi.w #-2,d0
        bge.w @x
        moveq #-2,d0
@x:
        add.w d0,obX(a1)
@y:
        move.w obY(a0),d0
        sub.w obY(a1),d0
        cmpi.w #2,d0
        ble.w @up
        moveq #2,d0
@up:
        cmpi.w #-2,d0
        bge.w @set
        moveq #-2,d0
@set:
        add.w d0,obY(a1)
        clr.w obVelX(a1)
        clr.w obVelY(a1)
        clr.w obInertia(a1)
        rts
AA_CarryCenter:
        lea (v_player).w,a1
        move.w obX(a0),obX(a1)
        move.w obY(a0),obY(a1)
        btst #0,(v_playermode+1).w
        beq.w @done
        lea (v_tails).w,a1
        move.w obX(a0),obX(a1)
        move.w obY(a0),obY(a1)
@done:
        rts

AA_Obj2F0:
        tst.b obRoutine(a0)
        bne.w AA_GateUpdate
        bsr.w AA_Init
        move.b #32,obHeight(a0)
        move.b #AA_Frame_2F0_0,$44(a0)
        lea AA_GateButtons(pc),a2
        bra.w AA_GateInit
AA_Obj2F4:
        tst.b obRoutine(a0)
        bne.w AA_GateUpdate
        bsr.w AA_Init
        move.b #64,obHeight(a0)
        move.b #AA_Frame_2F4_0,$44(a0)
        lea AA_TallGateButtons(pc),a2
AA_GateInit:
        move.b #16,obWidth(a0)
        moveq #0,d0
        move.b obSubtype(a0),d0
        lsl.w #3,d0
        adda.w d0,a2
        bsr.w AA_SpawnButton
AA_GateUpdate:
        tst.l $40(a0)
        bne.w @buttonReady
        lea AA_GateButtons(pc),a2
        cmpi.l #AA_Obj2F4,(a0)
        bne.w @table
        lea AA_TallGateButtons(pc),a2
@table:
        moveq #0,d0
        move.b obSubtype(a0),d0
        lsl.w #3,d0
        adda.w d0,a2
        bsr.w AA_SpawnButton
@buttonReady:
        tst.b $3A(a0)
        beq.w @solid
        cmpi.w #7,$30(a0)
        bhs.w @pose
        addq.w #1,$30(a0)
        bra.w @pose
@solid:
        moveq #0,d0
        move.b obHeight(a0),d0
        add.w d0,obY(a0)
        move.w d0,-(sp)
        bsr.w AA_Solid
        move.w (sp)+,d0
        sub.w d0,obY(a0)
@pose:
        moveq #0,d0
        move.b $44(a0),d0
        add.w $30(a0),d0
        move.b d0,obFrame(a0)
        bra.w AA_Display

AA_BounceContacts:
        lea (v_player).w,a1
        bsr.w @actor
        btst #0,(v_playermode+1).w
        beq.w @done
        lea (v_tails).w,a1
@actor:
        jsr (SSZ_CaptureContact).l
        bcc.w @done
        jsr (SSZ_Launch).l
@done:
        rts

AA_Obj280:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w AA_Init
        move.b #$0B,obColType(a0)
        move.b #8,obWidth(a0)
        move.b #8,obHeight(a0)
        move.b #AA_Frame_280_3,obFrame(a0)
        move.w #-$200,obVelX(a0)
@update:
        tst.b $3C(a0)
        bne.w @walk
        lea (v_player).w,a1
        bsr.w @range
        btst #0,(v_playermode+1).w
        beq.w @awake
        lea (v_tails).w,a1
        bsr.w @range
@awake:
        tst.b $3C(a0)
        beq.w AA_Display
@walk:
        jsr (SpeedToPos).l
        move.w obVelX(a0),d3
        bmi.w @wallLeft
        moveq #8,d3
        jsr (ObjHitWallRight).l
        bra.w @wall
@wallLeft:
        moveq #-8,d3
        jsr (ObjHitWallLeft).l
@wall:
        tst.w d1
        bpl.w @ledge
        neg.w obVelX(a0)
@ledge:
        moveq #8,d0
        tst.w obVelX(a0)
        bpl.w @probe
        neg.w d0
@probe:
        add.w d0,obX(a0)
        move.w d0,-(sp)
        addi.w #24,obY(a0)
        jsr (ObjFloorDist).l
        subi.w #24,obY(a0)
        move.w (sp)+,d0
        sub.w d0,obX(a0)
        tst.w d1
        ble.w @animate
        neg.w obVelX(a0)
@animate:
        bsr.w AA_FaceVelocity
        addq.w #1,$30(a0)
        moveq #0,d0
        move.w $30(a0),d0
        lsr.w #3,d0
        andi.w #3,d0
        lea AA_GroundEnemyPoses(pc),a1
        move.b (a1,d0.w),obFrame(a0)
        bra.w AA_Display
@range:
        move.w obX(a1),d0
        sub.w $34(a0),d0
        addi.w #64,d0
        cmpi.w #128,d0
        bhs.w @done
        move.b #1,$3C(a0)
@done:
        rts
AA_GroundEnemyPoses: dc.b AA_Frame_280_3,AA_Frame_280_0,AA_Frame_280_1,AA_Frame_280_2
        even
AA_FaceVelocity:
        bclr #0,obRender(a0)
        tst.w obVelX(a0)
        bpl.w @done
        bset #0,obRender(a0)
@done:
        rts

AA_Obj284:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w AA_Init
        move.b #$0B,obColType(a0)
        move.b #8,obWidth(a0)
        move.b #8,obHeight(a0)
@update:
        addq.w #1,$30(a0)
        cmpi.w #60,$30(a0)
        bne.w @move
        clr.w $30(a0)
        jsr (RandomNumber).l
        ext.l d0
        move.l d0,$38(a0)
        asr.l #8,d0
        move.w d0,obVelX(a0)
        jsr (RandomNumber).l
        ext.l d0
        move.l d0,$40(a0)
@move:
        move.l $38(a0),d0
        add.l d0,obX(a0)
        move.l $40(a0),d0
        add.l d0,obY(a0)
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
        move.b (v_framebyte).w,d0
        andi.b #1,d0
        addi.b #AA_Frame_284_0,d0
        move.b d0,obFrame(a0)
        bsr.w AA_FaceVelocity
        bra.w AA_Display

AA_Obj290:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w AA_Init
        move.b #$25,obColType(a0)
        move.b #10,obWidth(a0)
        move.b #13,obHeight(a0)
        move.w #$C0,obVelX(a0)
        move.w (v_player+obX).w,d0
        cmp.w obX(a0),d0
        bhs.w @update
        neg.w obVelX(a0)
@update:
        move.w obX(a0),d0
        sub.w $34(a0),d0
        addi.w #128,d0
        cmpi.w #256,d0
        blo.w @move
        neg.w obVelX(a0)
@move:
        jsr (SpeedToPos).l
        bsr.w AA_FaceVelocity
        addq.w #1,$30(a0)
        moveq #0,d0
        move.w $30(a0),d0
        divu.w #80,d0
        swap d0
        move.b #AA_Frame_290_0,obFrame(a0)
        cmpi.w #60,d0
        blo.w @probe
        move.b #AA_Frame_290_1,obFrame(a0)
        cmpi.w #65,d0
        blo.w @probe
        move.b #AA_Frame_290_2,obFrame(a0)
        cmpi.w #75,d0
        blo.w @probe
        move.b #AA_Frame_290_1,obFrame(a0)
        bra.w @probe

@probe:
        move.l obX(a0),-(sp)
        move.l obY(a0),-(sp)
        moveq #0,d0
        move.b obFrame(a0),d0
        subi.w #AA_Frame_290_0,d0
        lsl.w #2,d0
        lea AA_PatrolSpikeOffsets(pc),a1
        move.w (a1,d0.w),d1
        tst.w obVelX(a0)
        bmi.w @spike
        neg.w d1
@spike:
        add.w d1,obX(a0)
        move.w 2(a1,d0.w),d1
        add.w d1,obY(a0)
        clr.b obWidth(a0)
        clr.b obHeight(a0)
        bsr.w AA_HurtPoint
        move.l (sp)+,obY(a0)
        move.l (sp)+,obX(a0)
        move.b #10,obWidth(a0)
        move.b #13,obHeight(a0)
        bra.w AA_Display
AA_PatrolSpikeOffsets: dc.w -2,-40,-32,-32,-40,0

AA_Obj28C:
        tst.b obRoutine(a0)
        bne.w @retry
        bsr.w AA_Init
        move.b #$09,obColType(a0)
        move.b #12,obWidth(a0)
        move.b #16,obHeight(a0)
        move.w #$200,$32(a0)
        tst.b obSubtype(a0)
        bne.w @child
        move.w #$100,obVelX(a0)
@child:
@retry:
        tst.b $44(a0)
        bne.w @update
        jsr (FindFreeObj).l
        bne.w @update
        move.b #1,$44(a0)
        move.l #AA_ArmTip,(a1)
        move.l a0,$40(a1)
        move.w obX(a0),obX(a1)
        move.w obY(a0),obY(a1)
@update:
        ; Exact original14-bit sine is added directly to16.16 worldY.
        moveq #0,d0
        move.b $30(a0),d0
        addq.b #8,$30(a0)
        add.w d0,d0
        lea AA_OriginalSine(pc),a1
        move.w (a1,d0.w),d0
        ext.l d0
        add.l d0,obY(a0)
        move.w obX(a0),d0
        sub.w $34(a0),d0
        addi.w #128,d0
        cmpi.w #256,d0
        blo.w @move
        neg.w obVelX(a0)
@move:
        move.w obVelX(a0),d0
        ext.l d0
        asl.l #8,d0
        add.l d0,obX(a0)
        move.w $32(a0),d0
        add.w d0,$38(a0)
        moveq #$20,d1
        tst.w $38(a0)
        bmi.w @accelerate
        neg.w d1
@accelerate:
        add.w d1,$32(a0)
        moveq #0,d0
        move.b $38(a0),d0
        addi.b #$40,d0
        add.w d0,d0
        lea AA_ArmOffsets(pc),a1
        move.w (a1,d0.w),d0
        move.b d0,d1
        ext.w d1
        asr.w #8,d0
        move.w d0,$3A(a0)
        move.w d1,$3C(a0)
        move.b #AA_Frame_28C_0,obFrame(a0)
        tst.w obVelX(a0)
        bpl.w AA_Display
        move.b #AA_Frame_28C_4,obFrame(a0)
        bra.w AA_Display
AA_ArmTip:
        movea.l $40(a0),a2
        cmpi.l #AA_Obj28C,(a2)
        bne.w AA_Delete
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w AA_Init
        move.b #AA_Frame_28C_Tip,obFrame(a0)
        clr.b obWidth(a0)
        clr.b obHeight(a0)
@update:
        move.w obX(a2),d0
        add.w $3A(a2),d0
        move.w d0,obX(a0)
        move.w obY(a2),d0
        add.w $3C(a2),d0
        move.w d0,obY(a0)
        lea (v_player).w,a1
        bsr.w @pointDamage
        btst #0,(v_playermode+1).w
        beq.w @draw
        lea (v_tails).w,a1
        bsr.w @pointDamage
@draw:
        if Hybrid32X
        jsr (Mars_QueueObject).l
        else
        jsr (DisplaySprite).l
        endc
        if Hybrid32X
        jsr (Mars_QueueAALink).l
        endc
        rts
@pointDamage:
        bra.w AA_PointHurtActor
AA_Sine14:
        andi.w #255,d0
        add.w d0,d0
        lea AA_OriginalSine(pc),a1
        move.w d0,d1
        addi.w #128,d1
        andi.w #510,d1
        move.w (a1,d0.w),d0
        move.w (a1,d1.w),d1
        rts
; Exact original14-bit sine, and the same arithmetic >>8 for arm endpoints.
AA_ArmOffsets: incbin "artunc/AA Chaotix/Arm Offsets.bin"
AA_OriginalSine: incbin "artunc/SSZ Scenery/Sine.bin"
        even

; Original source springs use the same direction/velocity table asSSZ.
AASpring:
        tst.b obRoutine(a0)
        bne.w @update
        bsr.w AA_Init
        move.l #Map_AASpring,obMap(a0)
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
        out_of_range AA_Delete
        rts

; Shared source shrink reward. It lasts1200 gameplayupdates, just likegrow;
; the renderflag and actual sensor radii transition together, retainingfeet.
AA_ShrinkEffect:
        cmpi.b #id_AA,(v_zone).w
        blo.w @done
        movem.l d0-d2/a0,-(sp)
        tst.w (v_aa_effects).w
        bne.w @cancelGrow
        tst.b (v_aa_effects+2).w
        bne.w @cancelGrow
        addi.w #1200,(v_aa_effects+14).w
        bra.w @sound
@cancelGrow:
        clr.w (v_aa_effects).w
        lea (v_player).w,a0
        jsr (BBZ_PlayerEffects).l
@sound:
        movem.l (sp)+,d0-d2/a0
        sfx sfx_Shield,0,0,0
@done:
        rts
AA_GrowEffect:
        tst.w (v_aa_effects+14).w
        bne.w @cancelShrink
        tst.b (v_aa_effects+16).w
        bne.w @cancelShrink
        addi.w #1200,(v_aa_effects).w
        sfx sfx_Shield,0,0,0
        rts
@cancelShrink:
        bsr.w AA_CancelShrink
        sfx sfx_Shield,0,0,0
        rts
AA_CancelShrink:
        move.l a0,-(sp)
        lea (v_player).w,a0
        clr.w (v_aa_effects+14).w
        bsr.w AA_RestoreSize
        movea.l (sp)+,a0
        rts
AA_PlayerEffects:
        tst.w (v_debuguse).w
        bne.w @done
        cmpi.b #6,obRoutine(a0)
        blo.w @timer
        clr.w (v_aa_effects+14).w
@timer:
        tst.w (v_aa_effects+14).w
        beq.w AA_RestoreSize
        subq.w #1,(v_aa_effects+14).w
        beq.w AA_RestoreSize
        tst.b (v_aa_effects+16).w
        bne.w @done
        movem.l d0-d1,-(sp)
        moveq #0,d0
        move.b obHeight(a0),d0
        move.b d0,(v_aa_effects+17).w
        move.b obWidth(a0),(v_aa_effects+18).w
        move.w d0,d1
        lsr.w #1,d1
        move.b d1,obHeight(a0)
        sub.w d1,d0
        btst #1,obStatus(a0)
        bne.w @width
        add.w d0,obY(a0)
@width:
        moveq #0,d1
        move.b obWidth(a0),d1
        lsr.w #1,d1
        move.b d1,obWidth(a0)
        move.b #1,(v_aa_effects+16).w
        movem.l (sp)+,d0-d1
@done:
        rts
AA_RestoreSize:
        tst.b (v_aa_effects+16).w
        beq.w @done
        movem.l d0-d1,-(sp)
        moveq #0,d0
        move.b (v_aa_effects+17).w,d0
        moveq #0,d1
        move.b obHeight(a0),d1
        sub.w d1,d0
        move.b (v_aa_effects+17).w,obHeight(a0)
        move.b (v_aa_effects+18).w,obWidth(a0)
        btst #1,obStatus(a0)
        bne.w @flag
        sub.w d0,obY(a0)
@flag:
        clr.b (v_aa_effects+16).w
        movem.l (sp)+,d0-d1
@done:
        rts
AA_ScaleNewRadius:
        cmpa.w #v_player,a0
        bne.w @done
        tst.b (v_aa_effects+16).w
        beq.w @done
        movem.l d0-d2,-(sp)
        moveq #0,d0
        move.b (v_aa_effects+17).w,d0
        moveq #0,d1
        move.b obHeight(a0),d1
        move.w d0,d2
        sub.w d1,d2
        lsr.w #1,d0
        lsr.w #1,d1
        sub.w d1,d0
        sub.w d2,d0
        add.w d0,obY(a0)
        move.b obHeight(a0),(v_aa_effects+17).w
        move.b obWidth(a0),(v_aa_effects+18).w
        moveq #0,d1
        move.b obHeight(a0),d1
        lsr.w #1,d1
        move.b d1,obHeight(a0)
        moveq #0,d1
        move.b obWidth(a0),d1
        lsr.w #1,d1
        move.b d1,obWidth(a0)
        movem.l (sp)+,d0-d2
@done:
        rts

Map_AAShrinkIcon:
        dc.b 0
        even
Map_AAObjects:
        rept AA_Frame_Count
        dc.w @empty-Map_AAObjects
        endr
@empty: dc.b 0
        even
Map_AASpring:
        rept 6
        dc.w @empty-Map_AASpring
        endr
@empty: dc.b 0
        even
Map_AAMesh:
        dc.w @empty-Map_AAMesh,@empty-Map_AAMesh,@empty-Map_AAMesh
@empty: dc.b 0
        even
        include "_inc/AA Routes.asm"

; The checkpoint snapshot survives the per-level transient effects clear.
AA_RestoreCheckpointState:
        tst.b (v_lastlamp).w
        beq.w @done
        move.b ($FFFFFE55).w,(v_aa_effects+12).w
        moveq #0,d0
        move.b ($FFFFFE56).w,d0
        andi.w #7,d0
        move.w d0,(v_aa_time).w
@done:
        rts

AA_HurtPoint:
        lea (v_player).w,a1
        bsr.w AA_PointHurtActor
        btst #0,(v_playermode+1).w
        beq.w @done
        lea (v_tails).w,a1
        bra.w AA_PointHurtActor
@done:
        rts
; Source damage points use the actor's actual radii, including grow/shrink.
; Inline the point bounds so distant actors avoid generic contact setup.
AA_PointHurtActor:
        move.w obX(a1),d0
        sub.w obX(a0),d0
        moveq #0,d1
        move.b obWidth(a1),d1
        add.w d1,d0
        add.w d1,d1
        cmp.w d1,d0
        bhs.w @done
        move.w obY(a1),d0
        sub.w obY(a0),d0
        moveq #0,d1
        move.b obHeight(a1),d1
        add.w d1,d0
        add.w d1,d1
        cmp.w d1,d0
        bhs.w @done
        cmpi.b #4,obRoutine(a1)
        bhs.w @done
        move.l a0,-(sp)
        movea.l a1,a0
        movea.l (sp),a1
        jsr (React_ChkHurt).l
        movea.l (sp)+,a0
@done:
        rts
