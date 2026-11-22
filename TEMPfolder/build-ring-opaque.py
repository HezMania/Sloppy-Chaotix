from pathlib import Path
import re,struct,subprocess,json
R=Path.cwd();base=bytearray(Path('TEMPfolder/mm-unroll31.32x').read_bytes());bank=Path('32x/generated/mm-object-bank.bin').read_bytes();slot=struct.unpack_from('>I',bank,48)[0]
s=Path('32x/object-unmasked.asm').read_text();hook=f'''UnmaskedSourceReady:
        mov.l #ObjectArtBank,r0
        mov.l @r0,r0
        cmp/eq #4,r0
        bf RingSpanSkip
        cmp/eq r3,r1
        bf RingSpanSkip
        mov.l @(36,r6),r0
        mov.w @(4,r0),r0
        cmp/pz r0
        bf RingSpanSkip
        mov #5,r5
        cmp/hs r5,r0
        bt RingSpanSkip
        mov.l #BGTexture+{slot},r0
        jmp @r0
        nop
RingSpanSkip:
''';s=s.replace('UnmaskedSourceReady:\n',hook);Path('TEMPfolder/ring-span-unmasked.asm').write_text(s)
s=Path('32x/sh2.asm').read_text().replace('include "32x/object-unmasked.asm"','include "TEMPfolder/ring-span-unmasked.asm"');Path('TEMPfolder/ring-span-sh2.asm').write_text(s)
asm=str(R/'tools/32x/asmsh.exe')
def assemble(stem):
 p=subprocess.run([asm,'/p','/o','psh2,#+,l.,m+',f'TEMPfolder/{stem}.asm,TEMPfolder/{stem}.bin,,TEMPfolder/{stem}.lst'],capture_output=True);assert not p.returncode,p.stdout+p.stderr
assemble('ring-span-sh2');lst=Path('TEMPfolder/ring-span-sh2.lst').read_text();phase=int(re.search(r'^([0-9A-F]+)[^\n]*\bRingPhase:',lst,re.M)[1],16)
k=f''' org 0
 mov.l #{phase},r0
 mov.l @r0,r0
 shll2 r0
 shll2 r0
 shll r0
 mov r0,r11
 mova RingSpanRows,r0
 add r0,r11
 mov.w #512,r2
RingSpanRow:
 mov #2,r12
RingSpanRun:
 mov.b @r11+,r0
 extu.b r0,r0
 mov r0,r5
 and #15,r0
 tst r0,r0
 bt RingSpanNextRun
 mov r0,r10
 shlr2 r5
 shlr2 r5
 mov r7,r9
 add r5,r9
 mov r8,r13
 add r5,r13
 mov #16,r0
 sub r10,r0
 sub r0,r13
 shll2 r0
 mov r0,r5
 mova RingSpanCopy,r0
 add r5,r0
 jmp @r0
 nop
 cnop 0,4
RingSpanCopy:
'''
for n in range(16):k+=' mov.b @r9+,r0\n mov.b r0,'+('@r13'if n==0 else f'@({n},r13)')+'\n'
k+='''RingSpanNextRun:
 dt r12
 bf RingSpanRun
 add r1,r7
 add r2,r8
 dt r4
 bf RingSpanRow
 rts
 mov #1,r0
 lits
 cnop 0,4
RingSpanRows:
'''
a=Path('32x/generated/object-pixels.bin').read_bytes()
for off,w,flip in[(0,16,0),(256,16,0),(512,16,0),(768,8,0),(896,8,0),(768,8,1),(512,16,1),(256,16,1)]:
 data=[]
 for y in range(16):
  row=a[off+y*w:off+(y+1)*w];row=row[::-1]if flip else row;runs=[];x=0
  while x<w:
   if not row[x]:x+=1;continue
   start=x
   while x<w and row[x]:x+=1
   runs.append((start<<4)|(x-start))
  assert len(runs)<=2
  data.extend(runs+[0]*(2-len(runs)))
 k+=' dc.b '+','.join(map(str,data))+'\n'
Path('TEMPfolder/ring-span-kernel.asm').write_text(k);assemble('ring-span-kernel');kernel=Path('TEMPfolder/ring-span-kernel.bin').read_bytes();print('kernel',len(kernel),'slot',slot);assert len(kernel)<=1024
base[0x1e5700+slot:0x1e5700+slot+len(kernel)]=kernel
sh=Path('TEMPfolder/ring-span-sh2.bin').read_bytes();print('payload',len(sh));assert len(sh)<=258048;base[0xa0000:0xa0000+len(sh)]=sh;struct.pack_into('>I',base,0x3dc,len(sh));struct.pack_into('>H',base,0x18e,sum(struct.unpack('>'+str((len(base)-512)//2)+'H',base[512:]))&65535);Path('TEMPfolder/mm31-ring-opaque.32x').write_bytes(base)


