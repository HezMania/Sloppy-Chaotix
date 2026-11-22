; A two-record line keeps both world endpoints exact. C001 precedes C000.
; Only the C000 record draws, in the back-object pass at priority 3.
DrawRopeLine:
        mov.w @r1,r7
        mov.w @(2,r1),r0
        mov r0,r8
        add #-6,r1
        mov.w @r1,r9
        mov.w @(2,r1),r0
        mov r0,r10
        mov.l #$20000000+PackedFrame,r1
        mov.w @(12,r1),r0
        mov.w #$3FFF,r2
        and r2,r0
        sub r0,r7
        sub r0,r9
        mov.w @(14,r1),r0
        mov.w #$FFF,r2
        and r2,r0
        sub r0,r8
        sub r0,r10
        mov r9,r2
        sub r7,r2
        mov #1,r4
        cmp/pz r2
        bt RopeDXReady
        neg r2,r2
        mov #-1,r4
RopeDXReady:
        mov r10,r3
        sub r8,r3
        mov #1,r5
        cmp/pz r3
        bt RopeDYReady
        neg r3,r3
        mov #-1,r5
RopeDYReady:
        mov r7,r0
        cmp/gt r9,r0
        bf RopeLeftReady
        mov r9,r0
RopeLeftReady:
        mov.l @(20,r6),r1
        mov.l r0,@r1
        mov r8,r0
        cmp/gt r10,r0
        bf RopeTopReady
        mov r10,r0
RopeTopReady:
        mov.l r0,@(4,r1)
        mov r2,r0
        add #1,r0
        shll16 r0
        mov r3,r11
        add #1,r11
        or r11,r0
        mov.l r0,@(8,r1)
        add #12,r1
        mov.l r1,@(20,r6)
        mov.l #$20000000+ObjectRectCountPointer,r1
        mov.l @r1,r1
        mov.l @r1,r0
        add #1,r0
        mov.l r0,@r1
        neg r3,r3
        mov r2,r11
        add r3,r11
        mov.l #ObjectFrameOrigin,r0
        mov.l @r0,r12
        mov #BBZLineColor,r14
        mov.l #ObjectArtBank,r0
        mov.l @r0,r0
        cmp/eq #3,r0
        bf RopePixel
        mov.l #BGTexture,r0
        mov.l @(40,r0),r14
RopePixel:
        cmp/pz r7
        bf RopePixelDone
        mov.w #320,r0
        cmp/ge r0,r7
        bt RopePixelDone
        cmp/pz r8
        bf RopePixelDone
        mov.w #224,r0
        cmp/ge r0,r8
        bt RopePixelDone
        mov r8,r0
        shll8 r0
        shll r0
        add r7,r0
        add r12,r0
        mov.b r14,@r0
RopePixelDone:
        cmp/eq r7,r9
        bf RopeAdvance
        cmp/eq r8,r10
        bt RopeDone
RopeAdvance:
        mov r11,r13
        shll r13
        cmp/ge r3,r13
        bf RopeKeepX
        add r3,r11
        add r4,r7
RopeKeepX:
        cmp/ge r13,r2
        bf RopePixel
        add r2,r11
        add r5,r8
        bra RopePixel
        nop
RopeDone:
        rts
        nop
        lits
