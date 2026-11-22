import re
from pathlib import Path
s=Path('../chaotix-master/src/main.asm').read_text()
for lab in ('loc_89D09A','off_8A6BE2'):
 a=s.index('\n'+lab+':');print(s[a:a+600])
a=s.index('\noff_8A6BE2:');b=s[a:a+6000];labels=re.findall(r'^\s*dc.w\s+(\w+)-\*',b,re.M)
for i in (42,43):
 lab=labels[i];a=s.index('\n'+lab+':');print('AA274',i,lab,s[a:a+800])
