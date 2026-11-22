"""Emit fixed-shift SH2 row unpackers; padded 8-pixel groups fit 256B scratch.

Source widths are <=252 and streams have four safe trailing bytes. Final
group padding is never sampled; only the original source width is rendered.
"""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def shifts(lines,reg,n,left=False):
 while n>=2:lines.append(f'        sh{"ll"if left else"lr"}2 {reg}');n-=2
 if n:lines.append(f'        sh{"ll"if left else"lr"} {reg}')

def build(modes=range(8)):
 modes=set(modes);assert modes<=set(range(8))
 regs=(1,2,3,4,6,7,8,9,10,12,13)
 a=['; One immutable unpacker, two CPU-private row buffers.','BossDecodeIndexedRow:','        sts.l pr,@-r15','        bsr BossRowPointer','        nop','        mov r0,r11','        if EggMasterMode=0','        bra BossRowSharedDecode','        nop','        else','        mova BossSharedRowDecodeOffset,r0','        mov.l @r0,r0','        jmp @r0','        nop','        endc','        if EggMasterMode=0','BossRowSharedDecode:','        mov.l r11,@-r15']
 a +=[f'        mov.l r{r},@-r15'for r in regs]
 a +=['        shll r2','        mov r2,r0','        mov.w @(r0,r1),r0','        extu.w r0,r0','        add r1,r0','        mov.b @r0+,r12','        mov.b @r0+,r5','        extu.b r5,r5','        mov r0,r9','        add r5,r0','        mov r0,r10','        mov r3,r13','        mov r12,r0']
 a +=['        mov r0,r8','        shll2 r8','        mova BossRowDispatch,r0','        mov r0,r5','        mov r8,r0','        mov.l @(r0,r5),r0','        add r5,r0','        jmp @r0','        nop','        cnop 0,4','BossRowDispatch:']
 a +=[f'        dc.l '+(f'BossRowBits{b}'if b in modes else'BossRowBadMode')+'-BossRowDispatch'for b in range(8)]
 a +=['BossRowBits0:','        mov.b @r9,r0','BossRowConstant:','        mov.b r0,@r11','        add #1,r11','        dt r13','        bf BossRowConstant','        bra BossRowReturn','        nop','        lits']
 for b in range(1,6):
  if b not in modes:continue
  a +=[f'BossRowBits{b}:']
  for n in range(b):a +=[f'        mov.b @r10+,r{n+1}',f'        extu.b r{n+1},r{n+1}']
  for x in range(8):
   bit=x*b;p=bit//8;right=8-bit%8-b
   a +=[f'        mov r{p+1},r0']
   if right>=0:shifts(a,'r0',right)
   else:
    shifts(a,'r0',-right,True);a +=[f'        mov r{p+2},r8'];shifts(a,'r8',8+right);a +=['        or r8,r0']
   a +=[f'        and #{(1<<b)-1},r0','        mov.b @(r0,r9),r0','        mov.b r0,@r11','        add #1,r11']
  a +=['        add #-8,r13','        cmp/pl r13',f'        bt BossRowBits{b}',f'BossRowBits{b}Done:','        bra BossRowReturn','        nop','        lits']
 a +=['BossRowBadMode:','        mov #0,r0','        bra BossRowConstant','        nop','        lits']
 a +=['BossRowBits7:',
       '        mov r9,r10','        mov r9,r0','        add #-1,r0',
       '        mov.b @r0,r6','        extu.b r6,r6','        shll r6',
       '        add #3,r6','        mov #-4,r0','        and r0,r6',
       '        mov r1,r9','        add r6,r9',
       'BossRowWord:', '        mov.b @r10+,r0','        extu.b r0,r0',
       '        mov.w #255,r6','        cmp/eq r6,r0','        bt BossRowWordLiteral',
       '        shll2 r0','        mov.l @(r0,r9),r6',
       '        bra BossRowWordStore','        nop',
       'BossRowWordLiteral:','        mov.b @r10+,r6','        extu.b r6,r6']
 for _ in range(3):
  a +=['        shll8 r6','        mov.b @r10+,r0','        extu.b r0,r0','        or r0,r6']
 a +=['BossRowWordStore:','        mov.l r6,@r11','        add #4,r11',
       '        add #-4,r13','        cmp/pl r13','        bt BossRowWord',
       '        bra BossRowReturn','        nop','        lits']
 a +=['BossRowBits6:',
       '        mov.b @r10+,r0','        extu.b r0,r0','        mov r0,r6',
       '        and #31,r0','        mov.b @(r0,r9),r0',
       '        shlr2 r6','        shlr2 r6','        shlr r6','        add #1,r6',
       '        mov #8,r8','        cmp/eq r8,r6','        bf BossRowRunReady',
       '        mov.b @r10+,r6','        extu.b r6,r6',
       'BossRowRunReady:','        sub r6,r13',
       'BossRowRunFill:','        mov.b r0,@r11','        add #1,r11',
       '        dt r6','        bf BossRowRunFill',
       '        cmp/pl r13','        bt BossRowBits6',
       'BossRowReturn:']
 a +=[f'        mov.l @r15+,r{r}'for r in reversed(regs)]
 a +=['        mov.l @r15+,r11','        lds.l @r15+,pr','        rts','        nop','        endc','        lits','        cnop 0,4','BossSharedRowDecodeOffset: dc.l 0','BossRowPointer:','        mova BossRowScratch,r0','        rts','        nop','        cnop 0,4','BossRowScratch: dcb.b 256,0']
 (ROOT/'32x/generated/boss-row-decoder.asm').write_text('\n'.join(a)+'\n')

if __name__=='__main__':build()
