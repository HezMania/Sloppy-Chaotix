import re
from pathlib import Path
s=Path('../chaotix-master/src/main.asm').read_text()
for lab in ('Obj2_0148','Obj2_014C','Obj2_0150','Obj2_0154'):
 a=s.index('\n'+lab+':');m=re.search(r'\nObj[^\n]+:',s[a+1:]);b=s[a:a+1+m.start()] if m else s[a:a+5000]
 print(lab,re.findall(r'move\.\w\s+#\$([0-9A-F]+),\$(10|20)\(a6\)',b))
