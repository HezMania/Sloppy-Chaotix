; Ordinary CTTZ models and exact source scaling share the six-byte pose ABI.
; Namespace C400 uses 0..120 for the continuous D8 scale and 121..192 for
; the nine original door shapes at their eight inverse-Y scale values.
Mars_CTTZObjectModel:
        moveq #0,d2
        move.b obFrame(a0),d2
        cmpi.w #CTTZ_Frame_08C_0,d2
        blo.s @ordinary
        cmpi.w #CTTZ_Frame_0D8_0,d2
        bls.s Mars_CTTZSpecialModel
@ordinary:
        ori.w #$8400,d2
        tst.b d2
        bne.s @done
        btst #3,obGfx+1(a0)
        bne.s @done
        andi.w #$FBFF,d2
@done:
        rts

Mars_CTTZSpecialModel:
        cmpi.w #CTTZ_Frame_0D8_0,d2
        bne.s @door
        move.w $3E(a0),d0
        subi.w #256,d0
        bpl.s @positive
        moveq #0,d0
@positive:
        lsr.w #1,d0
        cmpi.w #120,d0
        bls.s @d8Ready
        moveq #120,d0
@d8Ready:
        move.w d0,d2
        ori.w #$C400,d2
        rts
@door:
        subi.w #CTTZ_Frame_08C_0,d2
        lsl.w #3,d2
        addi.w #121,d2
        move.w d2,d1
        lea CTTZDoorInverseScales(pc),a1
        move.w $3E(a0),d2
        moveq #0,d0
@scale:
        cmp.w (a1)+,d2
        beq.s @scaleReady
        addq.w #1,d0
        cmpi.w #8,d0
        blo.s @scale
        moveq #0,d0
@scaleReady:
        add.w d1,d0
        move.w d0,d2
        ori.w #$C400,d2
        rts
CTTZDoorInverseScales:
        dc.w $100,$124,$155,$199,$200,$2AA,$400,$800

Mars_CTTZSpringModel:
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
        lea CTTZSpringModels(pc),a1
        moveq #0,d2
        move.b (a1,d0.w),d2
        ori.w #$8400,d2
        rts
        include "32x/generated/cttz-model-selectors.asm"
