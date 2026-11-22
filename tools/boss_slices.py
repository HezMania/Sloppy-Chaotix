"""Retain a full source canvas's exact inverse-Q8 sampling across slices."""
def specialize_slices(text,report):
 source=report['slice_source'];models=source['models'];height=source['height'];whole=source['original_height'];y=source['original_y']
 offsets=[255]*report['model_count']
 for n,model in enumerate(models):offsets[model]=n*height
 text=text.replace('KState: dcb.l 16,0','KState: dcb.l 17,0')
 anchor='        mov r5,r0\n        and #127,r0\n        shll2 r0'
 text=text.replace(anchor,f'''        mov r5,r0
        and #127,r0
        mov.l @(56,r14),r1
        mov.l #BossSliceOffsets,r3
        add r1,r3
        mov.b @(r0,r3),r0
        extu.b r0,r0
        mov.w #255,r1
        cmp/eq r1,r0
        bf BossSliceFound
        mov #0,r3
        bra BossSliceStore
        nop
BossSliceFound:
        mov r0,r3
        mov.l @(60,r14),r0
        tst #2,r0
        bt BossSliceForward
        mov.w #{whole-height},r0
        sub r3,r0
        mov r0,r3
BossSliceForward:
        add #1,r3
BossSliceStore:
        mov r14,r1
        add #64,r1
        mov.l r3,@r1
'''+anchor)
 text=text.replace('        mov.l @(44,r6),r1\n        add r1,r0\n        mov.l r0,@(20,r14)', '''        mov r14,r1
        add #64,r1
        mov.l @r1,r3
        tst r3,r3
        bt BossSliceAnchorReady
        bsr BossSlicePhase
        nop
BossSliceAnchorReady:
        mov.l @(44,r6),r1
        add r1,r0
        mov.l r0,@(20,r14)''')
 text=text.replace('        sts macl,r1\n        shlr8 r1\n        mov.l @(60,r14),r0', '''        sts macl,r1
        mov r14,r0
        add #64,r0
        mov.l @r0,r0
        add r0,r1
        shlr8 r1
        mov.l @(40,r14),r0
        cmp/ge r0,r1
        bf BossSliceRowValid
        bra EggScaledNextRow
        nop
BossSliceRowValid:
        mov.l @(60,r14),r0''')
 helper=f'''
BossSlicePhase:
        sts.l pr,@-r15
        mov r3,r0
        add #-1,r0
        shll8 r0
        mov.l r0,@-r15
        add r2,r0
        add #-1,r0
        bsr EggDivide
        nop
        mov r0,r1
        muls.w r2,r1
        sts macl,r1
        mov.l @r15+,r3
        sub r3,r1
        mov r14,r3
        add #64,r3
        mov.l r1,@r3
        mov.l r0,@-r15
        mov.l @(60,r14),r0
        tst #2,r0
        bt BossSliceWholeForward
        mov.w #{-y-whole},r0
        bra BossSliceWholeAnchor
        nop
BossSliceWholeForward:
        mov.w #{y},r0
BossSliceWholeAnchor:
        shll8 r0
        bsr EggDivide
        nop
        mov.l @r15+,r1
        add r1,r0
        lds.l @r15+,pr
        rts
        nop
        lits
BossSliceOffsets:
        dc.b {','.join(str(v)for v in offsets)}
        cnop 0,4
EggBankOffset:'''
 return text.replace('EggBankOffset:',helper)
