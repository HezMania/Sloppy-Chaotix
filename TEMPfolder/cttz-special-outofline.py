from pathlib import Path
p=Path('32x/objects-sh2.asm');s=p.read_text();s=s.replace('''        tst r2,r0
        bf ObjectSpriteRecord
        bra ObjectRopeRecord
        nop
ObjectCheckAAMesh:''','''        tst r2,r0
        bt ObjectRopeRecord
        bra ObjectCTTZSpecialRecord
        nop
ObjectCheckAAMesh:''')
a=s.index('ObjectResidentModel:\n');b=s.index('        and #255,r0\n',a);s=s[:a]+'ObjectResidentModel:\n'+s[b:]
code='''; CTTZ uses a bank-local renderer/descriptor selector for exact source scales.
; This path is reached only by namespace C400 in resident bank6; legacy bitmap
; dispatch does not acquire per-object scale comparisons.
ObjectCTTZSpecialRecord:
        mov.l #$20000000+PackedFrame,r3
        mov.w @r1,r2
        mov.w @(12,r3),r0
        mov.w #$3FFF,r4
        and r4,r0
        sub r0,r2
        mov.l r2,@(40,r6)
        mov.w @(2,r1),r0
        mov r0,r2
        mov.w @(14,r3),r0
        mov.w #$FFF,r4
        and r4,r0
        sub r0,r2
        mov.l r2,@(44,r6)
        mov.w @(4,r1),r0
        mov r0,r2
        shlr8 r2
        mov #3,r3
        and r3,r2
        mov.l r2,@(28,r6)
        mov.w #$400,r2
        mov.l r2,@(24,r6)
        mov.l #BGTexture,r2
        mov.l @(36,r2),r7
        add r2,r7
        mov.l #ObjectFrameOrigin,r3
        mov.l @r3,r3
        mov.l #$20000000+ObjectRectCountPointer,r4
        mov.l @r4,r4
        jsr @r7
        nop
        tst r1,r1
        bt ObjectCTTZSpecialDone
        bra ObjectResolvedModel
        nop
ObjectCTTZSpecialDone:
        bra ObjectAdvance
        nop
        lits

'''
needle='ObjectRecordRect:\n';assert s.count(needle)==1;s=s.replace(needle,code+needle);p.write_bytes(s.encode('ascii'))
