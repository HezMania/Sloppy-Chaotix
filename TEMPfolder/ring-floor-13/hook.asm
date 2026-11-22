 org $7F000
Hook:
 movem.l d0-d7/a0-a6,-(sp)
 move.l #$1AC76,(a0)
 lea ($FF0100).l,a5
 lea Shapes(pc),a6
 moveq #0,d7
loop:
 moveq #0,d0
 move.w d7,d0
 divu.w #768,d0
 moveq #0,d4
 move.b (a6,d0.w),d4
 swap d0
 move.w d0,d3
 andi.w #15,d3
 addi.w #16,d3
 move.w d3,16(a0)
 move.w d0,d2
 lsr.w #6,d2
 andi.w #3,d2
 lea Phases(pc),a1
 move.b (a1,d2.w),d2
 ext.w d2
 addi.w #56,d2
 move.w d2,20(a0)
 move.w d0,d1
 lsr.w #4,d1
 andi.w #3,d1
 lsl.w #8,d1
 lsl.w #2,d1
 or.w d1,d4
 ori.w #$3000,d4
 lsr.w #8,d0
 cmpi.w #1,d0
 beq.s isolated
 cmpi.w #2,d0
 beq.s nexttile
 move.w d4,($FF00B2).l
 move.w d4,($FF00C2).l
 move.w d4,($FF00D2).l
 bra.s sensor
isolated:
 clr.w ($FF00B2).l
 move.w d4,($FF00C2).l
 clr.w ($FF00D2).l
 bra.s sensor
nexttile:
 clr.w ($FF00B2).l
 clr.w ($FF00C2).l
 move.w d4,($FF00D2).l
sensor:
 move.b #$AA,($FFFFF768).w
 jsr ($21744).l
 move.w d1,(a5)+
 move.b ($FFFFF768).w,(a5)+
 clr.b (a5)+
 addq.w #1,d7
 cmpi.w #6912,d7
 blo.w loop
 move.w #6912,($FFFFF5E0).w
 movem.l (sp)+,d0-d7/a0-a6
 rts
Shapes: dc.b 1,2,3,4,5,6,7,12,16
Phases: dc.b -1,0,7,15
 even
