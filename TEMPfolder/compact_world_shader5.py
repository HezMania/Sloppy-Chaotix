from pathlib import Path
def edit(name,old,new):
 p=Path(name);s=p.read_text();assert old in s,(name,old[:60]);p.write_text(s.replace(old,new,1))
edit('32x/object-bank.asm','''        mov.l #UpdateBBZTimePalette,r0
        jsr @r0
        nop''','''        bsr UpdateBBZTimePalette
        nop''')
edit('32x/object-bank.asm','''        mov.l #SSZCacheTailOffset,r1
        mov.l r0,@r1
        mov.l #22528+64576,r1
        sub r0,r1
        mov.l #SSZCacheCapacity,r0
        mov.l r1,@r0''','''        mov.l #SSZCacheTailOffset,r2
        mov.l r0,@r2
        mov.l #22528+64576,r1
        sub r0,r1
        mov.l r1,@(4,r2) ; Adjacent SSZCacheCapacity, same resident range.''')
edit('32x/object-bank.asm','''        mov.l r4,@r0
        mov.l #BBZLiftPaletteState,r0
        mov.l r4,@r0''','''        mov.l r4,@r0
        mov.l r4,@(4,r0) ; Adjacent BBZLiftPaletteState.''')
edit('32x/object-bank.asm','BBZTimePaletteState: dc.l -1','BBZTimePaletteState: dc.l -1\nBBZLiftPaletteState: dc.l -1')
edit('32x/lift-palette.asm','BBZLiftPaletteState: dc.l -1','; BBZLiftPaletteState is adjacent to BBZTimePaletteState in object-bank.asm.')
edit('32x/ssz-renderer.asm','''        mov r0,r3
        shll2 r0
        shll2 r0
        shll2 r0
        shll r0
        shll2 r3
        shll2 r3
        shll2 r3
        add r3,r0''','''        mov r0,r3
        shll r0
        add r3,r0
        shll2 r0
        shll2 r0
        shll2 r0 ; Exact palette stride192 =3*64.''')
edit('32x/object-bank.asm','''        mov.b @(r0,r1),r0
        shll2 r0
        shll2 r0
        shll2 r0
        shll r0''','''        mov.b @(r0,r1),r0
        shll8 r0
        shlr r0 ; IDs0..5, exact128-byte palette stride.''')
edit('32x/object-buckets.asm','''        mov #3,r3
        cmp/eq r3,r2
        bt ObjectBucketMesh
        mov #6,r3''','''        mov #3,r3
        cmp/eq r3,r2
        bt ObjectBucketMesh
        mov #8,r3
        cmp/eq r3,r2
        bt ObjectBucketWorld
        mov #6,r3''')
edit('32x/object-buckets.asm','ObjectBucketSprite:\n','''ObjectBucketWorld:
        extu.b r0,r3
        mov #-86,r2
        extu.b r2,r2 ; First World overlay selector170.
        cmp/hs r2,r3
        bt ObjectBucketSprite
        shlr8 r0
        shlr r0
        and #28,r0 ; Thumbnail views retain native priority in the back pass.
        bra ObjectBucketInsert
        nop
ObjectBucketSprite:
''')
