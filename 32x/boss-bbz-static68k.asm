; BBZ resource24/resource0 eligibility is checked by the common producer.
; The original pointer remains intact; only exact ROM suffixes or known RAM
; dynamic geometry are accepted. C=1 requests the unchanged native fallback.
CB_ValidateBBZCompound:
 cmpa.l #$FF0000,a3
 blo.s @static
 jmp (CB_ValidateBBZDynamicCompound).l
@static:
 move.l a3,d0
 subi.l #CB_unk_8B3464,d0
 cmpi.l #28,d0
 bhi.s @twoPart
 move.w d0,d6
 andi.w #3,d6
 bne.s @missing
 move.w d0,d2
 lsr.w #2,d0
 moveq #8,d6
 sub.w d0,d6
 add.w d2,d2
 ori.w #$C003,d2
 bra.s @accepted
@twoPart:
 cmpa.l #CB_unk_9D21D4,a3
 bne.s @tenPart
 moveq #2,d6
 move.w #$C043,d2
 bra.s @accepted
@tenPart:
 cmpa.l #CB_unk_9D21B4,a3
 bne.s @missing
 moveq #10,d6
 move.w #$C04B,d2
@accepted:
 andi #$FE,ccr
 rts
@missing:
 ori #1,ccr
 rts
CB_BBZStaticValidatorEnd:
