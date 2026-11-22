from pathlib import Path
p=Path('32x/wall-masks.asm');s=p.read_text();needle='''        cmp/eq #3,r0
        mov #1,r7
        bt CollectAAWalls
        bra CollectWallsDone
        nop''';new='''        cmp/eq #3,r0
        mov #1,r7
        bt CollectAAWalls
        cmp/eq #6,r0
        bf CollectWallsDone
        bra CollectCTTZWalls
        nop''';assert needle in s;s=s.replace(needle,new)
code='''; Four padded 128x64 masks retain every pixel of CTTZ's 138x105 arch.
CollectCTTZWalls:
        mov.l #$20000000+BBZWallEntries,r5
        mov.l #$20000000+ObjectFrameCount,r0
        mov.l @r0,r4
        mov.l #$20000000+ObjectFrame,r3
        tst r4,r4
        bt CollectCTTZDone
CollectCTTZNext:
        mov.w @(4,r3),r0
        mov.w #$C4FF,r2
        and r2,r0
        mov.w #$8400,r2
        cmp/eq r2,r0
        bf CollectCTTZSkip
        mov.l @r1,r0
        mov #124,r2
        cmp/hi r2,r0
        bt CollectCTTZSkip
        mov.w @r3,r2
        add #-68,r2
        mov.w @(2,r3),r7
        add #-51,r7
'''
for tx,ty,offset in((0,0,0),(128,0,1024),(0,64,2048),(128,64,3072)):
 code+='        mov r2,r0\n'
 for i in range(tx//64):code+='        add #64,r0\n'
 code+='        mov.w r0,@r5\n        mov r7,r0\n'
 if ty:code+='        add #64,r0\n'
 code+='        mov.w r0,@(2,r5)\n'+(f'        mov.w #{offset},r0\n'if offset else'        mov #0,r0\n')+'        mov.w r0,@(4,r5)\n        add #6,r5\n'
code+='''        mov.l @r1,r0
        add #4,r0
        mov.l r0,@r1
CollectCTTZSkip:
        add #6,r3
        dt r4
        bf CollectCTTZNext
CollectCTTZDone:
        bra CollectWallsDone
        nop
        lits

'''
needle='WallMaskBase: dc.l BBZWallMasks\n';assert needle in s;s=s.replace(needle,code+needle);p.write_bytes(s.encode('ascii'))
