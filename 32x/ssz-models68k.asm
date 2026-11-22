; SSZ models are tagged separately from common object models, so the resident
; bank can reuse all 256 frame IDs without duplicating global SH-2 metadata.
Mars_SSZObjectModel:
        moveq #0,d2
        move.b obFrame(a0),d2
        cmpi.w #SSZ_Frame_1E4_1,d2
        beq.w @rod
        cmpi.w #SSZ_Frame_1E4_2,d2
        beq.w @end
        cmpi.w #SSZ_Frame_258_1,d2
        beq.w @gate0
        cmpi.w #SSZ_Frame_258_2,d2
        beq.w @gate1
        cmpi.w #SSZ_Frame_2C4_0,d2
        beq.w @ring0
        cmpi.w #SSZ_Frame_2C4_1,d2
        beq.w @ring1
        bra.w @done
@rod:
        lea SSZScale_1E4_1(pc),a1
        bra.s @rodIndex
@end:
        lea SSZScale_1E4_2(pc),a1
@rodIndex:
        move.w $3E(a0),d0
        subi.w #120,d0
        bpl.s @rodPositive
        moveq #0,d0
@rodPositive:
        lsr.w #4,d0
        cmpi.w #16,d0
        bls.s @read
        moveq #16,d0
        bra.s @read
@gate0:
        lea SSZScale_258_1(pc),a1
        bra.s @gateIndex
@gate1:
        lea SSZScale_258_2(pc),a1
@gateIndex:
        move.w $3E(a0),d1
        moveq #0,d0
@gateShift:
        cmpi.w #256,d1
        bhs.s @read
        add.w d1,d1
        addq.w #1,d0
        cmpi.w #7,d0
        blo.s @gateShift
        bra.s @read
@ring0:
        lea SSZScale_2C4_0(pc),a1
        bra.s @ringIndex
@ring1:
        lea SSZScale_2C4_1(pc),a1
@ringIndex:
        move.w $3E(a0),d1
        lea SSZRingScaleValues(pc),a1
        moveq #0,d0
@ringValue:
        cmp.w (a1)+,d1
        bls.s @ringTable
        addq.w #1,d0
        cmpi.w #7,d0
        blo.s @ringValue
@ringTable:
        lea SSZScale_2C4_0(pc),a1
        cmpi.w #SSZ_Frame_2C4_0,d2
        beq.s @read
        lea SSZScale_2C4_1(pc),a1
@read:
        moveq #0,d2
        move.b (a1,d0.w),d2
@done:
        ori.w #$8000,d2
        cmpi.b #SSZ_Frame_008_0,d2
        bne.s @front
        btst #3,obGfx+1(a0)
        beq.s @priorityReady
@front:
        ori.w #$400,d2
@priorityReady:
        rts

Mars_SSZSpringModel:
        moveq #0,d0
        moveq #8,d1
        lea SSZSpringTypes(pc),a1
@type:
        move.b (a1)+,d0
        cmp.w $36(a0),d0
        beq.s @found
        dbf d1,@type
        moveq #8,d1
@found:
        moveq #8,d0
        sub.w d1,d0
        move.w d0,d2
        add.w d0,d0
        add.w d2,d0
        moveq #0,d2
        move.b obFrame(a0),d2
        cmpi.w #3,d2
        blo.s @pose
        subq.w #3,d2
@pose:
        add.w d2,d0
        lea SSZSpringModels(pc),a1
        moveq #0,d2
        move.b (a1,d0.w),d2
        ori.w #$8400,d2
        rts
SSZRingScaleValues: dc.w 256,384,512,768,1024,2048,4096,16384
        include "32x/generated/ssz-model-selectors.asm"
