 org 0
 mov.l r8,@-r15
 mov.l r9,@-r15
 mov.l r10,@-r15
 mov.l r11,@-r15
 mov.l @(20,r6),r1
 mov.l #637717912,r0
 mov.l @r0,r3
 mov.l @r3,r0
 tst r0,r0
 bt RectNew
 mov r1,r0
 add #-12,r0
 mov.l @(8,r0),r10
 mov r10,r8
 shlr16 r8
 extu.w r10,r9
 mulu.w r8,r9
 sts macl,r10
 mulu.w r4,r7
 sts macl,r3
 add r3,r10
 mov.l @r0,r11
 add r11,r8
 mov r2,r3
 add r4,r3
 cmp/gt r8,r3
 bf RectRightReady
 mov r3,r8
RectRightReady:
 cmp/gt r2,r11
 bf RectLeftReady
 mov r2,r11
RectLeftReady:
 sub r11,r8
 mov.l @(4,r0),r3
 add r3,r9
 mov r5,r0
 add r7,r0
 cmp/gt r9,r0
 bf RectBottomReady
 mov r0,r9
RectBottomReady:
 cmp/gt r5,r3
 bf RectTopReady
 mov r5,r3
RectTopReady:
 sub r3,r9
 mulu.w r8,r9
 sts macl,r0
 cmp/hi r10,r0
 bt RectNew
 mov r11,r2
 mov r3,r5
 mov r8,r4
 mov r9,r7
 add #-12,r1
 mov.l r2,@r1
 mov.l r5,@(4,r1)
 shll16 r4
 or r7,r4
 mov.l r4,@(8,r1)
 bra RectDone
 nop
RectNew:
 mov.l r2,@r1
 mov.l r5,@(4,r1)
 shll16 r4
 or r7,r4
 mov.l r4,@(8,r1)
 add #12,r1
 mov.l r1,@(20,r6)
 mov.l #637717912,r1
 mov.l @r1,r1
 mov.l @r1,r0
 add #1,r0
 mov.l r0,@r1
RectDone:
 mov.l @r15+,r11
 mov.l @r15+,r10
 mov.l @r15+,r9
 mov.l @r15+,r8
 rts
 mov #0,r0
 lits
