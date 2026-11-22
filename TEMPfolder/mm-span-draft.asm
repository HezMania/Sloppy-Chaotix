        org 0
MMSpanEntry0:
        bra MMSpanDraw
        mov #0,r12
MMSpanEntry1:
        bra MMSpanDraw
        mov #1,r12
MMSpanEntry2:
        bra MMSpanDraw
        mov #2,r12
MMSpanEntry3:
        bra MMSpanDraw
        mov #3,r12
MMSpanDraw:
        mov.l r0,@-r15
        mov.l @(28,r6),r0
        tst #1,r0
        bf MMSpanFallback
        mov.l @(16,r6),r13
        cmp/pz r13
        bf MMSpanFallback
        cmp/pz r14
        bf MMSpanFallback
        mov.w #264,r0
        cmp/gt r0,r13
        bt MMSpanFallback
        mov.w #204,r0
        cmp/gt r0,r14
        bt MMSpanFallback
        mov r14,r0
        shll8 r0
        shll r0
        add r13,r0
        mov.l #0,r8
