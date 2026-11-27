        include "32x/boss-pipeline-native-abi.asm"
; Native producer ownership primitives. Not enabled by the legacy caller.
; Header state is published last; VBlank must never observe a partially copied
; descriptor. Full epoch/ticket fields remain authoritative over low-bit tokens.
BPN_Initialize:
 clr.b (CBMD_MainInProgress).l ; initializer runs only after ownership is drained
 jsr (BPN_ResetUpdateCredits).l
 clr.w (BPN_FullRecordFlag).l
 movem.l d0-d1/a0,-(sp)
 lea (BPN_Slot0).l,a0
 moveq #0,d0
 move.w #($40/4)-1,d1
@clear0:
 move.l d0,(a0)+
 dbf d1,@clear0
 lea (BPN_Slot1).l,a0
 move.w #($40/4)-1,d1
@clear1:
 move.l d0,(a0)+
 dbf d1,@clear1
 clr.l (BPN_BuildSlot).l
 clr.l (BPN_CaptureSlot).l
 clr.l (BPN_AwaitCaptureSlot).l
 clr.l (BPN_ArmedSlot).l
 clr.w (BPN_Fault).l
 clr.w (BPN_Configured).l
 clr.w (BPN_TransportCommand).l
 clr.w (BPN_PreparingSnapshot).l
 clr.l (BPN_FifoSlot).l
 clr.w (BPN_FifoPhase).l
 clr.w (BPN_FifoCursor).l
 clr.w (BPN_BuildIndex).l
 clr.l (BPN_CapturedCount).l
 clr.l (BPN_PresentedCount).l
 clr.l (BPN_ArmedCount).l
 clr.l (BPN_StallCount).l
 move.w #1,(BPN_NextTicket).l
 addq.w #1,(BPN_EpochSerial).w
 move.w (BPN_EpochSerial).w,(BPN_Epoch).l
 movem.l (sp)+,d0-d1/a0
 rts

; A0=free slot or zero. No existing owner is overwritten on backpressure.
BPN_BeginNative:
 clr.w (BPN_FullRecordFlag).l
 movem.l d0-d1,-(sp)
 suba.l a0,a0
 tst.w (BPN_Fault).l
 bne.s @done
 tst.l (BPN_BuildSlot).l
 bne.s @blocked
 lea (BPN_Slot0).l,a0
 tst.w (BPN_BuildIndex).l
 beq.s @selected
 lea (BPN_Slot1).l,a0
@selected:
 tst.w BPN_State(a0)
 beq.s @free
 cmpi.w #BPN_Presented,BPN_State(a0)
 bne.s @blocked
@free:
 move.w (BPN_Epoch).l,BPN_SceneEpoch(a0)
 move.w (BPN_NextTicket).l,BPN_Ticket(a0)
 move.w (BPN_BuildIndex).l,BPN_Index(a0)
 clr.w BPN_Flags(a0)
 clr.w BPN_MDUsed(a0)
 clr.w BPN_PoseCount(a0)
 move.l a0,(BPN_BuildSlot).l
 move.w #BPN_Building,BPN_State(a0)
 bsr.w BPN_BeginFullRecords
 addq.w #1,(BPN_NextTicket).l
 eori.w #1,(BPN_BuildIndex).l
 bra.s @done
@blocked:
 addq.l #1,(BPN_StallCount).l
 suba.l a0,a0
@done:
 movem.l (sp)+,d0-d1
 rts

; Full FIFO never consumes the changed-pair bitmap. Latch this fact only for
; a newly reserved, valid owned simulation, and conservatively dirty every
; pair before exposing the cheaper writer. Configuration is epoch-owned.
BPN_BeginFullRecords:
 cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
 bne.s @done
 cmpi.w #2,(BPN_Mode).l
 bne.s @done
 tst.w (BPN_Configured).l
 beq.s @done
 tst.w (BPN_UseFIFO).l
 beq.s @done
 cmpi.b #2,(v_egg_encounter).w
 blo.s @done
 cmpi.b #7,(v_egg_encounter).w
 bhi.s @done
 move.w #1,(v_mars_objectdirty).w
 move.l #-1,(v_mars_objectpairs).w
 move.l #-1,(v_mars_objectpairs+4).w
 move.w #1,(BPN_FullRecordFlag).l
@done:
 rts

; A0=slot, A1=complete immutable 16-byte COMM image. Pose copy is performed
; before this final publication point. Never reconstruct it from later RAM.
BPN_SetDescriptor:
 clr.w (BPN_FullRecordFlag).l
 movem.l d0/a0-a1,-(sp)
 move.l (a1)+,BPN_Descriptor(a0)
 move.l (a1)+,BPN_Descriptor+4(a0)
 move.l (a1)+,BPN_Descriptor+8(a0)
 move.l (a1)+,BPN_Descriptor+12(a0)
 move.w BPN_Descriptor+8(a0),BPN_LegacyCommand(a0)
 ori.w #BPN_DescriptorReady,BPN_State(a0)
 movem.l (sp)+,d0/a0-a1
 rts

; A0=slot; D0=observed status. READY is also evidence of CAPTURED ownership.
BPN_AcceptCaptured:
 movem.l d0-d2,-(sp)
 move.w BPN_Ticket(a0),d1
 andi.w #7,d1
 add.w d1,d1
 move.w d0,d2
 andi.w #$FFF0,d2
 cmpi.w #$7200,d2
 beq.s @token
 cmpi.w #$7000,d2
 bne.s @done
@token:
 andi.w #$E,d0
 cmp.w d1,d0
 bne.s @done
 move.w BPN_SceneEpoch(a0),d0
 cmp.w (BPN_Epoch).l,d0
 bne.s @done
 cmpi.w #$7000,d2
 bne.s @capturedOnly
 ori.w #BPN_GPUReady,BPN_State(a0)
@capturedOnly:
 btst #2,BPN_State+1(a0)
 bne.s @done
 ori.w #BPN_Uploaded,BPN_State(a0)
 move.w BPN_Ticket(a0),(BPN_CapturedTicket).l
 move.w d0,(BPN_CapturedEpoch).l
 addq.l #1,(BPN_CapturedCount).l
@done:
 movem.l (sp)+,d0-d2
 rts

; A0=slot. Overflow is terminal for this producer, never a partial presentation.
BPN_EndCapture:
 tst.w (CBMD_Error).l
 beq.s @valid
 move.w (CBMD_Error).l,(BPN_Fault).l
 ori.w #BPN_Failed,BPN_State(a0)
 rts
@valid:
 ori.w #BPN_MDReady,BPN_State(a0)
 rts

; D0=odd command, D1..D4=arguments. Preserve every caller register except CCR.
; A bounded timeout retains ownership and records a fault; callers must drain
; rather than issue a different transaction over the outstanding command.
BPN_Command:
 movem.l d0-d7/a0,-(sp)
 move.w d0,d7
 tst.w (BPN_TransportCommand).l
 bne.s @occupied
 move.w d7,(BPN_TransportCommand).l
 lea ($A15120).l,a0
 move.w d1,(a0)
 move.w d2,2(a0)
 move.w d3,4(a0)
 move.w d4,6(a0)
 move.w d7,8(a0)
 move.w #$7FFF,d6
@wait:
 cmp.w 10(a0),d7
 beq.s @ack
 dbf d6,@wait
@occupied:
 move.w d7,(BPN_Fault).l
 bra.s @done
@ack:
 clr.w (BPN_TransportCommand).l
@done:
 movem.l (sp)+,d0-d7/a0
 rts

BPN_Configure:
 movem.l d0-d4,-(sp)
 move.w #$6021,d0
 move.w (BPN_Epoch).l,d1
 moveq #1,d2
 moveq #0,d3
 moveq #0,d4
 bsr.w BPN_Command
 tst.w (BPN_Fault).l
 bne.s @done
 move.w #1,(BPN_Configured).l
@done:
 movem.l (sp)+,d0-d4
 rts

; Reserve the SH2 pending payload before any mutable transfer begins.
; A0 must be the still-owned, complete native descriptor slot.
BPN_Bind:
 movem.l d0-d4,-(sp)
 move.w #$6025,d0
 move.w BPN_Ticket(a0),d1
 move.w BPN_SceneEpoch(a0),d2
 move.w BPN_LegacyCommand(a0),d3
 move.w BPN_Index(a0),d4
 bsr.w BPN_Command
 movem.l (sp)+,d0-d4
 rts

; Reset only after the GPU drain acknowledges. The caller must first consume
; an already-armed MD stream at its physical latch; no producer RAM is cleared
; while either side can still refer to it.
BPN_Drain:
 clr.w (BPN_FullRecordFlag).l
 movem.l d0-d4,-(sp)
 tst.b (CBMD_MainInProgress).l
 bne.w @blocked
 jsr (CBMD_MainCapture).l
 tst.w (BPN_FifoPhase).l
 beq.s @fifoFinished
 jsr (BPN_FifoStep).l
 tst.w d0
 bne.w @blocked
@fifoFinished:
 tst.l (BPN_ArmedSlot).l
 bne.w @blocked
 move.w (BPN_TransportCommand).l,d0
 beq.s @idle
 cmp.w ($A1512A).l,d0
 bne.w @blocked
 clr.w (BPN_TransportCommand).l
@idle:
 clr.w (BPN_Fault).l
 move.w #$6029,d0
 move.w (BPN_Epoch).l,d1
 addq.w #1,d1
 moveq #0,d2
 moveq #0,d3
 moveq #0,d4
 bsr.w BPN_Command
 tst.w (BPN_Fault).l
 bne.s @done
 move.w d1,(BPN_Epoch).l
 clr.w (BPN_Configured).l
 bsr.w BPN_InputEnd
 clr.w (BPN_InputPending1).l
 jsr (BPN_ResetUpdateCredits).l
 clr.w (BPN_Mode).l
 clr.w (CBMD_WorldModeValid).l ; an unsealed old-epoch register is cancelled
 clr.w (BPN_OwnerMagic).w
 clr.l (BPN_BuildSlot).l
 clr.l (BPN_CaptureSlot).l
 clr.l (BPN_AwaitCaptureSlot).l
 clr.w (BPN_Slot0+BPN_State).l
 clr.w (BPN_Slot1+BPN_State).l
 move.w #-1,(v_mars_objectprevious).w
 bra.s @done
@blocked:
 addq.l #1,(BPN_StallCount).l
@done:
 movem.l (sp)+,d0-d4
 rts

; A0=completed slot, D0=expected physical framebuffer bank (0/1).
; Publish armed references before issuing ARM: VBlank may interrupt while the
; command waits for readback. Interrupt consumer validates the same epoch/ticket.
BPN_ArmSlot:
 movem.l d0-d4/a0,-(sp)
 tst.w (BPN_TransportCommand).l
 bne.w @done
 move.w BPN_State(a0),d1
 andi.w #BPN_Uploaded+BPN_MDReady+BPN_GPUReady+BPN_Failed,d1
 cmpi.w #BPN_Uploaded+BPN_MDReady+BPN_GPUReady,d1
 bne.w @done
 tst.l (BPN_ArmedSlot).l
 bne.w @done
 move.w d0,(BPN_ArmedBank).l
 move.w BPN_Ticket(a0),(BPN_ArmedTicket).l
 move.w BPN_SceneEpoch(a0),(BPN_ArmedEpoch).l
 ori.w #BPN_Armed,BPN_State(a0)
 move.l a0,(BPN_ArmedSlot).l
 ; Reserve the exclusive transaction before touching COMM. Native simulation
 ; may use the other slot while the server waits for its active-display queue.
 move.w #$6027,(BPN_TransportCommand).l
 move.w BPN_Ticket(a0),($A15120).l
 move.w BPN_SceneEpoch(a0),($A15122).l
 move.w d0,($A15124).l
 clr.w ($A15126).l
 move.w #$6027,($A15128).l
 bsr.w BPN_PollArmACK
@done:
 movem.l (sp)+,d0-d4/a0
 rts

; The slave latches/reasserts6027 until COMM8 changes. Both main-loop and IRQ
; use this exact full-identity check, so a physical flip cannot bypass receipt.
BPN_PollArmACK:
 move.w sr,-(sp)
 ori.w #$700,sr
 movem.l d0-d2/a0,-(sp)
 cmpi.w #$6027,(BPN_TransportCommand).l
 bne.s @done
 cmpi.w #$6027,($A1512A).l
 bne.s @done
 movea.l (BPN_ArmedSlot).l,a0
 move.l a0,d0
 beq.s @fault
 move.w BPN_Ticket(a0),d1
 cmp.w (BPN_ArmedTicket).l,d1
 bne.s @fault
 move.w BPN_SceneEpoch(a0),d2
 cmp.w (BPN_ArmedEpoch).l,d2
 bne.s @fault
 cmp.w (BPN_Epoch).l,d2
 bne.s @fault
 btst #1,BPN_State(a0) ; high-bytebit1 is ArmAcknowledged bit9
 bne.s @received
 ori.w #BPN_ArmAcknowledged,BPN_State(a0)
 addq.l #1,(BPN_ArmedCount).l
@received:
 clr.w (BPN_TransportCommand).l
 bra.s @done
@fault:
 move.w #$6027,(BPN_Fault).l
 clr.w (BPN_FullRecordFlag).l
@done:
 movem.l (sp)+,d0-d2/a0
 move.w (sp)+,sr
 rts

; VBlank-only consumer. D0=current physical framebuffer bank. Complete MD replay
; is paired with that physical latch; never infer presentation from READY/ACK.
BPN_CommitPhysical:
 movem.l d0-d2/a0,-(sp)
 bsr.w BPN_PollArmACK
 movea.l (BPN_ArmedSlot).l,a0
 move.l a0,d1
 beq.w @done
 andi.w #1,d0
 cmp.w (BPN_ArmedBank).l,d0
 bne.w @done
 move.w BPN_SceneEpoch(a0),d1
 cmp.w (BPN_ArmedEpoch).l,d1
 bne.w @fault
 cmp.w (BPN_Epoch).l,d1
 bne.w @fault
 move.w BPN_Ticket(a0),d2
 cmp.w (BPN_ArmedTicket).l,d2
 bne.w @fault
 move.w BPN_State(a0),d1
 andi.w #BPN_Uploaded+BPN_MDReady+BPN_GPUReady+BPN_Armed+BPN_ArmAcknowledged+BPN_Failed+BPN_Presented,d1
 cmpi.w #BPN_Uploaded+BPN_MDReady+BPN_GPUReady+BPN_Armed+BPN_ArmAcknowledged,d1
 bne.w @fault
 jsr (BP_MD_Replay).l
 move.w BPN_Ticket(a0),(BPN_PresentedTicket).l
 move.w BPN_SceneEpoch(a0),(BPN_PresentedEpoch).l
 move.w #BPN_Presented,BPN_State(a0)
 addq.l #1,(BPN_PresentedCount).l
 clr.l (BPN_ArmedSlot).l
 bra.w @done
@fault:
 move.w #$6027,(BPN_Fault).l
 clr.w (BPN_FullRecordFlag).l
@done:
 movem.l (sp)+,d0-d2/a0
 rts

; A0=owned building slot. Copy native records while visibility/pose authority
; still belongs to this simulation frame, before BuildSprites reuses its queues.
BPN_CopyPoses:
 clr.w (BPN_FullRecordFlag).l
 bsr.w BPN_SyncShield
 movem.l d0-d2/a0-a2,-(sp)
 move.w (v_mars_objectcount).w,d0
 cmpi.w #128,d0
 bhi.s @overflow
 move.w d0,BPN_PoseCount(a0)
 move.w (v_mars_objectprevious).w,BPN_PreviousCount(a0)
 move.l (v_mars_objectpairs).w,BPN_PairMask(a0)
 move.l (v_mars_objectpairs+4).w,BPN_PairMask+4(a0)
 move.w d0,(v_mars_objectprevious).w
 clr.w (v_mars_objectdirty).w
 clr.l (v_mars_objectpairs).w
 clr.l (v_mars_objectpairs+4).w
 lea BPN_Poses(a0),a1
 lea (v_mars_objectposes).w,a2
 move.w d0,d1
 beq.s @done
 subq.w #1,d1
@copy:
 move.l (a2)+,(a1)+
 move.w (a2)+,(a1)+
 dbf d1,@copy
 ; Full-pair transmission owns an extra zero record for an odd record count.
 btst #0,d0
 beq.s @wirePadding
 clr.l (a1)+
 clr.w (a1)+
@wirePadding:
 ; Owned FIFO diagnostics may need two extra words to make a four-word group.
 ; Zero them now, before DescriptorReady; sealed payload is never modified.
 clr.l (a1)
 bra.s @done
@overflow:
 move.w #$6001,(BPN_Fault).l
 ori.w #BPN_Failed,BPN_State(a0)
@done:
 movem.l (sp)+,d0-d2/a0-a2
 rts

BPN_EndNative:
 clr.w (BPN_FullRecordFlag).l
 movem.l d0/a0,-(sp)
 movea.l (BPN_BuildSlot).l,a0
 move.l a0,d0
 beq.s @done
 btst #7,BPN_State(a0)
 bne.s @done
 btst #1,BPN_State+1(a0)
 bne.s @complete
 move.w #$6025,(BPN_Fault).l
 ori.w #BPN_Failed,BPN_State(a0)
 bra.s @done
@complete:
 ; MD owns a separate stream, so GPU receipt need not delay native capture.
 ; Pointer publication precedes the ready word observed by VBlank.
 move.l a0,(BPN_CaptureSlot).l
 ori.w #BPN_NativeReady,BPN_State(a0)
 clr.l (BPN_BuildSlot).l
@done:
 movem.l (sp)+,d0/a0
 rts

; Called at the existing Mars_Publish @packet boundary. Inputs are exactly the
; legacy descriptor ABI (D1 packedCOMM8,D4..D7 COMM0..6,A3/A4 player metadata).
; No transport writes or live visibility reads occur after this snapshot.
BPN_CapturePacket:
 clr.w (BPN_FullRecordFlag).l
 movem.l d0-d2/a0,-(sp)
 movea.l (BPN_BuildSlot).l,a0
 move.l a0,d0
 beq.w @done
 btst #1,BPN_State+1(a0)
 bne.w @done ; a frame owns exactly one immutable descriptor/dirty-mask seal
 move.w d4,BPN_Descriptor(a0)
 move.w d5,BPN_Descriptor+2(a0)
 move.w d6,BPN_Descriptor+4(a0)
 move.w d7,BPN_Descriptor+6(a0)
 move.w d1,BPN_Descriptor+8(a0)
 clr.w BPN_Descriptor+10(a0)
 move.w a3,d0
 andi.w #$100,d0
 lsl.w #7,d0
 move.w (v_screenposx).w,d2
 andi.w #$3FFF,d2
 or.w d2,d0
 move.w a4,d2
 andi.w #$4000,d2
 or.w d2,d0
 move.w d0,BPN_Descriptor+12(a0)
 move.w a3,d0
 andi.w #$F,d0
 ror.w #4,d0
 move.w (v_screenposy).w,d2
 andi.w #$FFF,d2
 or.w d2,d0
 move.w d0,BPN_Descriptor+14(a0)
 move.w d1,BPN_LegacyCommand(a0)
 bsr.w BPN_CopyPoses
 ori.w #BPN_DescriptorReady,BPN_State(a0)
 move.w #1,(v_mars_earlypublished).w ; ownership seal, not eventual IO sequence
 bsr.w BPN_Pump
@done:
 movem.l (sp)+,d0-d2/a0
 rts

; D2=exact stage identity assembled by Mars_SendStage. Current prototype only
; activates for resident custom arenas3/5/7; pointers still resolve every boss.
BPN_CaptureStage:
 movem.l d0/a0-a1,-(sp)
 movea.l (BPN_BuildSlot).l,a0
 move.l d2,BPN_Stage(a0)
 moveq #0,d0
 move.b (v_egg_encounter).w,d0
 cmpi.w #1,d0
 beq.s @egg
 subq.w #2,d0
 cmpi.w #5,d0
 bhi.s @fault
 lsl.w #2,d0
 lea (CB_BankPointers).l,a1
 move.l (a1,d0.w),BPN_Stage+4(a0)
 bra.s @done
@egg:
 move.l #$02000000+Egg_32XBank,BPN_Stage+4(a0)
 bra.s @done
@fault:
 move.w #$6011,(BPN_Fault).l
 ori.w #BPN_Failed,BPN_State(a0)
@done:
 movem.l (sp)+,d0/a0-a1
 moveq #0,d0
 rts

; D0=packedscore/time,D2=packedrings/lives/debugflags. Called only after all
; packing, before the original command writes its COMM payload.
BPN_CaptureHud:
 movem.l d0/a0,-(sp)
 movea.l (BPN_BuildSlot).l,a0
 move.l d0,BPN_Hud(a0)
 move.l d2,BPN_Hud+4(a0)
 move.w #$4001,BPN_Hud+8(a0)
 tst.b (v_blue_ring).w
 beq.s @done
 addq.w #2,BPN_Hud+8(a0)
@done:
 movem.l (sp)+,d0/a0
 moveq #0,d0
 rts

; A0=descriptor-ready owned slot. Complete acknowledged-pair upload; no FIFO,
; cartridge graphics transfer, live-C800 read or slot reuse during ownership.
BPN_UploadSlot:
 movem.l d0-d7/a0-a2,-(sp)
 movea.l a0,a2
 btst #0,BPN_State(a2) ; high-bytebit0 is DescriptorSent bit8
 bne.w @pollReceipt
 tst.l (BPN_FifoSlot).l
 beq.s @newUpload
 cmpa.l (BPN_FifoSlot).l,a2
 bne.w @fifoForeign
 jsr (BPN_FifoStep).l
 tst.w d0
 bne.w @done
 bra.w @descriptor
@newUpload:
 bsr.w BPN_Bind
 tst.w (BPN_Fault).l
 bne.w @done
 move.l BPN_Stage(a2),d2
 cmp.l (v_mars_stagesent).w,d2
 beq.s @hud
 move.l d2,($A15120).l
 move.l BPN_Stage+4(a2),($A15124).l
 move.w #$6009,d0
 bsr.w BPN_Exchange
 tst.w (BPN_Fault).l
 bne.w @done
 move.l BPN_Stage(a2),(v_mars_stagesent).w
@hud:
 move.l BPN_Hud(a2),($A15120).l
 move.l BPN_Hud+4(a2),($A15124).l
 move.w BPN_Hud+8(a2),d0
 bsr.w BPN_Exchange
 tst.w (BPN_Fault).l
 bne.w @done
 cmpi.b #1,(v_egg_encounter).w
 beq.s @full
 tst.w (BPN_UseFIFO).l
 bne.s @full
 tst.w (BPN_UseDelta).l
 beq.s @full
 move.w BPN_PoseCount(a2),d4
 cmp.w BPN_PreviousCount(a2),d4
 bne.s @full
 bsr.w BPN_UploadDelta
 tst.w (BPN_Fault).l
 bne.w @done
 bra.w @descriptor
@full:
 ; Owned full transfers share the six-byte pose ABI, including Egg.
 ; Egg still bypasses delta above and retains its original record writer.
 tst.w (BPN_UseFIFO).l
 beq.s @pairs
 tst.w BPN_PoseCount(a2)
 beq.s @pairs
 jsr (BPN_FifoBegin).l
 jsr (BPN_FifoStep).l
 tst.w d0
 bne.w @done
 bra.w @descriptor
@pairs:
 move.w #$6005,d0
 bsr.w BPN_Exchange
 tst.w (BPN_Fault).l
 bne.w @done
 move.w BPN_PoseCount(a2),d4
 beq.s @descriptor
 addq.w #1,d4
 lsr.w #1,d4
 subq.w #1,d4
 lea BPN_Poses(a2),a1
 move.w #$6001,d3
@pair:
 move.l (a1)+,($A15120).l
 move.l (a1)+,($A15124).l
 move.l (a1)+,($A1512C).l
 move.w d3,d0
 bsr.w BPN_Exchange
 tst.w (BPN_Fault).l
 bne.s @done
 eori.w #2,d3
 dbf d4,@pair
@descriptor:
 move.w BPN_LegacyCommand(a2),d0
 ori.w #1,d0
 move.w d0,($A15128).l
 move.l BPN_Descriptor(a2),($A15120).l
 move.l BPN_Descriptor+4(a2),($A15124).l
 move.l BPN_Descriptor+12(a2),($A1512C).l
 move.w BPN_LegacyCommand(a2),($A15128).l
 move.w BPN_LegacyCommand(a2),(v_mars_seq).w
 ; Publish Sent last; later pumps may poll but never rebind/resend this even
 ; packet. The prefix remains immutable while MD writes only at offset400.
 ori.w #BPN_DescriptorSent,BPN_State(a2)
 move.l a2,(BPN_AwaitCaptureSlot).l
 addq.w #1,(v_mars_publishcount).w
@pollReceipt:
 move.w ($A1512A).l,d0
 movea.l a2,a0
 bsr.w BPN_AcceptCaptured
 btst #2,BPN_State+1(a2)
 beq.s @done
 clr.l (BPN_AwaitCaptureSlot).l
 bra.s @done
@fifoForeign:
 move.w #$600B,(BPN_Fault).l
@done:
 movem.l (sp)+,d0-d7/a0-a2
 rts
BPN_Exchange:
 move.w d0,d5
 move.w d0,(BPN_TransportCommand).l
 jsr (Mars_ObjectExchange).l
 tst.w d0
 bpl.s @ack
 move.w d5,(BPN_Fault).l
 rts
@ack:
 clr.w (BPN_TransportCommand).l
 rts

; Main-loop-only pump. Always ARM the previous complete frame before reserving
; another GPU payload. The Slave's READY token otherwise masks next CAPTURED.
BPN_Pump:
 movem.l d0-d4/a0-a2,-(sp)
 tst.w (BPN_Configured).l
 beq.w @done
 tst.w (BPN_Fault).l
 bne.w @done
 bsr.w BPN_PollArmACK
 cmpi.w #$6027,(BPN_TransportCommand).l
 beq.w @done
 ; Physical slot0 can already hold a newer descriptor while an old slot1
 ; DMA is paused. Continue its full owner tuple before any new upload scan.
 movea.l (BPN_FifoSlot).l,a0
 move.l a0,d0
 beq.s @noFifoOwner
 jsr (BPN_ResumeOwnedFifo).l
 bra.w @done
@noFifoOwner:
 ; Until CAPTURED, the final even packet owns all COMM descriptor registers.
 movea.l (BPN_AwaitCaptureSlot).l,a0
 move.l a0,d0
 beq.s @receiptDone
 move.w ($A1512A).l,d0
 bsr.w BPN_AcceptCaptured
 btst #2,BPN_State+1(a0)
 beq.w @done
 clr.l (BPN_AwaitCaptureSlot).l
@receiptDone:
 lea (BPN_Slot0).l,a2
 moveq #1,d4
@readyScan:
 move.w BPN_State(a2),d1
 btst #2,d1
 beq.s @readyNext
 andi.w #BPN_Armed+BPN_Presented+BPN_Failed,d1
 bne.s @readyNext
 movea.l a2,a0
 move.w ($A1512A).l,d0
 bsr.w BPN_AcceptCaptured
 move.w BPN_State(a2),d1
 andi.w #BPN_MDReady+BPN_GPUReady,d1
 cmpi.w #BPN_MDReady+BPN_GPUReady,d1
 bne.w @done ; current render retains transport ownership until ready
 move.w ($A1518A).l,d0
 andi.w #1,d0
 eori.w #1,d0
 bsr.w BPN_ArmSlot
 tst.w (BPN_Fault).l
 bne.w @done
 tst.w (BPN_TransportCommand).l
 bne.w @done
@readyNext:
 lea (BPN_Slot1).l,a2
 dbf d4,@readyScan
 ; The only unarmed GPU frame, if any, has now been armed. Upload one next slot.
 lea (BPN_Slot0).l,a2
 moveq #1,d4
@uploadScan:
 move.w BPN_State(a2),d1
 andi.w #BPN_DescriptorReady+BPN_Uploaded+BPN_Armed+BPN_Presented+BPN_Failed,d1
 cmpi.w #BPN_DescriptorReady,d1
 bne.s @uploadNext
 movea.l a2,a0
 bsr.w BPN_UploadSlot
 bra.s @done
@uploadNext:
 lea (BPN_Slot1).l,a2
 dbf d4,@uploadScan
@done:
 movem.l (sp)+,d0-d4/a0-a2
 rts

; Preserve the original final-position adjustment before snapshotting poses.
BPN_SyncShield:
 movem.l d0-d1/a0-a1,-(sp)
 move.w (v_mars_shieldpose).w,d0
 beq.s @done
 movea.w d0,a0
 move.w (v_player+obX).w,d0
 cmp.w (a0),d0
 beq.s @y
 move.w d0,(a0)
 jsr (Mars_MarkShieldPair).l
@y:
 move.w (v_player+obY).w,d0
 cmp.w 2(a0),d0
 beq.s @done
 move.w d0,2(a0)
 jsr (Mars_MarkShieldPair).l
@done:
 movem.l (sp)+,d0-d1/a0-a1
 rts


; D0=0 permits one simulation update; D0=-1 backpressures without dropping it.
; Activation is diagnostic-only through ModeRequest; no menu/default enables it.
BPN_BeginUpdate:
 movem.l d1-d4/a0,-(sp)
 moveq #0,d0
 cmpi.b #id_Level,(v_gamemode).w
 bne.w @done
 tst.b (v_egg_encounter).w
 beq.w @done
 cmpi.b #7,(v_egg_encounter).w
 bhi.w @done
@initialize:
 tst.w (v_debuguse).w
 bne.w @done
 cmpi.w #2,(BPN_ModeRequest).l
 bne.w @done
 cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
 bne.s @cold
 cmpi.w #2,(BPN_Mode).l
 beq.s @running
@cold:
 bsr.w BPN_ColdPrepare
 tst.w d0
 bne.w @blocked
@running:
 bsr.w BPN_Pump
 ; Most retries have no live MD producer. Inspect both authoritative states
 ; before paying the main-capture save/selection path; pointer zero is not proof.
 lea (BPN_Slot0).l,a0
 bsr.w BPN_MDProducerPending
 tst.w d0
 bne.s @capturePending
 lea (BPN_Slot1).l,a0
 bsr.w BPN_MDProducerPending
 tst.w d0
 beq.s @reserve
@capturePending:
 ; Finish an old sealed producer at diagnostic opt-in, then recheck both slots.
 ; With flag0 this is a no-op and the original IRQ-only backpressure remains.
 jsr (CBMD_MainCapture).l
 lea (BPN_Slot0).l,a0
 bsr.w BPN_MDProducerPending
 tst.w d0
 bne.s @producerBlocked
 lea (BPN_Slot1).l,a0
 bsr.w BPN_MDProducerPending
 tst.w d0
 bne.s @producerBlocked
@reserve:
 bsr.w BPN_BeginNative
 move.l a0,d0
 beq.s @blocked
 bsr.w BPN_InputBegin
 jsr (BPN_AcceptUpdateCredit).l
 moveq #0,d0
 bra.s @done
@producerBlocked:
 addq.l #1,(BPN_StallCount).l
@blocked:
 moveq #-1,d0
@done:
 movem.l (sp)+,d1-d4/a0
 rts
BPN_EndUpdate:
 cmpi.b #1,(v_egg_encounter).w
 blo.s @done
 cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
 bne.s @done
 cmpi.w #2,(BPN_Mode).l
 bne.s @done
 bsr.w BPN_EndNative
 jsr (CBMD_MainCapture).l
 bsr.w BPN_InputEnd
 bra.w BPN_Pump
@done:
 rts

; Every resident-bank/scene replacement must cross this barrier before touching
; the old scene. An unarmed render may be explicitly cancelled; armed MD bytes
; remain owned until the actual physical latch, including during pause/quit.
BPN_SceneBarrier:
 movem.l d0-d7/a0-a4,-(sp)
 moveq #0,d7
 move.b (v_gamemode).w,d7
 cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
 beq.s @owned
 tst.b (BPN_ColdPhase).w
 beq.s @done
 ; A park or Configure may already have reached the SH2. Complete that
 ; handoff before draining; clearing its flags would abandon a live command.
 move.b #id_Level,(v_gamemode).w
@finishCold:
 bsr.w BPN_ColdPrepare
 tst.w d0
 beq.s @owned
 move.b #8,(v_vbla_routine).w
 jsr (WaitForVBla).l
 bra.s @finishCold
@owned:
 cmpi.w #2,(BPN_Mode).l
 bne.s @restoreMode
 move.b #id_Level,(v_gamemode).w
 clr.w (BPN_ModeRequest).l
@drain:
 bsr.w BPN_Drain
 tst.w (BPN_Mode).l
 beq.s @drained
 move.b #8,(v_vbla_routine).w
 jsr (WaitForVBla).l
 bra.s @drain
@drained:
@restoreMode:
 move.b d7,(v_gamemode).w
@done:
 movem.l (sp)+,d0-d7/a0-a4
 rts

; Live character-bank changes drain the old epoch, then request a fresh epoch
; on the next complete update. Replacement itself runs with the legacy park.
BPN_BankBarrier:
 movem.l d0-d1,-(sp)
 moveq #0,d1
 cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
 bne.s @done
 cmpi.w #2,(BPN_Mode).l
 bne.s @done
 moveq #2,d1
 bsr.w BPN_SceneBarrier
 move.w d1,(BPN_ModeRequest).l
@done:
 movem.l (sp)+,d0-d1
 rts

BPN_MDProducerPending:
 move.w BPN_State(a0),d0
 andi.w #BPN_NativeReady+BPN_MDReady+BPN_Presented,d0
 cmpi.w #BPN_NativeReady,d0
 seq d0
 andi.w #1,d0
 rts


; Use the remaining active-display budget to advance a waiting next descriptor.
; Never sleep until VBlank while READY/ARM/upload work could still meet it.
; This is bounded and preserves the actual deadline; missed work remains owned.
BPN_LatePump:
 movem.l d0-d4/a0,-(sp)
 move.w #$2000,d4
@again:
 bsr.w BPN_Pump
 tst.w (BPN_Fault).l
 bne.s @done
 lea (BPN_Slot0).l,a0
 bsr.s BPN_DescriptorWaiting
 tst.w d0
 bne.s @waiting
 lea (BPN_Slot1).l,a0
 bsr.s BPN_DescriptorWaiting
 tst.w d0
 beq.s @done
@waiting:
 cmpi.b #$DC,($C00008).l
 bhs.s @done
 dbf d4,@again
@done:
 movem.l (sp)+,d0-d4/a0
 rts
BPN_DescriptorWaiting:
 move.w BPN_State(a0),d0
 andi.w #BPN_DescriptorReady+BPN_Uploaded+BPN_Armed+BPN_Presented+BPN_Failed,d0
 cmpi.w #BPN_DescriptorReady,d0
 seq d0
 andi.w #1,d0
 rts


; Exact indexed-pair transaction against the previous captured native baseline.
; A2=owned slot, D4=count. No count/reset operation is sent on this path.
BPN_UploadDelta:
 movem.l d0-d7/a0-a2,-(sp)
 addq.w #1,d4
 lsr.w #1,d4
 subq.w #1,d4
 bmi.s @done
 lea BPN_Poses(a2),a1
 moveq #0,d6
 move.w #$6801,d3
@pair:
 move.w d6,d0
 lsr.w #3,d0
 lea BPN_PairMask(a2),a0
 move.b (a0,d0.w),d0
 move.w d6,d1
 andi.w #7,d1
 btst d1,d0
 beq.s @skip
 move.l (a1)+,($A15120).l
 move.l (a1)+,($A15124).l
 move.l (a1)+,($A1512C).l
 move.w d3,d0
 bsr.w BPN_Exchange
 tst.w (BPN_Fault).l
 bne.s @done
 bra.s @next
@skip:
 adda.w #12,a1
@next:
 addq.w #1,d6
 addq.w #2,d3
 dbf d4,@pair
@done:
 movem.l (sp)+,d0-d7/a0-a2
 rts

; New-boss record tracking: compare the exact packed six bytes before replacing
; them. Preserve EB_Record's register/CCR contract; Egg1 keeps its old writer.
BPN_RecordExact:
 tst.w (BPN_FullRecordFlag).l
 beq.s @tracked
 move.l d0,(a2)
 move.w d2,4(a2)
 bra.s BPN_RecordTail
@tracked:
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
BPN_RecordTail:
 cmpi.w #16,(v_mars_objectcount).w
 bhs.s @done
 ; Original short-list tail ends with MOVE.L #-1 (NZVC=1000, X unchanged).
 andi #$10,ccr
 ori #8,ccr
@done:
 rts

; Fresh-entry request lives outside transition-owned chunk storage.
BPN_ColdEntry:
 tst.b (v_egg_encounter).w
 beq.s @done
 cmpi.b #7,(v_egg_encounter).w
 bhi.s @done
@request:
 ; The six additional encounters use the owned FIFO pipeline. Egg Barrier
 ; retains its existing paired-transfer presentation path.
 cmpi.b #1,(v_egg_encounter).w
 beq.s @legacyEntry
 move.w #2,(BPN_ColdRequest).w
@legacyEntry:
 clr.w (CBMD_MainInProgress).l ; fresh scene revokes previous diagnostic flags
 jsr (BPN_ResetUpdateCredits).l
 clr.w (BPN_FullRecordFlag).l
 jsr (CBMD_ClearSceneScroll).l
 clr.w (CBMD_WorldModeValid).l
 ; The same low RAM belonged to ordinary terrain before this arena loaded.
 ; Never interpret an old chunk word as an opt-in or a configured epoch.
 clr.w (BPN_ModeRequest).l
 clr.w (BPN_Mode).l
 clr.w (BPN_UseDelta).l
 clr.w (BPN_UseFIFO).l
 clr.w (BPN_FifoBudget).l
 clr.b (BPN_DebugResume).w
 clr.b (BPN_ColdPhase).w
 cmpi.w #2,(BPN_ColdRequest).w
 bne.s @done
 move.w #2,(BPN_ModeRequest).l
 clr.w (BPN_ColdRequest).w
@done:
 rts

; Resumable visible park. ACK of the old final even packet precedes the park;
; the Master can acknowledge the park only after its old physical swap ends.
; No publisher may replace COMM while this state machine owns the handoff.
BPN_ColdPrepare:
 clr.w (BPN_FullRecordFlag).l
 tst.b (BPN_ColdPhase).w
 bne.s @resume
 bsr.w BPN_Initialize
 ; Finish a complete legacy packet before claiming the transport. A bounded
 ; odd upload may have returned without publishing its final descriptor.
 jsr (Mars_Publish).l
 move.w ($A15128).l,d0
 btst #0,d0
 bne.w @blocked
 andi.w #$BFFF,d0
 cmp.w (v_mars_seq).w,d0
 bne.w @blocked
 move.b #1,(BPN_ColdPhase).w
@resume:
 cmpi.b #3,(BPN_ColdPhase).w
 beq.s @configured
 cmpi.b #1,(BPN_ColdPhase).w
 bne.s @parked
 move.w (v_mars_seq).w,d0
 cmp.w ($A1512A).l,d0
 bne.w @blocked
 clr.l ($A1512C).l
 move.w #$FFFE,($A15122).l
 move.w #$FFFF,($A15128).l
 move.b #2,(BPN_ColdPhase).w
@parked:
 tst.w ($A15122).l
 bne.w @blocked
 cmpi.w #1,($A15128).l
 bne.w @blocked
 cmpi.w #$3210,($A1512C).l
 bne.w @blocked
 cmpi.w #$51A7,($A1512E).l
 bne.w @blocked
 move.b #3,(BPN_ColdPhase).w
 bsr.w BPN_Configure
@configured:
 move.w (BPN_TransportCommand).l,d0
 beq.s @publishOwner
 cmp.w ($A1512A).l,d0
 bne.w @blocked
 clr.w (BPN_TransportCommand).l
 clr.w (BPN_Fault).l
 move.w #1,(BPN_Configured).l
@publishOwner:
 tst.w (BPN_Fault).l
 bne.w @blocked
 bsr.w BPN_InputInit
 move.w #2,(BPN_Mode).l
 move.w #BPN_OwnerValue,(BPN_OwnerMagic).w
 move.w #1,(BPN_UseFIFO).l
 move.b #1,(CBMD_MainEnable).l
 jsr (CBMD_PinSceneScroll).l
 clr.b (BPN_ColdPhase).w
 moveq #0,d0
 rts
@blocked:
 moveq #-1,d0
 rts

; Debug DPLC/object placement runs in the legacy presentation backend. The
; current armed ticket remains owned until SceneBarrier observes its FS latch.
BPN_DebugEnter:
 movem.l d0-d7/a0-a4,-(sp)
 bclr #0,(BPN_DebugResume).w
 cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
 bne.s @done
 bset #0,(BPN_DebugResume).w
 bsr.w BPN_FinishNativeReady
 bsr.w BPN_SceneBarrier
@done:
 movem.l (sp)+,d0-d7/a0-a4
 rts

; Same-level fallback cannot cancel complete native producers: their captured
; flags may already be acknowledged, or their live buffers may be newer than
; the displayed GPU frame. Finish every complete ticket before the drain.
BPN_FinishNativeReady:
 movem.l d0-d1/a0,-(sp)
@finish:
 jsr (CBMD_MainCapture).l
 bsr.w BPN_Pump
 lea (BPN_Slot0).l,a0
 bsr.s BPN_NativePresentationPending
 tst.w d0
 bne.s @wait
 lea (BPN_Slot1).l,a0
 bsr.s BPN_NativePresentationPending
 tst.w d0
 beq.s @done
@wait:
 move.b #8,(v_vbla_routine).w
 jsr (WaitForVBla).l
 bra.s @finish
@done:
 movem.l (sp)+,d0-d1/a0
 rts
BPN_NativePresentationPending:
 move.w BPN_State(a0),d0
 andi.w #BPN_NativeReady+BPN_Presented,d0
 cmpi.w #BPN_NativeReady,d0
 seq d0
 andi.w #1,d0
 rts

BPN_PauseBarrier:
 movem.l d0-d7/a0-a4,-(sp)
 cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
 bne.s @cold
 bset #1,(BPN_DebugResume).w
 bsr.w BPN_FinishNativeReady
 bra.s @drain
@cold:
 tst.b (BPN_ColdPhase).w
 beq.s @drain
 bset #1,(BPN_DebugResume).w
@drain:
 bsr.w BPN_SceneBarrier
 movem.l (sp)+,d0-d7/a0-a4
 rts
BPN_PauseResume:
 btst #1,(BPN_DebugResume).w
 beq.s @done
 bclr #1,(BPN_DebugResume).w
 cmpi.b #id_Level,(v_gamemode).w
 bne.s @done
 tst.b (v_egg_encounter).w
 beq.s @done
 cmpi.b #7,(v_egg_encounter).w
 bhi.s @done
 move.w #2,(BPN_ModeRequest).l
 clr.b (BPN_ColdPhase).w
@done:
 rts

BPN_DebugExit:
 btst #0,(BPN_DebugResume).w
 beq.s @done
 bclr #0,(BPN_DebugResume).w
 move.w #2,(BPN_ModeRequest).l
 clr.b (BPN_ColdPhase).w
@done:
 rts

; VBlank-owned physical input. The ordinary read path is unchanged; only the
; already-selected MD capture/hold branches call this alternate reader.
BPN_ReadJoypads:
 cmpi.w #BPN_OwnerValue,(BPN_OwnerMagic).w
 beq.s @owned
 jmp (ReadJoypads).l
@owned:
 lea (BPN_InputPhysical).l,a0
 lea ($A10003).l,a1
 bsr.s @read
 addq.w #2,a1
 bsr.s @read
 move.b (BPN_InputPhysical+1).l,d0
 or.b d0,(BPN_InputPending1).l
 move.b (BPN_InputPhysical+3).l,d0
 or.b d0,(BPN_InputPending2).l
 tst.w (BPN_InputActive).l
 bne.s @done
 bsr.w BPN_InputCopy
@done:
 rts
@read:
 move.b #0,(a1)
 nop
 nop
 move.b (a1),d0
 lsl.b #2,d0
 andi.b #$C0,d0
 move.b #$40,(a1)
 nop
 nop
 move.b (a1),d1
 andi.b #$3F,d1
 or.b d1,d0
 not.b d0
 move.b (a0),d1
 eor.b d0,d1
 move.b d0,(a0)+
 and.b d0,d1
 move.b d1,(a0)+
 rts
BPN_InputInit:
 move.w (v_jpadhold1).w,(BPN_InputPhysical).l
 move.w (v_pad2).w,(BPN_InputPhysical+2).l
 clr.w (BPN_InputPending1).l
 clr.w (BPN_InputActive).l
 rts
BPN_InputCopy:
 move.l (BPN_InputPhysical).l,(v_jpadhold1).w
 move.b (BPN_InputPending1).l,(v_jpadpress1).w
 move.b (BPN_InputPending2).l,(v_pad2+1).w
 rts
BPN_InputBegin:
 move.w sr,-(sp)
 ori.w #$700,sr
 bsr.s BPN_InputCopy
 ; PauseGame runs before WaitForVBla. Retain Start until that next pause
 ; check; all gameplay action edges are consumed once by this snapshot.
 andi.b #btnStart,(BPN_InputPending1).l
 clr.b (BPN_InputPending2).l
 move.w #1,(BPN_InputActive).l
 move.w (sp)+,sr
 rts
BPN_InputEnd:
 move.w sr,-(sp)
 ori.w #$700,sr
 clr.w (BPN_InputActive).l
 bsr.s BPN_InputCopy
 move.w (sp)+,sr
 rts

; Owned FIFO code occupies guarded sound padding alongside credit helpers.

; VBlank chooses the oldest complete native producer independently of GPU
; receipt. There can be at most two live tickets; signed difference handles
; the16-bit wrap without treating stale-epoch or failed slots as producers.
BPN_SelectCaptureSlot:
 movem.l d0-d2/a0-a1,-(sp)
 suba.l a1,a1
 lea (BPN_Slot0).l,a0
 moveq #1,d2
@scan:
 move.w BPN_State(a0),d0
 andi.w #BPN_NativeReady+BPN_MDReady+BPN_Presented+BPN_Failed,d0
 cmpi.w #BPN_NativeReady,d0
 bne.s @next
 move.w BPN_SceneEpoch(a0),d0
 cmp.w (BPN_Epoch).l,d0
 bne.s @next
 move.l a1,d0
 beq.s @select
 move.w BPN_Ticket(a0),d0
 sub.w BPN_Ticket(a1),d0
 bpl.s @next
@select:
 movea.l a0,a1
@next:
 lea (BPN_Slot1).l,a0
 dbf d2,@scan
 move.l a1,(BPN_CaptureSlot).l
 movem.l (sp)+,d0-d2/a0-a1
 rts
