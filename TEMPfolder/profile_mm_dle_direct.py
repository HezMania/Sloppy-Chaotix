import os,sys,re,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
base=Path(os.environ['MM_TEST_ROM']).read_bytes();original=address('DeformLayers');body=Path('_inc/DeformLayers.asm').read_text().split('DeformLayers:',1)[1].split('; End of function DeformLayers')[0];body=body[:body.index('\t\tmoveq\t#0,d0')]+ '        jmp (MM_Deform).l\n'
body=re.sub(r'bsr.w\s+(\w+)',r'jsr (\1).l',body)
for variant in('before','after'):
 code=body
 if variant=='after':
  code=code.replace('jsr (DynamicLevelEvents).l','nop')
  code=code.replace('        endc','        endc\n        jsr (DynamicLevelEvents).l',1)
 code='        cmpi.b #5,(v_zone).w\n        beq.s runMM\n        tst.b (f_nobgscroll).w\n        beq.s nativeScroll\n        rts\nnativeScroll:\n        jmp ($%X).l\nrunMM:\n'% (original+8)+code
 asm=' org $7F800\nHybrid32X equ 1\nid_Level equ 12\n'
 for token in sorted(set(re.findall(r'\b(v_\w+|f_nobgscroll|ScrollHoriz|ScrollVertical|DynamicLevelEvents|Mars_Publish|MM_Deform)\b',code))):asm+=f'{token} equ ${address(token):X}\n'
 asm+=code;name='TEMPfolder/mm-dle-direct-'+variant;Path(name+'.asm').write_text(asm);p=subprocess.run(['asm68k.exe','/p','/o','ae-',name+'.asm,'+name+'.bin'],capture_output=True);assert not p.returncode,p.stdout
 raw=Path(name+'.bin').read_bytes();image=bytearray(base);assert len(raw)<0x700;assert image[0x7f800:0x7f800+len(raw)]==b'\xff'*len(raw);image[0x7f800:0x7f800+len(raw)]=raw;struct.pack_into('>HI',image,original,0x4ef9,0x7f800);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);Path(name+'.32x').write_bytes(image)
