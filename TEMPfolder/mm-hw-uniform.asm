        org 0
HWDayEntry:
        tst r5,r5
        bt HWDayFallback
        mov #16,r0
        cmp/gt r7,r0
        bt HWDayFallback
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        mov.l r11,@-r15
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
        bf H8Done
        cmp/gt r5,r3
        bf H8Height
        mov r5,r3
H8Height:
        mov.w #511,r0
        and r0,r4
        mov.l @(44,r1),r12
        add r1,r12
        shll r6
        add r6,r12
        mov.l @(56,r1),r13
        add r1,r13
        mov.w #512,r10
        sub r7,r10
        mov.w #320,r9
        sub r4,r9
        cmp/pz r9
        bt H8XAvailable
        mov #0,r9
H8XAvailable:
        cmp/gt r7,r9
        bf H8XClipped
        mov r7,r9
H8XClipped:
        mov r7,r8
        sub r9,r8
        shlr2 r8
        shlr2 r9
        mov.l #$20004104,r11
H8FillReady:
        mov.w @(6,r11),r0
        tst #2,r0
        bf H8FillReady
        mov r9,r0
        shll r0
        add #-1,r0
        mov.w r0,@r11
H8Row:
        mov.w @r12+,r0
        mov r9,r7
        tst r7,r7
        bt H8Tail
        cmp/pz r0
        bt H8Uniform
        extu.w r0,r0
        mov.w #$7FFF,r1
        and r1,r0
        add r13,r0
        add r4,r0
        mov r0,r1
H8Copy:
        mov.l @r1+,r0
        mov.l r0,@r2
        add #4,r2
        dt r7
        bf H8Copy
        bra H8Tail
        nop
H8Uniform:
        mov r0,r6
H8WaitBefore:
        mov.w @(6,r11),r0
        tst #2,r0
        bf H8WaitBefore
        mov r2,r0
        shlr r0
        mov.w r0,@(2,r11)
        mov r6,r0
        mov.w r0,@(4,r11)
H8WaitAfter:
        mov.w @(6,r11),r0
        tst #2,r0
        bf H8WaitAfter
        mov r9,r0
        shll2 r0
        add r0,r2
H8Tail:
        mov r8,r7
        tst r7,r7
        bt H8Next
        mov #0,r0
H8Zero:
        mov.l r0,@r2
        add #4,r2
        dt r7
        bf H8Zero
H8Next:
        add r10,r2
        dt r3
        bf H8Row
H8Done:
        mov.l @r15+,r13
        mov.l @r15+,r12
        mov.l @r15+,r11
        mov.l @r15+,r10
        mov.l @r15+,r9
        mov.l @r15+,r8
        rts
        nop
        lits
HWDayFallback:
        mov.l r8,@-r15
        mov.l r9,@-r15
        bra MM8CPUAfterFirst2
        nop
        lits
; Resident PIC MM backdrop. Original command-F plus automatic Obj0094 layers.
; Init: r1=bank,r2=22528-byte transition workspace,r4=StageFrame.
; Draw: r1=bank,r2=normal framebuffer,r3=height,r7=width,r4=StageFrame.
        org 1024
MMBackdropInit:
        mov r1,r7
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
MMInitCopy:
        mov.b @r1+,r0
        mov.b r0,@r2
        add #1,r2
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
        mov.l r8,@-r15
        mov.l r9,@-r15
        mov.l r10,@-r15
        mov.l r12,@-r15
        mov.l r13,@-r15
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
        mov r6,r0
        shll2 r0
        shll2 r0
        shll r0
        shll2 r6
        shll2 r6
        shll2 r6
        shll r6
        add r6,r0
        mov.l @(56,r1),r6
        add r6,r1
        add r0,r1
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
        mov r1,r4
        mov.w @r12+,r0
        cmp/pz r0
        bt MMDrawUniform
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
        mov.w #160,r0
        add r0,r4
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
        rts
        nop
        lits

; Day variants restore deduplicated byte rows directly; every restore span is
; aligned to four pixels by RestoreRect and PrepareBuffer. Uniform two-pixel
; patterns remain metadata and consume no atlas row storage.
MMBackdropDraw8:
        bra HWDayEntry
        nop
MM8CPUAfterFirst2:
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
MM8Copy:
        mov.l @r1+,r0
        mov.l r0,@r2
        add #4,r2
        dt r7
        bf MM8Copy
        bra MM8Tail
        nop
MM8Uniform:
        mov r0,r6
        shll16 r6
        or r0,r6
MM8UniformPixels:
        mov.l r6,@r2
        add #4,r2
        dt r7
        bf MM8UniformPixels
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
        rts
        nop
        lits
