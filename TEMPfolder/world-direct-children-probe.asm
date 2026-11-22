 org $7FD00
 move.w d0,-(sp)
 jsr ($1E94C).l
 beq.w allocated
 addq.l #2,sp
 andi #$FB,ccr
 rts
allocated:
 move.w (sp)+,d0
 move.b d0,$2C(a1)
 move.l a2,-(sp)
 lea ($3FC9CA).l,a2
 move.l (a2,d0.w),(a1)
 movea.l (sp)+,a2

done:
 ori #4,ccr
 rts
