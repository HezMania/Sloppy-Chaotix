; Snapshots belong to framebuffer banks, including frames drawn then discarded.
PrepareHudCounterMask:
        mov.l #$2603F300,r0
        mov.l @r0,r3
        add #1,r3
        mov.l r3,@r0
        mov.l #$20000000+HudCounterBanks,r1
        mov r13,r0
        shll2 r0
        shll2 r0
        add r0,r1
        mov.l #$20000000+HudFrame,r2
        mov #0,r5
        mov.l @r1,r0
        mov.l @r2,r3
        cmp/eq r3,r0
        bf HudScoreChanged
        mov.l @(8,r1),r0
        mov.l @(8,r2),r3
        cmp/eq r3,r0
        bt HudScoreUnchanged
        mov.b @(7,r2),r0
        tst #1,r0
        bt HudScoreChanged
        mov #17,r5
        mov.l #$2603F304,r0
        mov.l @r0,r3
        add #1,r3
        mov.l r3,@r0
        bra HudScoreUnchanged
        nop
HudScoreChanged:
        mov #1,r5
HudScoreUnchanged:
        mov.l @(12,r1),r0
        mov.l @(12,r2),r3
        cmp/eq r3,r0
        bt HudTimeUnchanged
        mov #2,r0
        or r0,r5
HudTimeUnchanged:
        mov.w @(4,r1),r0
        mov r0,r3
        mov.w @(4,r2),r0
        cmp/eq r3,r0
        bt HudRingsUnchanged
        mov #4,r0
        or r0,r5
HudRingsUnchanged:
        mov.b @(6,r1),r0
        mov r0,r3
        mov.b @(6,r2),r0
        cmp/eq r3,r0
        bt HudLivesUnchanged
        mov #8,r0
        or r0,r5
HudLivesUnchanged:
        mov.l #$20000000+HudCounterMask,r0
        mov.l r5,@r0
        rts
        nop
        lits
RememberHudCounters:
        mov.l #$20000000+HudCounterBanks,r1
        mov r13,r0
        shll2 r0
        shll2 r0
        add r0,r1
        mov.l #$20000000+HudFrame,r2
        mov #4,r3
HudRememberLong:
        mov.l @r2+,r0
        mov.l r0,@r1
        add #4,r1
        dt r3
        bf HudRememberLong
        rts
        nop
        lits
HudCounterBanks: dcb.l 8,0
HudCounterMask: dc.l 15
HudCounterBits: dc.b 1,2,4,8
        cnop 0,4
