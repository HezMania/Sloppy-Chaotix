; Experimental boss-only frame ownership. All control words use uncached SDRAM.
; Native commands reserve before transferring payload; the final even packet
; commits it. READY never authorizes a flip: ARM validates full epoch/ticket.
BP_Enable: equ 0
BP_Epoch: equ 4
BP_BindTicket: equ 8
BP_Expected: equ 12
BP_Binding: equ 16
BP_Pending: equ 20
BP_Ticket: equ 24
BP_Active: equ 28
BP_ActiveTicket: equ 32
BP_ActiveEpoch: equ 36
BP_Ready: equ 40
BP_Arm: equ 44
BP_LastArmed: equ 48
BP_LastCaptured: equ 52
BP_CapturedValid: equ 56
BP_Descriptor: equ 60
BP_Hud: equ 76
BP_Stage: equ 88
BP_ReadyBank: equ 92

BossPipeSlave:
        mov.l #$20000000+BossPipeState,r4
        mov.w #$6021,r2
        cmp/eq r2,r0
        bt BP_Configure
        mov.w #$6025,r2
        cmp/eq r2,r0
        bt BP_Bind
        mov.w #$6027,r2
        cmp/eq r2,r0
        bt BP_ArmCommand
        mov.w #$6029,r2
        cmp/eq r2,r0
        bt BP_Drain
        rts
        mov #0,r0
BP_Configure:
        mov.l @(BP_Pending,r4),r0
        mov.l @(BP_Binding,r4),r5
        or r5,r0
        tst r0,r0
        bf BP_Retry
        mov.l @(BP_Active,r4),r0
        tst r0,r0
        bf BP_Retry
        mov.l #$20004020,r5
        mov.w @r5,r0
        extu.w r0,r0
        mov.l r0,@(BP_Epoch,r4)
        mov.w @(2,r5),r0
        extu.w r0,r0
        mov.l r0,@r4
        mov #0,r0
        mov.l r0,@(BP_Pending,r4)
        mov.l r0,@(BP_Binding,r4)
        mov.l r0,@(BP_Ready,r4)
        mov.l r0,@(BP_Arm,r4)
        mov.l r0,@(BP_CapturedValid,r4)
        mov #-1,r0
        mov.l r0,@(BP_LastArmed,r4)
        mov.l @r4,r0
        tst r0,r0
        bf BP_ConfigurePalette
        mov.l #$20000000+BossPaletteTarget,r5
        mov.l #$20004200,r0
        mov.l r0,@r5
        bra BP_Ack
        nop
BP_ConfigurePalette:
        sts.l pr,@-r15
        bsr BP_PaletteBegin
        nop
        lds.l @r15+,pr
        bra BP_Ack
        nop
BP_Bind:
        mov.l @r4,r0
        tst r0,r0
        bt BP_Retry
        mov.l @(BP_Pending,r4),r0
        mov.l @(BP_Binding,r4),r5
        or r5,r0
        tst r0,r0
        bf BP_Retry
        mov.l #$20004020,r5
        mov.w @(2,r5),r0
        extu.w r0,r0
        mov.l @(BP_Epoch,r4),r6
        cmp/eq r6,r0
        bf BP_Retry
        mov.w @r5,r0
        extu.w r0,r0
        mov.l r0,@(BP_BindTicket,r4)
        mov.w @(4,r5),r0
        extu.w r0,r0
        mov.l r0,@(BP_Expected,r4)
        mov #0,r0
        mov.l r0,@(BP_CapturedValid,r4)
        mov #1,r0
        mov.l r0,@(BP_Binding,r4)
        bra BP_Ack
        nop
BP_ArmCommand:
        mov.l @r4,r0
        tst r0,r0
        bt BP_Retry
        mov.l #$20004020,r5
        mov.w @r5,r6
        extu.w r6,r6
        mov.w @(2,r5),r0
        extu.w r0,r0
        mov.l @(BP_Epoch,r4),r7
        cmp/eq r7,r0
        bf BP_Retry
        mov.l @(BP_ActiveEpoch,r4),r7
        cmp/eq r7,r0
        bf BP_Retry
        mov.l @(BP_LastArmed,r4),r0
        cmp/eq r6,r0
        bt BP_Ack
        mov.l @(BP_ActiveTicket,r4),r0
        cmp/eq r6,r0
        bf BP_Retry
        mov.l @(BP_Ready,r4),r0
        cmp/eq #1,r0
        bf BP_Retry
        mov.w @(4,r5),r0
        cmp/eq #-1,r0
        bt BP_ArmBankReady
        extu.w r0,r0
        mov r4,r7
        add #BP_ReadyBank,r7
        mov.l @r7,r7
        cmp/eq r7,r0
        bf BP_Retry
BP_ArmBankReady:
        mov #1,r0
        mov.l r0,@(BP_Arm,r4)
        bra BP_Retry
        nop
BP_Drain:
        mov #0,r0
        mov.l r0,@r4
        mov.l r0,@(BP_Pending,r4)
        mov.l r0,@(BP_Binding,r4)
        mov.l @(BP_Active,r4),r0
        tst r0,r0
        bf BP_Retry
        mov.l #$20004020,r5
        mov.w @r5,r0
        extu.w r0,r0
        mov.l r0,@(BP_Epoch,r4)
        mov.l #$20000000+BossPaletteTarget,r5
        mov.l #$20004200,r0
        mov.l r0,@r5
BP_Ack:
        rts
        mov #2,r0
BP_Retry:
        ; Defer without ACK, but let the existing unknown-command path service
        ; a queued object worker. A tight command retry can deadlock Drain
        ; before Master reaches its completed-render cancellation point.
        rts
        mov #0,r0
        lits

; Called only by SlaveIdle, never concurrently with its object raster worker.
BossPipeCapture:
        mov.l #$20000000+BossPipeState,r4
        mov.l @r4,r0
        tst r0,r0
        bt BP_CaptureDone
        mov.l @(BP_Binding,r4),r0
        tst r0,r0
        bt BP_PublishToken
        mov.w @r1,r0
        extu.w r0,r0
        mov.l @(BP_Expected,r4),r5
        cmp/eq r5,r0
        bf BP_PublishToken
        mov.l #$20004020,r5
        mov r4,r6
        add #BP_Descriptor,r6
        mov #4,r7
BP_CapturePose:
        mov.l @r5+,r0
        mov.l r0,@r6
        add #4,r6
        dt r7
        bf BP_CapturePose
        mov.l #$20000000+HudCommitted,r5
        mov #3,r7
BP_CaptureHud:
        mov.l @r5+,r0
        mov.l r0,@r6
        add #4,r6
        dt r7
        bf BP_CaptureHud
        mov.l #$20000000+StageCommitted,r5
        mov.l @r5,r0
        mov.l r0,@r6
        mov.l @(BP_BindTicket,r4),r0
        mov.l r0,@(BP_Ticket,r4)
        mov.l r0,@(BP_LastCaptured,r4)
        mov #0,r0
        mov.l r0,@(BP_Binding,r4)
        mov #1,r0
        mov.l r0,@(BP_CapturedValid,r4)
        mov.l r0,@(BP_Pending,r4) ; release publication is last
BP_PublishToken:
        mov.w @r1,r0
        tst #1,r0
        bf BP_CaptureDone
        mov.l @(BP_Ready,r4),r0
        cmp/eq #1,r0
        bt BP_ReadyToken
        mov.l @(BP_CapturedValid,r4),r0
        tst r0,r0
        bt BP_CaptureDone
        mov.l @(BP_LastCaptured,r4),r0
        mov.w #$7200,r5
        bra BP_WriteToken
        nop
BP_ReadyToken:
        mov.l @(BP_ActiveTicket,r4),r0
        mov.w #$7000,r5
BP_WriteToken:
        and #7,r0
        shll r0
        or r5,r0
        mov.l #$2000402A,r5
        mov.w r0,@r5
BP_CaptureDone:
        rts
        nop
        lits

; Return0 legacy,2 no pending,1 captured. ObjectCommitted is released only
; after CaptureObjects has made the active immutable copy.
BossPipeRead:
        mov.l #$20000000+BossPipeState,r1
        mov.l @r1,r0
        tst r0,r0
        bt BP_ReadLegacy
        mov.l @(BP_Pending,r1),r0
        tst r0,r0
        bt BP_ReadWait
        sts.l pr,@-r15
        mov r1,r3
        add #BP_Descriptor,r3
        mov.l #PackedFrame,r4
        mov #4,r5
BP_ReadPose:
        mov.l @r3+,r0
        mov.l r0,@r4
        add #4,r4
        dt r5
        bf BP_ReadPose
        mov.l #HudFrame,r4
        mov #3,r5
BP_ReadHud:
        mov.l @r3+,r0
        mov.l r0,@r4
        add #4,r4
        dt r5
        bf BP_ReadHud
        mov.l @r3,r0
        mov.l #StageFrame,r4
        mov.l r0,@r4
        mov.l @(BP_Ticket,r1),r0
        mov.l r0,@(BP_ActiveTicket,r1)
        mov.l @(BP_Epoch,r1),r0
        mov.l r0,@(BP_ActiveEpoch,r1)
        mov #1,r0
        mov.l r0,@(BP_Active,r1)
        mov.l #PackedFrame+8,r4
        mov.w @r4,r14
        extu.w r14,r14
        mov.l #CaptureObjects,r0
        jsr @r0
        nop
        mov.l #CollectWallMasks,r0
        jsr @r0
        nop
        mov.l #$20000000+BossPipeState,r1
        mov #0,r0
        mov.l r0,@(BP_Pending,r1)
        bsr BP_PaletteBegin
        nop
        lds.l @r15+,pr
        rts
        mov #1,r0
BP_ReadWait:
        rts
        mov #2,r0
BP_ReadLegacy:
        ; Master reaches this only outside rendering. A disabled-main-layer
        ; packet may bypass Finish before Drain disables the epoch. Release
        ; that abandoned, unarmed capture here, including a late Drain.
        ; READY/ARM owners still belong to the physical presentation path.
        mov.l @r1,r0
        tst r0,r0
        bf BP_ReadLegacyReturn
        mov.l @(BP_Ready,r1),r0
        tst r0,r0
        bf BP_ReadLegacyReturn
        mov.l @(BP_Arm,r1),r0
        tst r0,r0
        bf BP_ReadLegacyReturn
        mov #0,r0
        mov.l r0,@(BP_Active,r1)
BP_ReadLegacyReturn:
        rts
        mov #0,r0
        lits

; Explicit READY/ARM gate replaces only the experimental boss path.
BossPipeFinish:
        mov.l #$20000000+BossPipeState,r1
        mov.l @(BP_Active,r1),r0
        tst r0,r0
        bt BP_ReadLegacy
        mov r13,r0
        xor #1,r0
        mov r1,r2
        add #BP_ReadyBank,r2
        mov.l r0,@r2
        mov #1,r0
        mov.l r0,@(BP_Ready,r1)
BP_WaitArm:
        mov.l @r1,r0
        tst r0,r0
        bt BP_Cancel
        mov.l @(BP_Epoch,r1),r0
        mov.l @(BP_ActiveEpoch,r1),r2
        cmp/eq r2,r0
        bf BP_Cancel
        mov.l @(BP_Arm,r1),r0
        tst r0,r0
        bt BP_WaitArm
        mov.l #$2000410A,r2
BP_WaitActive:
        mov.l @(BP_Arm,r1),r0 ; alternate poll address, ownership unchanged
        mov.b @r2,r0
        tst #$80,r0
        bf BP_WaitActive
        mov #2,r0
        mov.l r0,@(BP_Ready,r1)
        rts
        mov #1,r0
BP_Cancel:
        mov #0,r0
        mov.l r0,@(BP_Active,r1)
        mov.l r0,@(BP_Ready,r1)
        rts
        mov #-1,r0
        lits

BossPipeArmQueued:
        mov.l #$2000410A,r2
        mov.w @r2,r0 ; serialize the actual framebuffer request before ARM ACK
        mov.l #$20000000+BossPipeState,r2
        mov.l @(BP_Ready,r2),r0
        cmp/eq #2,r0
        bf BP_ArmQueuedDone
        mov.l @(BP_ActiveTicket,r2),r0
        mov.l r0,@(BP_LastArmed,r2)
BP_ArmQueuedDone:
        rts
        nop
        lits

BP_PaletteBegin:
        mov.l #$20004200,r5
        mov.l #$20000000+StageMaskSpace+22016,r6
        mov.l #$20000000+BossPaletteTarget,r7
        mov.l r6,@r7
        mov.w #256,r7
BP_PaletteRead:
        mov.w @r5+,r0
        mov.w r0,@r6
        add #2,r6
        dt r7
        bf BP_PaletteRead
        rts
        nop
        lits
BossPipePaletteCommit:
        mov.l #$20000000+BossPipeState,r1
        mov.l @(BP_Active,r1),r0
        tst r0,r0
        bt BP_PaletteDone
        mov.l #$20000000+StageMaskSpace+22016,r5
        mov.l #$20004200,r6
        mov.w #256,r7
BP_PaletteWrite:
        mov.w @r5+,r0
        mov.w r0,@r6
        add #2,r6
        dt r7
        bf BP_PaletteWrite
        mov #0,r0
        mov.l r0,@(BP_Active,r1)
        mov.l r0,@(BP_Ready,r1)
        mov.l r0,@(BP_Arm,r1)
BP_PaletteDone:
        rts
        nop
        lits
        cnop 0,4
BossPaletteTarget: dc.l $20004200
BossPipeState: dcb.l 24,0
