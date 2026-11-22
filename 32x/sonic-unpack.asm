; Decode a changed Sonic pose once; rotation continues to sample byte pixels.
; The actor banks use four-bit streams (enforced by the bank builder).
UnpackSonic:
        mov.w @(8,r2),r0
        mov r0,r4
        mov.w @(10,r2),r0
        mulu.w r4,r0
        sts macl,r4
        tst r4,r4
        bt UnpackSonicDone
        mov.l @r2,r3
        add #1,r4
        shlr r4
        mov.w #160,r5
        mov.l #UnpackSpriteRLE,r0
        jmp @r0
        nop
UnpackSonicDone:
        rts
        nop
        lits
