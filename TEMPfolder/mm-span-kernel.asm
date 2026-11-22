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
 mov.l @(48,r6),r8
 add r0,r8
 mov r12,r0
 shll2 r0
 shll r0
 mov r0,r11
 shll2 r11
 add r11,r0
 mov r0,r11
 mova MMSpanRows,r0
 add r0,r11
 mov.l @r6,r7
 mov.l @(12,r6),r1
 mov #2,r3
 cmp/pz r1
 bt MMSpanSourceReady
 add #38,r11
 mov #-2,r3
MMSpanSourceReady:
 mov.w #512,r2
 mov.w #20,r4
 mov r8,r0
 tst #1,r0
 bf MMSpanByteRows
MMSpanWordRow:
 mov.b @r11,r0
 extu.b r0,r0
 mov r7,r9
 add r0,r9
 mov r8,r13
 add r0,r13
 mov.b @(1,r11),r0
 mov r0,r5
 tst r5,r5
 bt MMSpanWordNext
MMSpanWords:
 mov.w @r9+,r0
 mov.w r0,@r13
 mov.w @r9+,r0
 mov.w r0,@(2,r13)
 mov.w @r9+,r0
 mov.w r0,@(4,r13)
 mov.w @r9+,r0
 mov.w r0,@(6,r13)
 add #8,r13
 dt r5
 bf MMSpanWords
MMSpanWordNext:
 add r1,r7
 add r2,r8
 add r3,r11
 dt r4
 bf MMSpanWordRow
 add #4,r15
 rts
 mov #1,r0
MMSpanByteRows:
 mov.b @r11,r0
 extu.b r0,r0
 mov r7,r9
 add r0,r9
 mov r8,r13
 add r0,r13
 mov.b @(1,r11),r0
 mov r0,r5
 tst r5,r5
 bt MMSpanByteNext
MMSpanBytes:
 mov.b @r9+,r0
 mov.b r0,@r13
 mov.b @r9+,r0
 mov.b r0,@(1,r13)
 mov.b @r9+,r0
 mov.b r0,@(2,r13)
 mov.b @r9+,r0
 mov.b r0,@(3,r13)
 mov.b @r9+,r0
 mov.b r0,@(4,r13)
 mov.b @r9+,r0
 mov.b r0,@(5,r13)
 mov.b @r9+,r0
 mov.b r0,@(6,r13)
 mov.b @r9+,r0
 mov.b r0,@(7,r13)
 add #8,r13
 dt r5
 bf MMSpanBytes
MMSpanByteNext:
 add r1,r7
 add r2,r8
 add r3,r11
 dt r4
 bf MMSpanByteRows
 add #4,r15
 rts
 mov #1,r0
MMSpanFallback:
 mov #0,r12
 mov.l @r15+,r0
 jmp @r0
 nop
 lits
 cnop 0,4
MMSpanRows:
 dc.b 16,2,8,3,8,6,8,6,8,6,0,7,0,6,0,6,0,6,0,7,0,7,0,7,0,7,0,7,0,6,8,4,8,5,8,5,8,5,8,4
 dc.b 16,2,8,3,8,6,8,6,8,6,0,7,0,6,0,6,0,6,0,7,0,7,0,6,0,6,0,6,0,5,0,5,8,5,8,5,8,5,8,4
 dc.b 16,2,8,3,8,6,8,6,8,6,0,7,0,6,0,6,0,6,0,7,0,7,0,7,0,7,0,7,0,7,0,5,0,6,8,5,8,5,8,4
 dc.b 16,2,8,3,8,6,8,6,8,6,0,7,0,6,0,6,0,6,0,6,0,6,0,6,0,6,0,6,0,7,0,7,0,6,8,5,8,5,8,4
