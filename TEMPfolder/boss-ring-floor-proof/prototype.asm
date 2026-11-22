 include "Constants.asm"
 include "Variables.asm"
CB_Kai_Primary: equ $3BBD8C
 org $95A00
; Fixed-radius primary-plane floor solver for resident Chaotix boss terrain.
; Derived from the already proven MM solver, preserving exact signed distance.
; Rings are never player collision-plane actors. D7/A5/A6 remain unchanged.
CB_RingFloorDist:
        ; Original Kai's entire 1024-entry primary index is zero. The generic
        ; solver therefore sees two empty tiles for every X/flip/block word.
        ; Keep the pointer guard: replacement/synthetic indices use the full
        ; solver below. The resource/parity fixture verifies all1024 bytes.
        cmpi.b #7,(v_egg_encounter).w
        bne.s PrototypeFallback
        cmpi.l #CB_Kai_Primary,(v_collindex).w
        bne.s PrototypeFallback
        move.w obY(a0),d0
        addq.w #8,d0
        andi.w #15,d0
        moveq #31,d1
        sub.w d0,d1
        rts

PrototypeFallback:
 dc.b $36,$28,$00,$10,$34,$28,$00,$14
 jmp ($3AFAF0).l
