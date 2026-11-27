; Exact leading-zero bit-pair skip; the unchanged retail loop supplies all
; final D0-D4 values and CCR. Word shifts retain incoming D0 high16.
CB_CalcSqrt:
 move.l d0,d1
 moveq #0,d2
 moveq #0,d3
 moveq #15,d4
 cmpi.l #$10000,d1
 bhs.s @large
 swap d1
 lsl.w #8,d0
 moveq #7,d4
 bra.s @loop
@large:
 cmpi.l #$1000000,d1
 bhs.s @loop
 lsl.l #8,d1
 lsl.w #4,d0
 moveq #11,d4
@loop:
 jmp (CB_loc_8F5ADA).l
CB_SqrtROMEnd:
