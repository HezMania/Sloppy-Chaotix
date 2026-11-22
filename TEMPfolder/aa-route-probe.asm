 org $FFFFF5C0
 move.w #1023,d5
loop:
 jsr ($27588).l
 cmpi.b #$FF,d6
 beq.w done
 jsr ($1AD14).l
 addq.w #1,$44(a0)
 dbf d5,loop
 move.b #2,$46(a0)
 bra.w leave
done:
 move.b #1,$46(a0)
leave:
 move.l #$1AD98,(a0)
 rts
