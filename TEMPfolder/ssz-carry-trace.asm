 org $FFFFA600
 movem.l d2/a1,-(sp)
 addq.w #1,($FFFFA700).w
 move.w a0,($FFFFA714).w
 move.w $C(a0),($FFFFA702).w
 move.l d0,($FFFFA704).w
 move.l d1,($FFFFA708).w
 move.l 8(sp),($FFFFA70C).w
apply:
 add.l d0,8(a0)
 add.l d1,$C(a0)
 move.w sr,-(sp)
 move.w $C(a0),($FFFFA710).w
 move.w 8(a0),($FFFFA712).w
done:
 move.w (sp)+,ccr
 movem.l (sp)+,d2/a1
 rts
