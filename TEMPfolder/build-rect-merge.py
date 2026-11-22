from pathlib import Path
import struct,subprocess,re
R=Path.cwd();base=bytearray(Path('TEMPfolder/mm-unroll31.32x').read_bytes());bank=Path('32x/generated/mm-object-bank.bin').read_bytes();slot=struct.unpack_from('>I',bank,48)[0]
s=Path('32x/objects-sh2.asm').read_text();needle='        mov.l @(20,r6),r1\n        mov.l r2,@r1';rep=f'''        mov.l #ObjectArtBank,r0
        mov.l @r0,r0
        cmp/eq #4,r0
        bf ObjectRectNoMerge
        mov.l #BGTexture+{slot},r0
        jmp @r0
        nop
ObjectRectNoMerge:
        mov.l @(20,r6),r1
        mov.l r2,@r1''';assert needle in s;s=s.replace(needle,rep,1);Path('TEMPfolder/rect-merge-objects.asm').write_text(s)
s=Path('32x/sh2.asm').read_text().replace('include "32x/objects-sh2.asm"','include "TEMPfolder/rect-merge-objects.asm"');Path('TEMPfolder/rect-merge-sh2.asm').write_text(s)
def assemble(n):
 p=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',f'TEMPfolder/{n}.asm,TEMPfolder/{n}.bin,,TEMPfolder/{n}.lst'],capture_output=True);assert not p.returncode,p.stdout+p.stderr
assemble('rect-merge-sh2');lst=Path('TEMPfolder/rect-merge-sh2.lst').read_text();label=lambda n:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',lst,re.M)[1],16)
k=f''' org 0
 mov.l r8,@-r15
 mov.l r9,@-r15
 mov.l r10,@-r15
 mov.l r11,@-r15
 mov.l @(20,r6),r1
 mov.l #{label('ObjectRectCountPointer')|0x20000000},r0
 mov.l @r0,r3
 mov.l @r3,r0
 tst r0,r0
 bt RectNew
 mov r1,r0
 add #-12,r0
 mov.l @(8,r0),r10
 mov r10,r8
 shlr16 r8
 extu.w r10,r9
 mulu.w r8,r9
 sts macl,r10
 mulu.w r4,r7
 sts macl,r3
 add r3,r10
 mov.l @r0,r11
 add r11,r8
 mov r2,r3
 add r4,r3
 cmp/gt r8,r3
 bf RectRightReady
 mov r3,r8
RectRightReady:
 cmp/gt r2,r11
 bf RectLeftReady
 mov r2,r11
RectLeftReady:
 sub r11,r8
 mov.l @(4,r0),r3
 add r3,r9
 mov r5,r0
 add r7,r0
 cmp/gt r9,r0
 bf RectBottomReady
 mov r0,r9
RectBottomReady:
 cmp/gt r5,r3
 bf RectTopReady
 mov r5,r3
RectTopReady:
 sub r3,r9
 mulu.w r8,r9
 sts macl,r0
 cmp/hi r10,r0
 bt RectNew
 mov r11,r2
 mov r3,r5
 mov r8,r4
 mov r9,r7
 add #-12,r1
 mov.l r2,@r1
 mov.l r5,@(4,r1)
 shll16 r4
 or r7,r4
 mov.l r4,@(8,r1)
 bra RectDone
 nop
RectNew:
 mov.l r2,@r1
 mov.l r5,@(4,r1)
 shll16 r4
 or r7,r4
 mov.l r4,@(8,r1)
 add #12,r1
 mov.l r1,@(20,r6)
 mov.l #{label('ObjectRectCountPointer')|0x20000000},r1
 mov.l @r1,r1
 mov.l @r1,r0
 add #1,r0
 mov.l r0,@r1
RectDone:
 mov.l @r15+,r11
 mov.l @r15+,r10
 mov.l @r15+,r9
 mov.l @r15+,r8
 rts
 mov #0,r0
 lits
''';Path('TEMPfolder/rect-merge-kernel.asm').write_text(k);assemble('rect-merge-kernel');kernel=Path('TEMPfolder/rect-merge-kernel.bin').read_bytes();assert len(kernel)<=512;print('kernel',len(kernel))
base[0x1e5700+slot:0x1e5700+slot+len(kernel)]=kernel;sh=Path('TEMPfolder/rect-merge-sh2.bin').read_bytes();print('payload',len(sh));assert len(sh)<=258048;base[0xa0000:0xa0000+len(sh)]=sh;struct.pack_into('>I',base,0x3dc,len(sh));struct.pack_into('>H',base,0x18e,sum(struct.unpack('>'+str((len(base)-512)//2)+'H',base[512:]))&65535);Path('TEMPfolder/mm31-rect-merge.32x').write_bytes(base)
