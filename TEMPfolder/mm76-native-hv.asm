 org $7F000
Start:
 movem.l d0/a0,-(sp)
 cmpi.w #$D1A6,($FF7400).l
 bne.s startDone
 moveq #0,d0
 move.w ($FF7402).l,d0
 cmpi.w #32,d0
 bhs.s startDone
 lsl.w #4,d0
 lea ($FF7440).l,a0
 adda.w d0,a0
 move.w ($C00008).l,(a0)+
 move.w ($FFFFFE04).w,(a0)+
 move.w ($A15128).l,(a0)+
 move.w ($FFFFF58E).l,(a0)+
startDone:
 movem.l (sp)+,d0/a0
 dc.b $0C,$78,$32,$10,$F5,$80
 rts
 org $7F100
End:
 move.w d1,($A15128).l
 movem.l d0/a0,-(sp)
 cmpi.w #$D1A6,($FF7400).l
 bne.s endDone
 moveq #0,d0
 move.w ($FF7402).l,d0
 cmpi.w #32,d0
 bhs.s endDone
 lsl.w #4,d0
 lea ($FF7448).l,a0
 adda.w d0,a0
 move.w ($C00008).l,(a0)+
 move.w ($A15128).l,(a0)+
 move.w ($FFFFF59E).l,(a0)+
 clr.w (a0)
 addq.w #1,($FF7402).l
endDone:
 movem.l (sp)+,d0/a0
 rts
