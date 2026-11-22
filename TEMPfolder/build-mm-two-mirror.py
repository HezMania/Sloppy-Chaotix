from pathlib import Path
import re
s=Path('32x/generated/object-frames.asm').read_text();empty=re.findall(r'^(ObjectModel\d+): dc.w 0,0,0,0,0,0$',s,re.M);assert len(empty)==32,len(empty)
for n in empty[1:]:s=s.replace(n+': dc.w 0,0,0,0,0,0\n','')
s=s.replace(empty[0]+': dc.w 0,0,0,0,0,0','\n'.join(n+':'for n in empty)+' dc.w 0,0,0,0,0,0');Path('TEMPfolder/mm-two-mirror-frames.asm').write_text(s)
s=Path('32x/mirrored-object.asm').read_text();a=s.index('ResolveMirroredObject:');b=s.index('        mov r4,r7',a)
head='''ResolveMirroredObject:
        mulu.w r3,r4
        sts macl,r0
        mov.w #4096,r5
        cmp/hi r5,r0
        bt MirroredObjectDone
        mov.l #MirroredObjectSource,r8
        mov.w #256,r5
        cmp/hi r5,r0
        bt MirroredLargeSelect
        mov.l @(12,r8),r5
        mov.l #MirroredObjectPixels,r1
        cmp/eq r1,r5
        bf MirroredSmallReady
        mov #0,r5
        mov.l r5,@(8,r8)
MirroredSmallReady:
        bra MirroredKeyReady
        nop
MirroredLargeSelect:
        mov.l #MirroredObjectPixels+256,r1
        mov.w #3840,r5
        cmp/hi r5,r0
        bf MirroredLargeReady
        mov.l #MirroredObjectPixels,r1
        mov #0,r5
        mov.l r5,@r8
MirroredLargeReady:
        add #8,r8
        mov.l r1,@(4,r8)
MirroredKeyReady:
        mov.l @r8,r0
        cmp/eq r9,r0
        bt MirroredObjectReady
        mov.l r9,@r8
        mov.l @(4,r8),r1
'''
s=s[:a]+head+s[b:];s=s.replace('        mov.l #MirroredObjectPixels,r9','        mov.l @(4,r8),r9').replace('MirroredObjectSource: dc.l 0','MirroredObjectSource: dc.l 0,MirroredObjectPixels,0,MirroredObjectPixels+256');Path('TEMPfolder/mm-two-mirror.asm').write_text(s)
s=Path('32x/ssz-renderer.asm').read_text().replace('        mov.l r0,@r5\n        mov r8,r11','        mov.l r0,@r5\n        mov.l r0,@(8,r5)\n        mov r8,r11');Path('TEMPfolder/mm-two-mirror-ssz.asm').write_text(s)
s=Path('32x/objects-sh2.asm').read_text().replace('        mov.l r0,@r2\n        mov r9,r7','        mov.l r0,@r2\n        mov.l r0,@(8,r2)\n        mov r9,r7').replace('include "32x/ssz-renderer.asm"','include "TEMPfolder/mm-two-mirror-ssz.asm"');Path('TEMPfolder/mm-two-mirror-objects.asm').write_text(s)
s=Path('32x/sh2.asm').read_text().replace('include "32x/generated/object-frames.asm"','include "TEMPfolder/mm-two-mirror-frames.asm"').replace('include "32x/mirrored-object.asm"','include "TEMPfolder/mm-two-mirror.asm"').replace('include "32x/objects-sh2.asm"','include "TEMPfolder/mm-two-mirror-objects.asm"');Path('TEMPfolder/mm-two-mirror-sh2.asm').write_text(s)
