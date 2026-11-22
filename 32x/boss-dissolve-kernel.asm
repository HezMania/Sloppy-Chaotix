; Exact original sprite-mode5 pixel debris helpers.
; Header: pool0, RNG4, count8, Q14-sine pointer12, B-table pointer16,
;         seed-shuffle pointer20. Pool has2048 exact8-byte records:
; X/Y signedwords0/2, nativepaletteindex4, angle5,
; word6=(age<<9)|((life-32)<<3)|A. B=trunc(-64*A/life).
; Dense STABLE compaction retains original particle draw/birth order.
; All data stays in SDRAM. Owner-only spawn/update; both CPUs can draw the
; same compacted records, using storedAge-1 after the owner ages them.

; R1=header,R0=seed. ClobbersR0/R2..R9; preservesR1 andPR.
BD_Init:
        mov r1,r9
        mov.l @(4,r9),r8
        mov r0,r7
        mov #0,r0
        mov.l r0,@(8,r9)
        mov #124,r0
        mov.l r0,@r8
        add #4,r8
        mov.l @(20,r9),r5
        mov #1,r1
        mov #55,r2
BD_Seed:
        mov.b @r5+,r0
        extu.b r0,r0
        shll2 r0
        xor r7,r1
        xor r1,r7
        xor r7,r1
        sub r7,r1
        mov.l r1,@(r0,r8)
        dt r2
        bf BD_Seed
        mov #3,r2
BD_Warmup:
        mov.l @(4,r9),r8
        add #4,r8
        mov #124,r0
        mov #24,r1
BD_WarmFar:
        mov.l @r8,r3
        mov.l @(r0,r8),r4
        sub r4,r3
        mov.l r3,@r8
        dt r1
        bf/s BD_WarmFar
        add #4,r8
        mov #-96,r0
        mov #31,r1
BD_WarmNear:
        mov.l @r8,r3
        mov.l @(r0,r8),r4
        sub r4,r3
        mov.l r3,@r8
        dt r1
        bf/s BD_WarmNear
        add #4,r8
        dt r2
        bf BD_Warmup
        rts
        mov r9,r1
        lits

; Original lagged subtractive RNG ($3304). R1=224-byte state; R0=result.
; Preserves all other registers. Array words occupy offsets4..220.
BD_Random:
        mov.l r2,@-r15
        mov.l r3,@-r15
        mov.l @r1,r0
        add #-4,r0
        cmp/pl r0
        bt BD_RandomIndex
        mov #220,r0
BD_RandomIndex:
        mov.l r0,@r1
        mov.l @(r0,r1),r3
        add #-96,r0
        cmp/pl r0
        bt BD_RandomLag
        mov #220,r2
        add r2,r0
BD_RandomLag:
        mov.l @(r0,r1),r2
        sub r2,r3
        mov.l r3,@(r0,r1)
        mov r3,r0
        mov.l @r15+,r3
        rts
        mov.l @r15+,r2
        lits

; R1=header,R2=nonzero palette index,R3/R4=screen X/Y.
; R0=1 emitted,0 transparent/full. PreservesR1..R4/PR; clobbersR5..R9.
BD_SpawnPixel:
        tst r2,r2
        bt BD_SpawnFull
        mov.l @(8,r1),r0
        mov.w #2048,r5
        cmp/hs r5,r0
        bt BD_SpawnFull
        sts.l pr,@-r15
        mov.l r1,@-r15
        mov r1,r8
        mov.l @r1,r5
        mov r0,r9
        shll2 r0
        shll r0
        add r0,r5
        mov r3,r0
        mov.w r0,@r5
        mov r4,r0
        mov.w r0,@(2,r5)
        mov r2,r0
        mov.b r0,@(4,r5)
        mov.l @(4,r1),r1
        bsr BD_Random
        nop
        mov r0,r6
        and #63,r0
        shll2 r0
        shll r0
        mov r0,r7
        mov r6,r0
        shlr8 r0
        and #7,r0
        or r7,r0
        mov.w r0,@(6,r5)
        mov r6,r0
        shlr16 r0
        mov.b r0,@(5,r5)
        add #1,r9
        mov.l r9,@(8,r8)
        mov.l @r15+,r1
        lds.l @r15+,pr
        rts
        mov #1,r0
BD_SpawnFull:
        rts
        mov #0,r0
        lits

; R1=record,R2=age,R4=header. R0=X,R3=Y.
; PreservesR1/R2/R4/R10..R14; clobbersR5..R9/MACL.
; Analytic original trajectory: D=A*t+((B*t*t)>>8),
; X=x0+(D*sinQ14>>16), Y=y0+((D*cosQ14+(t*t<<9))>>16).
BD_Position:
        mov.w @(6,r1),r0
        extu.w r0,r0
        mov r0,r5
        and #7,r0
        mov r0,r6
        mov r5,r0
        shlr2 r0
        shlr r0
        and #63,r0
        mov r6,r7
        shll2 r7
        shll2 r7
        shll2 r7
        add r0,r7
        mov.l @(16,r4),r8
        mov r7,r0
        mov.b @(r0,r8),r7
        mulu.w r2,r2
        sts macl,r8
        muls.w r7,r8
        sts macl,r9
        shlr8 r9
        exts.w r9,r9
        muls.w r6,r2
        sts macl,r6
        add r9,r6
        mov.b @(5,r1),r0
        extu.b r0,r0
        shll r0
        mov.l @(12,r4),r5
        mov.w @(r0,r5),r7
        add #127,r0
        add #1,r0
        mov.w #511,r9
        and r9,r0
        mov.w @(r0,r5),r9
        muls.w r6,r7
        sts macl,r0
        shlr16 r0
        exts.w r0,r0
        mov.w @r1,r5
        add r5,r0
        muls.w r6,r9
        sts macl,r3
        shll8 r8
        shll r8
        add r8,r3
        shlr16 r3
        exts.w r3,r3
        mov r1,r5
        add #2,r5
        mov.w @r5,r5
        rts
        add r5,r3
        lits
