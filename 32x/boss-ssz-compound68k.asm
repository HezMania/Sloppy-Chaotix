; SSZ static source lists only; owned FIFO gate is applied by caller.
; Uses original logical record reservation, including pre-expanded slices.
CB_QueueSSZCompound:
 move.l a2,-(sp)
 cmpi.b #$56,$20(a6)
 bne.w @fallback
 tst.b (CB_ResourceMode).w
 bne.w @fallback
 move.l $10(a6),d0
 andi.l #$00FFFFFF,d0
 movea.l d0,a3
@staticLookup:
 lea (CB_SSZCompoundMap).l,a1
 moveq #0,d1
 moveq #CB_SSZCompoundMapCount-1,d2
@search:
 cmp.w d1,d2
 blt.w @fallback
 move.w d1,d4
 add.w d2,d4
 lsr.w #1,d4
 move.w d4,d0
 add.w d4,d0
 add.w d4,d0
 add.w d0,d0
 movea.l a1,a2
 adda.w d0,a2
 cmpa.l (a2),a3
 beq.s @found
 bhi.s @higher
 move.w d4,d2
 subq.w #1,d2
 bra.s @search
@higher:
 move.w d4,d1
 addq.w #1,d1
 bra.s @search
@found:
 moveq #0,d6
 move.b 5(a2),d6
 moveq #0,d2
 move.b 4(a2),d2
 lsl.w #3,d2
 ori.w #$C003,d2
@getScales:
 move.w $3C(a6),d4
 bne.s @xValid
 move.w #256,d4
@xValid:
 move.w $3E(a6),d5
 bne.s @yValid
 move.w #256,d5
@yValid:
 cmpi.w #256,d4
 bne.s @scaled
 cmpi.w #256,d5
 beq.s @sizeReady
@scaled:
 add.w d6,d6
@sizeReady:
 cmpi.w #2,d6
 blo.s @fallback
 move.w (v_mars_objectcount).w,d0
 cmpi.w #128,d0
 bhi.s @fallback
 add.w d6,d0
 cmpi.w #128,d0
 bhi.s @fallback
 jsr (EB_Record).l
 moveq #3,d0
 and.b $21(a6),d0
 lsl.w #8,d0
 move.w #$C4FF,d2
 or.w d3,d2
 or.w d0,d2
 move.w 8(a6),d4
 move.w $C(a6),d5
 jsr (EB_Record).l
 subq.w #2,d6
 beq.s @accepted
 ; Preserve every original logical slot and therefore all capacity/palette
 ; semantics. CaptureObjects expands the node then skips these source slots.
 add.w d6,(v_mars_objectcount).w
 lea 10(a2),a1
 subq.w #1,d6
@padding:
 clr.w (a1)
 adda.w #6,a1
 dbf d6,@padding
@accepted:
 andi #$FE,ccr
 movea.l (sp)+,a2
 rts
@fallback:
 ori #1,ccr
 movea.l (sp)+,a2
 rts

; Generated map is included beside this helper in guarded native ROM.

 include "32x/generated/boss-ssz-compound-sources.asm"
CB_SSZCompoundROMEnd:
