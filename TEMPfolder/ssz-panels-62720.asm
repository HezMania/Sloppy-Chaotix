 org $FFFFA300
 movem.l d7/a0/a6,-(sp)
 move.w ($FFFFF700).w,-(sp)
 move.w ($FFFFF704).w,-(sp)
 move.w ($FFFFA480).w,($FFFFF700).w
 move.w ($FFFFA482).w,($FFFFF704).w
 lea 8(a0),a6
 jsr ($3A2AC6).l
 tst.b ($FFFF9CB6).w
 bne.s New
 jsr ($3A2B4C).l
 move.w #$2000,d3
 jsr ($3ADD78).l
 bra.s Done
New: jsr ($3AD890).l
Done:
 move.w (sp)+,($FFFFF704).w
 move.w (sp)+,($FFFFF700).w
 movem.l (sp)+,d7/a0/a6
 rts
