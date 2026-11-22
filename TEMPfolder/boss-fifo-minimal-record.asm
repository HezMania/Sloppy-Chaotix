 org $3B1332
 move.w sr,-(sp)
 move.l d0,(a2)
 move.w d2,4(a2)
 move.w (sp)+,ccr
 cmpi.w #16,($FFFFF590).w
 bhs.s done
 andi #$10,ccr
 ori #8,ccr
done:rts
