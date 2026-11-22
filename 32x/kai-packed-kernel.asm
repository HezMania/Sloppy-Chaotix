; One palette-pair table is immutable while either CPU consumes a prepared
; pose. Its 512 bytes do not overlap the mailbox or the two 192-byte rows.
        if EggMasterMode=0
BossKaiPreparePairs:
        mov.l r0,@-r15
        mov.l r1,@-r15
        mov.l r2,@-r15
        mov.l r3,@-r15
        mov.l r4,@-r15
        mov.l r5,@-r15
        mov.l @(4,r14),r0
        cmp/eq #-1,r0
        bt BossKaiPairsDone
        mov.l #$7FFFFFFF,r1
        and r0,r1
        mov.l @(56,r14),r2
        mov.l #EggBankOffset,r0
        add r2,r0
        mov.l @r0,r0
        sub r0,r2
        mov.l @(44,r2),r0
        add r0,r2
        mov r2,r3
        mov.w #1008,r0
        add r0,r3
        mov.l @r3,r0
        cmp/eq r0,r1
        bt BossKaiPairsDone
        mov.l r1,@r3
        mov #0,r4
        mov.w #256,r3
BossKaiPairNext:
        mov r4,r0
        shlr2 r0
        shlr2 r0
        mov.b @(r0,r1),r0
        extu.b r0,r5
        shll8 r5
        mov r4,r0
        and #15,r0
        mov.b @(r0,r1),r0
        extu.b r0,r0
        or r5,r0
        mov.w r0,@r2
        add #2,r2
        add #1,r4
        dt r3
        bf BossKaiPairNext
BossKaiPairsDone:
        mov.l @r15+,r5
        mov.l @r15+,r4
        mov.l @r15+,r3
        mov.l @r15+,r2
        mov.l @r15+,r1
        mov.l @r15+,r0
        rts
        nop
        lits
        endc
