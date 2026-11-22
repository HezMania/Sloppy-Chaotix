; SSZ-only adjacent immutable panel packets. Native actors/state remain intact.
; CB_Queue supplies exact depth in D3; fallback retains arbitrary world origins.
CB_QueueSSZPanelBatch:
 movem.l d6/a1,-(sp)
 move.w 8(a6),d4
 move.w $C(a6),d5
 cmpi.w #$100,d4
 bne.w @fallback
 cmpi.w #$110,d5
 bne.w @fallback
 move.w $26(a6),d6
 cmpi.w #66,d6
 bhi.w @fallback
 btst #0,d6
 bne.w @fallback
 lea @masks(pc),a1
 move.w (a1,d6.w),d6
 beq.w @fallback
 move.w (v_mars_objectcount).w,d1
 beq.w @fallback
 cmpi.w #128,d1
 bhi.w @fallback
 subq.w #1,d1
 move.w d1,d0
 add.w d0,d0
 add.w d1,d0
 add.w d0,d0
 lea (v_mars_objectposes).w,a2
 adda.w d0,a2
 move.w 4(a2),d2
 eor.w d3,d2
 cmpi.w #$C462,d2
 beq.s @batch
 subi.w #$C440,d2
 cmpi.w #33,d2
 bhi.s @fallback
 add.w d2,d2
 move.w (a1,d2.w),d2
 beq.s @fallback
 cmpi.l #$01000110,(a2)
 bne.s @fallback
 or.w d6,d2
 moveq #0,d0
 move.w d2,d0
 swap d0
 move.w #$C462,d2
 or.w d3,d2
 ; A valid preceding single always changes tag, marking this exact pair dirty.
 jsr (BPN_RecordExact).l
 bra.s @done
@batch:
 tst.w 2(a2)
 bne.s @fallback
 move.w (a2),d0
 beq.s @fallback
 andi.w #$F000,d0
 bne.s @fallback
 ; Conversion already marked this pair dirty earlier in the same owned frame.
 or.w d6,(a2)
@done:
 movem.l (sp)+,d6/a1
 rts
@fallback:
 movem.l (sp)+,d6/a1
 jmp (CB_QueueSSZPanelOriginal).l
@masks:
 dc.w 1,0,0,2,0,0,4,0,0,8,0,0
 dc.w $10,0,0,$20,0,0,$40,0,0,$80,0,0
 dc.w $100,0,0,$200,0,0,$400,0,0,$800
