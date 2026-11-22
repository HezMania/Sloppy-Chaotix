 org $3B10B4
 move.w sr,-(sp)
 move.l d0,(a2)
 move.w d2,4(a2)
 move.w #1,($FFFFF594).w
 move.l #-1,($FFFFCFD0).w
 move.l #-1,($FFFFCFD4).w
 move.w (sp)+,ccr
 cmpi.w #16,($FFFFF590).w
 bhs.s done
 andi #$10,ccr
 ori #8,ccr
done:rts
