from pathlib import Path
p=Path('32x/ssz-renderer.asm');s=p.read_text();needle='''        mov.b @r7+,r0
        tst r0,r0
        bt SSZRLEToken''';new='''        mov.b @r7+,r0
        cmp/eq #3,r0
        bf SSZLegacyCodec
        mov.l #BGTexture,r5
        mov.l @(52,r5),r0
        add r5,r0
        jmp @r0
        nop
SSZLegacyCodec:
        tst r0,r0
        bt SSZRLEToken''';assert s.count(needle)==1;s=s.replace(needle,new);p.write_bytes(s.encode('ascii'))
p=Path('32x/objects-sh2.asm');s=p.read_text();needle='''        mov.l #ObjectArtBank,r2
        mov.l @r2,r0
        cmp/eq #3,r0
        bf ObjectRopeRecord''';new='''        mov.l #ObjectArtBank,r2
        mov.l @r2,r0
        cmp/eq #6,r0
        bf ObjectCheckAAMesh
        mov.w @(4,r1),r0
        mov.w #$400,r2
        tst r2,r0
        bf ObjectSpriteRecord
        bra ObjectRopeRecord
        nop
ObjectCheckAAMesh:
        cmp/eq #3,r0
        bf ObjectRopeRecord''';assert needle in s;s=s.replace(needle,new)
needle='''ObjectResidentModel:
        and #255,r0
        mov.l #BGTexture,r1''';new='''ObjectResidentModel:
        mov.w #$4000,r3
        tst r3,r0
        bt ObjectOrdinaryResidentModel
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
        bt ObjectAdvance
        bra ObjectResolvedModel
        nop
ObjectOrdinaryResidentModel:
        and #255,r0
        mov.l #BGTexture,r1''';assert needle in s;s=s.replace(needle,new);p.write_bytes(s.encode('ascii'))
