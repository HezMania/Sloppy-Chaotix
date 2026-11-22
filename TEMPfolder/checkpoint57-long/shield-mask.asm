; The overlay worker may paint the shield while actors render: actor writes
; skip its opaque pixels. Overwrite-window zero bytes preserve the other pixels.
DecodeShield:
        mov.l r2,@-r15
        mov.l #ShieldAlphaPointer,r1
        mov #0,r0
        mov.l r0,@r1
        mov.l #$20000000+ObjectFrameCount,r2
        mov.l @r2,r3
        tst r3,r3
        bt DecodeShieldDone
        mov.l #$20000000+ObjectFrame,r2
DecodeShieldNext:
        mov.w @(4,r2),r0
        mov.w #$4000,r4
        tst r4,r0
        bt DecodeShieldAdvance
        mov.w #$8000,r4
        tst r4,r0
        bf DecodeShieldAdvance
        and #255,r0
        mov.w #Object_ShieldBase,r4
        sub r4,r0
        mov #6,r4
        cmp/hs r4,r0
        bt DecodeShieldAdvance
        shll2 r0
        mov.l #ShieldAlphaFrames,r4
        mov.l @(r0,r4),r0
        mov.l r0,@r1
        mov.w @r2,r0
        add #-24,r0
        mov r0,r4
        mov #-16,r5
        and r5,r0
        mov.l #ShieldWorldX,r1
        mov.l r0,@r1
        mov.w @(2,r2),r0
        add #-24,r0
        mov.l r0,@(4,r1)
        mov r4,r0
        and #15,r0
        ; Alignment depends only on the immutable alpha pose and X mod16.
        ; World position still updates above when the aligned pixels are reused.
        mov.l #ShieldAlignedKey,r5
        mov.l @(4,r5),r6
        cmp/eq r0,r6
        bf ShieldAlignMiss
        mov.l #ShieldAlphaPointer,r6
        mov.l @r6,r6
        mov.l @r5,r7
        cmp/eq r6,r7
        bt DecodeShieldDone
ShieldAlignMiss:
        mov.l r0,@(4,r5)
        mov.l #ShieldAlphaPointer,r6
        mov.l @r6,r6
        mov.l r6,@r5
        tst r0,r0
        bt ShieldAlignCopy
        mov #16,r4
        sub r0,r4
        mov r4,r0
        shll r0
        mov.l #ShieldShiftPowers,r1
        mov.w @(r0,r1),r0
        extu.w r0,r4
        mov.l #ShieldAlphaPointer,r1
        mov.l @r1,r1
        add #2,r1
        mov.l #ShieldAlignedMask,r2
        mov #48,r3
ShieldAlignRow:
        mov #0,r7
ShieldAlignWord:
        mov.w @r1+,r0
        mulu.w r4,r0
        sts macl,r6
        mov r6,r0
        shlr16 r0
        or r7,r0
        mov.w r0,@r2
        add #2,r2
        extu.w r6,r7
        mov.w @r1+,r0
        mulu.w r4,r0
        sts macl,r6
        mov r6,r0
        shlr16 r0
        or r7,r0
        mov.w r0,@r2
        add #2,r2
        extu.w r6,r7
        mov.w @r1+,r0
        mulu.w r4,r0
        sts macl,r6
        mov r6,r0
        shlr16 r0
        or r7,r0
        mov.w r0,@r2
        add #2,r2
        extu.w r6,r7
        mov.w r7,@r2
        add #2,r2
        add #4,r1
        dt r3
        bf ShieldAlignRow
        bra DecodeShieldDone
        nop
ShieldAlignCopy:
        mov.l #ShieldAlphaPointer,r1
        mov.l @r1,r1
        add #2,r1
        mov.l #ShieldAlignedMask,r2
        mov #48,r3
ShieldAlignCopyRow:
ShieldAlignCopyWord:
        mov.w @r1+,r0
        mov.w r0,@r2
        add #2,r2
        mov.w @r1+,r0
        mov.w r0,@r2
        add #2,r2
        mov.w @r1+,r0
        mov.w r0,@r2
        add #2,r2
        mov #0,r0
        mov.w r0,@r2
        add #2,r2
        add #4,r1
        dt r3
        bf ShieldAlignCopyRow
        bra DecodeShieldDone
        nop
DecodeShieldAdvance:
        add #6,r2
        dt r3
        bf DecodeShieldNext
DecodeShieldDone:
        mov.l @r15+,r2
        rts
        nop
        lits

LoadActorWithShield:
        sts.l pr,@-r15
        mov.l #ActorTerrainReader,r0
        mov.l @r0,r0
        jsr @r0
        nop
        lds.l @r15+,pr
LoadShieldOnly:
        mov.l #Command,r1
        mov.w @(14,r1),r0
        extu.w r0,r4
        add r14,r4
        mov.l #ShieldWorldX,r2
        mov.l @(4,r2),r0
        sub r0,r4
        mov #48,r0
        cmp/hs r0,r4
        bt ShieldMaskDone
        mov.w @(12,r1),r0
        extu.w r0,r3
        add r13,r3
        mov #-16,r0
        and r0,r3
        mov.l @r2,r0
        sub r0,r3
        mov #64,r0
        cmp/hs r0,r3
        bt ShieldMaskDone
        shlr2 r3
        shlr r3
        shll2 r4
        shll r4
        add r3,r4
        mov r4,r0
        mov.l #ShieldAlignedMask,r1
        mov.w @(r0,r1),r0
        extu.w r0,r0
        mov.l @(56,r6),r1
        or r1,r0
        mov.l r0,@(56,r6)
ShieldMaskDone:
        rts
        nop
        lits
        cnop 0,4
ActorTerrainReader: dc.l LoadTerrainMaskRow
ShieldAlphaPointer: dc.l 0
ShieldWorldX: dc.l 0,0
        include "32x/generated/shield-alpha.asm"

ShieldAlignedKey: dc.l 0,-1
ShieldAlignedMask: dcb.b 384,0
        cnop 0,4

; BBZ has no native terrain mask. Resolve its shield-only actor span without
; the nested terrain-reader calls; offsets are constant across this actor.
        if ShieldRunRowsValid
BeginShieldSpan:
        mov.l #ActorShieldOffset,r1
        mov.l @(4,r1),r3
        add r14,r3
        mov #48,r0
        cmp/hs r0,r3
        bt ShieldSpanClearRow
        mov.l @r1,r2
        add r13,r2
        mov.l @(8,r1),r1
        mov r14,r0
        shll r0
        mov.w @(r0,r1),r0
        extu.w r0,r3
        and #255,r0
        cmp/ge r0,r2
        bt ShieldSpanClearRow
        shlr8 r3
        cmp/ge r3,r2
        bt ShieldRunInside
        sub r2,r3
        mov r3,r5
        cmp/gt r7,r5
        bf ShieldRunClearLength
        mov r7,r5
ShieldRunClearLength:
        sub r5,r7
        rts
        mov #0,r4
ShieldRunInside:
        sub r2,r0
        mov r0,r5
        mov #32,r0
        cmp/gt r0,r5
        bf ShieldRunLength32
        mov r0,r5
ShieldRunLength32:
        cmp/gt r7,r5
        bf ShieldRunLength
        mov r7,r5
ShieldRunLength:
        sub r5,r7
        sub r3,r2
        mov r2,r0
        tst #1,r0
        mov.l #$55555555,r4
        bf ShieldRunReady
        mov.l #$AAAAAAAA,r4
ShieldRunReady:
        rts
        nop
        else
BeginShieldSpan:
        mov.l #ActorShieldOffset,r1
        mov.l @(4,r1),r3
        add r14,r3
        mov #48,r0
        cmp/hs r0,r3
        bt ShieldSpanClearRow
        mov.l @r1,r2
        add r13,r2
        mov #64,r0
        cmp/ge r0,r2
        bt ShieldSpanClearRow
        cmp/pz r2
        bt ShieldSpanInside
        neg r2,r5
        cmp/gt r7,r5
        bf ShieldSpanLeftLength
        mov r7,r5
ShieldSpanLeftLength:
        sub r5,r7
        rts
        mov #0,r4
ShieldSpanInside:
        mov r2,r0
        and #15,r0
        mov #32,r5
        sub r0,r5
        cmp/gt r7,r5
        bf ShieldSpanLength
        mov r7,r5
ShieldSpanLength:
        sub r5,r7
        shll r0
        mov.l #ShieldShiftPowers,r1
        mov.w @(r0,r1),r1
        extu.w r1,r1
        shlr2 r2
        shlr r2
        mov #-2,r0
        and r0,r2
        shll2 r3
        shll r3
        add r2,r3
        mov r3,r0
        mov.l #ShieldAlignedMask,r4
        add r0,r4
        mov.w @r4,r0
        shll16 r0
        mov r0,r3
        mov #6,r0
        cmp/eq r0,r2
        bt ShieldSpanLastWord
        mov.w @(2,r4),r0
        extu.w r0,r0
        or r0,r3
ShieldSpanLastWord:
        mul.l r1,r3
        sts macl,r4
ShieldSpanDone:
        rts
        nop
        endc
ShieldSpanClearRow:
        mov #0,r4
        mov r7,r5
        rts
        mov #0,r7
        lits
        cnop 0,4
ActorShieldOffset: dc.l 0,0,0
