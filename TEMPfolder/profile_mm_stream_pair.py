from pathlib import Path
for kind in('Column','Row'):
 s=Path(f'_inc/MM Stream Tile {kind}.asm').read_text();a=s.index('@firstLength:');b=s.index('@done:',a)
 delta='        addq.w #2,d2' if kind=='Column' else '        addi.w #$80,d2'
 mask='        andi.w #$F0FF,d2\n        subq.w #2,d2' if kind=='Column' else '        andi.w #$FF80,d2\n        subi.w #$80,d2'
 tail='''@firstLength:
        stopZ80
        waitZ80
        lea (vdp_control_port).l,a5
'''+('        move.w #$8F80,(a5)\n' if kind=='Column' else '')+'''        move.l #$9400977F,(a5)
        move.w #$96E3,(a5)
        move.w #$83,(v_vdp_buffer2).w
        andi.w #$7FFF,d2
        move.w d7,d1
        add.w d1,d1
        ori.w #$9300,d1
        swap d1
        move.w #$9580,d1
        bsr.w MM_UploadStagedStrip
        addi.w #$40,d1
'''+delta+'''
        bsr.w MM_UploadStagedStrip
        sub.w d7,d3
        beq.s @done
        move.w d7,d0
        add.w d0,d0
        subi.w #$40,d1
        add.w d0,d1
'''+mask+'''
        swap d1
        move.w d3,d0
        add.w d0,d0
        ori.w #$9300,d0
        move.w d0,d1
        swap d1
        bsr.w MM_UploadStagedStrip
        addi.w #$40,d1
'''+delta+'''
        bsr.w MM_UploadStagedStrip
'''
 s=s[:a]+tail+s[b:]
 if kind=='Column':s=s[:s.index('; Source staging is always')]+'''MM_UploadStagedStrip:
        move.l d1,(a5)
        move.w d2,(a5)
        move.w (v_vdp_buffer2).w,(a5)
        rts
'''
 Path(f'TEMPfolder/MM Pair {kind}.asm').write_text(s)
import os,sys,re,struct,subprocess
sys.path.insert(0,'tools');from test_32x_sonic import address
image=bytearray(Path(os.environ['MM_TEST_ROM']).read_bytes());code=Path('TEMPfolder/MM Pair Column.asm').read_text()+'\n org $7F800\n'+Path('TEMPfolder/MM Pair Row.asm').read_text();asm=' org $7F000\n'
for token in sorted(set(re.findall(r'\b(v_\w+|vdp_control_port|MM_VariantOffset|MM_RowSets)\b',code))):asm+=f'{token} equ ${address(token):X}\n'
code=code.replace('        stopZ80\n        waitZ80','        move.w #$100,($A11100).l\n@wait:\n        btst #0,($A11100).l\n        bne.s @wait').replace('        startZ80','        move.w #0,($A11100).l')
asm+=code;name='TEMPfolder/mm-stream-pair-candidate';Path(name+'.asm').write_text(asm);p=subprocess.run(['asm68k.exe','/p','/o','ae-',name+'.asm,'+name+'.bin'],capture_output=True);assert not p.returncode,p.stdout
raw=Path(name+'.bin').read_bytes();assert len(raw)<0xf00;assert image[0x7f000:0x7f000+len(raw)]==b'\xff'*len(raw);image[0x7f000:0x7f000+len(raw)]=raw;struct.pack_into('>HI',image,address('MM_StreamPackedColumn'),0x4ef9,0x7f000);struct.pack_into('>HI',image,address('MM_StreamPackedRow'),0x4ef9,0x7f800);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);Path(name+'.32x').write_bytes(image)
