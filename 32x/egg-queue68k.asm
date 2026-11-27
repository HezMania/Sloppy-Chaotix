; Boss-local source ABI: a6 points at the original 64-byte record.
; Polygon vertices travel as skipped metadata followed by one draw record.
; All coordinates are world-space and use the synchronized camera packet.
EB_Queue:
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
 ; Retail builds draw commands downward, then the SH2 consumes them forward:
 ; higher source layers arrive first. Our buckets also draw 7 down to 0.
 ; Invert the old mapping so rear $88 precedes cockpit $80 and front $78.
 eori.w #7,d0
 lsl.w #8,d0
 lsl.w #3,d0
 move.w d0,d3
 tst.b $10(a6)
 bne.w EB_QueueCompound
 cmpi.b #3,$12(a6)
 beq.w EB_QueuePolygon
 cmpi.b #4,$12(a6)
 beq.w EB_QueueMesh
 moveq #0,d2
 move.b $20(a6),d2
 cmpi.w #18,d2
 bhs.s @done
 ori.w #$8400,d2
 or.w d3,d2
 moveq #3,d0
 and.b $21(a6),d0
 lsl.w #8,d0
 or.w d0,d2
 move.w 8(a6),d4
 move.w $C(a6),d5
 bra.w EB_Record
@done:rts

EB_QueueCompound:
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
 ori.w #$8400,d2
 or.w d3,d2
 add.w 8(a6),d4
 add.w $C(a6),d5
 ; Both cockpit modes use the resident sampler, including unity scale.
 ; This lets its top-half pixels wait for the polygon pass.
 cmpi.b #2,$10(a6)
 bhi.s @plain
 move.w d2,-(sp)
 move.l d4,-(sp)
 move.l d5,-(sp)
 move.w $3C(a6),d4
 move.w $3E(a6),d5
 move.w #$C001,d2
 bsr.w EB_Record
 move.l (sp)+,d5
 move.l (sp)+,d4
 move.w (sp)+,d2
 ori.w #$4000,d2
@plain:
 bsr.w EB_Record
 tst.b d6
 bpl.s @piece
 rts

EB_QueuePolygon:
 moveq #7,d6
 and.b $21(a6),d6
 addq.w #1,d6
 cmpi.w #3,d6
 blo.w @done
 cmpi.w #6,d6
 bhi.w @done
 move.w d6,d0
 lsl.w #2,d0
 lea $40(a6),a1
 suba.w d0,a1
 move.w d6,d2
 subq.w #3,d2
 lsl.w #8,d2
 move.b $13(a6),d2
 ori.w #$C400,d2
 or.w d3,d2
 cmpi.w #4,d6
 bhi.s @fullVertices
 cmpi.b #111,d2
 blo.s @fullVertices
 cmpi.b #118,d2
 bhi.s @fullVertices
 bsr.w EB_TryCompact
 bcs.w @done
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
@vertex:
 move.w (a1)+,d0
 add.w d4,d0
 move.w d0,(a2)+
 move.w (a1)+,d0
 add.w d5,d0
 move.w d0,(a2)+
 subq.w #1,d6
 beq.s @last
 move.w #$C001,(a2)+
 bra.s @vertex
@last:
 move.w d2,(a2)
 bra.w EB_Dirty
@done:rts

; Original triangle/quad meshes, with their three source rotation bytes.
; No tile or sprite approximation replaces the detached shield geometry.
; Two records carry three/four vertices losslessly inside the screen region.
; Coordinates outside that range retain the general word-vertex path.
EB_TryCompact:
 suba.w #8,sp
 clr.l (sp)
 clr.l 4(sp)
 movea.l sp,a3
 move.w d6,d5
 subq.w #1,d5
@pack:
 move.w (a1)+,d0
 subi.w #32,d0
 cmpi.w #255,d0
 bhi.s @fallback
 lsl.w #8,d0
 move.w (a1)+,d1
 addi.w #16,d1
 cmpi.w #255,d1
 bhi.s @fallback
 or.w d1,d0
 move.w d0,(a3)+
 dbf d5,@pack
 move.w (v_mars_objectcount).w,d0
 cmpi.w #126,d0
 bhi.s @fallback
 move.w d0,d7
 addq.w #2,(v_mars_objectcount).w
 move.w d0,d1
 add.w d0,d0
 add.w d1,d0
 add.w d0,d0
 lea (v_mars_objectposes).w,a2
 adda.w d0,a2
 move.l (sp),(a2)
 move.w #$C001,4(a2)
 move.l 4(sp),6(a2)
 subi.w #64,d2
 move.w d2,10(a2)
 bsr.w EB_Dirty
 adda.w #8,sp
 ori #1,ccr
 rts
@fallback:
 adda.w #8,sp
 andi #$FE,ccr
 rts

EB_QueueMesh:
 move.w $37(a6),d4
 moveq #0,d5
 move.b $39(a6),d5
 lsl.w #8,d5
 move.b $36(a6),d5
 move.w #$C001,d2
 bsr.w EB_Record
 moveq #0,d2
 move.b $20(a6),d2
 ori.w #$C480,d2
 or.w d3,d2
 move.w 8(a6),d4
 move.w $C(a6),d5
 bra.w EB_Record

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

EB_QueueLostRing:
 move.w obX(a0),d4
 move.w obY(a0),d5
 ; Native collision lists require the same visible flag as ordinary rings.
 ; Retain every queued32X pose; only native visibility/collectability changes.
 move.w d4,d0
 sub.w (v_screenposx).w,d0
 addq.w #8,d0
 cmpi.w #336,d0
 bhs.s @hidden
 move.w d5,d0
 sub.w (v_screenposy).w,d0
 addi.w #32,d0
 cmpi.w #288,d0
 bhs.s @hidden
 bset #7,obRender(a0)
 bra.s @queue
@hidden:
 bclr #7,obRender(a0)
@queue:
 move.w #$DC20,d2
 tst.w (BPN_FullRecordFlag).l
 beq.w EB_Record
 jmp (BPN_AppendFullLostRing).l
