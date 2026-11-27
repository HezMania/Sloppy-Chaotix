; Experimental owned-pose FIFO. Artwork remains resident in SDRAM. Both the
; hardware DREQ count and SH2 TCR are identical multiples of four words.
; A2=sealed slot. Every padding word already belongs to that immutable slot.
BPN_FifoBegin:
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
 ; RV remains0: native code/interrupts and sound use the fixed32X mirror.
 ; ROM-to-VDP DMA may switch RV only inside its separate RAM critical path.
 move.b #0,($A15107).l
 move.w d0,($A15110).l
 move.b #4,($A15107).l
 clr.w (BPN_FifoCursor).l
 move.w #1,(BPN_FifoPhase).l
 move.w #$600B,(BPN_TransportCommand).l
 move.w #$600B,($A15128).l
 rts

; D0=0 complete, -1 pending. A bounded return retains the DREQ transaction;
; neither VBlank nor cancellation may abandon a partially issued DMA. Drain
; finishes the immutable payload, waits600D, then cancels its unsealed binding.
BPN_FifoStep:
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
 cmpi.w #$600B,($A1512A).l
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
 lea ($A15112).l,a0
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
 cmpi.b #$DC,($C00008).l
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
 cmpi.w #$600D,($A1512A).l
 beq.s @finished
 dbf d6,@terminalAck
 bra.s @pending
@finished:
 ; DMA is complete and its tail has been restored before this ACK. Only now
 ; may a DREQ reset flush hardware bookkeeping or a new command replace600B.
 move.b #0,($A15107).l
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
