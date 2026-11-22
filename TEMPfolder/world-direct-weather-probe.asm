 org $7FD00
 move.w d0,-(sp)
 jsr ($1E94C).l
 beq.w allocated
 addq.l #2,sp
 andi #$FB,ccr
 rts
allocated:
 move.w (sp)+,d0
 move.l #$3FC9AC,(a1)
 move.b d0,$2C(a1)
 cmpi.b #8,d0
 bne.s cloud
 move.l #$3FCC2E,(a1)
 bra.s done
cloud:
 cmpi.b #12,d0
 bne.s done
 move.l #$3FCBAE,(a1)
done:
 ori #4,ccr
 rts
