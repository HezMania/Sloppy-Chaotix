; A3=masked source pointer. Only these two physics-owned seven-part lists are
; admitted. Validate every frame/end flag, without changing source RAM.
CB_ValidateCTTZDynamicCompound:
 cmpa.l #((CB_Work+$1A)&$00FFFFFF),a3
 beq.s @known
 cmpa.l #((CB_Work+$36)&$00FFFFFF),a3
 bne.s @missing
@known:
 movea.l a3,a1
 moveq #5,d1
@part:
 cmpi.w #$1700,2(a1)
 bne.s @missing
 addq.w #4,a1
 dbf d1,@part
 cmpi.w #$1780,2(a1)
 bne.s @missing
 moveq #7,d6
 move.w #$C3FB,d2
 andi #$FE,ccr
 rts
@missing:
 ori #1,ccr
 rts

CB_CTTZDynamicValidatorEnd:
 if CB_CTTZDynamicValidatorEnd-CB_ValidateCTTZDynamicCompound>162
 inform 3,"CTTZ dynamic validator exceeds its audited sound-padding budget"
 endc
