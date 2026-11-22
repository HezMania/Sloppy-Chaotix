Mars_QueueLostRing:
        ; RLoss_Count fixes every lost ring at priority $180/model 1. Its
        ; tail caller needs only a0/d7 preserved; dirty comparisons stay exact.
        move.w obX(a0),d0
        sub.w (v_screenposx).w,d0
        addq.w #8,d0
        cmpi.w #336,d0
        bhs.s @hidden
        move.w obY(a0),d0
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
        moveq #0,d1
        move.w obX(a0),d0
        swap d0
        move.w obY(a0),d0
        cmp.l (a1),d0
        beq.s @coordinates
        moveq #1,d1
@coordinates:
        move.l d0,(a1)+
        cmpi.w #$1801,(a1)
        beq.s @model
        moveq #1,d1
@model:
        move.w #$1801,(a1)
        tst.w d1
        bne.w Mars_MarkQueuedPair
@done:
        rts
@hidden:
        bclr #7,obRender(a0)
        rts

