 org $FFFF7C00
 move.w #$2700,sr
 move.w #128,($A15120).l
 move.w #384,($A15122).l
 move.b #0,($A15107).l
 move.w #384,($A15110).l
 move.b #4,($A15107).l
 move.w #$600B,($A15128).l
 move.w #511,d1
WaitStart:
 cmpi.w #$600B,($A1512A).l
 beq.s Started
 dbf d1,WaitStart
 bra.s Failed
Started:
 move.w #2,($FFFFF5E8).w
 move.w #$1234,($A15112).l
 move.w #$5678,($A15112).l
 move.w #$9ABC,($A15112).l
 move.w #$DEF0,($A15112).l
 move.b #0,($A15107).l
 move.w #$600D,($A15128).l
 move.w #511,d1
WaitCancel:
 cmpi.w #$600D,($A1512A).l
 beq.s Cancelled
 dbf d1,WaitCancel
Failed:
 move.w #-1,($FFFFF5E0).w
 bra.s Complete
Cancelled:
 move.w #3,($FFFFF5E8).w
 clr.w ($FFFFF5E0).w
Complete:
 move.w #$A400,($A15122).l
 move.w #8,($A15128).l
 move.w #1,($FFFFF5E2).w
Stopped: bra.s Stopped
