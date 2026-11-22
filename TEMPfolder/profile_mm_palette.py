import os,sys,re,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
image=bytearray(Path(os.environ['MM_TEST_ROM']).read_bytes());code='MM_FastPalette:'+Path('_inc/MM Scenery.asm').read_text().split('MM_PaletteCycle:',1)[1].split('MM_AnimateEarly:',1)[0]
code=code.replace('        bsr.w MM_GetScenery\n        bsr.w MM_InitScenery','        btst #0,(v_mm_scenery+6).w\n        bne.s @initReady\n        jsr (MM_GetScenery).l\n        jsr (MM_InitScenery).l\n@initReady:').replace('        movea.l 24(a6),a0','        lea (MM_Cycles009B930A).l,a0')
asm=' org $7FC00\n'
for token in sorted(set(re.findall(r'\b(v_\w+|MM_GetScenery|MM_InitScenery|AA_ApplyPalette|MM_Cycles009B930A)\b',code))):asm+=f'{token} equ ${address(token):X}\n'
asm+=code;Path('TEMPfolder/mm-palette-candidate.asm').write_text(asm);p=subprocess.run(['asm68k.exe','/p','/o','ae-','TEMPfolder/mm-palette-candidate.asm,TEMPfolder/mm-palette-candidate.bin'],capture_output=True);assert not p.returncode,p.stdout
raw=Path('TEMPfolder/mm-palette-candidate.bin').read_bytes();assert image[0x7fc00:0x7fc00+len(raw)]==b'\xff'*len(raw);image[0x7fc00:0x7fc00+len(raw)]=raw;struct.pack_into('>HI',image,address('MM_PaletteCycle'),0x4ef9,0x7fc00);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);Path('TEMPfolder/mm-palette-candidate.32x').write_bytes(image)
