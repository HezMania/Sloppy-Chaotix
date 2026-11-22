; Stage bank3 shares the resident-model packet format with Speed Slider.
Mars_AAObjectModel:
        moveq #0,d2
        move.b obFrame(a0),d2
        ori.w #$8000,d2
        cmpi.b #AA_Frame_008_0,d2
        bne.s @front
        btst #3,obGfx+1(a0)
        beq.s @ready
@front:
        ori.w #$400,d2
@ready:
        rts

Mars_AAMeshModel:
        moveq #0,d2
        move.b obFrame(a0),d2
        andi.w #3,d2
        lsl.w #8,d2
        move.b obAngle(a0),d2
        ori.w #$C400,d2
        rts

Mars_AAShrinkIconModel:
        cmpi.b #id_MM,(v_zone).w
        beq.w Mars_MMShrinkIconModel
        move.w #$8400+AA_Frame_ShrinkIcon,d2
        rts
Mars_AAShrinkMonitorModel:
        cmpi.b #id_MM,(v_zone).w
        beq.w Mars_MMShrinkMonitorModel
        move.w #$8400+AA_Frame_ShrinkMonitor,d2
        rts

Mars_AASpringModel:
        move.w $36(a0),d0
        lea AASpringTypes(pc),a1
        moveq #3,d2
@find:
        cmp.b (a1)+,d0
        beq.s @found
        dbf d2,@find
        moveq #3,d2
@found:
        moveq #3,d0
        sub.w d2,d0
        mulu.w #3,d0
        moveq #0,d2
        move.b obFrame(a0),d2
        cmpi.w #3,d2
        blo.s @pose
        subq.w #3,d2
@pose:
        add.w d2,d0
        lea AASpringModels(pc),a1
        moveq #0,d2
        move.b (a1,d0.w),d2
        ori.w #$8400,d2
        rts
        include "32x/generated/aa-model-selectors.asm"
