from pathlib import Path
for kind in ('Column','Row'):
 s=Path(f'_inc/MM Stream Tile {kind}.asm').read_text();s=s.replace('@source:\n        lsl.w #2,d1','@source:\n        move.w d1,d2\n        lsl.w #2,d1')
 if kind=='Column':start=s.index('        move.w d7,d0\n        add.w d0,d0\n        subq.w #1,d0\n@gather:');end=s.index('        sub.w d7,d6',start)
 else:start=s.index('        move.w d7,d0\n        subq.w #1,d0\n@copy:');end=s.index('        sub.w d7,d6',start)
 old=s[start:end]
 fast='''        tst.w d2
        bne.s @nonblank
        moveq #0,d0
        move.w d7,d1
        subq.w #1,d1
@fillBlank:
        move.l d0,(a1)+
        move.l d0,(a5)+
        dbf d1,@fillBlank
        bra.s @gathered
@nonblank:
'''+old+'@gathered:\n'
 s=(s[:start]+fast+s[end:]).replace('bne.s @stripe','bne.w @stripe');Path(f'TEMPfolder/MM Blank {kind}.asm').write_text(s)
import os,sys,re,struct,subprocess
sys.path.insert(0,'tools');from test_32x_sonic import address
image=bytearray(Path(os.environ['MM_TEST_ROM']).read_bytes());col=Path('TEMPfolder/MM Blank Column.asm').read_text();row=Path('TEMPfolder/MM Blank Row.asm').read_text();code=col+'\n org $7F800\n'+row
asm=' org $7F000\n'
for token in sorted(set(re.findall(r'\b(v_\w+|vdp_control_port|MM_VariantOffset|MM_RowSets)\b',code))):asm+=f'{token} equ ${address(token):X}\n'
code=code.replace('        stopZ80\n        waitZ80','        move.w #$100,($A11100).l\n@wait:\n        btst #0,($A11100).l\n        bne.s @wait').replace('        startZ80','        move.w #0,($A11100).l')
asm+=code;Path('TEMPfolder/mm-blank-candidate.asm').write_text(asm);p=subprocess.run(['asm68k.exe','/p','/o','ae-','TEMPfolder/mm-blank-candidate.asm,TEMPfolder/mm-blank-candidate.bin'],capture_output=True);assert not p.returncode,p.stdout
raw=Path('TEMPfolder/mm-blank-candidate.bin').read_bytes();assert image[0x7f000:0x7f000+len(raw)]==b'\xff'*len(raw);image[0x7f000:0x7f000+len(raw)]=raw
struct.pack_into('>HI',image,address('BBZ_StreamTileColumn'),0x4ef9,0x7f000);struct.pack_into('>HI',image,address('BBZ_StreamPackedRow'),0x4ef9,0x7f800);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);Path('TEMPfolder/mm-blank-candidate.32x').write_bytes(image)
