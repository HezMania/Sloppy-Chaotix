import os,sys,struct,subprocess,shutil
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
root=Path.cwd();t.LIST=root/'TEMPfolder/mm-integration26.lst';src=(root/'_inc/MM Objects.asm').read_text();src=src[src.index('MM_SetSpawnBounds:'):src.index('MM_ChildDisplay:')];equ='v_screenposx equ $FFFFF700\nv_screenposy equ $FFFFF704\nMM_SourceBoundsValid equ $FFFF9F41\nMM_SourceBounds equ $FFFF9F42\nMM_SourceCamera equ $FFFF9F4A\nobX equ $10\nobY equ $14\n';stem=root/'TEMPfolder/mm-unload-cached26';stem.with_suffix('.asm').write_text(equ+' org $7F000\n jmp (MM_Unload).l\n'+src+f'\nMM_Delete:jmp (${t.address("MM_Delete"):X}).l\n');p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
b=bytearray((root/'TEMPfolder/mm-integration26.32x').read_bytes());payload=stem.with_suffix('.bin').read_bytes();b[0x7f000:0x7f000+len(payload)]=payload;struct.pack_into('>HI',b,t.address('MM_Unload'),0x4ef9,0x7f000);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);stem.with_suffix('.32x').write_bytes(b);t.ROM=stem.with_suffix('.32x');out=root/'TEMPfolder/mm-unload-cached26';out.mkdir(exist_ok=True);t.OUT=out;shutil.copyfile(root/'32x/generated/mm-render-source.json',out/'mm-render-source.json')
for mode in(1,3):
 try:print(mode,t.busy('auto',0,mode,False,30,2),flush=True)
 except AssertionError as e:print(mode,'RESULT',e,flush=True)
os._exit(0)
