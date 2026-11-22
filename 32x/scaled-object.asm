; Chaotix's tall door uses every inverse-scale step, without duplicate artwork.
; r0 = native opening phase 0..192. The object worker owns these variables.
ConfigureTallDoor:
        mov.w #256,r1
        sub r0,r1
        mov.l #TallScaleX,r2
        mov.l r1,@r2
        shll2 r0
        mov.w #256,r3
        add r0,r3
        mov.l #TallScaleY,r2
        mov.l r3,@r2
        mov.l #8192,r2
        mov #0,r4
TallWidthDivide:
        sub r1,r2
        add #1,r4
        cmp/hs r1,r2
        bt TallWidthDivide
        mov.l #TallWidth,r2
        mov.l r4,@r2
        mov.l #32768,r2
        mov #0,r4
TallHeightDivide:
        sub r3,r2
        add #1,r4
        cmp/hs r3,r2
        bt TallHeightDivide
        mov.l #TallHeight,r2
        mov.l r4,@r2
        rts
        nop
        lits

; r7 destination width, r6 object work, r11 returned source row.
ObjectScaleDoorRow:
        mov.l @r6,r0
        shlr8 r0
        shll2 r0
        shll2 r0
        shll r0
        mov.l #TallPixels,r1
        mov.l @r1,r11
        add r0,r11
        mov.l #TallScaleX,r1
        mov.l @r1,r2
        mov.w #256,r0
        cmp/eq r2,r0
        bt TallRowReady
        mov.l #TallRowScratch,r8
        mov #64,r0
        cmp/eq r2,r0
        bt TallFourfold
        mov #0,r4
        mov r7,r3
TallSamplePixel:
        mov r4,r0
        shlr8 r0
        mov.b @(r0,r11),r0
        mov.b r0,@r8
        add #1,r8
        add r2,r4
        dt r3
        bf TallSamplePixel
        bra TallSampleReady
        nop
TallFourfold:
        mov #32,r3
TallRepeatFour:
        mov.b @r11+,r0
        extu.b r0,r0
        mov r0,r1
        shll8 r0
        or r1,r0
        mov r0,r1
        shll16 r0
        or r1,r0
        mov.l r0,@r8
        add #4,r8
        dt r3
        bf TallRepeatFour
TallSampleReady:
        mov.l #TallRowScratch,r11
TallRowReady:
        rts
        nop
        lits
TallScaleX: dc.l 256
TallScaleY: dc.l 256
TallWidth: dc.l 32
TallHeight: dc.l 128
TallPixels: dc.l 0
TallRowScratch: dcb.b 128,0
        cnop 0,4
