from pathlib import Path
p=Path('32x/ssz-renderer.asm');s=p.read_text();a=s.index('        mov.l #StageMaskSpace,r8',s.index('SSZDecodePose:'));b=s.index('        mov.l #MirroredObjectSource,r5',a)
s=s[:a]+'''        mov.l #SSZCachedCount,r5
        mov.l @r5,r10
        mov.l #SSZCachedSources,r5
        tst r10,r10
        bt SSZCacheMiss
SSZCacheSearch:
        mov.l @r5,r0
        cmp/eq r9,r0
        bt SSZCacheFound
        add #8,r5
        dt r10
        bf SSZCacheSearch
SSZCacheMiss:
        mov.l #SSZCachedEnd,r5
        mov.l @r5,r8
        mov r8,r0
        add r2,r0
        mov.w #22528,r10
        cmp/hi r10,r0
        bt SSZCacheReset
        mov.l #SSZCachedCount,r5
        mov.l @r5,r10
        mov #32,r0
        cmp/hs r0,r10
        bf SSZCacheAllocate
SSZCacheReset:
        mov #0,r8
        mov #0,r10
SSZCacheAllocate:
        mov.l #SSZCachedCount,r5
        mov r10,r0
        add #1,r0
        mov.l r0,@r5
        shll2 r10
        shll r10
        mov.l #SSZCachedSources,r5
        add r10,r5
        mov.l r9,@r5
        mov.l #StageMaskSpace,r0
        add r8,r0
        mov.l r0,@(4,r5)
        add r2,r8
        mov.l #SSZCachedEnd,r5
        mov.l r8,@r5
        mov r0,r8
''' + s[b:]
a=s.index('SSZCacheHit:');b=s.index('SSZVerticalDescriptor:',a)
s=s[:a]+'''SSZCacheHit:
        mov r8,r9
        rts
        nop
SSZCacheFound:
        mov.l @(4,r5),r9
        rts
        nop
        lits
SSZCachedCount: dc.l 0
SSZCachedEnd: dc.l 0
SSZCachedSources: dcb.l 64,0
''' +s[b:]
s=s.replace('; Its ordinary 32X sprites are in front of the native terrain, so the inactive\n; 22,528-byte native-mask bank becomes a 6K small + 16K large pose cache.','; Its ordinary 32X sprites are in front of native terrain, so the inactive\n; 22,528-byte native-mask bank is a packed multi-pose cache. A full cache wraps\n; as a unit; up to 32 immutable decoded sources coexist without size-class thrash.')
p.write_text(s)
p=Path('32x/object-bank.asm');s=p.read_text();s=s.replace('        mov.l #SSZCachedSources,r1\n        mov.l r0,@r1\n        mov.l r0,@(4,r1)','        mov #0,r0\n        mov.l #SSZCachedCount,r1\n        mov.l r0,@r1\n        mov.l #SSZCachedEnd,r1\n        mov.l r0,@r1');p.write_text(s)
