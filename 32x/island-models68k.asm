; Ordinary bank7 bitmaps. Pre-scaled V variants keep original SH2 row phases
; while the normal packet flip still supplies the original mirrored geometry.
Mars_IslandObjectModel:
        moveq #0,d2
        move.b obFrame(a0),d2
        cmpi.w #ISL_Frame_1D8_0,d2
        blo.s @ordinary
        cmpi.w #ISL_Frame_1D8_7,d2
        bhi.s @ordinary
        btst #1,obRender(a0)
        beq.s @ordinary
        addi.w #ISL_Private_VGateBase-ISL_Frame_1D8_0,d2
@ordinary:
        ori.w #$8400,d2
        rts

Mars_IslandSpringModel:
        move.w $36(a0),d0
        cmpi.w #24,d0
        blo.s @kind
        moveq #0,d0
@kind:
        mulu.w #3,d0
        moveq #0,d2
        move.b obFrame(a0),d2
        cmpi.w #3,d2
        blo.s @pose
        subq.w #3,d2
@pose:
        add.w d2,d0
        lea ISLSpringModels(pc),a1
        moveq #0,d2
        move.b (a1,d0.w),d2
        ori.w #$8400,d2
        rts
        include "32x/generated/isl-model-selectors.asm"
