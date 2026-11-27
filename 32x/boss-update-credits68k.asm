; Diagnostic boss1..7 main-owned producers; all producer adapters are closed. Physical IRQ count is the only
; credit source. All fields are live-boss-only and require absolute-long.
BPN_CreditConsumed equ $FF7D20
BPN_CreditReserved equ $FF7D24
BPN_CreditEpoch equ $FF7D26
BPN_CreditStart equ $FF7D28
BPN_CreditUsed equ $FF7D2C
BPN_CreditInit equ $FF7D30
BPN_CreditLastStart equ $FF7D32
BPN_MainCaptureEnabled:
 cmpi.b #id_Level,(v_gamemode).w
 bne.s @done
 cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
 bne.s @done
 cmpi.w #2,(BPN_Mode).l
 bne.s @done
 cmpi.b #1,(CBMD_MainEnable).l
 bne.s @done
 tst.w (v_debuguse).w
 bne.s @done
 tst.w (f_pause).w
 bne.s @done
 cmpi.b #1,(v_egg_encounter).w
 blo.s @done
 cmpi.b #7,(v_egg_encounter).w
 bhi.s @done
 cmp.w d0,d0 ; Z=1 for the explicitly owned seven boss scenes; preserve GPRs.
@done:rts

BPN_ResetUpdateCredits:
 jsr (CB_BBZInvalidateHScrollKeys).l
 move.w sr,-(sp)
 movem.l d0/a0,-(sp)
 lea (BPN_CreditConsumed).l,a0
 moveq #5,d0
@clear:clr.l (a0)+
 dbf d0,@clear
 movem.l (sp)+,d0/a0
 move.w (sp)+,ccr
 rts

; Called in place of the ordinary level's WaitForVBla. Disabled scenes retain
; the actual original waiter. Reserve but never consume before Begin succeeds.
BPN_WaitUpdateCredit:
 move.l d0,-(sp)
 bsr.s BPN_MainCaptureEnabled
 bne.w @legacy
 enable_ints
 cmpi.w #$4352,(BPN_CreditInit).l
 bne.s @initialize
 move.w (BPN_Epoch).l,d0
 cmp.w (BPN_CreditEpoch).l,d0
 beq.s @poll
@initialize:
 move.l (v_vbla_count).w,d0
 move.l d0,(BPN_CreditConsumed).l
 move.l d0,(BPN_CreditStart).l
 move.l d0,(BPN_CreditLastStart).l
 clr.l (BPN_CreditUsed).l
 clr.w (BPN_CreditReserved).l
 move.w (BPN_Epoch).l,d0
 move.w d0,(BPN_CreditEpoch).l
 move.w #$4352,(BPN_CreditInit).l
@poll:
 move.l (v_vbla_count).w,d0
 cmp.l (BPN_CreditLastStart).l,d0
 beq.s @wait
 sub.l (BPN_CreditConsumed).l,d0
 ble.s @wait
 move.w #1,(BPN_CreditReserved).l
 move.l (sp)+,d0
 rts
@wait:
 move.b #8,(v_vbla_routine).w
 bra.w @poll
@legacy:
 move.l (sp)+,d0
 jmp (WaitForVBla).l

; Only the successful BeginNative/InputBegin path calls this routine. A frame
; already building at diagnostic opt-in has no reservation and is not charged.
BPN_AcceptUpdateCredit:
 move.w sr,-(sp)
 move.l d0,-(sp)
 bsr.w BPN_MainCaptureEnabled
 bne.s @done
 ori.w #$700,sr
 cmpi.w #$4352,(BPN_CreditInit).l
 bne.s @done
 tst.w (BPN_CreditReserved).l
 beq.s @done
 move.w (BPN_Epoch).l,d0
 cmp.w (BPN_CreditEpoch).l,d0
 bne.s @done
 move.l (v_vbla_count).w,d0
 cmp.l (BPN_CreditLastStart).l,d0
 beq.s @done
 sub.l (BPN_CreditConsumed).l,d0
 ble.s @done
 move.l (v_vbla_count).w,d0
 move.l d0,(BPN_CreditLastStart).l
 addq.l #1,(BPN_CreditConsumed).l
 addq.l #1,(BPN_CreditUsed).l
 clr.w (BPN_CreditReserved).l
@done:
 move.l (sp)+,d0
 move.w (sp)+,sr
 rts

 ; Shared owned-transport validation fits the same audited sound-padding gap.
 include "32x/boss-fifo-owner68k.asm"

 include "32x/boss-fifo-native.asm"

 include "32x/boss-cttz-dynamic68k.asm"

 include "32x/boss-bbz-dynamic68k.asm"

 include "32x/boss-bbz-hscroll-reset68k.asm"

        include "32x/boss-bbz-hscroll-dma68k.asm"
