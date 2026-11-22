; Source-exact Q8 raster backend for Kai field. All edge/intersection math
; remains original; output uses resident CLUT bytes and each CPU's row range.
KFO_Init:
        sts.l pr,@-r15
        bsr KF_GetState
        nop
        mov.l @(16,r0),r2
        mov.l #EggSpecial,r3
        sub r3,r2
        mov.l @(8,r0),r3
        mov.l #KFO_474C,r1
        add r2,r1
        mov.l r3,@r1
        mov.l #KFO_FillState,r1
        add r2,r1
        mov.l r3,@r1
        mov.l #KFO_ReciprocalOffset,r1
        add r2,r1
        mov.l @r1,r3
        mov.l #KFO_4748,r1
        add r2,r1
        mov.l r3,@r1
        mov.l #KFO_Viewport,r3
        add r2,r3
        mov.l #KFO_48E8,r1
        add r2,r1
        mov.l r3,@r1
        mov.l #KFO_4924,r1
        add r2,r1
        mov.l r3,@r1
        add #2,r3
        mov.l #KFO_4998,r1
        add r2,r1
        mov.l r3,@r1
        add #2,r3
        mov.l #KFO_49F4,r1
        add r2,r1
        mov.l r3,@r1
        add #2,r3
        mov.l #KFO_4A54,r1
        add r2,r1
        mov.l r3,@r1
        lds.l @r15+,pr
        rts
        nop
        lits
KFO_Draw:
        sts.l pr,@-r15
        mov.l @r13,r2
        mov.l @(48,r2),r0
        add r2,r0
        mov r8,r1
        add #1,r1
        mov.b @r1,r1
        extu.b r1,r1
        add r1,r0
        mov.b @r0,r13
        extu.b r13,r13
        mov r8,r1
        add #3,r1
        bsr KFO_4630
        nop
        lds.l @r15+,pr
        rts
        nop
        lits
        include "32x/generated/kai-original-raster.asm"
KFO_4750:
        mov.l r1,@-r15
        mov.l r10,@-r15
        mova KFO_FillState,r0
        mov.l @r0,r10
        mov r12,r1
        sub r10,r1
        shlr8 r1
        shlr r1
        mov.w #EggSplitY,r10
        cmp/hs r10,r1
        if EggMasterMode=1
        bt KFO_SkipRow
        else
        bf KFO_SkipRow
        endif
        mov.l @r15+,r10
        mov.l @r15+,r1
        shlr8 r10
        shlr8 r1
        sub r10,r1
        cmp/pz r1
        bt KFO_Forward
        add r1,r10
        neg r1,r1
KFO_Forward:
        add r12,r10
        add #1,r1
        mov r10,r0
        tst #1,r0
        bt KFO_Aligned
        mov.b r13,@r10
        add #1,r10
        dt r1
        bt KFO_RowDone
KFO_Aligned:
        mov #2,r0
        cmp/hs r0,r1
        bf KFO_LastByte
KFO_Words:
        mov.w r13,@r10
        add #2,r10
        add #-2,r1
        cmp/hs r0,r1
        bt KFO_Words
KFO_LastByte:
        tst r1,r1
        bt KFO_RowDone
        mov.b r13,@r10
KFO_RowDone:
        rts
        add r11,r12
KFO_SkipRow:
        mov.l @r15+,r10
        mov.l @r15+,r1
        rts
        add r11,r12
        cnop 0,4
KFO_FillState: dc.l 0
KFO_Viewport: dc.w 0,319,0,223
KFO_ReciprocalOffset: dc.l 0

