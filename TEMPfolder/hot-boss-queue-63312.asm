 include "Constants.asm"
 include "Variables.asm"
CB_CTTZSplitExtraCounter: equ $2
CB_CTTZSplitFirst: equ $33
CB_CTTZSplitSecond: equ $40
CB_Final25Alternate: equ $19
CB_FrameMaps: equ $3AE016
CB_QueueDissolve: equ $3ADAD0
CB_QueueKaiField: equ $3AC168
CB_QueueMesh: equ $3ADD1C
CB_QueueRect: equ $3ADC74
CB_QueueSix: equ $3ADCBC
CB_QueueViewport: equ $3ADC4E
CB_ResourceMode: equ $FFFF9CB4
CB_SSZSplitExtraCounter: equ $6
CB_SSZSplitFirst: equ $22
CB_SSZSplitSecond: equ $26
 org $FF7C00
CB_Queue:
 btst #7,5(a6)
 beq.w @done
 moveq #0,d3
 move.b 4(a6),d3
 move.w #$90,d0
 sub.w d3,d0
 asr.w #2,d0
 bpl.s @positive
 moveq #0,d0
@positive:
 cmpi.w #7,d0
 bls.s @depth
 moveq #7,d0
@depth:
 lsl.w #8,d0
 lsl.w #3,d0
 move.w d0,d3
 ; The rotating field is the original background layer. Keep it ahead of
 ; Kai's raw body pieces in both CPU passes; the generic depth clamp would
 ; otherwise put them all in one reversed bucket and serialize the field.
 cmpi.b #7,(v_egg_encounter).w
 bne.s @depthReady
 cmpi.b #$B,$12(a6)
 beq.s @kaiFieldBack
 cmpi.w #$3800,d3
 bne.s @depthReady
 move.w #$3000,d3
 bra.s @depthReady
@kaiFieldBack:
 move.w #$3800,d3
@depthReady:
 tst.b $10(a6)
 bne.w CB_QueueCompound
 cmpi.b #2,$12(a6)
 bne.s @hotFar0
 jmp (CB_QueueRect).l
@hotFar0:
 cmpi.b #3,$12(a6)
 beq.w CB_QueuePolygon
 cmpi.b #4,$12(a6)
 bne.s @hotFar1
 jmp (CB_QueueMesh).l
@hotFar1:
 cmpi.b #9,$12(a6)
 bne.s @hotFar2
 jmp (CB_QueueViewport).l
@hotFar2:
 cmpi.b #$B,$12(a6)
 bne.s @hotFar3
 jmp (CB_QueueKaiField).l
@hotFar3:
 moveq #0,d1
 move.b $13(a6),d1
 moveq #0,d2
 move.b $20(a6),d2
 bsr.w CB_SourceFrame
 bcs.s @done
 cmpi.b #5,$12(a6)
 bne.s @hotFar4
 jmp (CB_QueueDissolve).l
@hotFar4:
 ori.w #$C480,d2
 or.w d3,d2
 moveq #3,d0
 and.b $21(a6),d0
 lsl.w #8,d0
 or.w d0,d2
 move.w d2,-(sp)
 move.w #256,d4
 move.w d4,d5
 cmpi.b #1,$12(a6)
 bne.s @rawScaleReady
 move.w $3C(a6),d4
 move.w $3E(a6),d5
@rawScaleReady:
 tst.w d4
 bne.s @rawXScaleValid
 move.w #256,d4
@rawXScaleValid:
 tst.w d5
 bne.s @rawYScaleValid
 move.w #256,d5
@rawYScaleValid:
 cmpi.w #256,d4
 bne.s @rawExplicitScale
 cmpi.w #256,d5
 beq.s @rawRecord
@rawExplicitScale:
 move.w #$C001,d2
 jsr (EB_Record).l
@rawRecord:
 move.w (sp)+,d2
 move.w 8(a6),d4
 move.w $C(a6),d5
 bra.w CB_RecordSprite
@done:rts

CB_QueueCompound:
 move.l $10(a6),d0
 andi.l #$00FFFFFF,d0
 movea.l d0,a1
@piece:
 move.b (a1)+,d5
 ext.w d5
 move.b (a1)+,d4
 ext.w d4
 moveq #0,d2
 move.b (a1)+,d2
 moveq #0,d6
 move.b (a1)+,d6
 moveq #3,d0
 and.b $21(a6),d0
 btst #0,d0
 beq.s @x
 neg.w d4
@x:
 btst #1,d0
 beq.s @y
 neg.w d5
@y:
 eor.w d6,d0
 andi.w #3,d0
 lsl.w #8,d0
 or.w d0,d2
 moveq #0,d1
 move.b $20(a6),d1
 move.w d0,-(sp)
 andi.w #$FF,d2
 bsr.w CB_SourceFrame
 bcc.s @mappedPart
 addq.w #2,sp
 bra.s @skipPart
@mappedPart:
 move.w (sp)+,d0
 or.w d0,d2
 ori.w #$C480,d2
 or.w d3,d2
 add.w 8(a6),d4
 add.w $C(a6),d5
 ; Both cockpit modes use the resident sampler, including unity scale.
 ; This lets its top-half pixels wait for the polygon pass.
 move.w d2,-(sp)
 move.l d4,-(sp)
 move.l d5,-(sp)
 move.w $3C(a6),d4
 move.w $3E(a6),d5
 tst.w d4
 bne.s @compoundXScaleValid
 move.w #256,d4
@compoundXScaleValid:
 tst.w d5
 bne.s @compoundYScaleValid
 move.w #256,d5
@compoundYScaleValid:
 cmpi.w #256,d4
 bne.s @compoundExplicitScale
 cmpi.w #256,d5
 beq.s @compoundRecord
@compoundExplicitScale:
 move.w #$C001,d2
 jsr (EB_Record).l
@compoundRecord:
 move.l (sp)+,d5
 move.l (sp)+,d4
 move.w (sp)+,d2
 ori.w #$4000,d2
@plain:
 bsr.w CB_RecordSprite
@skipPart:
 tst.b d6
 bpl.w @piece
 rts

CB_RecordSprite:
 ; Only the two sliced banks need saved model/slice registers. EB_Record
 ; already preserves D2/D6/D7 for ordinary one-record original sprites.
 cmpi.b #3,(v_egg_encounter).w
 beq.s @sszBank
 cmpi.b #5,(v_egg_encounter).w
 beq.s @cttzBank
 jmp (EB_Record).l
@cttzBank:
 movem.l d2/d6-d7,-(sp)
 jsr (EB_Record).l
 move.w d2,d0
 andi.w #$7F,d0
 cmpi.w #CB_CTTZSplitFirst,d0
 bne.s @done
 move.w #CB_CTTZSplitSecond,d6
 moveq #CB_CTTZSplitExtraCounter,d7
 bra.s @slices
@sszBank:
 movem.l d2/d6-d7,-(sp)
 jsr (EB_Record).l
 move.w d2,d0
 andi.w #$7F,d0
 cmpi.w #CB_SSZSplitFirst,d0
 bne.s @done
 move.w #CB_SSZSplitSecond,d6
 moveq #CB_SSZSplitExtraCounter,d7
@slices:
@part:
 cmpi.w #126,(v_mars_objectcount).w
 bhi.s @done
 cmpi.w #$C001,-2(a2)
 bne.s @unity
 movem.l d2/d4-d5,-(sp)
 move.w -6(a2),d4
 move.w -4(a2),d5
 move.w #$C001,d2
 jsr (EB_Record).l
 movem.l (sp)+,d2/d4-d5
@unity:
 andi.w #$FF80,d2
 or.w d6,d2
 jsr (EB_Record).l
 addq.w #1,d6
 dbf d7,@part
@done:
 movem.l (sp)+,d2/d6-d7
 rts


CB_QueuePolygon:
 moveq #7,d6
 and.b $21(a6),d6
 addq.w #1,d6
 cmpi.w #3,d6
 blo.w @done
 cmpi.w #6,d6
 bhi.w @done
 bne.s @hotFar5
 jmp (CB_QueueSix).l
@hotFar5:
 ; Source mode3 also describes axis-aligned rectangles (SSZ's limbs).
 ; Compact only the exact original vertex ordering, without approximating
 ; sloped, reversed-winding or nonrectangular source geometry.
 cmpi.w #4,d6
 bne.s @ordinaryPolygon
 lea $30(a6),a1
 move.w (a1),d0
 cmp.w $C(a1),d0
 bne.s @ordinaryPolygon
 move.w 2(a1),d0
 cmp.w 6(a1),d0
 bne.s @ordinaryPolygon
 move.w 4(a1),d0
 cmp.w 8(a1),d0
 bne.s @ordinaryPolygon
 move.w $A(a1),d0
 cmp.w $E(a1),d0
 beq.w CB_QueueCompactPolygon
@ordinaryPolygon:
CB_QueuePolygonOriginal equ *
 move.w d6,d0
 lsl.w #2,d0
 lea $40(a6),a1
 suba.w d0,a1
 ; Dedicated draw types keep every source color distinct from control tags.
 move.w d6,d2
 addi.w #$C424,d2 ; 3/4/5 vertices -> C427/C428/C429
 or.w d3,d2
@fullVertices:
 move.w d6,d0
 lsl.w #2,d0
 lea $40(a6),a1
 suba.w d0,a1
 move.w (v_mars_objectcount).w,d0
 move.w d0,d7
 add.w d6,d0
 cmpi.w #128,d0
 bhi.w @done
 move.w d0,(v_mars_objectcount).w
 move.w d7,d0
 move.w d0,d1
 add.w d0,d0
 add.w d1,d0
 add.w d0,d0
 lea (v_mars_objectposes).w,a2
 adda.w d0,a2
 move.w (v_screenposx).w,d4
 move.w (v_screenposy).w,d5
 moveq #0,d1
 move.b $13(a6),d1
 add.w d1,d1
 ori.w #$C201,d1
@vertex:
 move.w (a1)+,d0
 add.w d4,d0
 move.w d0,(a2)+
 move.w (a1)+,d0
 add.w d5,d0
 move.w d0,(a2)+
 subq.w #1,d6
 beq.s @last
 move.w d1,(a2)+
 bra.s @vertex
@last:
 move.w d2,(a2)
 jmp (EB_Dirty).l
@done:rts

CB_QueueCompactPolygon:
 cmpi.w #126,(v_mars_objectcount).w
 bhi.s @done
 move.w (a1),d4
 move.w 2(a1),d5
 add.w (v_screenposx).w,d4
 add.w (v_screenposy).w,d5
 moveq #0,d2
 move.b $13(a6),d2
 add.w d2,d2
 ori.w #$C201,d2
 jsr (EB_Record).l
 move.w 8(a1),d4
 move.w $A(a1),d5
 add.w (v_screenposx).w,d4
 add.w (v_screenposy).w,d5
 move.w #$C426,d2
 or.w d3,d2
 jmp (EB_Record).l
@done:rts



CB_SourceFrame:
 ; d1=original bank, d2=frame. Carry means absent; d3/depth and a1 preserved.
 moveq #0,d0
 move.b (v_egg_encounter).w,d0
 subq.w #2,d0
 cmpi.w #5,d0
 bhi.s @missing
 lsl.w #2,d0
 lea (CB_FrameMaps).l,a3
 movea.l (a3,d0.w),a3
 cmpi.w #127,d1
 bhi.s @missing
 lsl.w #2,d1
 adda.w d1,a3
 move.w (a3),d0
 bmi.s @missing
 cmp.w 2(a3),d2
 bhs.s @missing
 cmpi.w #100,d1 ; Original bank25, after multiplying bank by four.
 bne.s @baseReady
 tst.b (CB_ResourceMode).w
 beq.s @baseReady
 move.w #CB_Final25Alternate,d0
@baseReady:
 add.w d0,d2
 andi #$FE,ccr
 rts
@missing:
 ori #1,ccr
 rts


EB_Record:
 move.w (v_mars_objectcount).w,d0
 cmpi.w #128,d0
 bhs.s EB_RecordDone
 addq.w #1,(v_mars_objectcount).w
 move.w d0,d1
 add.w d0,d0
 add.w d1,d0
 add.w d0,d0
 lea (v_mars_objectposes).w,a2
 adda.w d0,a2
 move.w d4,d0
 swap d0
 move.w d5,d0
 move.l d0,(a2)
 move.w d2,4(a2)
EB_Dirty:
 move.w #1,(v_mars_objectdirty).w
 cmpi.w #16,(v_mars_objectcount).w
 bhs.s EB_RecordDone
 move.l #-1,(v_mars_objectpairs).w
 move.l #-1,(v_mars_objectpairs+4).w
EB_RecordDone:
 rts

