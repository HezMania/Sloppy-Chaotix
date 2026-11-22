 include "Constants.asm"
 include "Variables.asm"
CB_CTTZSplitExtraCounter: equ $2
CB_CTTZSplitFirst: equ $33
CB_CTTZSplitSecond: equ $40
CB_QueueDissolve: equ $3ADAD0
CB_QueueKaiField: equ $3AC168
CB_QueueMesh: equ $3ADD1C
CB_QueuePolygon: equ $3ADB48
CB_QueueRect: equ $3ADC74
CB_QueueViewport: equ $3ADC4E
CB_SSZSplitExtraCounter: equ $6
CB_SSZSplitFirst: equ $22
CB_SSZSplitSecond: equ $26
CB_SourceFrame: equ $3ADDBA
EB_Record: equ $154E10
 org $3AD872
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
 beq.w CB_QueueRect
 cmpi.b #3,$12(a6)
 beq.w CB_QueuePolygon
 cmpi.b #4,$12(a6)
 beq.w CB_QueueMesh
 cmpi.b #9,$12(a6)
 beq.w CB_QueueViewport
 cmpi.b #$B,$12(a6)
 beq.w CB_QueueKaiField
 moveq #0,d1
 move.b $13(a6),d1
 moveq #0,d2
 move.b $20(a6),d2
 bsr.w CB_SourceFrame
 bcs.s @done
 cmpi.b #5,$12(a6)
 beq.w CB_QueueDissolve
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

