; Enabled 32X cartridge addressing. All executing native code and interrupt
; handlers live in the fixed $880000 window. Physical far-asset pointers are
; translated only at their read boundary; $900000 is a data-only bank window.
; The Z80's music/sample banks are also fixed and do not follow this selector.
;
; Map preserves SR and every register except its named address register.
; Interrupt handlers must restore the incoming $A15104 selector on every exit.
Mars_MapA0:
        move.w sr,-(sp)
        movem.l d0-d1,-(sp)
        move.l a0,d0
        andi.l #$FFFFFF,d0 ; level headers pack a PLC ID above the 24-bit bus address
        cmpi.l #$400000,d0
        bhs.s @done
        cmpi.l #$80000,d0
        bhs.s @banked
        addi.l #$880000,d0
        movea.l d0,a0
        bra.s @done
@banked:
        move.l d0,d1
        swap d1
        lsr.w #4,d1
        andi.w #3,d1
        move.w d1,($A15104).l
        andi.l #$FFFFF,d0
        ori.l #$900000,d0
        movea.l d0,a0
@done:
        movem.l (sp)+,d0-d1
        move.w (sp)+,sr
        rts

Mars_MapA1:
        exg a0,a1
        bsr.s Mars_MapA0
        exg a0,a1
        rts
Mars_MapA2:
        exg a0,a2
        bsr.s Mars_MapA0
        exg a0,a2
        rts
Mars_MapA3:
        exg a0,a3
        bsr.s Mars_MapA0
        exg a0,a3
        rts
Mars_MapA4:
        exg a0,a4
        bsr.s Mars_MapA0
        exg a0,a4
        rts
Mars_MapA5:
        exg a0,a5
        bsr.w Mars_MapA0
        exg a0,a5
        rts
Mars_MapA6:
        exg a0,a6
        bsr.w Mars_MapA0
        exg a0,a6
        rts

; Persist an advancing banked stream as a physical pointer, so its next read
; can select the correct bank even after another asset has used the window.
Mars_UnmapA0:
        move.w sr,-(sp)
        movem.l d0-d1,-(sp)
        move.l a0,d0
        cmpi.l #$900000,d0
        blo.s @done
        cmpi.l #$A00000,d0
        bhi.s @done
        subi.l #$900000,d0
        moveq #0,d1
        move.w ($A15104).l,d1
        andi.w #3,d1
        lsl.w #4,d1
        swap d1
        add.l d1,d0
        movea.l d0,a0
@done:
        movem.l (sp)+,d0-d1
        move.w (sp)+,sr
        rts

; Native fixed-window table pointers sent to an SH2 must use cartridge offsets,
; not the 68000's $88xxxx alias. Far physical asset offsets pass unchanged.
Mars_PhysicalD0:
        cmpi.l #$880000,d0
        blo.s @done
        cmpi.l #$900000,d0
        bhs.s @done
        subi.l #$880000,d0
@done:  rts
