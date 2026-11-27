; BBZ physics owns the ten XY offsets; only immutable source frame/flags
; are admitted. Capture the entire list into the owned packet, never mutate it.
CB_ValidateBBZDynamicCompound:
 cmpa.l #((CB_Work+4)&$00FFFFFF),a3
 bne.s @missing
 movea.l a3,a1
 lea (CB_unk_9D218C+2).l,a2
 moveq #9,d1
@part:
 move.w (a2),d0
 cmp.w 2(a1),d0
 bne.s @missing
 addq.w #4,a1
 addq.w #4,a2
 dbf d1,@part
 moveq #10,d6
 move.w #$C3FB,d2
 andi #$FE,ccr
 rts
@missing:
 ori #1,ccr
 rts
CB_BBZDynamicValidatorEnd:
