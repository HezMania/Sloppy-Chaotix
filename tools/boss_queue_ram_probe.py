"""Build a TEST-ONLY RAM copy of native queue code for fetch-cost diagnosis.

B000..BFFF is used only by the IRQ-masked standalone mailbox executor. This
does not allocate shipping gameplay RAM or claim those bytes are free live.
"""
import os,re,subprocess
from pathlib import Path
from test_32x_sonic import address
R=Path(__file__).resolve().parents[1]

def install(core):
 source=(R/'32x/boss-queue68k.asm').read_text().split('CB_LoadResources:')[0]
 egg=(R/'32x/egg-queue68k.asm').read_text();source+='\n'+egg[egg.index('EB_Record:'):egg.index('EB_QueueLostRing:')]
 native=(R/'32x/boss-pipeline-native.asm').read_text();tail=native[native.index('BPN_RecordExact:'):]
 next_label=re.search(r'(?m)^BPN_\w+:',tail[len('BPN_RecordExact:'):])
 if next_label:tail=tail[:len('BPN_RecordExact:')+next_label.start()]
 source+='\n'+tail
 defined=set(re.findall(r'(?m)^([A-Za-z_]\w*)\s*(?::|equ\b)',source))
 identifiers=set(re.findall(r'\b(?:CB_|EB_|BPN_|v_)[A-Za-z0-9_]+\b',source))
 external=identifiers-defined
 equates='\n'.join(f'{n}: equ ${address(n):X}' for n in sorted(external))
 bridges={}
 def branch(m):
  indent,op,target,comment=m.groups()
  if target not in external:return m[0]
  if op=='bra':return f'{indent}jmp ({target}).l'
  if op=='bsr':return f'{indent}jsr ({target}).l'
  name='RAMBridge_'+target;bridges[name]=target
  return f'{indent}{op}.w {name}'
 source=re.sub(r'(?m)^(\s*)(b\w+)\.[sw]\s+([A-Za-z_]\w*)\s*(;[^\n]*)?$',branch,source)
 source+='\n'+'\n'.join(f'{n}: jmp ({target}).l' for n,target in bridges.items())
 stem=R/f'TEMPfolder/queue-ram-code-{os.getpid()}'
 stem.with_suffix('.asm').write_text(' org $FFFFB000\n'+equates+'\n'+source)
 p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))+',,'+str(stem.with_suffix('.lst'))],capture_output=True)
 assert not p.returncode,p.stdout+p.stderr
 code=stem.with_suffix('.bin').read_bytes();assert len(code)<=4096,len(code)
 for i,b in enumerate(code):core.byte(0xb000+i,b)
 text=stem.with_suffix('.lst').read_text()
 labels={n:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',text,re.M)[1],16) for n in ('CB_Queue','EB_Record')}
 return labels,len(code)
