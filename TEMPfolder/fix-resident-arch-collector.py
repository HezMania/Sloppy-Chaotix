from pathlib import Path
p=Path('32x/wall-masks.asm');s=p.read_text();a=s.index('CollectWallNext:');b=s.index('CollectWallsDone:',a)
s=s[:a]+'''CollectWallNext:
        mov.w @(4,r3),r0
        cmp/pz r0
        bf CollectWallSkip
        and #255,r0
        add #-93,r0
        mov #1,r2
        cmp/hi r2,r0
        bt CollectWallSkip
        shll8 r0
        shll2 r0
        mov.w r0,@(4,r5)
        mov.w @r3,r0
        add #-64,r0
        mov.w r0,@r5
        mov.w @(2,r3),r0
        add #-32,r0
        mov.w r0,@(2,r5)
        add #6,r5
        mov.l @r1,r0
        add #1,r0
        mov.l r0,@r1
CollectWallSkip:
        add #6,r3
        dt r4
        bf CollectWallNext
''' +s[b:]
a=s.index('CollectAAWallNext:');b=s.index('CollectAAWallSkip:',a)
s=s[:a]+'''CollectAAWallNext:
        mov.w @(4,r3),r0
        mov.w #$C4FF,r2
        and r2,r0
        mov.w #$8400,r2
        cmp/eq r2,r0
        bf CollectAAWallSkip
        mov.w @r3,r0
        add #-64,r0
        mov.w r0,@r5
        mov.w @(2,r3),r0
        mov #2,r2
        cmp/eq r2,r7
        bf CollectArchTopReady
        add #-32,r0
CollectArchTopReady:
        add #-32,r0
        mov.w r0,@(2,r5)
        mov #0,r0
        mov.w r0,@(4,r5)
        add #6,r5
        mov.l @r1,r0
        add #1,r0
        mov.l r0,@r1
        mov #2,r2
        cmp/eq r2,r7
        bf CollectAAWallSkip
        mov.w @r3,r0
        add #-64,r0
        mov.w r0,@r5
        mov.w @(2,r3),r0
        mov.w r0,@(2,r5)
        mov.w #1024,r0
        mov.w r0,@(4,r5)
        add #6,r5
        mov.l @r1,r0
        add #1,r0
        mov.l r0,@r1
''' +s[b:];p.write_text(s)
