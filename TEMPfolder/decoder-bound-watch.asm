 org $0603F400
EntryHook:
 mov.l r1,@-r15
 mov.l #$0603FC00,r0
 cmp/hs r0,r15
 bf slave_record0
 mov.l #$2603F200,r1
 bra selected0
 nop
slave_record0: mov.l #$2603F240,r1
selected0:
 mov.l r8,@r1
 mov.l r2,@(4,r1)
 mov.l r9,@(8,r1)
 mov.l r3,@(12,r1)
 mov.l r4,@(16,r1)
 sts pr,r0
 mov.l r0,@(20,r1)
 mov.l @(24,r1),r0
 add #1,r0
 mov.l r0,@(24,r1)
 mov.l @r15+,r1
 mov r8,r11
 mov r9,r7
 cmp/pz r7
 bt positive_source
 mov.l #$00FFFFFF,r0
 and r0,r7
 mov.l #$06000000,r0
 or r0,r7
positive_source:
 mov.l #$6038110,r0
 jmp @r0
 nop
 lits
RLEHook:
 mov.l r1,@-r15
 mov.l #$0603FC00,r0
 cmp/hs r0,r15
 bf slave_record1
 mov.l #$2603F200,r1
 bra selected1
 nop
slave_record1: mov.l #$2603F240,r1
selected1:
 cmp/pz r2
 bf bad_rle
 mov.l @r15+,r1
 tst r2,r2
 bf repeat_rle
 tst r12,r12
 bt decoded
 mulu.w r3,r4
 sts macl,r2
 mov.l #$603817A,r0
 jmp @r0
 nop
repeat_rle: mov.l #$6038142,r0
 jmp @r0
 nop
decoded: mov.l #$60381A2,r0
 jmp @r0
 nop
bad_rle: mov #1,r0
 bra fail
 nop
 lits
ExpandHook:
 mov.l r1,@-r15
 mov.l #$0603FC00,r0
 cmp/hs r0,r15
 bf slave_record2
 mov.l #$2603F200,r1
 bra selected2
 nop
slave_record2: mov.l #$2603F240,r1
selected2:
 tst r12,r12
 bt bad_palette
 tst r2,r2
 bt bad_palette
 mov.l @r1,r0
 cmp/hi r0,r10
 bf bad_palette
 mov.l @(4,r1),r0
 add r8,r0
 cmp/hi r0,r10
 bt bad_palette
 mov.l @r15+,r1
 add #-1,r11
 mov.b @r11,r0
 extu.b r0,r5
 and #15,r0
 mov.b @(r0,r12),r0
 add #-1,r10
 mov.b r0,@r10
 mov.l #$6038192,r0
 jmp @r0
 nop
bad_palette: mov #2,r0
fail:
 mov.l r0,@(28,r1)
 mov.l r10,@(32,r1)
 mov.l r11,@(36,r1)
 mov.l r12,@(40,r1)
 mov.l r2,@(44,r1)
park:
 mov.l #$20004028,r0
 mov.w @r0,r0
 mov.l #$2000402C,r0
 mov.w @r0,r0
 bra park
 nop
 lits
