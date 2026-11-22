 include "Constants.asm"
 include "Variables.asm"
 org $95000
 move.w #$2300,sr
Wait:
 tst.b (v_vbla_routine).w
 bne.s Wait
 rts
