from pathlib import Path
p=Path('TEMPfolder/MM Cache.asm');s=p.read_text().split('MM_RowCoverageMasks:')[0];a=s.index('MM_CacheRow:');b=s.index('MM_CacheColumn:');s=s[:a]+'''MM_CacheRow:
        bsr.w MM_CacheEntry
        move.l a2,-(sp)
        lea (MM_RowCoverageMasks).l,a2
        move.w d5,d0
        andi.w #$70,d0
        lsr.w #1,d0
        add.w d7,d0
        subq.w #1,d0
        move.b (a2,d0.w),d0
        move.w d4,d1
        andi.w #$70,d1
        lsr.w #4,d1
        lea 4(a3,d1.w),a3
        moveq #0,d1
        move.b (a3),d1
        and.b d0,d1
        cmp.b d0,d1
        beq.s @covered
        or.b d0,(a3)
        bset #31,d3
@covered:
        movea.l (sp)+,a2
        rts
'''+s[b:]
s=s.replace('        bsr.w MM_CacheEntry\n','        bsr.w MM_CacheEntry\n        move.l 4(a3),d0\n        and.l 8(a3),d0\n        not.l d0\n        bne.s @notFull\n        rts\n@notFull:\n')
s+='MM_RowCoverageMasks: dc.b '+','.join(str(((1<<n)-1)<<x&255)for x in range(8)for n in range(1,9))+'\n        even\n'
s+='MM_ColumnCoverageMasks: dc.l '+','.join(f'${0x01010101<<x:08X}'for x in range(8))+'\n'
s+='MM_YCoverageMasks:\n'
for y in range(8):
 for n in range(1,9):
  mask=bytes(255 if y<=k<y+n else 0 for k in range(8));s+=' dc.b '+','.join(str(v)for v in mask)+'\n'
p.write_text(s)
for kind in('Row','Column'):
 s=Path(f'_inc/MM Stream Tile {kind}.asm').read_text();s=s.replace('        move.w d6,d3','        moveq #0,d3\n        move.w d6,d3').replace('        movea.l (a2,d1.w),a0','        movea.l (a2,d1.w),a0\n        move.l a0,d2')
 s=s.replace('@length:\n','@length:\n        bsr.w MM_Cache'+kind+'\n')
 if kind=='Row':
  row='''        move.w d4,d0
        lsr.w #5,d0
        andi.w #$7C,d0
@layoutRowReady:
        movea.w (a4,d0.w),a3
'''
  assert row in s;s=s.replace(row,'');s=s.replace('@stripe:\n','@stripe:\n'+row)
  s=s.replace('        move.w (sp)+,d5','        move.w (sp)+,d5\n        tst.l d3\n        bpl.w @restore')
 else:
  s=s.replace('        move.w (sp)+,d4','        move.w (sp)+,d4\n        tst.l d3\n        bpl.w @restore')
  s=s.replace('        movem.l (sp)+,d0-d7/a0-a6','@restore:\n        movem.l (sp)+,d0-d7/a0-a6')
 s=s.replace('bne.s @stripe','bne.w @stripe');Path(f'TEMPfolder/MM Cache {kind}.asm').write_text(s)
import os,sys,re,struct,subprocess
sys.path.insert(0,'tools');from test_32x_sonic import address
image=bytearray(Path(os.environ['MM_TEST_ROM']).read_bytes());col=Path('TEMPfolder/MM Cache Column.asm').read_text();row=Path('TEMPfolder/MM Cache Row.asm').read_text();code=col+'\n org $7F800\n'+row+'\n'+Path('TEMPfolder/MM Cache.asm').read_text()
asm=' org $7F000\n'
for token in sorted(set(re.findall(r'\b(v_\w+|vdp_control_port|MM_VariantOffset|MM_RowSets)\b',code))):asm+=f'{token} equ ${address(token):X}\n'
code=code.replace('        stopZ80\n        waitZ80','        move.w #$100,($A11100).l\n@wait:\n        btst #0,($A11100).l\n        bne.s @wait').replace('        startZ80','        move.w #0,($A11100).l')
asm+=code;Path('TEMPfolder/mm-tag-full-candidate.asm').write_text(asm);p=subprocess.run(['asm68k.exe','/p','/o','ae-','TEMPfolder/mm-tag-full-candidate.asm,TEMPfolder/mm-tag-full-candidate.bin'],capture_output=True);assert not p.returncode,p.stdout
raw=Path('TEMPfolder/mm-tag-full-candidate.bin').read_bytes();assert len(raw)<0xf00,(len(raw),'overflow');assert image[0x7f000:0x7f000+len(raw)]==b'\xff'*len(raw);image[0x7f000:0x7f000+len(raw)]=raw
struct.pack_into('>HI',image,address('BBZ_StreamTileColumn'),0x4ef9,0x7f000);struct.pack_into('>HI',image,address('BBZ_StreamPackedRow'),0x4ef9,0x7f800);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);Path('TEMPfolder/mm-tag-full-candidate.32x').write_bytes(image);print(len(raw))
