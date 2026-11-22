 org $7F000
 movea.l a0,a1
 moveq #0,d5
 move.w ($FFFFFE20).w,d5
 moveq #32,d0
 cmp.w d0,d5
 bcs.s below
 move.w d0,d5
below:
 subq.w #1,d5
 lea ($FFFFD940).w,a2
 move.b #-1,($FFFFFEC6).w
 move.w #$288,d4
 bra.s make
loop:
 movea.l a2,a1
scan:
 cmpa.w #$F500,a1
 bhs.w reset
 tst.l (a1)
 beq.s free
 lea 74(a1),a1
 bra.s scan
free:
 lea 74(a1),a2
make:
 move.l #$1917A,(a1)
 move.w #$0808,$1E(a1)
 move.w $10(a0),$10(a1)
 move.w $14(a0),$14(a1)
 move.l #$19366,$C(a1)
 move.l #$018027B2,$8(a1)
 move.l #$44020008,$4(a1)
 move.b #$47,$28(a1)
 tst.w d4
 bmi.s store
 move.w d4,d0
 jsr ($12368).l
 move.w d4,d2
 lsr.w #8,d2
 asl.w d2,d0
 asl.w d2,d1
 move.w d0,d2
 move.w d1,d3
 addi.b #$10,d4
 bcc.s store
 subi.w #$80,d4
 bcc.s store
 move.w #$288,d4
store:
 move.w d2,$18(a1)
 move.w d3,$1A(a1)
 neg.w d2
 neg.w d4
 dbf d5,loop
reset:
 clr.w ($FFFFFE20).w
 move.b #$80,($FFFFFE1D).w
 clr.b ($FFFFFE1B).w
 move.w #$C6,d0
 jsr ($111A0).l
 jmp ($19232).l
