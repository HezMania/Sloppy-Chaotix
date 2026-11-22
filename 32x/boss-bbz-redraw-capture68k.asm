; BBZ cap redraw is the only caller. Other native DrawBlock hotpaths remain
; unchanged. Credit control ends at7D37, SSZ scroll counters start at7D40.
CBMD_BBZTileScratch equ $FF7D38
CBMD_BBZDrawBlock:
 move.w sr,-(sp)
 jsr (CBMD_CheckActive).l
 beq.s @capture
 move.w (sp)+,ccr
 jmp (DrawBlock).l
@capture:
 move.w (sp)+,ccr
 movem.l d1-d3/a0/a2,-(sp)
 lea (CBMD_BBZTileScratch).l,a2
 or.w d2,d0
 swap d0
 btst #3,(a0)
 bne.s @flipY
 btst #2,(a0)
 bne.s @flipX
 move.l (a1)+,(a2)+
 move.l d0,d1
 add.l d7,d0
 move.l (a1)+,(a2)
 bra.s @emit
@flipX:
 move.l (a1)+,d4
 eori.l #$08000800,d4
 swap d4
 move.l d4,(a2)+
 move.l d0,d1
 add.l d7,d0
 move.l (a1)+,d4
 eori.l #$08000800,d4
 swap d4
 move.l d4,(a2)
 bra.s @emit
@flipY:
 btst #2,(a0)
 bne.s @flipXY
 move.l (a1)+,d5
 move.l (a1)+,d4
 eori.l #$10001000,d4
 move.l d4,(a2)+
 move.l d0,d1
 add.l d7,d0
 eori.l #$10001000,d5
 move.l d5,(a2)
 bra.s @emit
@flipXY:
 move.l (a1)+,d5
 move.l (a1)+,d4
 eori.l #$18001800,d4
 swap d4
 move.l d4,(a2)+
 move.l d0,d1
 add.l d7,d0
 eori.l #$18001800,d5
 swap d5
 move.l d5,(a2)
@emit:
 ; The original final tile MOVE sets NZVC; X belongs to the row ADD.L.
 move.w sr,-(sp)
 move.l d0,-(sp)
 move.l d1,d2
 moveq #4,d1
 move.w (CBMD_Stride).l,d3
 lea (CBMD_BBZTileScratch).l,a0
 jsr (CBMD_Capture).l
 move.l (sp)+,d0
 move.l d0,d2
 lea (CBMD_BBZTileScratch+4).l,a0
 jsr (CBMD_Capture).l
 move.w (sp)+,ccr
 movem.l (sp)+,d1-d3/a0/a2
 rts
