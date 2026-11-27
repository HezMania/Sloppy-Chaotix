; Master-side top-half pass; the slave owns dirty rectangles for both halves.
; Ready is published AFTER restoration, so neither CPU erases new pixels.
EggMasterEntry:
        sts.l pr,@-r15
        mov.l r1,@-r15
        mov.l r2,@-r15
        mov.l r3,@-r15
        mov.l r4,@-r15
        mov.l r5,@-r15
        mov.l r6,@-r15
        mov.l r7,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        mov.l r11,@-r15
        mov.l r12,@-r15
        mov.l r13,@-r15
        mov.l r14,@-r15
        mov.l #EggClear,r2
        sub r2,r0
        mov.l #EggMasterWork,r6
        add r0,r6
        mov.l r0,@(24,r6)
        mov.l r1,@(12,r6)
        mov #7,r0
        mov.l r0,@(0,r6)
        mov.l #EggBucketsReadyAddress,r1
EggMasterWaitBuckets:
        mov.l #BossObjectWorkerStatusAddress,r0
        mov.l @r0,r0
        mov.l @r1,r0
        tst r0,r0
        bt EggMasterWaitBuckets
        ; Restoration may have had no rectangles. Reset the per-frame union
        ; explicitly before either processor registers this frame's bounds.
        mov.l @(12,r6),r1
        mov.l @(56,r1),r0
        add r1,r0
        mov.l #$20000000,r1
        or r1,r0
        mov #0,r1
        mov.l r1,@(4,r0)
        mov.l #EggCameraAddress,r1
        mov.l @r1,r2
        mov.l @(4,r1),r0
        shll8 r0
        shll r0
        add r2,r0
        mov.l #$24020200,r1
        add r1,r0
        mov.l r0,@(16,r6)
        bra BossMasterGeometryFinished
        nop
EggMasterPriority:
        mov.l @(0,r6),r0
        shll2 r0
        mov.l #EggBucketsAddress,r1
        mov.l @(r0,r1),r0
        mov.l r0,@(4,r6)
EggMasterRecord:
        mov.l @(4,r6),r0
        tst r0,r0
        bt EggMasterNextPriority
        add #-1,r0
        shll2 r0
        mov.l #EggBucketNodesAddress,r1
        add r1,r0
        mov.w @r0+,r1
        extu.w r1,r1
        mov.w @r0,r0
        extu.w r0,r0
        mov.l r0,@(4,r6)
        mov.l #EggObjectFrameAddress,r0
        add r0,r1
        mov.w @(4,r1),r0
        mov r0,r2
        mov.w #$C400,r3
        and r3,r2
        cmp/eq r3,r2
        bf EggMasterNextRecord
        mov r0,r2
        extu.b r2,r2
        mov #32,r3
        cmp/hs r3,r2
        bt EggMasterPolygon
        if EggSerializeVDP=0
        ; A scaled cockpit spans both CPU halves. Rendezvous at its exact
        ; ordered record, rather than painting it over every top-half panel.
        mov.l #EggObjectFrameAddress,r2
        sub r2,r1
        mov.l #$10000,r2
        add r1,r2
        mov.l #$24000200,r3
        mov.l @r3,r0 ; drain preceding top-half framebuffer writes
        mov.l #EggBucketsReadyAddress,r3
        mov.l r2,@r3
        mov.l #$10000,r0
        add r0,r2
EggMasterWaitCockpit:
        mov.l @r3,r0
        cmp/eq r2,r0
        bf EggMasterWaitCockpit
        endc
        bra EggMasterNextRecord
        nop
EggMasterPolygon:
        mov.w @r1,r2
        mov.l #EggPackedFrameAddress,r3
        mov.w @(12,r3),r0
        mov.w #$3FFF,r4
        and r4,r0
        sub r0,r2
        mov.l r2,@(40,r6)
        mov.w @(2,r1),r0
        mov r0,r2
        mov.w @(14,r3),r0
        mov.w #$FFF,r4
        and r4,r0
        sub r0,r2
        mov.l r2,@(44,r6)
        mov.w @(4,r1),r0
        mov.l @(12,r6),r2
        mov.l @(16,r6),r3
        mov #0,r4
        mov.l @(24,r6),r7
        mov.l #EggMasterOffset,r5
        add r7,r5
        mov.l @r5,r7
        add r2,r7
        jsr @r7
        nop
EggMasterNextRecord:
        bra EggMasterRecord
        nop
EggMasterNextPriority:
        mov.l @(0,r6),r0
        add #-1,r0
        mov.l r0,@(0,r6)
        cmp/pz r0
        bf EggMasterDone
        bra EggMasterPriority
        nop
EggMasterDone:
        ; Read back the framebuffer before the slave composites cockpit
        ; pixels over this pass; an SDRAM flag alone is not a VDP readback.
        mov.l #$24000200,r1
        mov.l @r1,r0
BossMasterGeometryFinished:
        mov.l @(12,r6),r1
        mov.l @(44,r1),r0
        add r1,r0
        mov.w #512,r1
        add r1,r0
        mov.l #$20000000,r1
        or r1,r0
        mov.l r0,@(8,r6)
        mov #0,r1
        mov.l r1,@r0
        mov.l #EggBucketsReadyAddress,r1
        mov #2,r0
        mov.l r0,@r1
BossMasterJobs:
        mov.l @(8,r6),r1
        mov.l @r1,r0
        cmp/eq #1,r0
        bt BossMasterScaledJob
        mov.l #BossObjectWorkerStatusAddress,r0
        mov.l @r0,r0
        cmp/eq #4,r0
        bt BossMasterJobsDone
        bra BossMasterJobs
        nop
BossMasterScaledJob:
        mov.l @(12,r6),r2
        mov.l @(24,r6),r7
        mov.l #BossParallelMasterOffset,r0
        add r7,r0
        mov.l @r0,r7
        add r2,r7
        jsr @r7
        nop
        mov.l #$24000200,r0
        mov.l @r0,r0
        mov.l @(8,r6),r1
        mov #2,r0
        mov.l r0,@r1
        bra BossMasterJobs
        nop
BossMasterJobsDone:
        mov.l @r15+,r14
        mov.l @r15+,r13
        mov.l @r15+,r12
        mov.l @r15+,r11
        mov.l @r15+,r10
        mov.l @r15+,r9
        mov.l @r15+,r8
        mov.l @r15+,r7
        mov.l @r15+,r6
        mov.l @r15+,r5
        mov.l @r15+,r4
        mov.l @r15+,r3
        mov.l @r15+,r2
        mov.l @r15+,r1
        lds.l @r15+,pr
        rts
        nop
        lits
        cnop 0,4
EggMasterOffset: dc.l 0
BossParallelMasterOffset: dc.l 0
EggMasterWork: dcb.l 24,0
