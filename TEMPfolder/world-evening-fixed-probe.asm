 org $7F800
 jsr ($3FD284).l
 beq.w done
 move.w ($FFFF9FA4).w,d0
 bset d0,($FFFF9FAD).w
try:
 moveq #1,d2
 moveq #6,d0
 and.w ($FFFFFFE8).w,d0
 bne.w evening
 moveq #-1,d2
 bra.w step
evening:
 cmpi.w #4,d0
 bne.w step
 jsr ($123CE).l
 lsr.w #4,d0
 andi.w #3,d0
 move.w d0,d2
 addq.w #1,d2
step:
 add.w d2,($FFFF9FA4).w
 move.w ($FFFF9FA4).w,d0
 bpl.w upper
 moveq #4,d0
upper:
 cmpi.w #5,d0
 bcs.w check
 moveq #0,d0
check:
 move.w d0,($FFFF9FA4).w
 move.b d0,($FFFFFFCE).w
 lea ($FFFFFFC8).w,a1
 cmpi.b #6,(a1,d0.w)
 bne.w selected
 bra.w try
selected:bclr d0,($FFFF9FAD).w
done:rts
