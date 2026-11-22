 include "Constants.asm"
 include "Variables.asm"
 org $7F400
MM_ApplyNormalPaletteCached:
        move.l a4,-(sp)
        move.w (a0)+,d6
        subq.w #1,d6
        bmi.w @done
        lea (v_pal_dry).w,a1
        lea (v_pal_buffer).w,a3
        lea (v_pal_buffer+16).w,a4
@color:
        move.w (a0)+,d3
        movea.l (a0)+,a2
        moveq #0,d0
        move.b 1(a3),d0
        subq.b #1,d0
        bgt.s @held
        beq.s @cursor
        moveq #0,d1
        move.w 2(a2),d0
        move.b #4,2(a3)
        bra.s @write
@cursor:
        moveq #0,d1
        move.b (a3),d1
        lsl.w #2,d1
@advance:
        moveq #0,d2
        move.b 2(a3),d2
        ext.w d2
        add.w d2,d1
        bge.s @read
        move.b #4,2(a3)
        addq.w #8,d1
@read:
        move.w 2(a2,d1.w),d0
        move.w (a2,d1.w),d2
        cmpi.w #$FFFF,d2
        bne.s @pingpong
        moveq #0,d1
        move.w 2(a2),d0
        bra.s @write
@pingpong:
        cmpi.w #$FFFE,d2
        bne.s @write
        move.b #$FC,2(a3)
        subq.w #8,d1
        move.w 2(a2,d1.w),d0
@write:
        move.w (a2,d1.w),d2
        move.w d2,(a4)
        move.w d2,(a1,d3.w)
        move.b d0,1(a3)
        asr.w #2,d1
        move.b d1,(a3)
        bra.s @next
@held:
        move.b d0,1(a3)
        move.w (a4),(a1,d3.w)
@next:
        addq.w #3,a3
        addq.w #2,a4
        dbf d6,@color
@done:
        movea.l (sp)+,a4
        rts
