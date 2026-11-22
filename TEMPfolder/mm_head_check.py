import sys,subprocess
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
t.LIST=Path('TEMPfolder/mm-integration26.lst');s=Path('_inc/MM Objects.asm').read_text();s=s[:s.index('MM_ChildDisplay:')];e='Hybrid32X equ 1\nv_mm_motion equ $FFFF9F20\nv_screenposx equ $FFFFF700\nv_screenposy equ $FFFFF704\nobX equ $10\nobY equ $14\nobMap equ $C\n';e+='\n'.join(f'{n} equ ${t.address(n):X}'for n in('AA_Init','Map_MMObjects','Mars_QueueMMObject','DisplaySprite','MM_Delete'))+'\n org $7F000\n';p=Path('TEMPfolder/mm-unload-head-check.asm');p.write_text(e+s);q=subprocess.run(['asm68k.exe','/p','/o','ae-',str(p)+',TEMPfolder/mm-unload-head-check.bin'],capture_output=True,text=True);print(q.stdout+q.stderr);assert q.returncode==0
