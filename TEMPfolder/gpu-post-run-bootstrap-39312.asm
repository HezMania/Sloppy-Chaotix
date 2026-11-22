 org $603F18C
PostRunBootstrap:
 mov.l r1,@-r15
 mov.l r2,@-r15
 mov.l r3,@-r15
 mov.l #$20000000+PostRunInstalled,r1
 mov.l @r1,r0
 tst r0,r0
 bf PostRunInstalledReady
 mov.l #$02000000+$95000,r1
 mov.l #$26000000+$3F200,r2
 mov.w #255,r3
PostRunCopy:
 mov.l @r1+,r0
 mov.l r0,@r2
 add #4,r2
 dt r3
 bf PostRunCopy
 mov.l #$20000000+PostRunInstalled,r1
 mov #1,r0
 mov.l r0,@r1
PostRunInstalledReady:
 mov.l @r15+,r3
 mov.l @r15+,r2
 mov.l @r15+,r1
 mov.l #$603F400,r0
 jmp @r0
 nop
 lits
 align 4
PostRunInstalled: dc.l 0
