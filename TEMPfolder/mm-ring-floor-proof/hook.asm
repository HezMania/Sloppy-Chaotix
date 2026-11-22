 include "Constants.asm"
 include "Variables.asm"
 org $95000
Hook:
 movem.l d0-d7/a0-a6,-(sp)
 move.l #$1B932,(a0)
 move.l (v_mm_motion).w,-(sp)
 clr.l ($FFFFF5D0).w
 clr.l ($FFFFF5D4).w
 clr.l ($FFFFF5D8).w
 clr.w ($FFFFF5DC).w
 movea.l #$FF0100,a5
 movea.l #$FF7FF0,a6
 moveq #0,d7
loop:
 move.w d7,d0
 lsr.w #7,d0
 andi.w #7,d0
 lsl.w #2,d0
 lea Translations(pc),a1
 move.l (a1,d0.w),(v_mm_motion).w
 tst.w ($FFFFF5EC).w
 bne.w synthetic
 move.w d7,d0
 mulu.w #73,d0
 andi.w #$1FFF,d0
 subi.w #256,d0
 move.w d0,obX(a0)
 move.w d7,d0
 mulu.w #157,d0
 andi.w #$FFF,d0
 subi.w #128,d0
 move.w d0,obY(a0)
 move.w d7,d0
 andi.w #63,d0
 cmpi.w #16,d0
 bhs.w sensor
 add.w d0,d0
 lea XEdges(pc),a1
 move.w (a1,d0.w),d3
 cmpi.w #$4000,d3
 bne.s edgeX
 move.w (v_lvllayout+2).w,d3
 lsl.w #7,d3
edgeX:
 move.w d3,obX(a0)
 lea YEdges(pc),a1
 move.w (a1,d0.w),d2
 cmpi.w #$4000,d2
 bne.s edgeY
 move.w (v_lvllayout+6).w,d2
 lsl.w #7,d2
edgeY:
 move.w d2,obY(a0)
 bra.w sensor
synthetic:
 move.w d7,d4
 lsr.w #8,d4
 andi.w #$FF,d4
 move.w d7,d0
 lsr.w #6,d0
 andi.w #3,d0
 lsl.w #8,d0
 lsl.w #2,d0
 or.w d0,d4
 ori.w #$1000,d4
 move.w d4,($FF4032).l
 move.w d4,($FF4042).l
 move.w d4,($FF4052).l
 addi.b #37,d4
 eori.w #$C00,d4
 move.w d4,($FF40B2).l
 move.w d4,($FF40C2).l
 move.w d4,($FF40D2).l
 move.w d7,d3
 lsr.w #2,d3
 andi.w #15,d3
 addi.w #16,d3
 move.w d3,obX(a0)
 move.w d7,d0
 andi.w #3,d0
 lea Phases(pc),a1
 move.b (a1,d0.w),d2
 ext.w d2
 addi.w #56,d2
 move.w d2,obY(a0)
sensor:
 move.w obX(a0),d3
 move.w obY(a0),d2
 addq.w #8,d2
 lea (v_anglebuffer).w,a4
 move.b #$AA,(a4)
 movea.w #16,a3
 moveq #0,d6
 moveq #13,d5
 move.l d7,-(sp)
 move.l a5,-(sp)
 move.l a6,-(sp)
 jsr ($2A956).l
 cmp.l 8(sp),d7
 bne.w abiGeneric
 cmpa.l 4(sp),a5
 bne.w abiGeneric
 cmpa.l (sp),a6
 bne.w abiGeneric
 move.w d1,-(sp)
 jsr ($2B16E).l
 cmp.l 10(sp),d7
 bne.w abiFast
 cmpa.l 6(sp),a5
 bne.w abiFast
 cmpa.l 2(sp),a6
 bne.w abiFast
 cmp.w (sp),d1
 bne.s mismatch
 addq.l #2,sp
 lea 12(sp),sp
 move.l ($FFFFF5D0).w,d0
 rol.l #1,d0
 eor.w d1,d0
 move.l d0,($FFFFF5D0).w
 tst.w d1
 bmi.s negative
 beq.s zero
 addq.w #1,($FFFFF5D8).w
 bra.s next
negative:
 addq.w #1,($FFFFF5D4).w
 bra.s next
zero:
 addq.w #1,($FFFFF5D6).w
next:
 addq.w #1,d7
 tst.w ($FFFFF5EC).w
 bne.s syntheticLimit
 cmpi.w #8192,d7
 blo.w loop
 bra.s done
syntheticLimit:
 tst.w d7
 bne.w loop
done:
 move.w #1,($FFFFF5E0).w
 bra.s finish
mismatch:
 move.w d7,($FFFFF5E2).w
 move.w (sp),($FFFFF5E4).w
 move.w d1,($FFFFF5E6).w
 addq.l #2,sp
 lea 12(sp),sp
 move.w #$FFFF,($FFFFF5E0).w
 bra.s finish
abiFast:
 addq.l #2,sp
abiGeneric:
 move.w d7,($FFFFF5E2).w
 lea 12(sp),sp
 move.w #$FFFE,($FFFFF5E0).w
finish:
 move.l (sp)+,(v_mm_motion).w
 movem.l (sp)+,d0-d7/a0-a6
 rts
Translations: dc.w 0,0,16,0,-16,0,0,16,0,-16,128,-128,-256,256,640,32
XEdges: dc.w -129,-128,-17,-16,-1,0,1,15,16,127,128,255,256,511,512,$4000
YEdges: dc.w -129,-128,-17,-16,-1,0,1,15,16,127,128,255,256,511,512,$4000
Phases: dc.b -1,0,7,15
 even
