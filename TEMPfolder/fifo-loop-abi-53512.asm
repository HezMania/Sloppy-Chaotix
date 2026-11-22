BPN_ABI_Defined equ 1
; Native frame ownership ABI. Every address below $FFFF8000 requires absolute-long.
; Slots are live-boss-only: transition loaders own/clear these addresses.
BPN_ModeRequest equ $FFFF7B80 ; 0 legacy, 1 same-frame oracle, 2 overlap
BPN_Mode equ $FFFF7B82
BPN_Epoch equ $FFFF7B84
BPN_NextTicket equ $FFFF7B86
BPN_BuildIndex equ $FFFF7B88
BPN_BuildSlot equ $FFFF7B8A
BPN_CaptureSlot equ $FFFF7B8E
BPN_ArmedSlot equ $FFFF7B92
BPN_ArmedBank equ $FFFF7B96
BPN_CapturedTicket equ $FFFF7B98
BPN_CapturedEpoch equ $FFFF7B9A
BPN_ArmedTicket equ $FFFF7BA0
BPN_ArmedEpoch equ $FFFF7BA2
BPN_PresentedTicket equ $FFFF7BA4
BPN_PresentedEpoch equ $FFFF7BA6
BPN_Fault equ $FFFF7BAC
BPN_Configured equ $FFFF7BAE
BPN_CapturedCount equ $FFFF7BB0
BPN_PresentedCount equ $FFFF7BB4
BPN_ArmedCount equ $FFFF7BB8
BPN_StallCount equ $FFFF7BBC
BPN_Slot0 equ $FFFF3C00
BPN_Slot1 equ $FFFF4E00
BPN_SlotBytes equ $1200
BPN_State equ 0
BPN_SceneEpoch equ 2
BPN_Ticket equ 4
BPN_Index equ 6
BPN_LegacyCommand equ 8
BPN_Flags equ $A
BPN_MDUsed equ $C
BPN_MDStreamOffset equ $400 ; independent immutable GPU prefix below400
BPN_Descriptor equ $40 ; complete 16-byte COMM packet
BPN_Hud equ $50 ; eight payload bytes, then command word
BPN_Stage equ $5C ; identity long, resident-bank pointer long
BPN_PoseCount equ $20
BPN_Poses equ $64 ; immutable maximum128*6 bytes, below independent MD+$400
BPN_Building equ 1
BPN_DescriptorReady equ 2
BPN_Uploaded equ 4
BPN_NativeReady equ 8
BPN_MDReady equ $10
BPN_GPUReady equ $20
BPN_Armed equ $40
BPN_Presented equ $80
BPN_DescriptorSent equ $100
BPN_ArmAcknowledged equ $200
BPN_Failed equ $8000
BPN_PreparingSnapshot equ $FFFF7BCC
BPN_TransportCommand equ $FFFF7BCE
BPN_EpochSerial equ $FFFFF588 ; unused diagnostics gap, outside arena transition clear
BPN_OwnerMagic equ $FFFFF5AA ; persistent ownership, not transition chunk RAM
BPN_OwnerValue equ $4250
BPN_ColdRequest equ $FFFFF5AC ; request2 survives arena chunk loading
BPN_DebugResume equ $FFFFF5AE ; byte
BPN_ColdPhase equ $FFFFF5AF ; byte; freezes legacy publisher during park
BPN_UseDelta equ $FFFF7BD0 ; diagnostic only, zero retains full acknowledged pairs
BPN_InputPhysical equ $FFFF7BD2 ; physical ports1/2 held,pressed bytes
BPN_InputPending1 equ $FFFF7BD6
BPN_InputPending2 equ $FFFF7BD7
BPN_InputActive equ $FFFF7BD8 ; live F604..F607 immutable during simulation
BPN_UseFIFO equ $FFFF7BDA ; diagnostic only, never selected by defaults
BPN_FifoSlot equ $FFFF7BDC
BPN_FifoCursor equ $FFFF7BE0 ; words accepted by FIFO, multiples of4
BPN_FifoWords equ $FFFF7BE2 ; matched TCR/DREQ count, multiple4
BPN_FifoCount equ $FFFF7BE4 ; even logical count matching pair ABI
BPN_FifoPhase equ $FFFF7BE6 ; 0none,1startACK,2payload,3terminalACK
BPN_FifoTicket equ $FFFF7BE8
BPN_FifoEpoch equ $FFFF7BEA
BPN_FifoBudget equ $FFFF7BEC ; diagnostic groups per Pump, zero=normal
BPN_AwaitCaptureSlot equ $FFFF7BF0 ; final even sent, receipt not yet observed
BPN_FullRecordFlag equ $FFFF7BF4 ; owned simulation only; full FIFO dirty latch
BPN_PreviousCount equ $22
BPN_PairMask equ $28 ; eight owned bytes, no DMA-header overlap
 org $FFFFA800
; Experimental owned-pose FIFO. Artwork remains resident in SDRAM. Both the
; hardware DREQ count and SH2 TCR are identical multiples of four words.
; A2=sealed slot. Every padding word already belongs to that immutable slot.
OldBegin:
 move.l a2,(BPN_FifoSlot).l
 move.w BPN_Ticket(a2),(BPN_FifoTicket).l
 move.w BPN_SceneEpoch(a2),(BPN_FifoEpoch).l
 move.w BPN_PoseCount(a2),d0
 addq.w #1,d0
 andi.w #$FFFE,d0
 move.w d0,(BPN_FifoCount).l
 move.w d0,($A15120).l
 move.w d0,d1
 add.w d0,d1
 add.w d1,d0
 addq.w #3,d0
 andi.w #$FFFC,d0
 move.w d0,(BPN_FifoWords).l
 move.w d0,($A15122).l
 clr.b ($FFFFB830).l
 move.w d0,($A15110).l
 move.b #4,($FFFFB830).l
 clr.w (BPN_FifoCursor).l
 move.w #1,(BPN_FifoPhase).l
 move.w #$600B,(BPN_TransportCommand).l
 move.w #$600B,($A15128).l
 rts

; D0=0 complete, -1 pending. A bounded return retains the DREQ transaction;
; neither VBlank nor cancellation may abandon a partially issued DMA. Drain
; finishes the immutable payload, waits600D, then cancels its unsealed binding.
OldStep:
 movem.l d1-d7/a0-a2,-(sp)
 movea.l (BPN_FifoSlot).l,a2
 move.l a2,d0
 beq.w @complete
 move.w BPN_Ticket(a2),d0
 cmp.w (BPN_FifoTicket).l,d0
 bne.w @foreign
 move.w BPN_SceneEpoch(a2),d0
 cmp.w (BPN_FifoEpoch).l,d0
 bne.w @foreign
 cmpi.w #1,(BPN_FifoPhase).l
 bne.s @payload
 move.w #127,d6
@startAck:
 cmpi.w #$600B,($FFFFB800).l
 beq.s @started
 dbf d6,@startAck
 bra.w @pending
@started:
 move.w #2,(BPN_FifoPhase).l
@payload:
 cmpi.w #3,(BPN_FifoPhase).l
 beq.w @terminal
 move.w (BPN_FifoCursor).l,d2
 move.w (BPN_FifoWords).l,d3
 lea BPN_Poses(a2),a1
 move.w d2,d0
 add.w d0,d0
 adda.w d0,a1
 lea ($FFFFB820).l,a0
 move.w (BPN_FifoBudget).l,d7
 bne.s @budget
 move.w #96,d7
@budget:
 subq.w #1,d7
@group:
 cmp.w d3,d2
 bhs.s @payloadDone
 ; Once native producers are complete, the next blocked main-loop pump may
 ; run inside blank. It must finish its owned IO there rather than repeatedly
 ; refusing the same blank and sleeping until another one. Early uploads still
 ; leave the original margin for SAT/scroll completion.
 btst #3,BPN_State+1(a2)
 bne.s @room
 cmpi.b #$DC,($FFFFB810).l
 bhs.w @pending
@room:
 tst.b -11(a0)
 bmi.w @pending
 move.w (a1)+,(a0)
 move.w (a1)+,(a0)
 move.w (a1)+,(a0)
 move.w (a1)+,(a0)
 addq.w #4,d2
 move.w d2,(BPN_FifoCursor).l
 dbf d7,@group
 cmp.w d3,d2
 blo.w @pending
@payloadDone:
 move.w #3,(BPN_FifoPhase).l
@terminal:
 move.w #127,d6
@terminalAck:
 cmpi.w #$600D,($FFFFB800).l
 beq.s @finished
 dbf d6,@terminalAck
 bra.s @pending
@finished:
 ; DMA is complete and its tail has been restored before this ACK. Only now
 ; may a DREQ reset flush hardware bookkeeping or a new command replace600B.
 clr.b ($FFFFB830).l
 clr.w (BPN_TransportCommand).l
 clr.w (BPN_FifoPhase).l
 clr.l (BPN_FifoSlot).l
@complete:
 moveq #0,d0
 bra.s @done
@foreign:
 move.w #$600B,(BPN_Fault).l
@pending:
 moveq #-1,d0
@done:
 movem.l (sp)+,d1-d7/a0-a2
 rts

 org $FFFFB000
; Experimental owned-pose FIFO. Artwork remains resident in SDRAM. Both the
; hardware DREQ count and SH2 TCR are identical multiples of four words.
; A2=sealed slot. Every padding word already belongs to that immutable slot.
NewBegin:
 move.l a2,(BPN_FifoSlot).l
 move.w BPN_Ticket(a2),(BPN_FifoTicket).l
 move.w BPN_SceneEpoch(a2),(BPN_FifoEpoch).l
 move.w BPN_PoseCount(a2),d0
 addq.w #1,d0
 andi.w #$FFFE,d0
 move.w d0,(BPN_FifoCount).l
 move.w d0,($A15120).l
 move.w d0,d1
 add.w d0,d1
 add.w d1,d0
 addq.w #3,d0
 andi.w #$FFFC,d0
 move.w d0,(BPN_FifoWords).l
 move.w d0,($A15122).l
 clr.b ($FFFFB830).l
 move.w d0,($A15110).l
 move.b #4,($FFFFB830).l
 clr.w (BPN_FifoCursor).l
 move.w #1,(BPN_FifoPhase).l
 move.w #$600B,(BPN_TransportCommand).l
 move.w #$600B,($A15128).l
 rts

; D0=0 complete, -1 pending. A bounded return retains the DREQ transaction;
; neither VBlank nor cancellation may abandon a partially issued DMA. Drain
; finishes the immutable payload, waits600D, then cancels its unsealed binding.
NewStep:
 movem.l d1-d7/a0-a2,-(sp)
 movea.l (BPN_FifoSlot).l,a2
 move.l a2,d0
 beq.w @complete
 move.w BPN_Ticket(a2),d0
 cmp.w (BPN_FifoTicket).l,d0
 bne.w @foreign
 move.w BPN_SceneEpoch(a2),d0
 cmp.w (BPN_FifoEpoch).l,d0
 bne.w @foreign
 cmpi.w #1,(BPN_FifoPhase).l
 bne.s @payload
 move.w #127,d6
@startAck:
 cmpi.w #$600B,($FFFFB800).l
 beq.s @started
 dbf d6,@startAck
 bra.w @pending
@started:
 move.w #2,(BPN_FifoPhase).l
@payload:
 cmpi.w #3,(BPN_FifoPhase).l
 beq.w @terminal
 move.w (BPN_FifoCursor).l,d2
 move.w (BPN_FifoWords).l,d3
 lea BPN_Poses(a2),a1
 move.w d2,d0
 add.w d0,d0
 adda.w d0,a1
 lea ($FFFFB820).l,a0
 move.w (BPN_FifoBudget).l,d7
 bne.s @budget
 move.w #96,d7
@budget:
 subq.w #1,d7
 ; NativeReady is written only by this main thread. IRQ may capture MD or
 ; latch an older frame, but cannot change this producer-completion bit.
 btst #3,BPN_State+1(a2)
 bne.s @readyGroup
@earlyGroup:
 cmp.w d3,d2
 bhs.s @payloadDone
 ; An early upload still leaves the original per-group SAT/scroll margin.
 cmpi.b #$DC,($FFFFB810).l
 bhs.s @payloadPending
 tst.b -11(a0)
 bmi.s @payloadPending
 move.w (a1)+,(a0)
 move.w (a1)+,(a0)
 move.w (a1)+,(a0)
 move.w (a1)+,(a0)
 addq.w #4,d2
 dbf d7,@earlyGroup
 bra.s @budgetDone
@readyGroup:
 cmp.w d3,d2
 bhs.s @payloadDone
 ; A completed native producer may finish owned IO during blank.
 tst.b -11(a0)
 bmi.s @payloadPending
 move.w (a1)+,(a0)
 move.w (a1)+,(a0)
 move.w (a1)+,(a0)
 move.w (a1)+,(a0)
 addq.w #4,d2
 dbf d7,@readyGroup
@budgetDone:
 cmp.w d3,d2
 blo.s @payloadPending
@payloadDone:
 move.w d2,(BPN_FifoCursor).l
 move.w #3,(BPN_FifoPhase).l
 bra.s @terminal
@payloadPending:
 ; Only the main thread resumes/cancels FIFO. Publish accepted words once,
 ; on every payload exit, before any caller can observe/resume this owner.
 move.w d2,(BPN_FifoCursor).l
 bra.s @pending
@terminal:
 move.w #127,d6
@terminalAck:
 cmpi.w #$600D,($FFFFB800).l
 beq.s @finished
 dbf d6,@terminalAck
 bra.s @pending
@finished:
 ; DMA is complete and its tail has been restored before this ACK. Only now
 ; may a DREQ reset flush hardware bookkeeping or a new command replace600B.
 clr.b ($FFFFB830).l
 clr.w (BPN_TransportCommand).l
 clr.w (BPN_FifoPhase).l
 clr.l (BPN_FifoSlot).l
@complete:
 moveq #0,d0
 bra.s @done
@foreign:
 move.w #$600B,(BPN_Fault).l
@pending:
 moveq #-1,d0
@done:
 movem.l (sp)+,d1-d7/a0-a2
 rts

 org $FFFFB600
 move.w ($FFFFB902).l,sr
 jsr OldStep
 rts
 org $FFFFB620
 move.w ($FFFFB902).l,sr
 jsr NewStep
 rts
