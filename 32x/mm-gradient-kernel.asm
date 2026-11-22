; Resident PIC MM backdrop. Original command-F plus automatic Obj0094 layers.
; Init: r1=bank,r2=22528-byte transition workspace,r4=StageFrame.
; Draw: r1=bank,r2=normal framebuffer,r3=height,r7=width,r4=StageFrame.
        org 0
        bra MMBackdropInit
        nop
        dc.l MMWaterPrepare,MMWaterPost
MMWaterPlansOffset: dc.l 0
MMWaterContext: dc.l 0
MMWaterExternalOffset: dc.l 0
MMWaterExternalBytes: dc.l 0
        dc.l MMWaterSlave
        dc.l MMWaterRingSource
MMBackdropInit:
        mov r1,r7
        mov r2,r6
        mov.l @(32,r7),r5
        add r7,r5
        mov.l @(20,r5),r1
        add r7,r1
        mov.l @(24,r5),r3
        mov.w #15232,r0
        add r0,r2
MMWaterLoadSource:
        mov.b @r1+,r0
        mov.b r0,@r2
        add #1,r2
        dt r3
        bf MMWaterLoadSource
        mov r6,r0
        mov.w #19456+2944,r3
        add r3,r0
        mov #0,r3
        mov.l r3,@r0
        mov.l r3,@(4,r0)
        mov.l r3,@(24,r0)
        mov.l r3,@(28,r0)
        mov.w #224,r3
        mov.l r3,@(8,r0)
        mov.l #$24000200,r2 ; Transition-only RLE scratch; PrepareBuffer replaces it.
        mov r4,r0
        shlr16 r0
        shlr8 r0
        shlr2 r0
        shlr2 r0
        and #3,r0
        cmp/eq #3,r0
        mov #0,r0
        bf MMInitDay
        mov #16,r0
MMInitDay:
        mov.l @(36,r7),r5
        add r7,r5
        add r0,r5
        mov.l @r5+,r1
        mov.l @r5+,r3
        mov.l @r5,r0
        mov.l r0,@(44,r7)
        mov.l @(4,r5),r0
        mov.l @(56,r7),r4
        add r4,r0
        mov.l r0,@(28,r7)
        add r7,r1
        mov r2,r6
        add #1,r3
        shlr r3
MMInitCopy:
        mov.w @r1+,r0
        mov.w r0,@r2
        add #2,r2
        dt r3
        bf MMInitCopy
        mov r6,r1
        mov.l @(56,r7),r2
        mov.l @(28,r7),r3
        sub r2,r3
        add r7,r2
MMInitToken:
        mov.b @r1+,r0
        mov r0,r5
        and #127,r0
        add #1,r0
        mov r0,r4
        sub r4,r3
        mov r5,r0
        tst #128,r0
        bt MMInitRun
MMInitLiteral:
        mov.b @r1+,r0
        mov.b r0,@r2
        add #1,r2
        dt r4
        bf MMInitLiteral
        bra MMInitNext
        nop
MMInitRun:
        mov.b @r1+,r0
MMInitRepeat:
        mov.b r0,@r2
        add #1,r2
        dt r4
        bf MMInitRepeat
MMInitNext:
        tst r3,r3
        bf MMInitToken
        rts
        nop
        lits

MMBackdropDraw:
        mov r4,r0
        shlr16 r0
        shlr8 r0
        shlr2 r0
        shlr2 r0
        and #3,r0
        cmp/eq #3,r0
        bt MMBackdropDraw4
        bra MMBackdropDraw8
        nop
MMBackdropDraw4:
        sts.l pr,@-r15
        mov.l r14,@-r15
        mov.l r11,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        mov.l r12,@-r15
        mov.l r13,@-r15
        bsr MMWaterBackgroundThreshold
        nop
        mov #0,r11
        mov.l @(52,r1),r13
        add r1,r13
        mov.l #$24000200,r0
        mov r2,r6
        sub r0,r6
        mov r6,r4
        shlr8 r6
        shlr r6
        mov.w #224,r5
        sub r6,r5
        cmp/pl r5
        bf MMDrawDone
        cmp/gt r5,r3
        bf MMDrawHeight
        mov r5,r3
MMDrawHeight:
        mov.w #511,r0
        and r0,r4
        mov.l @(44,r1),r12
        add r1,r12
        mov r6,r0
        shll r0
        add r0,r12
        mov.l @(56,r1),r6
        add r6,r1
        mov r4,r0
        shlr r0
        add r0,r1
        mov.w #512,r10
        sub r7,r10
        mov.w #320,r9
        sub r4,r9
        cmp/pz r9
        bt MMDrawXAvailable
        mov #0,r9
MMDrawXAvailable:
        cmp/gt r7,r9
        bf MMDrawXClipped
        mov r7,r9
MMDrawXClipped:
        mov r7,r8
        sub r9,r8
        shlr2 r8
        shlr r9
MMDrawRow:
        tst r11,r11
        bf MMNightRowReady
        cmp/hs r14,r2
        bf MMNightRowReady
        mov.l #$10101010,r11
        bsr MMWaterNightWet
        nop
MMNightRowReady:
        mov r1,r4
        mov.w @r12+,r0
        cmp/pz r0
        bt MMDrawUniform
        extu.w r0,r0
        mov.w #$7FFF,r6
        and r6,r0
        add r4,r0
        mov r0,r1
        mov r9,r7
        tst r7,r7
        bt MMDrawTail
MMDrawPairs:
        mov.b @r1+,r0
        extu.b r0,r0
        shll r0
        mov.w @(r0,r13),r6
        mov.w r6,@r2
        add #2,r2
        dt r7
        bf MMDrawPairs
        bra MMDrawTail
        nop
MMDrawUniform:
        mov r0,r6
        shll16 r6
        or r0,r6
        mov r6,r0
        mov.l #$40404040,r5
        and r5,r0
        shlr2 r0
        and r11,r0
        or r0,r6
        mov r9,r7
        shlr r7
        tst r7,r7
        bt MMDrawTail
MMDrawUniformPixels:
        mov.l r6,@r2
        add #4,r2
        dt r7
        bf MMDrawUniformPixels
MMDrawTail:
        mov r8,r7
        tst r7,r7
        bt MMDrawNext
        mov #0,r0
MMDrawZero:
        mov.l r0,@r2
        add #4,r2
        dt r7
        bf MMDrawZero
MMDrawNext:
        mov r4,r1
        add r10,r2
        dt r3
        bf MMDrawRow
MMDrawDone:
        mov.l @r15+,r13
        mov.l @r15+,r12
        mov.l @r15+,r10
        mov.l @r15+,r9
        mov.l @r15+,r8
        mov.l @r15+,r11
        mov.l @r15+,r14
        lds.l @r15+,pr
        rts
        nop
        lits

; Day variants restore deduplicated byte rows directly; every restore span is
; aligned to four pixels by RestoreRect and PrepareBuffer. Uniform two-pixel
; patterns remain metadata and consume no atlas row storage.
MMBackdropDraw8:
        sts.l pr,@-r15
        mov.l r14,@-r15
        mov.l r11,@-r15
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        mov.l r12,@-r15
        mov.l r13,@-r15
        mov.l #$24000200,r0
        mov r2,r6
        sub r0,r6
        mov r6,r4
        shlr8 r6
        shlr r6
        mov.w #224,r5
        sub r6,r5
        cmp/pl r5
        bf MM8Done
        cmp/gt r5,r3
        bf MM8Height
        mov r5,r3
MM8Height:
        mov.w #511,r0
        and r0,r4
        mov.l @(44,r1),r12
        add r1,r12
        shll r6
        add r6,r12
        bsr MMWaterBackgroundThreshold
        nop
        mov #0,r11
        mov.l @(56,r1),r13
        add r1,r13
        mov.w #512,r10
        sub r7,r10
        mov.w #320,r9
        sub r4,r9
        cmp/pz r9
        bt MM8XAvailable
        mov #0,r9
MM8XAvailable:
        cmp/gt r7,r9
        bf MM8XClipped
        mov r7,r9
MM8XClipped:
        mov r7,r8
        sub r9,r8
        shlr2 r8
        shlr2 r9
MM8Row:
        tst r11,r11
        bf MM8WaterReady
        cmp/hs r14,r2
        bf MM8WaterReady
        mov.l #$10101010,r11
MM8WaterReady:
        mov.w @r12+,r0
        mov r9,r7
        tst r7,r7
        bt MM8Tail
        cmp/pz r0
        bt MM8Uniform
        extu.w r0,r0
        mov.w #$7FFF,r1
        and r1,r0
        add r13,r0
        add r4,r0
        mov r0,r1
        mov r7,r5
        shlr2 r5
        mov r7,r0
        and #3,r0
        mov r0,r7
        tst r5,r5
        bt MM8CopyTail
MM8Copy:
        mov.l @r1+,r0
        or r11,r0
        mov.l r0,@r2
        mov.l @r1+,r0
        or r11,r0
        mov.l r0,@(4,r2)
        mov.l @r1+,r0
        or r11,r0
        mov.l r0,@(8,r2)
        mov.l @r1+,r0
        or r11,r0
        mov.l r0,@(12,r2)
        add #16,r2
        dt r5
        bf MM8Copy
MM8CopyTail:
        tst r7,r7
        bt MM8Tail
MM8CopyQuad:
        mov.l @r1+,r0
        or r11,r0
        mov.l r0,@r2
        add #4,r2
        dt r7
        bf MM8CopyQuad
        bra MM8Tail
        nop
MM8Uniform:
        mov r0,r6
        shll16 r6
        or r0,r6
        or r11,r6
        mov r7,r5
        shlr2 r5
        mov r7,r0
        and #3,r0
        mov r0,r7
        tst r5,r5
        bt MM8UniformTail
MM8UniformPixels:
        mov.l r6,@r2
        mov.l r6,@(4,r2)
        mov.l r6,@(8,r2)
        mov.l r6,@(12,r2)
        add #16,r2
        dt r5
        bf MM8UniformPixels
MM8UniformTail:
        tst r7,r7
        bt MM8Tail
MM8UniformQuad:
        mov.l r6,@r2
        add #4,r2
        dt r7
        bf MM8UniformQuad
MM8Tail:
        mov r8,r7
        tst r7,r7
        bt MM8Next
        mov #0,r0
MM8Zero:
        mov.l r0,@r2
        add #4,r2
        dt r7
        bf MM8Zero
MM8Next:
        add r10,r2
        dt r3
        bf MM8Row
MM8Done:
        mov.l @r15+,r13
        mov.l @r15+,r12
        mov.l @r15+,r10
        mov.l @r15+,r9
        mov.l @r15+,r8
        mov.l @r15+,r11
        mov.l @r15+,r14
        lds.l @r15+,pr
        rts
        nop
        lits

        include "32x/mm-water-kernel.asm"
