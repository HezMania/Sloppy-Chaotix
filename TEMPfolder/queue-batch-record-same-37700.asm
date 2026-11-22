 org $FFFFA900
 move.w sr,-(sp)
 movem.l d0-d7/a0-a6,-(sp)
Sync:
 cmpi.b #64,($C00008).l
 bne.s Sync
 move.w ($C00008).l,($FFFFA3E0).w
 moveq #15,d7
Loop:
 clr.w ($FFFFF590).w
 move.l #$01000100,($FFFFC800).w
 move.w #$C480,($FFFFC804).w
 move.w #256,d4
 move.w #256,d5
 move.w #$C480,d2
 lea ($FFFFA800).w,a6
 move.w d7,-(sp)
 jsr ($FFFFB58E).l
 move.w (sp)+,d7
 dbf d7,Loop
 move.w ($C00008).l,($FFFFA3E2).w
 movem.l (sp)+,d0-d7/a0-a6
 move.w (sp)+,ccr
 rts
