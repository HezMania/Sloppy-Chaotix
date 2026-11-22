; Continue the one immutable FIFO owner before looking at physical-slot order.
; A0=FifoSlot. The main pump owns its saved scratch-register frame.
BPN_ResumeOwnedFifo:
 cmpa.l #BPN_Slot0,a0
 beq.s @pointer
 cmpa.l #BPN_Slot1,a0
 bne.s @foreign
@pointer:
 move.w (BPN_FifoPhase).l,d0
 cmpi.w #1,d0
 blo.s @foreign
 cmpi.w #3,d0
 bhi.s @foreign
 ; A final even descriptor is published only after FIFO completes. Both live
 ; owners at once would permit overwriting an unconsumed descriptor's COMM.
 tst.l (BPN_AwaitCaptureSlot).l
 bne.s @foreign
 move.w BPN_State(a0),d0
 andi.w #BPN_DescriptorReady+BPN_Uploaded+BPN_DescriptorSent+BPN_Armed+BPN_Presented+BPN_Failed,d0
 cmpi.w #BPN_DescriptorReady,d0
 bne.s @foreign
 move.w BPN_Ticket(a0),d0
 cmp.w (BPN_FifoTicket).l,d0
 bne.s @foreign
 move.w BPN_SceneEpoch(a0),d0
 cmp.w (BPN_FifoEpoch).l,d0
 bne.s @foreign
 cmp.w (BPN_Epoch).l,d0
 bne.s @foreign
 jmp (BPN_UploadSlot).l
@foreign:
 move.w #$600B,(BPN_Fault).l
 rts
