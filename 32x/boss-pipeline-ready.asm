; Experimental Mode2 only: service an already complete prior frame before the
; current simulation seals/copies its next descriptor. Never upload here.
; Caller is behind CB_EndFrame's existing FrameSynced branch, so ordinary
; levels retain their path. All ARM/full MD checks stay
; in the existing native/SH2 lifecycle; this helper grants no presentation.
BPN_ServiceReady:
 move.w sr,-(sp)
 movem.l d0-d4/a0-a2,-(sp)
 cmpi.w #2,(BPN_Mode).l
 bne.w @done
 tst.w (BPN_Configured).l
 beq.w @done
 tst.w (BPN_Fault).l
 bne.w @done
 tst.w (BPN_TransportCommand).l
 bne.w @done
 tst.l (BPN_ArmedSlot).l
 bne.w @done
 ; Physical VBLK is authoritative, including the NTSC V-counter wrap in blank.
 move.w ($A1518A).l,d0
 bmi.w @done
 ; Leave at least eight scanlines for the existing acknowledged ARM exchange.
 cmpi.b #216,($C00008).l
 bhs.w @done
 lea (BPN_Slot0).l,a2
 moveq #1,d4
@scan:
 move.w BPN_State(a2),d1
 andi.w #BPN_MDReady+BPN_Armed+BPN_Presented+BPN_Failed,d1
 cmpi.w #BPN_MDReady,d1
 bne.s @next
 move.w BPN_State(a2),d1
 andi.w #BPN_Uploaded+BPN_DescriptorSent,d1
 beq.s @next
 move.w BPN_SceneEpoch(a2),d0
 cmp.w (BPN_Epoch).l,d0
 bne.s @next
 movea.l a2,a0
 move.w ($A1512A).l,d0
 bsr.w BPN_AcceptCaptured
 ; Early service may be the first receipt observer. Release only this exact
 ; matching ownership pointer before ARM can let the slot become Presented.
 btst #2,BPN_State+1(a2)
 beq.s @next
 cmpa.l (BPN_AwaitCaptureSlot).l,a2
 bne.s @receiptDone
 clr.l (BPN_AwaitCaptureSlot).l
@receiptDone:
 move.w BPN_State(a2),d1
 andi.w #BPN_Uploaded+BPN_MDReady+BPN_GPUReady+BPN_Armed+BPN_Presented+BPN_Failed,d1
 cmpi.w #BPN_Uploaded+BPN_MDReady+BPN_GPUReady,d1
 bne.s @next
 ; Recheck the physical window after reading READY; never wait across blank.
 move.w ($A1518A).l,d0
 bmi.s @done
 cmpi.b #216,($C00008).l
 bhs.s @done
 andi.w #1,d0
 eori.w #1,d0
 bsr.w BPN_ArmSlot
 bra.s @done
@next:
 lea (BPN_Slot1).l,a2
 dbf d4,@scan
@done:
 movem.l (sp)+,d0-d4/a0-a2
 move.w (sp)+,ccr
 rts
