 org $06004050
BD_Test:
 mov.l r14,@-r15
 sts.l pr,@-r15
 add #7,r14
 mov.l #$0600328C,r5
 mov.l #$12345678,r0
 jsr @r5
 nop
 mov.l #$0603E200,r1
 mov.l #$0603E000,r0
 mov.l r0,@(4,r1)
 mova BD_TestShuffle,r0
 mov.l r0,@(20,r1)
 mov.l #$12345678,r0
 bsr BD_Init
 nop
 mov.l #$06003868,r1
 mov.l #$0603E800,r2
 mov #56,r3
BD_GoldCopy:
 mov.l @r1+,r0
 mov.l r0,@r2
 add #4,r2
 dt r3
 bf BD_GoldCopy
 mov.l #$0603E000,r1
 mov.l #$0603E900,r2
 mov #56,r3
BD_NativeCopy:
 mov.l @r1+,r0
 mov.l r0,@r2
 add #4,r2
 dt r3
 bf BD_NativeCopy
 mov.l #$0603E100,r10
 mov.l #$0603E180,r11
 mov #32,r12
BD_TestRandom:
 mov.l #$06003304,r5
 jsr @r5
 nop
 mov.l r0,@r10
 add #4,r10
 mov.l #$0603E000,r1
 bsr BD_Random
 nop
 mov.l r0,@r11
 add #4,r11
 dt r12
 bf BD_TestRandom
 lds.l @r15+,pr
 rts
 mov.l @r15+,r14
 lits
 include "32x/boss-dissolve-kernel.asm"
 cnop 0,4
BD_TestShuffle: incbin "TEMPfolder/dissolve-shuffle.bin"

