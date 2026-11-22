from pathlib import Path
import re
s=Path('TEMPfolder/boss-packed-candidate.lst').read_text()
own=set()
for f in ('_inc/Chaotix Kai.asm','_inc/Chaotix Kai Source.asm'):
 own.update(re.findall(r'^(\w+):',Path(f).read_text(),re.M))
out=[];seen=set()
for m in re.finditer(r'^([0-9A-F]{8})\s+(?:=([0-9A-F]+)\s+)?(?:[0-9A-F +]{0,40}\s+)?(\w+):',s,re.M):
 a,b,n=m.groups()
 if n not in own and n not in seen:out.append(f'{n}: equ ${b or a}');seen.add(n)
out.append('CB_KaiFlash: equ $39F000 ; syntax-only external callback')
Path('TEMPfolder/kai-syntax-symbols.asm').write_text('\n'.join(out)+'\n')
Path('TEMPfolder/kai-syntax.asm').write_text(' include "TEMPfolder/kai-syntax-symbols.asm"\n org $3B0000\n include "_inc/Chaotix Kai.asm"\n include "_inc/Chaotix Kai Source.asm"\n')
