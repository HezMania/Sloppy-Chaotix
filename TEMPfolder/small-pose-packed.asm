Hybrid32X: equ 1
Revision: equ 1
        include "Constants.asm"
        include "Variables.asm"
Mars_MarkQueuedPair: equ $1318
        org $1370
Mars_QueueSmallPose:
        bclr #7,obRender(a0)
        move.w obX(a0),d0
        sub.w (v_screenposx).w,d0
        addq.w #8,d0
        cmpi.w #336,d0
        bhs.w @done
        move.w obY(a0),d0
        sub.w (v_screenposy).w,d0
        addi.w #32,d0
        cmpi.w #288,d0
        bhs.w @done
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
        movem.l (sp)+,d1-d2
        rts

