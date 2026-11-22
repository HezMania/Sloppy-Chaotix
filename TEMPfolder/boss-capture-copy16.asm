 org $95000
CBMD_Cursor equ $FF7D04
CBMD_Limit equ $FF7D08
CBMD_Error equ $FF7D18
CBMD_Capture:
 movem.l d0-d4/a0-a2,-(sp)
 movea.l (CBMD_Cursor).l,a1
 movea.l a1,a2
 adda.w d1,a2
 addq.l #8,a2
 cmpa.l (CBMD_Limit).l,a2
 bhi.s @overflow
 move.w d1,(a1)+
 move.w d3,(a1)+
 move.l d2,(a1)+
 move.w d1,d4
 lsr.w #1,d4
 move.w d4,d0
 lsr.w #3,d4
 beq.s @tail
 subq.w #1,d4
@copy16:
 move.l (a0)+,(a1)+
 move.l (a0)+,(a1)+
 move.l (a0)+,(a1)+
 move.l (a0)+,(a1)+
 dbf d4,@copy16
@tail:
 andi.w #7,d0
 beq.s @copied
 subq.w #1,d0
@copyWord:move.w (a0)+,(a1)+
 dbf d0,@copyWord
@copied:
 ; Preserve the original LSR/initial SUBQ's outgoing X, including odd callers.
 move.w d1,d4
 lsr.w #1,d4
 beq.s @cursor
 subq.w #1,d4
@cursor:
 move.l a1,(CBMD_Cursor).l
 bra.s @done
@overflow:st (CBMD_Error).l
@done:movem.l (sp)+,d0-d4/a0-a2
 rts

