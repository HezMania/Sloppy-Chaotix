 include "Constants.asm"
 include "Variables.asm"
CB_Final25Alternate: equ $19
CB_FrameMaps: equ $3AE016
CB_ResourceMode: equ $FFFF9CB4
 org $3ADDBA
CB_SourceFrame:
 ; d1=original bank, d2=frame. Carry means absent; d3/depth and a1 preserved.
 moveq #0,d0
 move.b (v_egg_encounter).w,d0
 subq.w #2,d0
 cmpi.w #5,d0
 bhi.s @missing
 lsl.w #2,d0
 lea (CB_FrameMaps).l,a3
 movea.l (a3,d0.w),a3
 cmpi.w #127,d1
 bhi.s @missing
 lsl.w #2,d1
 adda.w d1,a3
 move.w (a3),d0
 bmi.s @missing
 cmp.w 2(a3),d2
 bhs.s @missing
 cmpi.w #100,d1 ; Original bank25, after multiplying bank by four.
 bne.s @baseReady
 tst.b (CB_ResourceMode).w
 beq.s @baseReady
 move.w #CB_Final25Alternate,d0
@baseReady:
 add.w d0,d2
 andi #$FE,ccr
 rts
@missing:
 ori #1,ccr
 rts

