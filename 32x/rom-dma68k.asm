; Fixed-window native helpers. CPU pointers and VDP DMA sources are different
; address spaces while the 32X adapter is enabled.
; D0 input/output (24-bit bus address; discard any pointer tag). Preserve D1,
; all address registers and the caller's SR.
Mars_DMAPhysicalD0:
        move.w sr,-(sp)
        move.l d1,-(sp)
        andi.l #$FFFFFF,d0
        cmpi.l #$880000,d0
        blo.s @done
        cmpi.l #$900000,d0
        blo.s @fixed
        cmpi.l #$A00000,d0
        bhs.s @done
        andi.l #$FFFFF,d0
        moveq #0,d1
        move.w ($A15104).l,d1
        andi.w #3,d1
        swap d1
        lsl.l #4,d1
        or.l d1,d0
        bra.s @done
@fixed:
        subi.l #$880000,d0
@done:
        move.l (sp)+,d1
        move.w (sp)+,sr
        rts

; A5=VDP control port, v_vdp_buffer2=final DMA command word. The caller
; already owns the Z80 bus and wrote the source, length and first command.
; No global RAM is reserved: 24 bytes of executable stack scratch live only
; during the masked transfer. Preserve GPRs and reproduce MOVE.W's CCR result.
Mars_ROMDMATrigger:
        move.w sr,-(sp)
        ori.w #$700,sr
        movem.l d0/a0-a1,-(sp)
        lea Mars_ROMDMAStackCode(pc),a0
        lea -24(sp),sp
        movea.l sp,a1
        move.l (a0)+,(a1)+
        move.l (a0)+,(a1)+
        move.l (a0)+,(a1)+
        move.l (a0)+,(a1)+
        move.l (a0)+,(a1)+
        move.l (a0)+,(a1)+
        movea.l sp,a1
        jsr (a1)
        lea 24(sp),sp
        ; Merge the trigger's CCR into the saved interrupt mask before
        ; unmasking. An IRQ must not replace the latch between restore/TST.
        tst.w (v_vdp_buffer2).w
        move.w sr,d0
        andi.w #$1F,d0
        andi.w #$FFE0,12(sp)
        or.w d0,12(sp)
        movem.l (sp)+,d0/a0-a1
        move.w (sp)+,sr
        rts
Mars_ROMDMAStackCode:
        bset #0,($A15107).l ; preserve an in-flight FIFO's 68S/control bits
        move.w (v_vdp_buffer2).w,(a5)
        bclr #0,($A15107).l ; CPU resumes fixed-window execution only at RV=0
        rts
        nop
Mars_ROMDMAStackCodeEnd:
        if Mars_ROMDMAStackCodeEnd-Mars_ROMDMAStackCode<>24
        inform 3,"Native ROM DMA stack stub must remain exactly24 bytes"
        endc
