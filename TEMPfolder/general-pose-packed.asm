Hybrid32X: equ 1
Revision: equ 1
        include "Constants.asm"
        include "Variables.asm"
Mars_ObjectModel: equ $11BC
Mars_MarkQueuedPair: equ $1318
DisplaySprite: equ $1A906
Object_BBZBase: equ $53
Object_ShieldBase: equ $88
        org $EA4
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
        move.w a1,(v_mars_shieldpose).w
@notShield:
        move.w obX(a0),d0
        swap d0
        move.w obY(a0),d0
        cmp.l (a1),d0
        beq.s @sameCoordinates
        moveq #1,d3
@sameCoordinates:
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

