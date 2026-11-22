 org $7FC00
AA_ApplyPalette equ $26C8A
MM_Cycles009B930A equ $FFFF6
MM_GetScenery equ $29C82
MM_InitScenery equ $29CA0
v_framecount equ $FFFFFE04
v_mm_motion equ $FFFF9F20
v_mm_scenery equ $FFFFFFA0
MM_FastPalette:
        move.w (v_framecount).w,d0
        cmp.w (v_mm_scenery+4).w,d0
        beq.s @done
        move.w d0,(v_mm_scenery+4).w
        addq.l #1,(v_mm_scenery).w
        btst #0,(v_mm_scenery+6).w
        bne.s @initReady
        jsr (MM_GetScenery).l
        jsr (MM_InitScenery).l
@initReady:
        btst #3,(v_mm_motion+9).w
        bne.s @done
        btst #1,(v_mm_scenery+6).w
        bne.s @done
        btst #4,(v_mm_motion+9).w
        beq.s @cycle
        bset #1,(v_mm_scenery+6).w
        rts
@cycle:
        lea (MM_Cycles009B930A).l,a0
        jmp (AA_ApplyPalette).l
@done:
        rts
