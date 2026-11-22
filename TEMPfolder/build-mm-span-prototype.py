from pathlib import Path
import json
s='        org 0\n'
for i in range(4):s+=f'MMSpanEntry{i}:\n        bra MMSpanDraw\n        mov #{i},r12\n'
s+='''MMSpanDraw:
 mov.l r0,@-r15
 mov.l @(28,r6),r0
 tst #1,r0
 bf MMSpanFallback
 mov.l @(16,r6),r13
 cmp/pz r13
 bf MMSpanFallback
 cmp/pz r14
 bf MMSpanFallback
 mov.w #264,r0
 cmp/gt r0,r13
 bt MMSpanFallback
 mov.w #204,r0
 cmp/gt r0,r14
 bt MMSpanFallback
 mov r14,r0
 shll8 r0
 shll r0
 add r13,r0
 mov.l @(48,r6),r8
 add r0,r8
 mov r12,r0
 shll2 r0
 mov r0,r11
 shll r0
 shll2 r11
 add r11,r0
 shll r0
 mov r0,r11
 mova MMSpanRows,r0
 add r0,r11
 mov.l @r6,r7
 mov.l @(12,r6),r1
 mov #2,r3
 cmp/pz r1
 bt MMSpanSourceReady
 add #38,r11
 mov #-2,r3
MMSpanSourceReady:
 mov.w #512,r2
 mov.w #20,r4
 mov r8,r0
 tst #1,r0
 bf MMSpanByteRows
MMSpanWordRow:
 mov.b @r11,r0
 extu.b r0,r0
 mov r7,r9
 add r0,r9
 mov r8,r13
 add r0,r13
 mov.b @(1,r11),r0
 mov r0,r5
 tst r5,r5
 bt MMSpanWordNext
MMSpanWords:
'''
for i in range(4):s+=' mov.w @r9+,r0\n mov.w r0,'+('@r13'if i==0 else f'@({i*2},r13)')+'\n'
s+=''' add #8,r13
 dt r5
 bf MMSpanWords
MMSpanWordNext:
 add r1,r7
 add r2,r8
 add r3,r11
 dt r4
 bf MMSpanWordRow
 add #4,r15
 rts
 mov #1,r0
MMSpanByteRows:
 mov.b @r11,r0
 extu.b r0,r0
 mov r7,r9
 add r0,r9
 mov r8,r13
 add r0,r13
 mov.b @(1,r11),r0
 mov r0,r5
 tst r5,r5
 bt MMSpanByteNext
MMSpanBytes:
'''
for i in range(8):s+=' mov.b @r9+,r0\n mov.b r0,'+('@r13'if i==0 else f'@({i},r13)')+'\n'
s+=''' add #8,r13
 dt r5
 bf MMSpanBytes
MMSpanByteNext:
 add r1,r7
 add r2,r8
 add r3,r11
 dt r4
 bf MMSpanByteRows
 add #4,r15
 rts
 mov #1,r0
MMSpanFallback:
 mov #0,r12
 mov.l @r15+,r0
 jmp @r0
 nop
 lits
 cnop 0,4
MMSpanRows:
'''
b=json.loads(Path('artunc/MM Chaotix/Source.json').read_text())['source']['banks']['50']
for f in range(4):
 p=bytes.fromhex(b[f]['pixels']);data=[]
 for y in range(20):
  ink=[x for x in range(56)if p[y*56+x]]
  left=min(ink)//8*8 if ink else 0;right=(max(ink)+8)//8*8 if ink else 0;data.extend((left,(right-left)//8))
 s+=' dc.b '+','.join(map(str,data))+'\n'
Path('TEMPfolder/mm-span-kernel.asm').write_text(s)
s=Path('32x/object-unmasked.asm').read_text().replace('DrawUnmaskedObject:\n        bra UnmaskedBegin\n        nop','DrawUnmaskedObject:\n        cmp/pz r12\n        bt UnmaskedBegin\n        mov.l #BGTexture+$8000,r5\n        add r5,r12\n        jmp @r12\n        add #24,r0');Path('TEMPfolder/mm-span-unmasked.asm').write_text(s)
s=Path('32x/ssz-renderer.asm').read_text().replace('        mov #0,r12\n        bt SSZPrimitiveReady','        mov.w @(14,r2),r12\n        bt SSZPrimitiveReady').replace('        mov.l r3,@(4,r6)\n        mov.l r4,@(8,r6)\n        lds.l @r15+,pr\n        rts\n        nop','        mov.l r3,@(4,r6)\n        lds.l @r15+,pr\n        rts\n        mov.l r4,@(8,r6)');Path('TEMPfolder/mm-span-ssz.asm').write_text(s)
s=Path('32x/objects-sh2.asm').read_text().replace('        mov.l #ObjectFrameOrigin,r1\n        mov.l r0,@r1','        mov.l #ObjectFrameOrigin,r1\n        mov.l r0,@r1\n        mov.l r0,@(48,r6)').replace('        tst r0,r0\n        bf ObjectMirrorReady','        tst #3,r0\n        bf ObjectMirrorReady');Path('TEMPfolder/mm-span-objects.asm').write_text(s)
s=Path('32x/sh2.asm').read_text()
for a,b in(('object-unmasked','mm-span-unmasked'),('ssz-renderer','mm-span-ssz'),('objects-sh2','mm-span-objects')):s=s.replace(f'include "32x/{a}.asm"',f'include "TEMPfolder/{b}.asm"')
Path('TEMPfolder/mm-span-sh2.asm').write_text(s)
