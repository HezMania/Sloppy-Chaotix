; Position-independent Super-only span clipping, resident in the actor bank.
; r9/r10 source origin, r11/r12 steps, r2/r3 source extents, r7 span length.
 org 0
SuperTrimSpan:
TrimPrefix:
 cmp/hs r2,r9
 bt TrimOutside
 cmp/hs r3,r10
 bf TrimSuffix
TrimOutside:
 add r11,r9
 add r12,r10
 add #1,r13
 add #1,r8
 add #-1,r7
 cmp/pl r7
 bt TrimPrefix
 rts
 nop
TrimSuffix:
 mov r7,r0
 add #-1,r0
 muls.w r11,r0
 sts macl,r4
 add r9,r4
 muls.w r12,r0
 sts macl,r5
 add r10,r5
TrimLast:
 cmp/hs r2,r4
 bt TrimLastOutside
 cmp/hs r3,r5
 bf TrimDone
TrimLastOutside:
 sub r11,r4
 sub r12,r5
 add #-1,r7
 cmp/pl r7
 bt TrimLast
TrimDone:
 rts
 nop
 cnop 0,4
