; Queue world-space poses while the original display queue is populated.
; Bit 6 marks the common objects whose native sprite artwork is replaced.
Mars_QueueObject:
        move.w (v_mars_objectcount).w,d0
        cmpi.w #128,d0
        bhs.w @skip
        bclr #7,obRender(a0)
        move.w obX(a0),d0
        sub.w (v_screenposx).w,d0
        movea.w d0,a1
        moveq #0,d0
        move.b obActWid(a0),d0
        add.w a1,d0
        bmi.w @skip
        moveq #0,d0
        move.b obActWid(a0),d0
        sub.w a1,d0
        cmpi.w #-320,d0
        ble.w @skip
        move.w obY(a0),d0
        sub.w (v_screenposy).w,d0
        cmpi.b #32,obActWid(a0)
        blo.s @shortSprite
        addi.w #128,d0
        cmpi.w #480,d0
        bra.s @spriteYChecked
@shortSprite:
        addi.w #32,d0
        cmpi.w #288,d0
@spriteYChecked:
        bhs.w @skip
        bset #7,obRender(a0)
@inBounds:
        movem.l d1-d3,-(sp)
        moveq #0,d3
        bsr.w Mars_ObjectModel
        cmpi.w #-1,d2
        beq.w @nativeFallback
        move.w (v_mars_objectcount).w,d0
        addq.w #1,(v_mars_objectcount).w
        move.w d0,d1
        add.w d0,d0
        add.w d1,d0
        add.w d0,d0
        lea (v_mars_objectposes).w,a1
        adda.w d0,a1
        btst #14,d2
        beq.s @notShield
        btst #15,d2
        bne.s @notShield
        move.w a1,(v_mars_shieldpose).w
@notShield:
        move.w obX(a0),d0
        swap d0
        move.w obY(a0),d0
        cmp.l (a1),d0
        beq.s @sameXY
        moveq #1,d3
@sameXY:
        move.l d0,(a1)+
        cmpi.w #Object_BBZBase,d2
        blo.s @flags
        cmpi.w #Object_ShieldBase,d2
        bhs.s @flags
        ori.w #$400,d2 ; original BBZ sprite pieces are high priority
        moveq #3,d0
        and.b obStatus(a0),d0
        bra.s @packFlags
@flags:
        moveq #3,d0
        and.b obRender(a0),d0
@packFlags:
        lsl.w #8,d0
        or.w d0,d2
        move.w obPriority(a0),d0
        andi.w #$380,d0
        lsl.w #4,d0
        or.w d0,d2
        btst #7,obGfx(a0)
        beq.s @pose
        ori.w #$400,d2
@pose:
        cmp.w (a1),d2
        beq.s @sameModel
        moveq #1,d3
@sameModel:
        move.w d2,(a1)
        tst.w d3
        beq.s @done
        bsr.w Mars_MarkQueuedPair
@done:
        movem.l (sp)+,d1-d3
@skip:
        rts
@nativeFallback:
        movem.l (sp)+,d1-d3
        bclr #6,obRender(a0) ; e.g. an enemy has changed into the existing S1 explosion
        jmp (DisplaySprite).l

; Two six-byte poses per slave exchange, alternating opcodes prevent stale ACKs.
Mars_SendObjects:
        movem.l d2-d5/a0-a2,-(sp)
        cmpi.b #id_Level,(v_gamemode).w
        bne.w @disabled
        move.w (v_mars_shieldpose).w,d0
        beq.s @shieldPositionReady
        movea.w d0,a0
        move.w (v_player+obX).w,d0
        cmp.w (a0),d0
        beq.s @shieldXReady
        move.w d0,(a0)
        bsr.w Mars_MarkShieldPair
@shieldXReady:
        move.w (v_player+obY).w,d0
        cmp.w 2(a0),d0
        beq.s @shieldPositionReady
        move.w d0,2(a0)
        bsr.w Mars_MarkShieldPair
@shieldPositionReady:
        move.w (v_mars_objectcount).w,d4
        cmp.w (v_mars_objectprevious).w,d4
        bne.s @transfer
        tst.w (v_mars_objectdirty).w
        beq.w @unchanged
        bra.w @deltaTransfer
@transfer:
        cmpi.w #16,d4
        bhs.w @bulk
        move.w #$6005,d0
        bsr.w Mars_ObjectExchange
        tst.w d0
        bmi.w @done
        tst.w d4
        beq.w @success
        lea (v_mars_objectposes).w,a0
        btst #0,d4
        beq.s @even
        move.w d4,d0
        add.w d4,d0
        add.w d4,d0
        add.w d0,d0
        lea (a0,d0.w),a0
        clr.l (a0)+
        clr.w (a0)
        lea (v_mars_objectposes).w,a0
        addq.w #1,d4
@even:
        lsr.w #1,d4
        subq.w #1,d4
        move.w #$6001,d3
@send:
        move.l (a0)+,($A15120).l
        move.l (a0)+,($A15124).l
        move.l (a0)+,($A1512C).l
        move.w d3,d0
        bsr.w Mars_ObjectExchange
        tst.w d0
        bmi.w @done
        eori.w #2,d3
        dbf d4,@send
        bra.s @success
@deltaTransfer:
        cmpi.w #16,d4
        bhs.w @bulk
        lea (v_mars_objectposes).w,a0
        moveq #0,d5
        addq.w #1,d4
        lsr.w #1,d4
        subq.w #1,d4
        bmi.s @success
        move.w #$6801,d3
@deltaPair:
        move.w d5,d0
        lsr.w #3,d0
        lea (v_mars_objectpairs).w,a1
        move.b (a1,d0.w),d0
        move.w d5,d1
        andi.w #7,d1
        btst d1,d0
        beq.s @deltaSkip
        move.l (a0)+,($A15120).l
        move.l (a0)+,($A15124).l
        move.l (a0)+,($A1512C).l
        move.w d3,d0
        bsr.w Mars_ObjectExchange
        tst.w d0
        bmi.s @done
        bra.s @deltaNext
@deltaSkip:
        adda.w #12,a0
@deltaNext:
        addq.w #1,d5
        addq.w #2,d3
        dbf d4,@deltaPair
@success:
        move.w (v_mars_objectcount).w,(v_mars_objectprevious).w
        clr.w (v_mars_objectdirty).w
        clr.l (v_mars_objectpairs).w
        clr.l (v_mars_objectpairs+4).w
@unchanged:
        moveq #0,d0
        bra.s @done
@disabled:
        move.w #-1,(v_mars_objectprevious).w
        move.w #$6005,d0
        bsr.w Mars_ObjectExchange
        bra.s @done
@bulk:
        bsr.w Mars_SendObjectBulk
        tst.w d0
        bpl.w @success
@done:
        movem.l (sp)+,d2-d5/a0-a2
        rts

; Dense moving lists use the hardware FIFO instead of a handshake per pair.
; Only pose words travel: sprite artwork stays resident in SH-2 SDRAM.
Mars_SendObjectBulk:
        move.w d4,($A15120).l
        move.w d4,d3
        add.w d4,d3
        add.w d4,d3
        addq.w #3,d3
        andi.w #$FFFC,d3
        move.w d3,($A15122).l
        move.b #0,($A15107).l
        move.w d3,($A15110).l
        move.b #4,($A15107).l
        move.w #$600B,d0
        bsr.w Mars_ObjectExchange
        tst.w d0
        bmi.s @cancel
        lea (v_mars_objectposes).w,a0
        lea ($A15112).l,a1
        lsr.w #2,d3
        subq.w #1,d3
@group:
        move.w (a0)+,(a1)
        move.w (a0)+,(a1)
        move.w (a0)+,(a1)
        move.w (a0)+,(a1)
        move.w #511,d1
@room:
        tst.b -11(a1)
        bpl.s @next
        dbf d1,@room
        bra.s @timeout
@next:
        dbf d3,@group
        move.w #511,d1
@complete:
        cmpi.w #$600D,($A1512A).l
        beq.s @success
        dbf d1,@complete
@timeout:
        addq.w #1,(v_mars_objectfail).w
@cancel:
        move.b #0,($A15107).l
        move.w #$600D,($A15128).l
        move.w #-1,(v_mars_objectprevious).w
        moveq #-1,d0
        rts
@success:
        move.b #0,($A15107).l
        moveq #0,d0
        rts

Mars_ObjectExchange:
        move.w d0,($A15128).l
        move.w #511,d1
@wait:
        cmp.w ($A1512A).l,d0
        beq.s @ok
        dbf d1,@wait
        addq.w #1,(v_mars_objectfail).w
        moveq #-1,d0
        rts
@ok:
        moveq #0,d0
        rts

Mars_ObjectModel:
        moveq #-1,d2
        move.l obMap(a0),d0
        andi.l #$FFFFFF,d0
        cmpi.l #Map_MMObjects,d0
        beq.w Mars_MMObjectModel
        cmpi.l #Map_MMSpring,d0
        beq.w Mars_MMSpringModel
        cmpi.l #Map_AAObjects,d0
        beq.w Mars_AAObjectModel
        cmpi.l #Map_AASpring,d0
        beq.w Mars_AASpringModel
        cmpi.l #Map_AAMesh,d0
        beq.w Mars_AAMeshModel
        cmpi.l #Map_AAShrinkIcon,d0
        beq.w Mars_AAShrinkIconModel
        cmpi.l #Map_SSZObjects,d0
        beq.w Mars_SSZObjectModel
        cmpi.l #Map_SSZSpring,d0
        beq.w Mars_SSZSpringModel
        cmpi.l #Map_Ring,d0
        beq.w @ring
        cmpi.l #Map_Monitor,d0
        beq.w @monitor
        cmpi.l #Map_Spike,d0
        beq.w @spikes
        cmpi.l #Map_TTZSpikes,d0
        beq.w @ttz
        cmpi.l #Map_BBZTallDoor,d0
        beq.w @tallDoor
        cmpi.l #Map_BBZZoneObjects,d0
        beq.s @bbzzone
        cmpi.l #Map_BBZObjects,d0
        beq.s @bbz
        cmpi.l #Map_Shield,d0
        beq.s @shield
        cmpi.l #Map_ExplodeItem,d0
        beq.s @explosion
        cmpi.l #Map_ExplodeBomb,d0
        beq.s @explosion
        cmpi.l #PowerUp,(a0)
        bne.s @done
        moveq #50,d2
        add.b obAnim(a0),d2
        rts
@tallDoor:
        moveq #0,d2
        move.b obFrame(a0),d2
        ori.w #$8400,d2
        rts
@bbzzone:
        moveq #0,d2
        move.b obFrame(a0),d2
        addi.w #150+$400,d2
        rts
@bbz:
        moveq #0,d2
        move.b obFrame(a0),d2
        addi.w #Object_BBZBase,d2
        rts
@explosion:
        moveq #0,d2
        move.b obFrame(a0),d2
        addi.w #Object_ExplosionBase+$400,d2
        rts
@shield:
        moveq #0,d2
        move.b obFrame(a0),d2
        addi.w #Object_ShieldBase+$4000,d2
        rts
@ring:
        moveq #0,d2
        move.b obFrame(a0),d2
        cmpi.b #4,d2
        bhs.s @sparkle
        moveq #1,d2
        rts
@sparkle:
        addq.w #5,d2
        rts
@monitor:
        cmpi.b #16,obFrame(a0)
        beq.w Mars_AAShrinkMonitorModel
        moveq #30,d2
        add.b obFrame(a0),d2
        rts
@spikes:
        moveq #70,d2
        add.b obFrame(a0),d2
        rts
@ttz:
        moveq #80,d2
        add.b obFrame(a0),d2
@done:
        rts

; a0 = spider, $40(a0) = head. Lines use two ordinary staging records.
Mars_QueueAALink:
Mars_QueueRope:
        movem.l d0-d5/a1-a2,-(sp)
        cmpi.w #126,(v_mars_objectcount).w
        bhi.s @done
        movea.l $40(a0),a2
        move.w obX(a0),d4
        move.w obY(a0),d5
        move.w #$C001,d2
        bsr.s @record
        move.w obX(a2),d4
        move.w obY(a2),d5
        cmpi.b #id_AA,(v_zone).w
        beq.s @lineYReady
        subq.w #8,d5
@lineYReady:
        move.w #$C000,d2
        bsr.s @record
@done:
        movem.l (sp)+,d0-d5/a1-a2
        rts
@record:
        moveq #0,d3
        move.w (v_mars_objectcount).w,d0
        addq.w #1,(v_mars_objectcount).w
        move.w d0,d1
        add.w d0,d0
        add.w d1,d0
        add.w d0,d0
        lea (v_mars_objectposes).w,a1
        adda.w d0,a1
        move.w d4,d0
        swap d0
        move.w d5,d0
        cmp.l (a1),d0
        beq.s @sameXY
        moveq #1,d3
@sameXY:
        move.l d0,(a1)+
        cmp.w (a1),d2
        beq.s @sameModel
        moveq #1,d3
@sameModel:
        move.w d2,(a1)
        tst.w d3
        beq.s @recordDone
        bsr.w Mars_MarkQueuedPair
@recordDone:
        rts

; The queue index is stable for a same-size frame; only changed pairs travel.
Mars_MarkQueuedPair:
        move.w (v_mars_objectcount).w,d0
        subq.w #1,d0
        lsr.w #1,d0
Mars_MarkPair:
        cmpi.w #16,(v_mars_objectprevious).w
        bhs.s @denseDirty
        ; All callers have finished with their queue cursor in a1.
        move.w d0,d1
        lsr.w #3,d1
        lea (v_mars_objectpairs).w,a1
        bset d0,(a1,d1.w)
@denseDirty:
        move.w #1,(v_mars_objectdirty).w
        rts
Mars_MarkShieldPair:
        move.l a0,d0
        subi.l #v_mars_objectposes,d0
        divu.w #12,d0
        bra.s Mars_MarkPair

; Ordinary and lost S1 rings share graphics. Keep their gameplay
; handler while bypassing the general artwork dispatch for this common case.
; Both constructors fix the packed model. Expand the exact same bounds,
; pose, render-flag and dirty-pair logic without a runtime priority parameter.
Mars_FixedRingPose: macro packedModel
        move.w obX(a0),d2
        move.w d2,d0
        sub.w (v_screenposx).w,d0
        addq.w #8,d0
        cmpi.w #336,d0
        bhs.s @hidden
        swap d2
        move.w obY(a0),d2
        move.w d2,d0
        sub.w (v_screenposy).w,d0
        addi.w #32,d0
        cmpi.w #288,d0
        bhs.s @hidden
        bset #7,obRender(a0)
        move.w (v_mars_objectcount).w,d0
        cmpi.w #128,d0
        bhs.s @done
        addq.w #1,(v_mars_objectcount).w
        move.w d0,d1
        add.w d0,d0
        add.w d1,d0
        add.w d0,d0
        lea (v_mars_objectposes).w,a1
        adda.w d0,a1
        cmp.l (a1),d2
        beq.s @sameCoordinates
        ; A changed coordinate already makes the pair dirty. Its fixed model
        ; cannot change that result, so do not compare it again.
        move.l d2,(a1)+
        move.w #packedModel,(a1)
@markChanged:
        cmpi.w #16,(v_mars_objectprevious).w
        bhs.s @denseRingDirty
        ; d1 still holds the original queue index from the six-byte offset.
        move.w d1,d0
        lsr.w #4,d1
        lsr.w #1,d0
        lea (v_mars_objectpairs).w,a1
        bset d0,(a1,d1.w)
@denseRingDirty:
        move.w #1,(v_mars_objectdirty).w
        rts
@sameCoordinates:
        addq.w #4,a1
        cmpi.w #packedModel,(a1)
        beq.s @done
        move.w #packedModel,(a1)
        bra.s @markChanged
@done:
        rts
@hidden:
        bclr #7,obRender(a0)
        rts
        endm

Mars_QueueLostRing:
        ; RLoss_Count sets priority $180/model1; a0/d7 remain preserved.
        Mars_FixedRingPose $1801

Mars_QueueRing:
        cmpi.b #id_Level,(v_gamemode).w
        beq.s @level
        jmp (DisplaySprite).l
@level:
        ; Ring_MakeRings and BBZ_RingFormation both set priority $100/model1.
        ; Ring_Animate needs only a0/d7 preserved after this queue call.
        Mars_FixedRingPose $1001

; Resident BBZ debris has a known mapping and 16-pixel width. Avoid the
; general mapping dispatch sixteen times in a busy collapse frame.
Mars_QueueBBZPiece:
        movem.l d1-d2,-(sp)
        moveq #3,d2
        and.b obStatus(a0),d2
        lsl.w #8,d2
        move.b obFrame(a0),d2
        addi.w #150+$400,d2
        bsr.s Mars_QueueSmallPose
        movem.l (sp)+,d1-d2
        rts
Mars_QueueSmallPose:
        move.w obX(a0),d0
        sub.w (v_screenposx).w,d0
        addq.w #8,d0
        cmpi.w #336,d0
        bhs.w @hidden
        move.w obY(a0),d0
        sub.w (v_screenposy).w,d0
        addi.w #32,d0
        cmpi.w #288,d0
        bhs.w @hidden
        bset #7,obRender(a0)
        move.w (v_mars_objectcount).w,d0
        cmpi.w #128,d0
        bhs.s @done
        addq.w #1,(v_mars_objectcount).w
        move.w d0,d1
        add.w d0,d0
        add.w d1,d0
        add.w d0,d0
        lea (v_mars_objectposes).w,a1
        adda.w d0,a1
        ; One exact packed-coordinate comparison retains the six-byte pose
        ; and dirty-pair semantics without separate X/Y branches and stores.
        moveq #0,d1
        move.w obX(a0),d0
        swap d0
        move.w obY(a0),d0
        cmp.l (a1),d0
        beq.s @coordinates
        moveq #1,d1
@coordinates:
        move.l d0,(a1)+
        move.w obPriority(a0),d0
        lsl.w #4,d0
        or.w d2,d0
        cmp.w (a1),d0
        beq.s @model
        moveq #1,d1
@model:
        move.w d0,(a1)
        tst.w d1
        beq.s @done
        bsr.w Mars_MarkQueuedPair
@done:
        rts
@hidden:
        bclr #7,obRender(a0)
        rts

        include "32x/ssz-models68k.asm"
        include "32x/aa-models68k.asm"
        include "32x/mm-models68k.asm"

        include "TEMPfolder/aa-queue68k-dense36.asm"

        include "TEMPfolder/mm-queue68k-dense36.asm"
