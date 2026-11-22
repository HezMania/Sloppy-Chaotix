; HUD may run beside actors only when their conservative bounds are disjoint.
; Otherwise retain the serial top-layer blit. All shared HUD state is uncached.
ChooseParallelHud:
        mov.l #$20000000+HudWorkerDraw,r1
        mov #0,r0
        mov.l r0,@r1
        mov.l #ObjectArtBank,r2
        mov.l @r2,r0
        mov #9,r3
        cmp/hs r3,r0
        bf ParallelHudOrdinaryBank
        rts
        nop
ParallelHudOrdinaryBank:
        mov.l #$20000000+ObjectWorkerStatus,r2
        mov.l @r2,r0
        tst r0,r0
        bt ParallelHudDone
        mov.l #$20000000+HudReuse,r2
        mov.l @r2,r0
        tst r0,r0
        bt ParallelHudObjectsChecked
        sts.l pr,@-r15
        mov.l r1,@-r15
        mov.l #HudObjectsOverlap,r0
        jsr @r0
        nop
        mov.l @r15+,r1
        lds.l @r15+,pr
        xor #1,r0
        mov.l #$20000000+HudReuse,r2
        mov.l r0,@r2
ParallelHudObjectsChecked:
        mov #40,r7
        mov.l #ActorGrowth,r2
        mov.l @r2,r0
        cmp/pz r0
        bf ParallelHudRadius
        mov #80,r7
ParallelHudRadius:
        mov.l #HudActorSources,r2
        mov #3,r6
ParallelHudActor:
        mov.l @r2+,r3
        mov.w @r3,r0
        mov.w #$200,r4
        tst r4,r0
        bt ParallelHudNext
        mov.w @(4,r3),r0
        add r7,r0
        cmp/pl r0
        bf ParallelHudNext
        mov.w @(4,r3),r0
        sub r7,r0
        mov.w #224,r4
        cmp/ge r4,r0
        bt ParallelHudNext
        mov r7,r5
        mov r7,r0
        cmp/eq #80,r0
        bt ParallelHudVerticalReady
        mov.w @(2,r3),r0
        shlr8 r0
        tst r0,r0
        bf ParallelHudVerticalReady
        mov.l #SonicFrames,r4
        mov r6,r0
        cmp/eq #3,r0
        bt ParallelHudFrameTable
        mov.l #TailsFrames,r4
ParallelHudFrameTable:
        mov.w @r3,r0
        and #255,r0
        shll2 r0
        shll2 r0
        add r0,r4
        mov.w @(6,r4),r0
        mov r0,r5
        mov.w @(10,r4),r0
        add r5,r0
        neg r5,r5
        cmp/gt r5,r0
        bf ParallelHudVerticalReady
        mov r0,r5
        mov.w @(4,r4),r0
        neg r0,r7
        mov.w @(8,r4),r0
        sub r7,r0
        cmp/gt r7,r0
        bf ParallelHudVerticalReady
        mov r0,r7
ParallelHudVerticalReady:
        mov.w @(6,r3),r0
        sub r5,r0
        mov #56,r4
        cmp/ge r4,r0
        bf ParallelHudDone
        mov.w @(6,r3),r0
        add r5,r0
        mov.w #200,r4
        cmp/gt r4,r0
        bf ParallelHudNext
        mov.w @(4,r3),r0
        sub r7,r0
        mov.w #128,r4
        cmp/ge r4,r0
        bf ParallelHudDone
ParallelHudNext:
        dt r6
        bf ParallelHudActor
        mov #1,r0
        mov.l r0,@r1
ParallelHudDone:
        rts
        nop
        lits
HudActorSources: dc.l Command,TailsCommands,TailsCommands+8
HudWorkerDraw: dc.l 0

; Inspect the selected bank before restoration and after the object back pass.
; Reuse label pixels only when neither the old nor new object rectangles hit them.
HudObjectsOverlap:
        mov.l #$20000000+CameraOffset,r2
        mov.l @r2,r5
        mov.l @(4,r2),r6
HudObjectsAtOrigin:
        mov r13,r0
        shll2 r0
        mov.l #$20000000+ObjectRectCounts,r1
        mov.l @(r0,r1),r7
        tst r7,r7
        bt HudObjectsClear
        mov r13,r0
        shll8 r0
        shll r0
        mov r0,r2
        shll r0
        add r2,r0
        mov.l #$20000000+ObjectRects,r1
        add r0,r1
HudObjectRect:
        mov.l @r1,r2
        sub r5,r2
        mov.w #128,r0
        cmp/ge r0,r2
        bt HudObjectNext
        mov.l @(8,r1),r4
        mov r4,r0
        shlr16 r0
        add r2,r0
        cmp/pl r0
        bf HudObjectNext
        mov.l @(4,r1),r3
        sub r6,r3
        extu.w r4,r4
        add r3,r4
        cmp/pl r4
        bf HudObjectNext
        mov #56,r0
        cmp/ge r0,r3
        bf HudObjectsHit
        mov.w #200,r0
        cmp/gt r0,r4
        bf HudObjectNext
        mov #76,r0
        cmp/ge r0,r2
        bf HudObjectsHit
HudObjectNext:
        add #12,r1
        dt r7
        bf HudObjectRect
HudObjectsClear:
        rts
        mov #0,r0
HudObjectsHit:
        rts
        mov #1,r0
        lits

; A jumping partner may touch the counters while Sonic's shield is far below.
; Finish the actors first, then paint the HUD beside the disjoint shield pass.
TryDrawHudEarly:
        mov.l #HudEarlyDrawn,r1
        mov #0,r0
        mov.l r0,@r1
        mov.l #$20000000+HudWorkerDraw,r0
        mov.l @r0,r0
        tst r0,r0
        bf HudEarlyReturn
        mov.l #ShieldAlphaPointer,r0
        mov.l @r0,r0
        tst r0,r0
        bt HudEarlyDraw
        mov.l #ShieldWorldX+4,r0
        mov.l @r0,r2
        mov.l #Command,r1
        mov.w @(14,r1),r0
        sub r0,r2
        mov #56,r0
        cmp/ge r0,r2
        bf HudEarlyReturn
        mov.w #152,r0
        cmp/gt r0,r2
        bt HudEarlyReturn
HudEarlyDraw:
        sts.l pr,@-r15
        mov.l #DrawHud,r0
        jsr @r0
        nop
        mov.l #HudEarlyDrawn,r1
        mov #1,r0
        mov.l r0,@r1
        lds.l @r15+,pr
HudEarlyReturn:
        rts
        nop
        lits
        cnop 0,4
HudEarlyDrawn: dc.l 0
