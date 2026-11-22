 org $FFFFB000
CB_CTTZMeshSources: equ $3AEC44
CB_CTTZSplitExtraCounter: equ $0
CB_CTTZSplitFirst: equ $FFFFFFFF
CB_CTTZSplitSecond: equ $0
CB_Final25Alternate: equ $19
CB_FinalMeshSources: equ $3AEC78
CB_FrameMaps: equ $3AE02C
CB_GeometryIDs: equ $FFFF9C80
CB_GeometryScratch: equ $FFFF9E00
CB_QueueKaiField: equ $3AC184
CB_ResourceMode: equ $FFFF9CB4
CB_SSZSplitExtraCounter: equ $0
CB_SSZSplitFirst: equ $22
CB_SSZSplitSecond: equ $26
v_egg_encounter: equ $FFFFFF8D
v_mars_objectcount: equ $FFFFF590
v_mars_objectdirty: equ $FFFFF594
v_mars_objectpairs: equ $FFFFCFD0
v_mars_objectposes: equ $FFFFC800
v_screenposx: equ $FFFFF700
v_screenposy: equ $FFFFF704
; Shared boss source ABI: a6 points at the original 64-byte record.
; Polygon vertices travel as skipped metadata followed by one draw record.
; All coordinates are world-space and use the synchronized camera packet.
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
 beq.w RAMBridge_CB_QueueKaiField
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
 ; Only source mode1 carries explicit scale. Other raw modes are unity by
 ; definition and can publish their XY directly, retaining the same record.
 cmpi.b #1,$12(a6)
 bne.s @rawUnscaledRecord
 move.w d2,-(sp)
 move.w $3C(a6),d4
 move.w $3E(a6),d5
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
@rawUnscaledRecord:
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

CB_QueueParticleTick:
 cmpi.b #2,(v_egg_encounter).w
 blo.s @done
 cmpi.b #6,(v_egg_encounter).w
 bhi.s @done
 moveq #0,d4
 moveq #0,d5
 move.w #$C424,d2
 jmp (EB_Record).l
@done:rts

CB_QueueDissolve:
 movem.l d6-d7,-(sp)
 move.w d2,d6
 move.w d6,-(sp)
 cmpi.b #3,(v_egg_encounter).w
 beq.s @ssz
 cmpi.b #5,(v_egg_encounter).w
 bne.s @single
 cmpi.w #CB_CTTZSplitFirst,d6
 bne.s @single
 move.w #CB_CTTZSplitSecond,d6
 moveq #CB_CTTZSplitExtraCounter,d7
 bra.s @slices
@ssz:
 cmpi.w #CB_SSZSplitFirst,d6
 bne.s @single
 move.w #CB_SSZSplitSecond,d6
 moveq #CB_SSZSplitExtraCounter,d7
@slices:
 add.w d7,d6
@part:
 bsr.s @model
 subq.w #1,d6
 dbf d7,@part
 move.w (sp),d6
@single:
 bsr.s @model
@done:
 addq.w #2,sp
 movem.l (sp)+,d6-d7
 rts
@model:
 cmpi.w #126,(v_mars_objectcount).w
 bhi.s @full
 move.w d6,d4
 moveq #3,d5
 and.b $21(a6),d5
 move.w #$C001,d2
 jsr (EB_Record).l
 move.w 8(a6),d4
 move.w $C(a6),d5
 move.w #$C425,d2
 or.w d3,d2
 jmp (EB_Record).l
@full:rts

CB_QueuePolygon:
 moveq #7,d6
 and.b $21(a6),d6
 addq.w #1,d6
 cmpi.w #3,d6
 blo.w @done
 cmpi.w #6,d6
 bhi.w @done
 beq.w CB_QueueSix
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


CB_QueueViewport:
 move.w $38(a6),d4
 move.w $3C(a6),d5
 move.w #$C001,d2
 jsr (EB_Record).l
 move.w $3A(a6),d4
 move.w $3E(a6),d5
 move.w #$C422,d2
 or.w d3,d2
 jmp (EB_Record).l

CB_QueueRect:
 ; Two opposite corners completely describe the original axis-aligned quad.
 ; The odd metadata tag carries the full original color byte and remains
 ; invisible to the generic object buckets. Both CPUs reconstruct the same
 ; four ordered vertices before invoking the original rectangle rasterizer.
 cmpi.w #126,(v_mars_objectcount).w
 bhi.s @done
 move.w $38(a6),d4
 move.w $3A(a6),d5
 add.w (v_screenposx).w,d4
 add.w (v_screenposy).w,d5
 moveq #0,d2
 move.b $13(a6),d2
 add.w d2,d2
 ori.w #$C201,d2
 jsr (EB_Record).l
 move.w $3C(a6),d4
 add.w (v_screenposx).w,d4
 move.w $3E(a6),d5
 add.w (v_screenposy).w,d5
 move.w #$C426,d2
 or.w d3,d2
 jmp (EB_Record).l
@done:
 rts

CB_QueueSix:
 ; Preserve the original polygon while reserving subtype3 for 3D meshes.
 movem.l d0-d7/a0-a3,-(sp)
 cmpi.w #120,(v_mars_objectcount).w
 bhi.s @done
 lea @offsets(pc),a3
 moveq #0,d7
 move.b $13(a6),d7
 add.w d7,d7
 ori.w #$C201,d7
 moveq #7,d6
@vertex:
 move.w (a3)+,d0
 move.w (a6,d0.w),d4
 move.w 2(a6,d0.w),d5
 add.w (v_screenposx).w,d4
 add.w (v_screenposy).w,d5
 move.w d7,d2
 move.w d6,d0
 andi.w #3,d0
 bne.s @record
 move.w #$C428,d2
 or.w d3,d2
@record:
 jsr (EB_Record).l
 dbf d6,@vertex
@done:
 movem.l (sp)+,d0-d7/a0-a3
 rts
@offsets: dc.w $28,$2C,$30,$34,$28,$34,$38,$3C

CB_QueueMesh:
 bra.w CB_ProjectMesh

CB_ProjectMesh:
 moveq #0,d0
 move.b $36(a6),d0
 cmpi.w #31,d0
 bhi.s @missing
 lea (CB_GeometryIDs).w,a3
 move.b (a3,d0.w),d0
 beq.s @missing
 subq.b #1,d0
 move.w $37(a6),d4
 moveq #0,d5
 move.b $39(a6),d5
 lsl.w #8,d5
 move.b d0,d5
 moveq #0,d2
 move.b $20(a6),d2
 add.w d2,d2
 ori.w #$C201,d2
 jsr (EB_Record).l
 move.w #$C42A,d2
 or.w d3,d2
 move.w 8(a6),d4
 move.w $C(a6),d5
 jmp (EB_Record).l
@missing:
 rts

CB_AllocateGeometry:
 ; Source loaders expand immutable XY records with zero Z. Preserve the
 ; original source pointer's resident catalog identity, then provide scratch
 ; for their unchanged native writes. Projection remains on the SH2.
 movem.l d0-d3/a1-a3,-(sp)
 move.w d0,d3
 lsr.w #8,d3
 andi.w #31,d3
 cmpi.b #5,(v_egg_encounter).w
 bne.s @final
 lea (CB_CTTZMeshSources).l,a2
 moveq #12,d2
 bra.s @lookup
@final:
 lea 2(a5),a1
 adda.w (a1),a1
 lea (CB_FinalMeshSources).l,a2
 moveq #4,d2
@lookup:
 moveq #1,d1
@find:
 cmpa.l (a2)+,a1
 beq.s @found
 addq.b #1,d1
 dbf d2,@find
 moveq #0,d1
@found:
 lea (CB_GeometryIDs).w,a3
 move.b d1,(a3,d3.w)
 movem.l (sp)+,d0-d3/a1-a3
 lea (CB_GeometryScratch).w,a0
 rts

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
 cmpi.b #2,(v_egg_encounter).w
 blo.s @legacyStore
 jmp (BPN_RecordExact).l
@legacyStore:
 move.l d0,(a2)
 move.w d2,4(a2)
EB_Dirty:
 move.w #1,(v_mars_objectdirty).w
 cmpi.b #2,(v_egg_encounter).w
 bhs.s @allPairs
 cmpi.w #16,(v_mars_objectcount).w
 bhs.s EB_RecordDone
@allPairs:
 move.l #-1,(v_mars_objectpairs).w
 move.l #-1,(v_mars_objectpairs+4).w
 cmpi.w #16,(v_mars_objectcount).w
 bhs.s EB_RecordDone
 move.l #-1,(v_mars_objectpairs+4).w ; preserve original MOVE.L tail NZVC
EB_RecordDone:
 rts


BPN_RecordExact:
 move.w sr,-(sp)
 cmp.l (a2),d0
 bne.s @changed
 cmp.w 4(a2),d2
 beq.s @flags
@changed:
 move.l d0,(a2)
 move.w d2,4(a2)
 ; D0's exact packed XY is already resident at A2. Reuse it for the byte
 ; offset and reload it afterward, avoiding a full MOVEM/call/return for
 ; each changed record. Pair bit=(record>>1)&7, byte=record>>4.
 move.w d1,-(sp)
 move.l a1,-(sp)
 move.w d1,d0
 lsr.w #4,d0
 lea (v_mars_objectpairs).w,a1
 lsr.w #1,d1
 bset d1,(a1,d0.w)
 move.w #1,(v_mars_objectdirty).w
 movea.l (sp)+,a1
 move.w (sp)+,d1
 move.l (a2),d0
@flags:
 move.w (sp)+,ccr ; marking a pair shifts bits; preserve original X
 cmpi.w #16,(v_mars_objectcount).w
 bhs.s @done
 ; Original short-list tail ends with MOVE.L #-1 (NZVC=1000, X unchanged).
 andi #$10,ccr
 ori #8,ccr
@done:
 rts

; Fresh-entry request lives outside transition-owned chunk storage.

RAMBridge_CB_QueueKaiField: jmp (CB_QueueKaiField).l