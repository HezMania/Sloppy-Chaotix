; The unused slave boot gap owns this resident trampoline.
WaterSelectRing:
        sts.l pr,@-r15
        mov.l r1,@-r15
        mov.l #ObjectArtBank,r1
        mov.l @r1,r0
        cmp/eq #4,r0
        bt WaterRingHookCall
        cmp/eq #5,r0
        bf WaterRingHookDone
WaterRingHookCall:
        mov.l #BGTexture,r1
        mov.l @(32,r1),r0
        add r1,r0
        mov.l @(32,r0),r1
        add r1,r0
        mov.l #$20000000+StageMaskSpace+19456,r1
        jsr @r0
        nop
WaterRingHookDone:
        mov.l @r15+,r1
        lds.l @r15+,pr
        rts
        nop
        lits
