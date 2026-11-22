; A single prepared-pose mailbox. The slave owns decoding and does not
; release a cached pose until the master acknowledges its upper-half draw.
        if EggMasterMode=0
BossPublishScaled:
        sts.l pr,@-r15
        if BossKaiPacked
        mov.l @(56,r14),r0
        mov.l #BossKaiPreparePairs,r1
        add r0,r1
        jsr @r1
        nop
        endc
        mov.l #BossObjectWorkerStatusAddress,r0
        mov.l @r0,r0
        cmp/eq #2,r0
        bf BossPublishDone
        if BossPreparedDraw
        mov.l #EggBucketsReadyAddress,r1
BossPreparedWaitReady:
        mov.l #BossObjectWorkerStatusAddress,r0
        mov.l @r0,r0
        mov.l @r1,r0
        cmp/eq #2,r0
        bf BossPreparedWaitReady
        mov.l @(56,r14),r0
        mov.l #BossClipState,r1
        add r0,r1
        mov r14,r2
        add #96,r2
        mov #4,r3
BossPreparedCopyClip:
        mov.l @r1+,r0
        mov.l r0,@r2
        add #4,r2
        dt r3
        bf BossPreparedCopyClip
        endc
        if BossKaiPacked+BossPreparedDraw
        ; With the field already behind all poses, divide this pose's visible
        ; rows rather than leaving a lower-screen boss entirely on one CPU.
        mov.l @(20,r14),r0
        cmp/pz r0
        bt BossKaiCutTop
        mov #0,r0
BossKaiCutTop:
        mov.l @(28,r14),r1
        mov.w #223,r2
        cmp/gt r2,r1
        bf BossKaiCutBottom
        mov r2,r1
BossKaiCutBottom:
        add r1,r0
        add #1,r0
        shlr r0
        mov r14,r2
        add #64,r2
        mov.l r0,@(4,r2)
        endc
        bsr BossScaledMailbox
        nop
        mov r1,r2
        add #16,r2
        mov r14,r3
        mov #24+4*BossPreparedDraw,r4
BossPublishCopy:
        mov.l @r3+,r0
        mov.l r0,@r2
        add #4,r2
        dt r4
        bf BossPublishCopy
        mov.l #$24000200,r0
        mov.l @r0,r0
        mov #1,r0
        mov.l r0,@r1
BossPublishDone:
        lds.l @r15+,pr
        rts
        nop
        lits
BossWaitScaled:
        sts.l pr,@-r15
        bsr BossScaledMailbox
        nop
        ; Alternate two synchronization addresses. Some dynamic recompilers
        ; otherwise classify the successful ACK read as an idle poll and
        ; suspend this CPU after its own clear, with nobody left to wake it.
        mov.l #BossObjectWorkerStatusAddress,r0
        mov.l @r0,r0
        mov.l @r1,r0
        tst r0,r0
        bt BossScaledAcknowledged
BossScaledWaitAck:
        mov.l #BossObjectWorkerStatusAddress,r0
        mov.l @r0,r0
        mov.l @r1,r0
        cmp/eq #2,r0
        bf BossScaledWaitAck
        mov.l #$24000200,r0
        mov.l @r0,r0
        mov #0,r0
        mov.l r0,@r1
BossScaledAcknowledged:
        lds.l @r15+,pr
        rts
        nop
        lits
BossScaledMailbox:
        mov.l @(56,r14),r0
        mov.l #EggBankOffset,r1
        add r0,r1
        mov.l @r1,r1
        sub r1,r0
        mov.l @(44,r0),r1
        add r0,r1
        mov.l #$20000000,r0
        or r0,r1
        mov.w #512,r0
        add r0,r1
        rts
        nop
        lits
        else
; R1=mailbox, R7=absolute entry. Model setup, division of anchors, and
; decompression have already completed on the slave.
BossParallelDraw:
        ; The owner has finished decoding before publishing this job. Purge
        ; stale pose cache lines, then use cached SDRAM for the raster reads.
        mov.l #$FFFFFE92,r0
        mov #$11,r2
        mov.b r2,@r0
        mov r7,r13
        mov.l #BossParallelDraw,r0
        sub r0,r13
        mov.l #KState,r14
        add r13,r14
        mov r1,r2
        add #16,r2
        mov r14,r3
        mov #24+4*BossPreparedDraw,r4
BossParallelCopy:
        mov.l @r2+,r0
        mov.l r0,@r3
        add #4,r3
        dt r4
        bf BossParallelCopy
        mov.l r13,@(56,r14)
        if BossPreparedDraw
        mov r14,r2
        add #96,r2
        mov.l #BossClipState,r1
        add r13,r1
        mov #4,r3
BossPreparedLoadClip:
        mov.l @r2+,r0
        mov.l r0,@r1
        add #4,r1
        dt r3
        bf BossPreparedLoadClip
        endc
        sts.l pr,@-r15
        if BossPreparedDraw
        mov.l @(4,r14),r0
        cmp/pz r0
        bf BossPreparedScaled
        mov.l #EggPolygonDraw,r0
        add r13,r0
        jmp @r0
        nop
BossPreparedScaled:
        endc
        mov.l #EggDrawScaled,r0
        add r13,r0
        jmp @r0
        nop
        lits
        endc
