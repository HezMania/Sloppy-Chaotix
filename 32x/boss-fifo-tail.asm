; Owned Mode2 only. Matched hardware TCR/DREQ counts are multiples of four
; words. A logical even count2 mod4 has four unused DMA padding bytes; restore
; those bytes before Count/600D so all768 committed bytes match pair transport.
; R1(COMM8),R2(command),R3(DMAC),R5(count) remain unchanged. R6/R7 survive DMA.
BossFifoTailSave:
        mov #0,r6
        mov.l #$20000000+BossFifoOwned,r4
        mov.l r6,@r4
        mov.l #$20000000+BossPipeState,r4
        mov.l @(BP_Enable,r4),r0
        tst r0,r0
        bt BossFifoTailDone
        mov.l @(BP_Binding,r4),r0
        tst r0,r0
        bt BossFifoTailDone
        mov.l #$20000000+BossFifoOwned,r4
        mov #1,r0
        mov.l r0,@r4
        mov r5,r0
        and #3,r0
        cmp/eq #2,r0
        bf BossFifoTailDone
        mov r5,r0
        shll r0
        mov r0,r6
        shll r0
        add r6,r0
        mov.l #$20000000+ObjectCommitted,r6
        add r0,r6
        mov.l @r6,r7
BossFifoTailDone:
        rts
        nop
        lits

        cnop 0,4
BossFifoOwned: dc.l 0 ; Slave-only, reset before each DMA request
