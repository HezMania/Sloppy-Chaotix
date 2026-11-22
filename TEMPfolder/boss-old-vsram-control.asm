 org $95000
 movem.l d0-d3/a0,-(sp)
 jsr ($3B00B0).l
 bne.s direct
 move.l ($FFFFF616).w,-(sp)
 movea.l sp,a0
 moveq #4,d1
 move.l #$40000010,d2
 moveq #2,d3
 jsr ($3AFD42).l
 addq.l #4,sp
 bra.s done
direct:
 move.l #$40000010,($C00004).l
 move.l ($FFFFF616).w,($C00000).l
done:
 movem.l (sp)+,d0-d3/a0
 rts
