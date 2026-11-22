; Decode a changed Sonic pose once; rotation continues to sample byte pixels.
; Six-bit packing preserves the existing support for up to 64 Sonic colors.
UnpackSonic:
        mov.w @(8,r2),r0
        mov r0,r4
        mov.w @(10,r2),r0
        mulu.w r4,r0
        sts macl,r4
        tst r4,r4
        bt UnpackSonicDone
        mov.l @r2,r3
        mov #SonicPixelBits,r0
        cmp/eq #4,r0
        bf UnpackSonicSix
        add #1,r4
        shlr r4
        mov.w #160,r5
        mov.l #UnpackSpriteRLE,r0
        jmp @r0
        nop
UnpackSonicSix:
        add #3,r4
        shlr2 r4
UnpackSonicQuad:
        mov.b @r3+,r0
        extu.b r0,r7
        shll16 r7
        mov.b @r3+,r0
        extu.b r0,r0
        shll8 r0
        or r0,r7
        mov.b @r3+,r0
        extu.b r0,r0
        or r0,r7
        shll8 r7
        mov #4,r5
UnpackSonicSixPixel:
        mov r7,r0
        shlr16 r0
        shlr8 r0
        shlr2 r0
        tst r0,r0
        bt UnpackSonicSixStore
        add #-96,r0
UnpackSonicSixStore:
        mov.b r0,@r8
        add #1,r8
        shll2 r7
        shll2 r7
        shll2 r7
        dt r5
        bf UnpackSonicSixPixel
        dt r4
        bf UnpackSonicQuad
UnpackSonicDone:
        rts
        nop
        lits
