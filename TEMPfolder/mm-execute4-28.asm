 org $7F000
loop:
 move.l (a0),d0
 beq.s next0
 movea.l d0,a1
 jsr (a1)
next0:
 lea 74(a0),a0
 subq.w #1,d7
 move.l (a0),d0
 beq.s next1
 movea.l d0,a1
 jsr (a1)
next1:
 lea 74(a0),a0
 subq.w #1,d7
 move.l (a0),d0
 beq.s next2
 movea.l d0,a1
 jsr (a1)
next2:
 lea 74(a0),a0
 subq.w #1,d7
 move.l (a0),d0
 beq.s next3
 movea.l d0,a1
 jsr (a1)
next3:
 lea 74(a0),a0
 dbf d7,loop
 rts
