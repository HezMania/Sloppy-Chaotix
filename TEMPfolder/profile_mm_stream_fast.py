import os,sys,re,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
image=bytearray(Path(os.environ['MM_TEST_ROM']).read_bytes());code=Path('TEMPfolder/MM Fast Column.asm').read_text()+'\n        even\nMM_RowCandidateEntry:\n'+Path('TEMPfolder/MM Fast Row.asm').read_text();asm=' org $7F000\n'
for token in sorted(set(re.findall(r'\b(v_\w+|vdp_control_port|MM_VariantOffset|MM_RowSets|BBZ_UploadArt)\b',code))):asm+=f'{token} equ ${address(token):X}\n'
code=code.replace('        stopZ80\n        waitZ80','        move.w #$100,($A11100).l\n@wait:\n        btst #0,($A11100).l\n        bne.s @wait').replace('        startZ80','        move.w #0,($A11100).l')
asm+=code;Path('TEMPfolder/mm-stream-fast-candidate.asm').write_text(asm);p=subprocess.run(['asm68k.exe','/p','/o','ae-','TEMPfolder/mm-stream-fast-candidate.asm,TEMPfolder/mm-stream-fast-candidate.bin'],capture_output=True);assert not p.returncode,p.stdout
raw=Path('TEMPfolder/mm-stream-fast-candidate.bin').read_bytes();assert image[0x7f000:0x7f000+len(raw)]==b'\xff'*len(raw);image[0x7f000:0x7f000+len(raw)]=raw
# This diagnostic ROM enters only MM, so the shared entry can target it.
struct.pack_into('>HI',image,address('BBZ_StreamTileColumn'),0x4ef9,0x7f000);struct.pack_into('>HI',image,address('BBZ_StreamPackedRow'),0x4ef9,0x7f000+374);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);Path('TEMPfolder/mm-stream-fast-candidate.32x').write_bytes(image);print(len(raw))
