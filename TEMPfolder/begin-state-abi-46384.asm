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
v_gamemode equ $FFFFF600
v_egg_encounter equ $FFFFFF8D
v_debuguse equ $FFFFFE08
id_Level equ $C
BPN_ColdPrepare equ $FFFFB800
BPN_Pump equ $FFFFB810
BPN_BeginNative equ $FFFFB820
BPN_InputBegin equ $3B18F6
BPN_AcceptUpdateCredit equ $96CF0
BPN_MDProducerPending equ $3B14DA
CBMD_MainCapture equ $FFFFB840
 org $FFFFA800
OldBegin:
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
 jsr (BPN_ColdPrepare).l
 tst.w d0
 bne.w @blocked
@running:
 jsr (BPN_Pump).l
 jsr (CBMD_MainCapture).l
 lea (BPN_Slot0).l,a0
 jsr (BPN_MDProducerPending).l
 tst.w d0
 bne.s @producerBlocked
 lea (BPN_Slot1).l,a0
 jsr (BPN_MDProducerPending).l
 tst.w d0
 bne.s @producerBlocked
 jsr (BPN_BeginNative).l
 move.l a0,d0
 beq.s @blocked
 jsr (BPN_InputBegin).l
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

 org $FFFFB000
NewBegin:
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
 jsr (BPN_ColdPrepare).l
 tst.w d0
 bne.w @blocked
@running:
 jsr (BPN_Pump).l
 ; Most retries have no live MD producer. Inspect both authoritative states
 ; before paying the main-capture save/selection path; pointer zero is not proof.
 lea (BPN_Slot0).l,a0
 jsr (BPN_MDProducerPending).l
 tst.w d0
 bne.s @capturePending
 lea (BPN_Slot1).l,a0
 jsr (BPN_MDProducerPending).l
 tst.w d0
 beq.s @reserve
@capturePending:
 ; Finish an old sealed producer at diagnostic opt-in, then recheck both slots.
 ; With flag0 this is a no-op and the original IRQ-only backpressure remains.
 jsr (CBMD_MainCapture).l
 lea (BPN_Slot0).l,a0
 jsr (BPN_MDProducerPending).l
 tst.w d0
 bne.s @producerBlocked
 lea (BPN_Slot1).l,a0
 jsr (BPN_MDProducerPending).l
 tst.w d0
 bne.s @producerBlocked
@reserve:
 jsr (BPN_BeginNative).l
 move.l a0,d0
 beq.s @blocked
 jsr (BPN_InputBegin).l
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

 org $FFFFB800
 moveq #-1,d0
 rts
 org $FFFFB810
 rts
 org $FFFFB820
 movea.l ($FFFFB930).l,a0
 rts
 org $FFFFB840
 move.w sr,-(sp)
 movem.l d0-a6,-(sp)
 addq.w #1,($FFFFB934).l
 jsr ($96C00).l
 bne.s Done
 jsr ($3B192A).l
 movea.l ($FFFF7B8E).l,a0
 move.l a0,d0
 beq.s Done
 ori.w #$10,(a0)
 clr.l ($FFFF7B8E).l
Done:
 movem.l (sp)+,d0-a6
 move.w (sp)+,sr
 rts
