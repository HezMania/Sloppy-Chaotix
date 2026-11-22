; Bank4 preserves original Marina Madness components and independent colors.
Mars_MMObjectModel:
        moveq #0,d2
        move.b obFrame(a0),d2
        ori.w #$8400,d2
        rts

Mars_MMShrinkIconModel:
        move.w #$8400+MM_Frame_ShrinkIcon,d2
        rts
Mars_MMShrinkMonitorModel:
        move.w #$8400+MM_Frame_ShrinkMonitor,d2
        rts

Mars_MMSpringModel:
        move.w $36(a0),d0
        lea MMSpringTypes(pc),a1
        moveq #7,d2
@find:
        cmp.b (a1)+,d0
        beq.s @found
        dbf d2,@find
        moveq #7,d2
@found:
        moveq #7,d0
        sub.w d2,d0
        mulu.w #3,d0
        moveq #0,d2
        move.b obFrame(a0),d2
        cmpi.w #3,d2
        blo.s @pose
        subq.w #3,d2
@pose:
        add.w d2,d0
        lea MMSpringModels(pc),a1
        moveq #0,d2
        move.b (a1,d0.w),d2
        ori.w #$8400,d2
        rts
        include "32x/generated/mm-model-selectors.asm"

