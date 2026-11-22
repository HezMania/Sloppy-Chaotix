from pathlib import Path
import re
s=Path('../chaotix-master/src/main.asm').read_text();labels=['Obj2_0084','Obj2_008C','Obj2_0090','Obj2_00D8','Obj2_00E8','Obj2_00EC','Obj2_0120','Obj2_0128','Obj2_0130','Obj2_0138','Obj2_0140','Obj2_0144','Obj2_01CC','Obj2_0298','Obj2_0308','Obj2_0310']
for label in labels:
 a=s.index('\n'+label+':');end=s.find('\nObj2_',a+len(label));chunk=s[a:end if end!=-1 else a+5000];print(label)
 for l in chunk.splitlines():
  if re.search(r'lea\s+[^,]+,a1|#\$2[8D]|#unk_|#off_|#\$[0-9A-F]{4,}',l,re.I) and ('var20' in l or 'Sprite' in l or 'a1' in l or 'var36' in l):print(l.strip())
