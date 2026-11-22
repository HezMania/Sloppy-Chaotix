 org $7FC00
v_mars_objectcount: equ $FFFFF590
v_screenposx: equ $FFFFF700
v_screenposy: equ $FFFFF704
v_mars_objectposes: equ $FFFFC800
v_mars_objectpairs: equ $FFFFCFD0
v_mars_objectdirty: equ $FFFFF594
Map_AAMesh: equ $281A2
obRender: equ $4
obActWid: equ $7
obX: equ $10
obY: equ $14
obMap: equ $C
obGfx: equ $A
obFrame: equ $22
obAngle: equ $26
obPriority: equ $8
; Tail-only AA display ABI: a0 and ExecuteObjects' d7 are preserved.
; AA_Display / AA_ChildDisplay own only Map_AAObjects and Map_AAMesh.
; All other callers retain the general queue's register-preserving ABI.
Mars_QueueAAObject:
        cmpi.w #128,(v_mars_objectcount).w
        bhs.w @done
        bclr #7,obRender(a0)
        move.w obX(a0),d4
        move.w d4,d0
        sub.w (v_screenposx).w,d0
        move.w d0,d2
        moveq #0,d3
        move.b obActWid(a0),d3
        move.w d3,d1
        add.w d0,d1
        bmi.w @done
        move.w d3,d1
        sub.w d2,d1
        cmpi.w #-320,d1
        ble.w @done
        swap d4
        move.w obY(a0),d4
        move.w d4,d0
        sub.w (v_screenposy).w,d0
        move.w d0,d5
        cmpi.w #32,d3
        blo.s @shortSprite
        addi.w #128,d0
        cmpi.w #480,d0
        bra.s @yChecked
@shortSprite:
        addi.w #32,d0
        cmpi.w #288,d0
@yChecked:
        bhs.w @done
        bset #7,obRender(a0)
        cmpi.l #Map_AAMesh,obMap(a0)
        beq.s @mesh
        move.w #$8400,d2
        move.b obFrame(a0),d2
        cmpi.b #40,d2
        blo.s @tightY
        cmpi.b #57,d2
        blo.s @depth
@tightY:
        addi.w #31,d5
        cmpi.w #287,d5
        bhs.w @done
@depth:
        tst.b d2
        bne.s @modelReady
        btst #3,obGfx+1(a0)
        bne.s @modelReady
        andi.w #$FBFF,d2 ; Arch masks only under the original overlap flag.
        bra.s @modelReady
@mesh:
        moveq #3,d2
        and.b obFrame(a0),d2
        lsl.w #8,d2
        move.b obAngle(a0),d2
        ori.w #$C400,d2
@modelReady:
        moveq #3,d0
        and.b obRender(a0),d0
        lsl.w #8,d0
        or.w d0,d2
        move.w obPriority(a0),d0
        andi.w #$380,d0
        lsl.w #4,d0
        or.w d0,d2
        btst #7,obGfx(a0)
        beq.s @priorityReady
        ori.w #$400,d2
@priorityReady:
        move.w (v_mars_objectcount).w,d0
        addq.w #1,(v_mars_objectcount).w
        move.w d0,d5
        move.w d0,d1
        add.w d0,d0
        add.w d1,d0
        add.w d0,d0
        lea (v_mars_objectposes).w,a1
        adda.w d0,a1
        cmp.l (a1),d4
        beq.s @sameCoordinates
        move.l d4,(a1)+
        move.w d2,(a1)
@markChanged:
        move.w d5,d0
        lsr.w #4,d5
        lsr.w #1,d0
        lea (v_mars_objectpairs).w,a1
        bset d0,(a1,d5.w)
        move.w #1,(v_mars_objectdirty).w
@done:
        rts
@sameCoordinates:
        addq.w #4,a1
        cmp.w (a1),d2
        beq.s @done
        move.w d2,(a1)
        bra.s @markChanged
