 org $0603F600
 mov.l #$2186598,r9
 mov.l #$6011CE0,r8
 mov.l #22528,r2
 mov r2,r3
 mov #7,r4
 mov.l #$6038100,r0
 jsr @r0
 nop
 mov.l #$2603F200,r1
 mov.l #$13572468,r0
 mov.l r0,@r1
 master_park:
 mov.l #$20004028,r1
 mov.w @r1,r0
 mov.l #$2000402C,r1
 mov.w @r1,r0
 bra master_park
 nop
 lits
 org $0603F7C0
 slave_park:
 mov.l #$20004028,r1
 mov.w @r1,r0
 mov.l #$2000402C,r1
 mov.w @r1,r0
 bra slave_park
 nop
 lits
